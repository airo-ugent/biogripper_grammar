"""Re-score the stored elites of the segment and tip archives with the box body masses and with
the compiled ones (bench.yaml `body_mass`), without writing the archives
(docs/research/2026-10-20-mjcf-masses.md). Restricted families are skipped.

Usage: uv run python scripts/rescore_mass_elites.py [--procs 12] [--archives experiments/bricks]
[--csv out.csv]
"""

from __future__ import annotations

import argparse
import csv
import pathlib
from multiprocessing import Pool

import numpy as np
import yaml

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.search.brick_qd import BrickArchive
from biogripper.sim import bench as B

STATES = ("box", "compiled")


def _job(args):
    state, family, params = args
    cfg = {**B.load_bench_config(), "body_mass": state}
    r = B.bench(family, params, CalibParams.load(), reg=load_registry(), cfg=cfg)
    return r.valid, r.fitness, r.d1, r.d2, r.reason


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--procs", type=int, default=12)
    ap.add_argument("--archives", default="experiments/bricks")
    ap.add_argument("--csv", default=None)
    a = ap.parse_args()
    reg, cfg = load_registry(), B.load_bench_config()
    fams = [f for g in ("segments", "tips") for f in cfg["groups"][g]["families"]
            if not reg[f].restricted and (pathlib.Path(a.archives) / f / "elites.yaml").exists()]
    jobs, index = [], []
    for fam in fams:
        doc = yaml.safe_load((pathlib.Path(a.archives) / fam / "elites.yaml").read_text())
        for k, e in enumerate(doc["elites"]):
            for s in STATES:
                jobs.append((s, fam, e["params"]))
                index.append((fam, k, s))
    with Pool(a.procs, maxtasksperchild=20) as p:
        res = p.map(_job, jobs, chunksize=1)
    arch = {f: BrickArchive(f, cfg=cfg) for f in fams}
    rows = {}
    for (fam, k, s), (valid, fit, d1, d2, reason) in zip(index, res, strict=True):
        rows[(fam, k, s)] = {"family": fam, "elite": k, "state": s, "valid": valid, "fitness": fit,
                             "d1": d1, "d2": d2, "cell": arch[fam].cell(d1, d2) if valid else None,
                             "reason": reason[:120]}
    out = []
    print("family            elites  fitness change mean (min, max)   max |d1| rel  max |d2|  cells changed  invalid")
    for fam in fams:
        n = len({k for (f, k, s) in rows if f == fam})
        df, rd1, dd2, moved, inval = [], [], [], 0, 0
        for k in range(n):
            h, x = rows[(fam, k, "box")], rows[(fam, k, "compiled")]
            if not (h["valid"] and x["valid"]):
                inval += 1
                continue
            df.append(x["fitness"] - h["fitness"])
            rd1.append(abs(x["d1"] / h["d1"] - 1) if h["d1"] else 0.0)
            dd2.append(abs(x["d2"] - h["d2"]))
            moved += x["cell"] != h["cell"]
        df = np.array(df) if df else np.zeros(1)
        print(f"{fam:16s} {n:7d}  {df.mean():+.4f} ({df.min():+.4f}, {df.max():+.4f})   "
              f"{max(rd1, default=0):.3f}   {max(dd2, default=0):8.3f}   {moved:3d}/{len(df)}   {inval}", flush=True)
        out += [rows[(fam, k, s)] for k in range(n) for s in STATES]
    if a.csv:
        pathlib.Path(a.csv).parent.mkdir(parents=True, exist_ok=True)
        with open(a.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0]))
            w.writeheader()
            w.writerows(out)


if __name__ == "__main__":
    main()
