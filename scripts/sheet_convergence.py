"""Mesh convergence of the cloth sheet pad (sim-engineer, 2026-10-20, Task 20 follow-up).

Runs the protocol's own wipe trial (`biogripper.sim.protocol.run_trial`) for the control pinch
ee87183ac012 (`tests/sim/data/rq85_pinch_control.json`) with the sheet pad
(`tasks.PAD_MODEL` "sheet") at a set of vertex spacings, solver settings, bending values, grasp
rules, and records per trial, next to the protocol's result, a diagnosis read off the state after
every step by a recorder object (the recorder only reads; tests/sim/test_recording.py):

- n_held: vertices within 8 mm of a gripper contact at the end of the close (the protocol's
  held set), and the share of the cloth's vertices that is;
- lost_phase: protocol phase in which the held vertices' mean first leaves 2 cm (SLIP_M) of its
  place in the flange frame (None: never), and the largest drift;
- support_<phase>: share of the cloth's weight carried by the gripper (vertical part of the full
  contact force, friction included) at the end of lift, carry and in the last 0.2 s of the raise;
- coverage under three per-contact thresholds during the raster: 0.05 N (the protocol's),
  0.05 N x (vertex area / 10 mm vertex area) (a pressure threshold) and any force > 0;
- solver: largest Newton/CG iteration count of a step, MuJoCo warning counts.

    uv run python scripts/sheet_convergence.py run --set mesh8 --jobs 12
    uv run python scripts/sheet_convergence.py table
    uv run python scripts/sheet_convergence.py bend-cal

Output: experiments/sim/2026-10-20-sheet-convergence/<set>.jsonl (one line per trial, appended
as trials finish, so a stopped set keeps what ran). MuJoCo on the CPU only.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

os.environ.setdefault("OMP_NUM_THREADS", "1")

import itertools

import mujoco
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "experiments/sim/2026-10-20-sheet-convergence"
CONTROL = ROOT / "tests/sim/data/rq85_pinch_control.json"
SPACINGS = {"12.5": 0.0125, "10": 0.010, "8.3": 0.1 / 12, "7.1": 0.1 / 14, "6.25": 0.00625, "5": 0.005}
D_SWEEP = {"1e-4": 1e-4, "1e-3": 1e-3, "1e-2": 1e-2}   # flexural rigidity of the folded pad, N m


def _v(fold, sp, pairs=("S1", "S2"), **kw):
    return {"fold": fold, "elem": sp, "pairs": list(pairs), **kw}


# set name -> list of variants; a variant: fold, elem (key of SPACINGS), pairs, and optional
# sim_opt, bend (key of D_SWEEP), grasp ({"rule": "press", "depth_m": d})
SETS: dict[str, list[dict]] = {
    "mesh8": [_v("eight", s) for s in ("12.5", "10", "8.3", "7.1")],
    "mesh8_fine": [_v("eight", "6.25")],
    "mesh4": [_v("four", s) for s in ("10", "8.3")],
    "mesh4_fine": [_v("four", s) for s in ("7.1",)],
    "mesh4_5": [_v("four", s) for s in ("6.25", "5")],
    "solver8": [_v("eight", s, sim_opt=o) for s in ("10", "7.1")
                for o in ({"solver": "CG"}, {"substeps": 2})],
    "bend8": [_v("eight", s, bend=b) for b in ("1e-4", "1e-3", "1e-2") for s in ("10", "7.1")],
    "bend8_more": [_v("eight", s, bend="1e-4") for s in ("12.5", "8.3")],
    "bend8_dt": [_v("eight", s, bend="1e-4", sim_opt={"substeps": 2}) for s in ("10",)],
    "bend8_fine": [_v("eight", "6.25", bend="1e-3")],
    # cost without the diagnosis recorder (protocol only), pose 0 and 1 of S1
    "cost": [_v("eight", s, pairs=("S1",), nodiag=True) for s in ("12.5", "10", "8.3", "7.1", "6.25")]
    + [_v("eight", s, pairs=("S1",), nodiag=True, bend="1e-3") for s in ("10", "7.1")]
    + [_v("block8", "10", pairs=("S1",), nodiag=True)],
    "bend4": [_v("four", "10", bend=b) for b in ("1e-4", "1e-3")],
    "wad4": [_v("four", "10", pairs=("S1",), rep=1)],
    "solver8_more": [_v("eight", s, sim_opt={"substeps": 2}) for s in ("12.5", "8.3")],
    # the mesh set again (determinism check) with the peak split and the cloth's extent in hand
    "mesh8_rep": [_v("eight", s, rep=1) for s in ("12.5", "10", "8.3", "7.1")],
    "press": [_v("four", "10", pairs=("S1",), grasp={"rule": "press", "depth_m": d}) for d in (0.0014, 0.0028)]
    + [_v("eight", "10", pairs=("S1",), grasp={"rule": "press", "depth_m": d}) for d in (0.0028, 0.0056)],
}


def vname(v: dict) -> str:
    s = f"{v['fold']}-{v['elem']}mm"
    if v.get("sim_opt"):
        s += "-" + "-".join(f"{k}{val}" for k, val in v["sim_opt"].items())
    if v.get("bend"):
        s += f"-D{v['bend']}"
    if v.get("grasp"):
        s += f"-press{v['grasp']['depth_m'] * 1e3:.1f}"
    if v.get("nodiag"):
        s += "-nodiag"
    if v.get("rep"):
        s += f"-rep{v['rep']}"
    return s


def make_task(v: dict, pair: str):
    from biogripper.sim import tasks as T

    t = T.get_task(pair)
    if v["fold"] == "block8":     # the block pad folded in eight (cost reference)
        return T.with_pad_model(T.with_pad(t, *T.fold_dims("eight")), "block")
    t = T.with_pad_model(T.with_pad(t, *T.fold_dims(v["fold"])), "sheet", SPACINGS[v["elem"]])
    return T.with_sheet_options(t, sim_opt=v.get("sim_opt"),
                                pad_bend_nm=D_SWEEP[v["bend"]] if v.get("bend") else None,
                                pad_grasp=v.get("grasp"))


class Diag:
    """Reads the state after each protocol step (never writes it)."""

    def __init__(self):
        self.run = None
        self.phase = None
        self.out: dict = {"phases": {}, "lost_phase": None, "max_drift_mm": 0.0, "niter_max": 0}
        self.sel = None
        self.off0 = None
        self.k_raster = 0
        self.raise_sup: list[float] = []

    def _setup(self, run):
        from biogripper.sim import protocol as P
        from biogripper.sim import tasks as T

        self.run = run
        be, sc, m = run.be, run.sc, run.m
        self.flex = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "pad")
        self.va, self.vn = int(m.flex_vertadr[self.flex]), int(m.flex_vertnum[self.flex])
        self.pad = be.group(sc, flexes=("pad",))
        self.grip = be.group(sc)
        self.grip.geoms = sc.gripper.geoms.copy()
        self.surf = be.group(sc, geom_prefixes=("surface",))
        self.env = be.group(sc, geom_prefixes=("table", "surface", "pipe_block"))
        self.f_ge = self.f_pe = 0.0
        self.out["peak_grip_env_n"] = self.out["peak_pad_env_n"] = 0.0
        self.w = P.flex_mass(m, self.flex) * 9.81
        task = sc.task
        self.task = task
        self.cells, self.cell = T.patch_cells(task)
        self.hits = {k: np.zeros(len(self.cells), bool) for k in ("protocol", "pressure", "any")}
        sx, sy, _ = T.pad_dims(task)
        nx, ny = T.sheet_grid(T.pad_dims(task), T.pad_sheet_elem(task))
        a_v = (sx / (nx - 1)) * (sy / (ny - 1))
        self.f_pressure = 0.05 * a_v / 1e-4
        self.shift = T.fixture_shift(task, sc.pose)
        self.P = P
        self.T = T
        self.out["grid"] = [nx, ny]
        self.out["f_pressure_n"] = self.f_pressure

    def _support(self) -> float:
        return float(self.run.be.force_vector_full(self.run.sc, self.grip, self.pad)[2]) / self.w

    def _end_phase(self, name: str):
        run = self.run
        self.out["phases"].setdefault(name, {})
        rec = self.out["phases"][name]
        rec["t_end"] = run.sc.steps * run.sc.dt
        rec["support"] = round(self._support(), 3)
        f_grip, _, _ = run.be.force_between(run.sc, self.grip, self.pad)
        rec["grip_n"] = round(float(f_grip), 2)
        if self.off0 is not None:
            rec["drift_mm"] = round(self._drift() * 1e3, 1)
        if name in ("lift", "carry"):
            # the cloth's extent in the hand (flange frame x, y, z ranges in mm): the wad size
            V = run.in_flange(run.d.flexvert_xpos[self.va:self.va + self.vn])
            rec["extent_mm"] = [round(float(x) * 1e3, 1) for x in V.max(0) - V.min(0)]

    def _drift(self) -> float:
        V = self.run.d.flexvert_xpos[self.va:self.va + self.vn]
        return float(np.linalg.norm(self.run.in_flange(V[self.sel].mean(0)) - self.off0))

    def __call__(self, run):
        if self.run is None:
            self._setup(run)
        d = run.d
        self.out["niter_max"] = max(self.out["niter_max"], int(d.solver_niter[0]))
        ph = run.phase
        if ph != self.phase:
            if self.phase is not None:
                self._end_phase(self.phase)
            if self.phase == "close":     # the protocol's held set, from the state after the close
                pass
            self.phase = ph
            self.t_phase = time.perf_counter()
        if ph == "close":
            # held set at this step (the last close step's value is the protocol's `sel`)
            _, pts, _ = run.be.force_between(run.sc, self.grip, self.pad)
            V = d.flexvert_xpos[self.va:self.va + self.vn]
            if len(pts):
                near = np.flatnonzero(np.min(np.linalg.norm(V[:, None, :] - pts[None, :, :], axis=2), axis=1) < 0.008)
            else:
                near = np.zeros(0, int)
            self.sel_close = near if len(near) else np.arange(self.vn)
            self.off0_close = run.in_flange(V[self.sel_close].mean(0))
        elif self.off0 is None and hasattr(self, "sel_close"):
            self.sel, self.off0 = self.sel_close, self.off0_close
            self.out["n_held"] = len(self.sel) if len(self.sel) < self.vn else 0
            self.out["held_share"] = round(self.out["n_held"] / self.vn, 3)
        if self.off0 is not None and run.sc.steps % 10 == 0:
            dr = self._drift()
            self.out["max_drift_mm"] = max(self.out["max_drift_mm"], round(dr * 1e3, 1))
            if dr > self.P.SLIP_M and self.out["lost_phase"] is None:
                self.out["lost_phase"] = ph
        if ph in ("descend", "press", "dwell", "raster"):
            # split of the protocol's peak: gripper on fixture and table, cloth on fixture and table
            dt = run.sc.dt
            self.f_ge = self.P._filt(self.f_ge, run.be.force_between(run.sc, self.grip, self.env)[0], dt)
            self.f_pe = self.P._filt(self.f_pe, run.be.force_between(run.sc, self.pad, self.env)[0], dt)
            self.out["peak_grip_env_n"] = max(self.out["peak_grip_env_n"], round(self.f_ge, 2))
            self.out["peak_pad_env_n"] = max(self.out["peak_pad_env_n"], round(self.f_pe, 2))
        if ph == "raster":
            self.k_raster += 1
            if self.k_raster % 5 == 0:
                be, sc = run.be, run.sc
                f_pad, pts, fn = be.force_between(sc, self.pad, self.surf)
                if f_pad >= 1.0 and len(pts):
                    for key, thr in (("protocol", 0.05), ("pressure", self.f_pressure), ("any", 0.0)):
                        q = self.T.uv_of(self.task, pts[fn > thr], self.shift)
                        np.logical_or(self.hits[key], self.P.cells_touched(self.cells, self.cell, q), out=self.hits[key])
                if self.k_raster % 500 == 0:
                    self.out.setdefault("raster_ncon", []).append(len(pts))
                    self.out.setdefault("raster_fn_median", []).append(round(float(np.median(fn)), 4) if len(fn) else 0.0)

    def finish(self):
        if self.phase is not None:
            self._end_phase(self.phase)
        d = self.run.d
        self.out["coverage_alt"] = {k: round(float(h.mean()), 3) for k, h in self.hits.items()}
        self.out["warnings"] = {mujoco.mjtWarning(i).name: int(d.warning[i].number)
                                for i in range(len(d.warning)) if d.warning[i].number}
        return self.out


def _job(args):
    v, pair, pose_idx, design_json, g_star, info = args
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim.backend import MujocoBackend

    reg, cal = load_registry(), CalibParams.load()
    design = Design.model_validate_json(design_json)
    task = make_task(v, pair)
    diag = Diag()
    t0 = time.perf_counter()
    try:
        res = P.run_trial(design, reg, cal, task, task.poses[pose_idx], MujocoBackend(), g_star, info,
                          recorder=None if v.get("nodiag") else diag)
        out = res.to_dict()
        try:
            out["diag"] = diag.finish() if diag.run is not None else {}
        except Exception as e:   # noqa: BLE001  keep the trial when the diagnosis fails
            out["diag"] = {**diag.out, "error": str(e)[:200]}
    except Exception as e:   # noqa: BLE001  a variant MuJoCo rejects does not stop the set
        out = {"task_id": pair, "pose_idx": pose_idx, "success": False, "reason": f"error: {e}"[:300]}
    out.update({"variant": vname(v), "v": v, "pair": pair, "pose": pose_idx, "g_star": g_star,
                "wall_total_s": time.perf_counter() - t0})
    return out


def run_set(name: str, jobs: int, poses: int = 5) -> None:
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim.backend import MujocoBackend

    if jobs > 12:
        raise SystemExit("at most 12 processes (dispatch 2026-10-20)")
    OUT.mkdir(parents=True, exist_ok=True)
    dj = CONTROL.read_text()
    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend()
    d = Design.model_validate_json(dj)
    info = P.rest_info(d, reg, cal, be)
    g_star = P.force_target(d, reg, cal, be, info)["g_star"]
    print(f"design {d.design_id}: g* {g_star:.4f}", flush=True)
    path = OUT / f"{name}.jsonl"
    done = set()
    if path.exists():
        for line in path.read_text().splitlines():
            r = json.loads(line)
            done.add((r["variant"], r["pair"], r["pose"]))
    todo = [(v, pair, p, dj, g_star, info) for v in SETS[name] for pair in v["pairs"] for p in range(poses)
            if (vname(v), pair, p) not in done]
    print(f"{name}: {len(todo)} trials to run ({len(done)} done)", flush=True)
    import multiprocessing as mp

    ctx = mp.get_context("forkserver")
    with ProcessPoolExecutor(max_workers=jobs, mp_context=ctx) as ex, path.open("a") as fh:
        futs = [ex.submit(_job, a) for a in todo]
        for f in as_completed(futs):
            r = f.result()
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            print(f"{r['variant']:28s} {r['pair']} t{r['pose']} success {r.get('success')} cov {r.get('coverage')} "
                  f"held {r.get('retained')} peak {r.get('peak_force_n')} {r['wall_total_s']:.0f} s {r.get('reason', '')}",
                  flush=True)


def bend_cal() -> None:
    """D_eff / D_plate of MuJoCo's 2D flex bending against the grid spacing (cantilever strip
    under its own weight, 50 mm overhang, two rows pinned, small deflection, E 1 MPa, the
    folded-in-eight thickness 5.6 mm and areal mass 2.4 kg/m2)."""
    th, area_mass, nu, L, young = 0.0056, 0.012 / (0.05 * 0.1), 0.3, 0.05, 1e6
    rows = []
    for sp in (0.0125, 0.01, 0.1 / 12, 0.1 / 14, 0.00625, 0.005, 0.0025):
        nx, ny = round(L / sp) + 2, max(3, round(0.025 / sp) + 1)
        lx = (nx - 2) * sp
        mass = area_mass * (nx - 1) * sp * (ny - 1) * sp
        pins = " ".join(str(i) for i in range(2 * ny))
        xml = (f'<mujoco><option timestep="0.001" integrator="discrete"/><worldbody>'
               f'<flexcomp name="s" type="grid" dim="2" count="{nx} {ny} 1" spacing="{sp} {sp} 0.01" pos="0 0 0.1" '
               f'radius="0.0005" mass="{mass}"><edge equality="true" damping="0.0005"/>'
               f'<elasticity young="{young}" poisson="{nu}" thickness="{th}" elastic2d="bend" damping="0"/>'
               f'<pin id="{pins}"/><contact contype="0" conaffinity="0"/></flexcomp></worldbody></mujoco>')
        m = mujoco.MjModel.from_xml_string(xml)
        d = mujoco.MjData(m)
        for _ in range(8000):
            mujoco.mj_step(m, d)
        V = d.flexvert_xpos
        delta = V[:2 * ny, 2].mean() - V[:, 2].min()
        d_eff = area_mass * 9.81 * lx**4 / (8 * delta)
        d_plate = young * th**3 / (12 * (1 - nu**2))
        rows.append({"spacing_mm": round(sp * 1e3, 3), "droop_mm": round(delta * 1e3, 3),
                     "D_eff_Nm": d_eff, "ratio": round(d_eff / d_plate, 3)})
        print(rows[-1], flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "bend-cal.json").write_text(json.dumps(rows, indent=1) + "\n")


def load(names=None) -> list[dict]:
    rows = []
    for p in sorted(OUT.glob("*.jsonl")):
        if names and p.stem not in names:
            continue
        rows += [json.loads(x) for x in p.read_text().splitlines() if x.strip()]
    return rows


def table() -> None:
    rows = load()
    by: dict = {}
    for r in rows:
        by.setdefault(r["variant"], []).append(r)
    print("| Variant | Pair | Held (vtx) | Held (mass) | Success | Success (mass rule) | Coverage poses 0-4 | Peak N | s/trial mean (max) |")
    print("|---|---|---|---|---|---|---|---|---|")
    for vn in sorted(by):
        for pair in ("S1", "S2"):
            rs = sorted((r for r in by[vn] if r["pair"] == pair), key=lambda r: r["pose"])
            if not rs:
                continue
            held = sum(bool(r.get("retained")) for r in rs)
            heldm = sum((r.get("pad_support") or 0) >= 0.5 for r in rs)
            succ = sum(bool(r.get("success")) for r in rs)
            succm = sum(bool((r.get("coverage") or 0) >= 0.9 and (r.get("peak_force_n") or 99) < 20
                             and (r.get("pad_support") or 0) >= 0.5) for r in rs)
            cov = ", ".join(f"{r.get('coverage') or 0:.2f}" for r in rs)
            pk = [r.get("peak_force_n") or 0 for r in rs]
            w = [r["wall_total_s"] for r in rs]
            print(f"| {vn} | {pair} | {held}/{len(rs)} | {heldm}/{len(rs)} | {succ} | {succm} | {cov} | "
                  f"{min(pk):.1f}-{max(pk):.1f} | {np.mean(w):.0f} ({max(w):.0f}) |")


def outcome(r: dict, rule: str = "protocol") -> tuple[bool, float]:
    """(pass, coverage) of a trial under the protocol's rules ("protocol": held vertices, 0.05 N
    per contact), the mass held rule ("mass") or the mass rule with the pressure threshold
    ("mass+pressure")."""
    cov = r.get("coverage") or 0.0
    pk = r.get("peak_force_n") or 99.0
    if rule == "protocol":
        return bool(r.get("success")), cov
    held = (r.get("pad_support") or 0.0) >= 0.5
    if rule == "mass+pressure":
        cov = ((r.get("diag") or {}).get("coverage_alt") or {}).get("pressure", cov) if r.get("coverage") is not None else 0.0
    return bool(cov >= 0.9 and pk < 20.0 and held), cov


def family(v: dict) -> str:
    return vname({**v, "elem": "*"})


def converge() -> None:
    """Agreement of successive spacings per family (same fold and options): poses (of S1 and
    S2 x 5) with the same pass/fail, with coverage within 0.1, and both."""
    rows = [r for r in load() if "v" in r and not r["v"].get("nodiag")]
    fam: dict = {}
    for r in rows:
        fam.setdefault(family(r["v"]), {}).setdefault(r["v"]["elem"], {})[(r["pair"], r["pose"])] = r
    print("| Family | Pair of spacings | Rule | Pass agrees | Coverage within 0.1 | Both | Successes coarse / fine |")
    print("|---|---|---|---|---|---|---|")
    for f in sorted(fam):
        el = sorted(fam[f], key=lambda e: -SPACINGS[e])
        for a, b in itertools.pairwise(el):
            keys = sorted(set(fam[f][a]) & set(fam[f][b]))
            if not keys:
                continue
            for rule in ("protocol", "mass", "mass+pressure"):
                oa = [outcome(fam[f][a][k], rule) for k in keys]
                ob = [outcome(fam[f][b][k], rule) for k in keys]
                pa = sum(x[0] == y[0] for x, y in zip(oa, ob, strict=True))
                cv = sum(abs(x[1] - y[1]) <= 0.1 for x, y in zip(oa, ob, strict=True))
                both = sum(x[0] == y[0] and abs(x[1] - y[1]) <= 0.1 for x, y in zip(oa, ob, strict=True))
                print(f"| {f} | {a} / {b} mm | {rule} | {pa}/{len(keys)} | {cv}/{len(keys)} | {both}/{len(keys)} | "
                      f"{sum(x[0] for x in oa)} / {sum(y[0] for y in ob)} |")


PERTURB = [("eight-10mm", "eight-10mm-substeps2"), ("eight-7.1mm", "eight-7.1mm-substeps2"),
           ("eight-12.5mm", "eight-12.5mm-substeps2"), ("eight-8.3mm", "eight-8.3mm-substeps2"),
           ("eight-10mm-D1e-4", "eight-10mm-substeps2-D1e-4"), ("eight-10mm", "eight-10mm-rep1"),
           ("eight-7.1mm", "eight-7.1mm-rep1"), ("four-10mm", "four-10mm-rep1")]


def compare(a: str, b: str, rows: list[dict]) -> list[str]:
    ra = {(r["pair"], r["pose"]): r for r in rows if r["variant"] == a}
    rb = {(r["pair"], r["pose"]): r for r in rows if r["variant"] == b}
    keys = sorted(set(ra) & set(rb))
    out = []
    if not keys:
        return out
    for rule in ("protocol", "mass", "mass+pressure"):
        oa = [outcome(ra[k], rule) for k in keys]
        ob = [outcome(rb[k], rule) for k in keys]
        pa = sum(x[0] == y[0] for x, y in zip(oa, ob, strict=True))
        cv = sum(abs(x[1] - y[1]) <= 0.1 for x, y in zip(oa, ob, strict=True))
        both = sum(x[0] == y[0] and abs(x[1] - y[1]) <= 0.1 for x, y in zip(oa, ob, strict=True))
        mc = (np.mean([x[1] for x in oa]), np.mean([y[1] for y in ob]))
        out.append(f"| {a} / {b} | {rule} | {pa}/{len(keys)} | {cv}/{len(keys)} | {both}/{len(keys)} | "
                   f"{sum(x[0] for x in oa)} / {sum(y[0] for y in ob)} | {mc[0]:.2f} / {mc[1]:.2f} |")
    return out


def summary() -> None:
    """Per variant and pair set: held (vertex rule, mass rule), successes (protocol, mass,
    mass+pressure), mean coverage, peak range, s per trial; then the perturbation pairs."""
    rows = [r for r in load() if "v" in r]
    by: dict = {}
    for r in rows:
        by.setdefault(r["variant"], []).append(r)
    print("| Variant | Trials | Held vtx / mass | Successes protocol / mass / mass+pressure | Mean coverage protocol / pressure | "
          "Peak N min-max | Peak > 20 N | s per trial mean (max) |")
    print("|---|---|---|---|---|---|---|---|")
    for vn in sorted(by):
        rs = by[vn]
        n = len(rs)
        hv = sum(bool(r.get("retained")) for r in rs)
        hm = sum((r.get("pad_support") or 0) >= 0.5 for r in rs)
        s = [sum(outcome(r, k)[0] for r in rs) for k in ("protocol", "mass", "mass+pressure")]
        c = [np.mean([outcome(r, k)[1] for r in rs]) for k in ("protocol", "mass+pressure")]
        pk = [r.get("peak_force_n") or 0 for r in rs]
        w = [r.get("wall_s") or r["wall_total_s"] for r in rs]
        print(f"| {vn} | {n} | {hv} / {hm} | {s[0]} / {s[1]} / {s[2]} | {c[0]:.2f} / {c[1]:.2f} | {min(pk):.1f}-{max(pk):.1f} | "
              f"{sum(p >= 20 for p in pk)} | {np.mean(w):.0f} ({max(w):.0f}) |")
    print()
    print("| Variants | Rule | Pass agrees | Coverage within 0.1 | Both | Successes | Mean coverage |")
    print("|---|---|---|---|---|---|---|")
    for a, b in PERTURB:
        for line in compare(a, b, rows):
            print(line)


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--set", required=True, choices=sorted(SETS))
    r.add_argument("--jobs", type=int, default=12)
    r.add_argument("--poses", type=int, default=5)
    sub.add_parser("table")
    sub.add_parser("bend-cal")
    sub.add_parser("converge")
    sub.add_parser("summary")
    a = ap.parse_args()
    if a.cmd == "run":
        run_set(a.set, a.jobs, a.poses)
    elif a.cmd == "summary":
        summary()
    elif a.cmd == "table":
        table()
    elif a.cmd == "converge":
        converge()
    else:
        bend_cal()


if __name__ == "__main__":
    main()
