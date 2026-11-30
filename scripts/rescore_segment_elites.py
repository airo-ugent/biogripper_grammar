"""Re-score the elites of the segment archives under three model states, without writing the
archives (docs/research/2026-10-20-mass-model.md):

- head: the code of f474ca5 (fixed 0.35 shell share; vertebra law phi = 0.35 + 0.65 x the
  effective `infill_pct`, YAML default 15),
- mass: the shell-area mass model, the vertebra law as head,
- new: the shell-area mass model and the vertebra law on the web's printed solid fraction.

Prints, per family and state, the elites' fitness and descriptor changes against head and the
elites whose cell changes. Usage: uv run python scripts/rescore_segment_elites.py [--procs 12]
[--archives experiments/bricks] [--csv out.csv]
"""

from __future__ import annotations

import argparse
import csv
import pathlib
from multiprocessing import Pool

import numpy as np
import yaml

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar import effective
from biogripper.grammar.bricks import load_registry
from biogripper.search.brick_qd import BrickArchive
from biogripper.sim import bench as B

FAMILIES = ["fin_ray", "flexure", "jamming_string", "log_spiral", "vertebra", "rolling_contact"]
STATES = ("head", "mass", "new")
_ORIG_WEB = effective.web_fill_fraction


def _head_web(material, explicit=None, *, thickness_mm):
    return 0.35 + 0.65 * float((explicit or {}).get("infill_pct", 15)) / 100


def _set_state(state: str) -> None:
    effective.MASS_RULE = "shell35" if state == "head" else "shell_area"
    effective.web_fill_fraction = _ORIG_WEB if state == "new" else _head_web
    B._REF_CACHE.clear()
    B._CAD_CACHE.clear()


def _job(args):
    state, family, params = args
    _set_state(state)
    r = B.bench(family, params, CalibParams.load(), reg=load_registry(), cfg=B.load_bench_config())
    return state, family, r.valid, r.fitness, r.d1, r.d2, r.reason


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--procs", type=int, default=12)
    ap.add_argument("--archives", default="experiments/bricks")
    ap.add_argument("--csv", default=None)
    a = ap.parse_args()
    cfg = B.load_bench_config()
    jobs, index = [], []
    for fam in FAMILIES:
        doc = yaml.safe_load((pathlib.Path(a.archives) / fam / "elites.yaml").read_text())
        for k, e in enumerate(doc["elites"]):
            for s in STATES:
                jobs.append((s, fam, e["params"]))
                index.append((fam, k, s, tuple(e["cell"]), e["fitness"]))
    with Pool(a.procs, maxtasksperchild=20) as p:
        res = p.map(_job, jobs, chunksize=1)
    arch = {f: BrickArchive(f, cfg=cfg) for f in FAMILIES}
    rows = {}
    for (fam, k, s, cell0, f0), (_, _, valid, fit, d1, d2, reason) in zip(index, res, strict=True):
        cell = arch[fam].cell(d1, d2) if valid else None
        rows[(fam, k, s)] = {"family": fam, "elite": k, "state": s, "stored_cell": cell0, "stored_fitness": f0,
                             "valid": valid, "fitness": fit, "d1": d1, "d2": d2, "cell": cell, "reason": reason}
    out = []
    for fam in FAMILIES:
        n = len({k for (f, k, s) in rows if f == fam})
        print(f"\n{fam}: {n} elites")
        for s in ("mass", "new"):
            df, dd1, dd2, moved, inval = [], [], [], 0, 0
            for k in range(n):
                h, x = rows[(fam, k, "head")], rows[(fam, k, s)]
                if not (h["valid"] and x["valid"]):
                    inval += 1
                    continue
                df.append(x["fitness"] - h["fitness"])
                dd1.append(x["d1"] - h["d1"])
                dd2.append(x["d2"] - h["d2"])
                moved += x["cell"] != h["cell"]
            df = np.array(df)
            print(f"  {s:4s} vs head: fitness mean {df.mean():+.4f} min {df.min():+.4f} max {df.max():+.4f}; "
                  f"|d1| max {np.abs(dd1).max():.3f}, |d2| max {np.abs(dd2).max():.3f}; "
                  f"cell changes {moved}/{len(df)}; invalid {inval}")
        out += [rows[(fam, k, s)] for k in range(n) for s in STATES]
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0]))
            w.writeheader()
            w.writerows(out)


if __name__ == "__main__":
    main()
