"""Tips bench fitness candidates (question 21, 2026-10-20; report
docs/research/2026-10-20-tips-bench-fitness.md).

    uv run python scripts/tips_bench_candidates.py audit   [--procs 12]
    uv run python scripts/tips_bench_candidates.py survey  [--procs 12]
    uv run python scripts/tips_bench_candidates.py archives [--procs 12] [--families ...]

- audit: re-evaluates every elite of the committed tip archives (experiments/bricks/<family>/)
  with the version-5 bench (options off): fitness reproduced, stall flags, loaded fraction,
  time on the pitch stop and the fitness under each swept f with and without the hold-off.
- survey: the first 200 evaluations of each committed run (uniform in the box, seed 6001),
  re-evaluated and scored under f in {0.1, 0.25, 0.5}, with and without the hold-off.
- archives: MAP-Elites at 2,000 evaluations, seed 6001, with min_contact_fraction 0.25 (`--f`;
  `none` for no condition), the pitch hold-off and the stall cap on, into
  experiments/bricks/_candidates/tips-f025/<family>/ (`--out`; the committed archives are not
  touched). The hold-off-only run: --f none --out experiments/bricks/_candidates/tips-hold.
Outputs (JSON) go to experiments/bricks/_candidates/tips-f025/.
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import copy
import csv
import json
import multiprocessing as mp
import pathlib
import sys

import yaml

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.search.brick_qd import run_brick_qd
from biogripper.sim import bench as B

ROOT = pathlib.Path(__file__).resolve().parents[1]
BRICKS = ROOT / "experiments" / "bricks"
OUT = BRICKS / "_candidates" / "tips-f025"
KEYS = ("fitness_f010", "fitness_f010_hold", "fitness_f025", "fitness_f025_hold", "fitness_f050",
        "fitness_f050_hold", "fitness_hold")


def candidate_cfg(f: float | None = 0.25) -> dict:
    cfg = copy.deepcopy(B.load_bench_config())
    op = cfg["groups"]["tips"].setdefault("options", {})
    op["min_contact_fraction"] = f
    op["pitch_hold_off"] = {**(op.get("pitch_hold_off") or {}), "enabled": True}
    op["stall"] = {**(op.get("stall") or {}), "enabled": True}
    return cfg


_W: dict = {}


def _init() -> None:
    _W["reg"], _W["cal"], _W["cfg"] = load_registry(), CalibParams.load(), B.load_bench_config()


def _eval(args):
    fam, p = args
    r = B.bench(fam, p, _W["cal"], reg=_W["reg"], cfg=_W["cfg"])
    return r.to_dict()


def _pool(procs: int):
    return cf.ProcessPoolExecutor(max_workers=procs, mp_context=mp.get_context("spawn"), initializer=_init)


def _tip_families() -> list[str]:
    return [f for f in B.families() if B.group_of(f) == "tips" and (BRICKS / f / "elites.yaml").exists()]


def audit(procs: int) -> None:
    out = {}
    with _pool(procs) as pool:
        for fam in _tip_families():
            doc = yaml.safe_load((BRICKS / fam / "elites.yaml").read_text())
            els = doc["elites"]
            res = list(pool.map(_eval, [(fam, e["params"]) for e in els]))
            rows = []
            for e, r in zip(els, res, strict=True):
                m = r["metrics"]
                rows.append({"cell": e["cell"], "params": e["params"], "fitness_committed": e["fitness"],
                             "fitness": r["fitness"], "d2": r["d2"], "valid": r["valid"],
                             "stalled": m.get("stalled"), "stalled_ridges_across": m.get("stalled_ridges_across"),
                             "stalled_ridges_along": m.get("stalled_ridges_along"),
                             "carriage_travel_textured_mm": m.get("carriage_travel_textured_mm"),
                             "loaded_fraction": m.get("loaded_fraction"), "on_stop_fraction": m.get("on_stop_fraction"),
                             "pitch_deg": m.get("pitch_deg"), **{k: m.get(k) for k in KEYS}})
            out[fam] = rows
            print(fam, len(rows), "elites,", sum(bool(x["stalled"]) for x in rows), "stalled", file=sys.stderr)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "audit_committed_elites.json").write_text(json.dumps(out, indent=1))


def survey(procs: int, n: int = 200) -> None:
    out = {}
    with _pool(procs) as pool:
        for fam in _tip_families():
            with open(BRICKS / fam / "evals.csv") as f:
                rows = [r for r in csv.DictReader(f)][:n]
            ps = [json.loads(r["params"]) for r in rows]
            res = list(pool.map(_eval, [(fam, p) for p in ps]))
            out[fam] = [{"params": p, "valid": r["valid"], "fitness": r["fitness"], "d1": r["d1"], "d2": r["d2"],
                         **{k: r["metrics"].get(k) for k in KEYS + ("loaded_fraction", "on_stop_fraction", "stalled")}}
                        for p, r in zip(ps, res, strict=True)]
            print(fam, "survey done", file=sys.stderr)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "survey_f_sweep.json").write_text(json.dumps(out, indent=1))


def archives(procs: int, fams: list[str] | None, f: float | None = 0.25, out: pathlib.Path = OUT) -> None:
    cfg = candidate_cfg(f)
    reg, cal = load_registry(), CalibParams.load()
    summ = {}
    for fam in fams or _tip_families():
        a = run_brick_qd(fam, evals=2000, seed=6001, cal=cal, out_dir=out / fam, processes=procs, cfg=cfg, reg=reg,
                         log=lambda s: print(s, file=sys.stderr) if s.split(":")[1].strip().startswith(("2000", "992")) else None)
        summ[fam] = a.summary()
        print(json.dumps(summ[fam]), file=sys.stderr)
    (out / "options.yaml").write_text(yaml.safe_dump({"tips_options": cfg["groups"]["tips"]["options"],
                                                       "evals": 2000, "seed": 6001, "processes": procs}))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["audit", "survey", "archives"])
    ap.add_argument("--procs", type=int, default=12)
    ap.add_argument("--families", nargs="*")
    ap.add_argument("--f", default="0.25", help="min_contact_fraction for archives, or 'none'")
    ap.add_argument("--out", default=str(OUT), help="output folder for archives")
    a = ap.parse_args()
    {"audit": lambda: audit(a.procs), "survey": lambda: survey(a.procs),
     "archives": lambda: archives(a.procs, a.families, None if a.f == "none" else float(a.f),
                                 pathlib.Path(a.out))}[a.what]()
