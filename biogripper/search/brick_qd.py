"""Per-brick MAP-Elites (plan Task 14b, decision D5): one 8 x 8 grid archive per brick family
over the two bench descriptors, with the brick YAML ranges as design variables.

- Design variables: every parameter of the brick YAML with a range or an enum of two or more
  values, scaled to [0, 1]; integer ranges are rounded, enums are the rounded index
  (`ParamSpace`). Single-valued enums keep their value, and so do the parameters that
  bench.yaml `search.frozen` lists for the family (held at the brick YAML default: a key the
  bench cannot score, such as `pad_plain.infill_pct`, which changes only the mass there).
- Constraints: `check_params`, the validator on the bench design (brick_geometry included)
  and the quick DfM proxy, all inside `bench()`; an invalid candidate counts against the
  budget and is logged with its reason. Before that, `ParamSpace.decode` applies the family's
  genome coupling (`bench.couple_params`: an enum combination the brick refuses becomes the one
  the grammar sampler draws; 2026-11-17, tip_corner_scraper tooth_prebent in PETG as tooth),
  counted as `n_coupled` and logged per evaluation in the `coupled` column.
- Emitter: the first `random_init` evaluations (200) are uniform in the box; then each
  candidate is a uniformly chosen elite plus Gaussian noise of `sigma` (0.1) of each range,
  clipped. Candidates are generated in batches of `batch` (32) from the archive as it stood
  after the previous batch and evaluated in parallel (`processes`, 16), so a seed gives the
  same archive for any number of processes.
- Archive: pyribs `GridArchive(solution_dim=len(params), dims=[8, 8])`. Each raw descriptor
  is mapped to its bin (log10 for `scale: log`, values outside the range in the edge bins)
  and offered at bin + 0.5, as `CompositionArchive` does, so the bins are exactly those of
  `experiments/bricks/bench.yaml`.
- Calibration coupons (`pick_calibration_elites`): the best elite, then greedy farthest-point
  in descriptor space (bin coordinates) among elites with fitness >= 0.7 of the best.

On disk (`out_dir`): `archive.parquet` (one row per elite), `elites.yaml` (run summary, the
calibration elites and every elite with parameters, descriptors, fitness and metrics),
`evals.csv` (every evaluation with its reason when invalid; `fitness_sd` over the bench's replicate
runs when the bench has them, segment bench version 9) and `heatmap.png`. Restricted
families (`restricted: true`) write under `assets/restricted/out/bricks/` only.
"""

from __future__ import annotations

import concurrent.futures as cf
import contextlib
import csv
import json
import math
import multiprocessing as mp
import pathlib
import time
from dataclasses import dataclass, field

import numpy as np
import pandas as pd
import typer
import yaml
from ribs.archives import GridArchive

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import BrickSpec, load_registry
from biogripper.search.threads import bound_occt_pool, bounded_thread_env
from biogripper.sim import bench as B

STATUS = {0: "not_better", 1: "improved", 2: "new"}
EXPERIMENTS = pathlib.Path("experiments/bricks")
RESTRICTED = pathlib.Path("assets/restricted/out/bricks")
QD_STATUSES = ("template", "available")   # `--all`: families whose CAD builds (plan Step 5)


# ------------------------------------------------------------------ parameter space


@dataclass
class ParamSpace:
    names: list[str]
    kinds: list[str]           # float | int | enum
    lo: list[float]
    hi: list[float]
    choices: list[list]
    fixed: dict = field(default_factory=dict)
    family: str = ""           # for the genome coupling (`bench.couple_params`)

    @classmethod
    def from_spec(cls, spec: BrickSpec, frozen: list[str] | tuple[str, ...] = ()) -> ParamSpace:
        """`frozen`: parameters held at the YAML default (bench.yaml `search.frozen.<family>`)."""
        names, kinds, lo, hi, choices, fixed = [], [], [], [], [], {}
        unknown = set(frozen) - set(spec.params)
        if unknown:
            raise KeyError(f"{spec.name}: frozen parameters {sorted(unknown)} not in the brick YAML")
        for k, ps in spec.params.items():
            if not ps.drawn:   # not in the genome, not stored (2026-11-03, vertebra `chain`)
                continue
            if k in frozen:
                fixed[k] = ps.default
                continue
            if ps.enum is not None:
                if len(ps.enum) < 2:
                    fixed[k] = ps.enum[0]
                    continue
                names.append(k)
                kinds.append("enum")
                lo.append(0.0)
                hi.append(float(len(ps.enum)))
                choices.append(list(ps.enum))
            elif ps.min is not None and ps.max is not None:
                is_int = (isinstance(ps.default, int) and not isinstance(ps.default, bool)
                          and float(ps.min).is_integer() and float(ps.max).is_integer())
                names.append(k)
                kinds.append("int" if is_int else "float")
                lo.append(float(ps.min))
                hi.append(float(ps.max))
                choices.append([])
        return cls(names, kinds, lo, hi, choices, fixed, spec.name)

    @property
    def dim(self) -> int:
        return len(self.names)

    def decode(self, x: np.ndarray, couple: bool = True) -> dict:
        """The parameters of genome `x`; with `couple` (default) after the family's coupling
        (`bench.couple_params`: an enum combination the brick refuses becomes the one the grammar
        sampler draws, 2026-11-17), so the logged parameters are the evaluated design."""
        out = self._decode(x)
        return B.couple_params(self.family, out)[0] if couple else out

    def coupled(self, x: np.ndarray) -> bool:
        """Whether `decode(x)` changed the raw genome's parameters (counted in the run)."""
        return B.couple_params(self.family, self._decode(x))[1]

    def _decode(self, x: np.ndarray) -> dict:
        out = dict(self.fixed)
        for i, k in enumerate(self.names):
            u = float(min(1.0, max(0.0, x[i])))
            if self.kinds[i] == "enum":
                n = len(self.choices[i])
                out[k] = self.choices[i][min(n - 1, math.floor(u * n))]
            else:
                v = self.lo[i] + u * (self.hi[i] - self.lo[i])
                out[k] = round(v) if self.kinds[i] == "int" else round(v, 3)
        return out

    def encode(self, params: dict) -> np.ndarray:
        x = np.zeros(self.dim)
        for i, k in enumerate(self.names):
            v = params.get(k)
            if self.kinds[i] == "enum":
                n = len(self.choices[i])
                x[i] = (self.choices[i].index(v) + 0.5) / n if v in self.choices[i] else 0.5
            else:
                x[i] = (float(v) - self.lo[i]) / (self.hi[i] - self.lo[i]) if v is not None else 0.5
        return x


def frozen_params(family: str, cfg: dict) -> list[str]:
    """bench.yaml `search.frozen.<family>`: parameters the search holds at their defaults."""
    return list(((cfg.get("search") or {}).get("frozen") or {}).get(family) or [])


def _params_key(p: dict) -> str:
    return json.dumps(p, sort_keys=True, default=str)


# ------------------------------------------------------------------ archive


class BrickArchive:
    def __init__(self, family: str, reg: dict[str, BrickSpec] | None = None, cfg: dict | None = None):
        self.family = family
        self.cfg = cfg or B.load_bench_config()
        self.reg = reg if reg is not None else load_registry()
        self.group = B.group_of(family, self.cfg)
        self.gcfg = self.cfg["groups"][self.group]
        self.space = ParamSpace.from_spec(self.reg[family], frozen_params(family, self.cfg))
        self.dims = [int(v) for v in self.cfg["search"]["grid"]]
        self.grid = GridArchive(solution_dim=max(1, self.space.dim), dims=self.dims,
                                ranges=[(0, n) for n in self.dims])
        self._meta: dict[tuple[int, int], dict] = {}
        self.history: list[dict] = []
        self.n_evals = 0
        self.n_invalid = 0
        self.n_coupled = 0
        self.run_info: dict = {}

    @property
    def restricted(self) -> bool:
        return bool(self.reg[self.family].restricted)

    @property
    def n_cells(self) -> int:
        return int(np.prod(self.dims))

    def cell(self, d1: float, d2: float) -> tuple[int, int]:
        return (B.descriptor_bin(d1, self.gcfg["d1"], self.dims[0]), B.descriptor_bin(d2, self.gcfg["d2"], self.dims[1]))

    def add(self, x: np.ndarray, params: dict, r: B.BenchResult, idx: int, batch: int, cached: bool = False,
            coupled: bool = False) -> str:
        """Record one evaluation and offer it to the grid. `coupled`: the genome's raw parameters
        were mapped by `bench.couple_params` (logged; `params` is what was evaluated)."""
        self.n_evals += 1
        self.n_coupled += int(coupled)
        row = {"eval": idx, "batch": batch, "valid": r.valid, "reason": r.reason, "fitness": r.fitness,
               "d1": r.d1, "d2": r.d2, "cell": None, "status": "invalid", "cached": cached,
               "ms": r.metrics.get("ms"), "fitness_sd": r.metrics.get("fitness_sd"), "params": params,
               "coupled": coupled}
        if not r.valid:
            self.n_invalid += 1
            self.history.append(row)
            return "invalid"
        cell = self.cell(r.d1, r.d2)
        sol = np.asarray(x, float).reshape(1, -1) if self.space.dim else np.zeros((1, 1))
        add = self.grid.add(sol, objective=np.array([r.fitness]), measures=np.array([[c + 0.5 for c in cell]]))
        status = STATUS[int(add["status"][0])]
        if status != "not_better":
            self._meta[cell] = {"params": params, "d1": float(r.d1), "d2": float(r.d2), "fitness": float(r.fitness),
                                "eval": idx, "metrics": {k: v for k, v in r.metrics.items() if k != "dfm"}}
        row.update(cell=list(cell), status=status)
        self.history.append(row)
        return status

    # ------------------------------------------------------------- queries

    def elite_rows(self) -> list[dict]:
        data = self.grid.data()
        rows = []
        for sol, obj, meas in zip(data["solution"], data["objective"], data["measures"], strict=True):
            cell = tuple(int(m) for m in meas)
            rows.append({"cell": cell, "x": [float(v) for v in sol], **self._meta[cell], "fitness": float(obj)})
        return sorted(rows, key=lambda r: -r["fitness"])

    def elites_x(self) -> list[np.ndarray]:
        return [np.asarray(r["x"], float) for r in self.elite_rows()]

    def __len__(self) -> int:
        return len(self.grid)

    def coverage(self) -> float:
        return len(self.grid) / self.n_cells

    def qd_score(self) -> float:
        """Sum of elite fitness (fitness is in [0, 1], no offset)."""
        return float(sum(max(0.0, r["fitness"]) for r in self.elite_rows()))

    def best_fitness(self) -> float:
        rows = self.elite_rows()
        return rows[0]["fitness"] if rows else float("nan")

    def summary(self) -> dict:
        rows = self.elite_rows()
        flagged = sum(bool(elite_flags(r)) for r in rows)
        return {"family": self.family, "group": self.group, "restricted": self.restricted,
                "evals": self.n_evals, "invalid": self.n_invalid, "n_elites": len(rows),
                **({"n_flagged_stalled": flagged} if flagged else {}),
                **({"n_coupled": self.n_coupled} if self.n_coupled else {}),
                "coverage": round(self.coverage(), 4), "qd_score": round(self.qd_score(), 4),
                "best_fitness": None if not rows else round(rows[0]["fitness"], 4), **self.run_info}

    # ------------------------------------------------------------- disk

    def save(self, out_dir: str | pathlib.Path) -> pathlib.Path:
        out = pathlib.Path(out_dir)
        _guard_restricted(self, out)
        out.mkdir(parents=True, exist_ok=True)
        rows = self.elite_rows()
        df = pd.DataFrame([{"cell_d1": r["cell"][0], "cell_d2": r["cell"][1], "d1": r["d1"], "d2": r["d2"],
                            "fitness": r["fitness"], "eval": r["eval"], "params": _params_key(r["params"]),
                            **{f"x_{n}": v for n, v in zip(self.space.names, r["x"])}} for r in rows])
        df.to_parquet(out / "archive.parquet", index=False)
        coupons = pick_calibration_elites(self, k=int(self.cfg["search"]["coupons"]),
                                          min_ratio=float(self.cfg["search"]["min_fitness_ratio"]))
        doc = {**self.summary(), "bench_version": self.cfg.get("version"),
               "descriptors": {"d1": self.gcfg["d1"], "d2": self.gcfg["d2"], "bins": self.dims},
               # the family's own weights (tips: fitness_by_family, options.media_fitness), as the bench scores it
               "fitness": B.fitness_weights(self.family, self.gcfg),
               "calibration_elites": [_elite_doc(e) for e in coupons],
               "elites": [_elite_doc(r) for r in rows]}
        (out / "elites.yaml").write_text(yaml.safe_dump(_plain(doc), sort_keys=False, width=110))
        with open(out / "evals.csv", "w", newline="") as f:
            w = csv.writer(f)
            # fitness_sd: the sd over the bench's replicate runs (segment bench version 9), when it has them
            sd_col = any(h.get("fitness_sd") is not None for h in self.history)
            # coupled: the genome's raw parameters mapped by bench.couple_params (2026-11-17), when any were
            cp_col = any(h.get("coupled") for h in self.history)
            w.writerow(["eval", "batch", "valid", "reason", "fitness", "d1", "d2", "cell_d1", "cell_d2", "status",
                        "cached", "ms", *(["fitness_sd"] if sd_col else []), *(["coupled"] if cp_col else []),
                        "params"])
            for h in self.history:
                c = h["cell"] or [None, None]
                w.writerow([h["eval"], h["batch"], int(h["valid"]), h["reason"], round(h["fitness"], 6),
                            _num(h["d1"]), _num(h["d2"]), c[0], c[1], h["status"], int(h["cached"]), h["ms"],
                            *([_num(h.get("fitness_sd"))] if sd_col else []),
                            *([int(bool(h.get("coupled")))] if cp_col else []), _params_key(h["params"])])
        self.heatmap(out / "heatmap.png", coupons)
        return out

    def heatmap(self, path_png, coupons: list[dict] | None = None) -> None:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        n1, n2 = self.dims
        grid = np.full((n2, n1), np.nan)
        for r in self.elite_rows():
            grid[r["cell"][1], r["cell"][0]] = r["fitness"]
        fig, ax = plt.subplots(figsize=(6.4, 5.2))
        im = ax.imshow(grid, origin="lower", cmap="viridis", vmin=0, vmax=1, interpolation="nearest")
        ax.set_xticks(np.arange(n1 + 1) - 0.5, [_edge(self.gcfg["d1"], n1, k) for k in range(n1 + 1)], rotation=45)
        ax.set_yticks(np.arange(n2 + 1) - 0.5, [_edge(self.gcfg["d2"], n2, k) for k in range(n2 + 1)])
        ax.set_xlabel(self.gcfg["d1"]["name"] + (" (log bins)" if self.gcfg["d1"].get("scale") == "log" else ""))
        ax.set_ylabel(self.gcfg["d2"]["name"])
        for e in coupons or []:
            ax.plot(e["cell"][0], e["cell"][1], marker="o", ms=14, mfc="none", mec="red", mew=2)
        title = (f"{self.family}: coverage {self.coverage():.3f}, QD-score {self.qd_score():.2f}, "
                 f"{self.n_evals} evals")
        if self.restricted:
            title += "\nRESTRICTED: not for figures or Slack"
        ax.set_title(title, fontsize=9)
        fig.colorbar(im, ax=ax, label="fitness")
        fig.tight_layout()
        fig.savefig(path_png, dpi=130)
        plt.close(fig)

    @classmethod
    def load(cls, out_dir, family: str | None = None, reg=None, cfg=None) -> BrickArchive:
        out = pathlib.Path(out_dir)
        doc = yaml.safe_load((out / "elites.yaml").read_text())
        a = cls(family or doc["family"], reg=reg, cfg=cfg)
        for e in doc["elites"]:
            r = B.BenchResult(e["fitness"], e["d1"], e["d2"], e.get("metrics", {}), True, "")
            a.add(a.space.encode(e["params"]), e["params"], r, e.get("eval", -1), -1)
        a.n_evals, a.n_invalid = int(doc.get("evals", a.n_evals)), int(doc.get("invalid", 0))
        a.n_coupled = int(doc.get("n_coupled", 0))
        a.history = []
        a.run_info = {k: doc[k] for k in ("seed", "wall_s", "ms_per_eval", "processes", "cost_ref_g") if k in doc}
        return a


def _num(v):
    return None if v is None or (isinstance(v, float) and not math.isfinite(v)) else round(float(v), 6)


def _edge(spec: dict, bins: int, k: int) -> str:
    lo, hi = spec["range"]
    if spec.get("scale") == "log":
        v = 10 ** (math.log10(lo) + k * (math.log10(hi) - math.log10(lo)) / bins)
        return f"{v:.3g}"
    return f"{lo + k * (hi - lo) / bins:.3g}"


def _plain(x):
    if isinstance(x, dict):
        return {str(k): _plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_plain(v) for v in x]
    if isinstance(x, (np.floating,)):
        return float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, float):
        return round(x, 6) if math.isfinite(x) else None
    return x


def elite_flags(e: dict) -> list[str]:
    """Flags of an elite from its bench metrics: `stalled` when the run that gives d2 stalled
    (tips bench, `sim/bench.stall_of`: a locked drag, not a friction value)."""
    return ["stalled"] if (e.get("metrics") or {}).get("stalled") else []


def _elite_doc(e: dict) -> dict:
    doc = {"cell": list(e["cell"]), "fitness": e["fitness"], "d1": e["d1"], "d2": e["d2"], "eval": e.get("eval"),
           "params": e["params"], "metrics": e.get("metrics", {})}
    flags = elite_flags(e)
    return {**doc, "flags": flags} if flags else doc


def _guard_restricted(a: BrickArchive, out: pathlib.Path) -> None:
    """A restricted family never writes under experiments/ (its archive stays off figures)."""
    if not a.restricted:
        return
    try:
        out.resolve().relative_to(EXPERIMENTS.resolve())
    except ValueError:
        return
    raise ValueError(f"{a.family} is restricted: write under {RESTRICTED}, not {out}")


def default_out_dir(family: str, reg: dict[str, BrickSpec]) -> pathlib.Path:
    return (RESTRICTED if reg[family].restricted else EXPERIMENTS) / family


# ------------------------------------------------------------------ calibration coupons


def pick_calibration_elites(archive: BrickArchive, k: int = 3, min_ratio: float = 0.7) -> list[dict]:
    """The best elite, then greedy farthest-point in descriptor space (bin coordinates) among
    the elites whose fitness is at least `min_ratio` of the best. Fewer than `k` when fewer
    elites qualify. Flagged elites (`elite_flags`: a stalled drag on the tips bench) are never
    coupons; they are dropped before the best is taken, so the ratio is against the best
    unflagged elite (bench.yaml version 6, docs/decisions/2026-10-23-bench-v6-tips.md)."""
    rows = [r for r in archive.elite_rows() if not elite_flags(r)]
    if not rows:
        return []
    best = rows[0]["fitness"]
    pool = [r for r in rows if r["fitness"] >= min_ratio * best]
    chosen = [pool[0]]
    rest = pool[1:]
    while len(chosen) < k and rest:
        def dmin(r):
            return min(math.dist(r["cell"], c["cell"]) for c in chosen)
        nxt = max(rest, key=lambda r: (dmin(r), r["fitness"]))
        chosen.append(nxt)
        rest.remove(nxt)
    return chosen


# ------------------------------------------------------------------ the loop


_W: dict = {}


def _init_worker(cal_data: dict, servo_data: dict, refs: dict, cfg: dict) -> None:
    # one OpenCascade thread per worker; the BLAS/OpenMP variables come from the parent
    # (`bounded_thread_env` in `run_brick_qd`), so `--procs N` uses about N cores
    bound_occt_pool(1)
    _W["cal"] = CalibParams(cal_data, servo_data)
    _W["reg"] = load_registry()
    _W["cfg"] = cfg
    B._REF_CACHE.update(refs)


def _eval_worker(args: tuple[str, dict]) -> dict:
    family, params = args
    r = B.bench(family, params, _W["cal"], reg=_W["reg"], cfg=_W["cfg"])
    return r.to_dict()


def run_brick_qd(family: str, evals: int = 2000, seed: int = 6001, cal: CalibParams | None = None,
                 out_dir: str | pathlib.Path | None = None, processes: int | None = None,
                 cfg: dict | None = None, reg: dict[str, BrickSpec] | None = None,
                 log=None) -> BrickArchive:
    """MAP-Elites on one brick family with exactly `evals` evaluations; saves to `out_dir`
    (default `experiments/bricks/<family>/`, restricted families under
    `assets/restricted/out/bricks/<family>/`)."""
    cfg = cfg or B.load_bench_config()
    reg = reg if reg is not None else load_registry()
    cal = cal or CalibParams.load()
    sc = cfg["search"]
    procs = int(processes if processes is not None else sc["processes"])
    a = BrickArchive(family, reg=reg, cfg=cfg)
    out = pathlib.Path(out_dir) if out_dir is not None else default_out_dir(family, reg)
    _guard_restricted(a, out)
    rng = np.random.default_rng(seed)
    n_rand, sigma, batch = int(sc["random_init"]), float(sc["sigma"]), int(sc["batch"])
    t0 = time.perf_counter()
    ref = B.cost_ref_g(family, reg, cal, cfg)
    refs = {B.cost_ref_key(family, cal): ref}
    seen: dict[str, dict] = {}
    pool = None
    threads = contextlib.ExitStack()
    if procs > 1:
        # spawned workers start on the first submit and read the variables at import time
        threads.enter_context(bounded_thread_env(1))
        pool = cf.ProcessPoolExecutor(max_workers=procs, mp_context=mp.get_context("spawn"),
                                      initializer=_init_worker,
                                      initargs=(cal.data, cal.servo_data, refs, cfg))
    else:
        # serial: numpy is already loaded here, so only the OpenCascade pool can be bounded
        bound_occt_pool(1)
    eval_ms: list[float] = []
    try:
        idx, b = 0, 0
        while idx < evals:
            n = min(batch, evals - idx)
            elites = a.elites_x()
            xs = []
            for j in range(n):
                if idx + j < n_rand or not elites or a.space.dim == 0:
                    x = rng.random(max(1, a.space.dim))
                else:
                    parent = elites[int(rng.integers(len(elites)))]
                    x = np.clip(parent + rng.normal(0.0, sigma, size=parent.shape), 0.0, 1.0)
                xs.append(x)
            ps = [a.space.decode(x) for x in xs]
            todo = [i for i, p in enumerate(ps) if _params_key(p) not in seen]
            todo_keys: dict[str, int] = {}
            for i in todo:
                todo_keys.setdefault(_params_key(ps[i]), i)
            uniq = list(todo_keys.values())
            if pool is not None:
                res = list(pool.map(_eval_worker, [(family, ps[i]) for i in uniq]))
            else:
                res = [B.bench(family, ps[i], cal, reg=reg, cfg=cfg).to_dict() for i in uniq]
            for i, r in zip(uniq, res, strict=True):
                seen[_params_key(ps[i])] = r
                if r["metrics"].get("ms") is not None:
                    eval_ms.append(float(r["metrics"]["ms"]))
            for j, (x, p) in enumerate(zip(xs, ps, strict=True)):
                r = seen[_params_key(p)]
                cached = j not in uniq
                a.add(x, p, B.BenchResult(**r), idx + j, b, cached=cached, coupled=a.space.coupled(x))
            idx += n
            b += 1
            if log is not None:
                log(f"{family}: {idx}/{evals} evals, {len(a)} elites, coverage {a.coverage():.3f}, "
                    f"best {a.best_fitness():.3f}, {time.perf_counter() - t0:.0f} s")
    finally:
        if pool is not None:
            pool.shutdown()
        threads.close()
    wall = time.perf_counter() - t0
    a.run_info = {"seed": seed, "processes": procs, "wall_s": round(wall, 1),
                  "ms_per_eval": round(1000 * wall / max(1, evals), 1),
                  "ms_per_eval_single": round(float(np.mean(eval_ms)), 1) if eval_ms else None,
                  "cost_ref_g": round(ref, 3)}
    a.save(out)
    return a


# ------------------------------------------------------------------ CLI


app = typer.Typer(no_args_is_help=True, help="per-brick benches and MAP-Elites archives (Task 14b)")


def qd_families(reg: dict[str, BrickSpec], include_pending: bool = False) -> list[str]:
    ok = QD_STATUSES + (("pending_drawing",) if include_pending else ())
    return [f for f in B.families() if f in reg and reg[f].status in ok]


@app.command("qd")
def qd_cmd(family: str = typer.Argument(None, help="brick family, or --all"),
           all_: bool = typer.Option(False, "--all", help="every family with a bench and a building template"),
           evals: int = typer.Option(None, "--evals", help="evaluations per family (bench.yaml: 2000)"),
           seed: int = typer.Option(None, "--seed", help="6001 first run, 6002 re-run"),
           procs: int = typer.Option(None, "--procs", help="worker processes (bench.yaml: 16)"),
           out: str = typer.Option(None, "--out", help="output folder (one family only)"),
           include_pending: bool = typer.Option(False, "--include-pending",
                                                help="with --all: also pending_drawing families")) -> None:
    """Run MAP-Elites on one family (or all) and write the archive, elites and heat map."""
    reg = load_registry()
    cfg = B.load_bench_config()
    sc = cfg["search"]
    fams = qd_families(reg, include_pending) if all_ else [family]
    if not fams or fams == [None]:
        raise typer.BadParameter("give a family or --all")
    for f in fams:
        if f not in B.families(cfg):
            raise typer.BadParameter(f"{f}: no bench (locks, tendons, antagonists, hubs and mounts get no archive)")
        a = run_brick_qd(f, evals=evals or int(sc["evals"]), seed=seed if seed is not None else int(sc["seed"]),
                         out_dir=out if (out and not all_) else None, processes=procs, cfg=cfg, reg=reg,
                         log=lambda s: typer.echo(s, err=True))
        typer.echo(json.dumps(a.summary()))


@app.command("show")
def show_cmd(family: str = typer.Argument(..., help="brick family"),
             out: str = typer.Option(None, "--out", help="archive folder (default by family)")) -> None:
    """Print the archive summary and the calibration elites of a family."""
    reg = load_registry()
    folder = pathlib.Path(out) if out else default_out_dir(family, reg)
    if not (folder / "elites.yaml").exists():
        raise typer.BadParameter(f"no archive in {folder}")
    doc = yaml.safe_load((folder / "elites.yaml").read_text())
    keys = ("family", "group", "restricted", "evals", "invalid", "n_elites", "coverage", "qd_score", "best_fitness",
            "seed", "processes", "wall_s", "ms_per_eval")
    typer.echo(json.dumps({k: doc.get(k) for k in keys}))
    for e in doc.get("calibration_elites", []):
        typer.echo(json.dumps({"cell": e["cell"], "fitness": e["fitness"], "d1": e["d1"], "d2": e["d2"],
                               "params": e["params"]}))
