"""Candidate re-runs of the tip_nail_scoop archive with the scoop measurement made robust
(docs/research/2026-10-20-mass-model.md, scoop section). Writes, without touching
experiments/bricks/tip_nail_scoop/:

- experiments/bricks/_candidates/tip_nail_scoop-single-1n/: the current bench (one run at
  press_n 1 N, 700 push steps), current code (the shell-area mass model): the baseline.
- experiments/bricks/_candidates/tip_nail_scoop-robust/: push at half the speed (push_steps
  1400, 10 mm/s) and the lift fraction averaged over the press ladder 0.5, 1, 1.5, 2 N.

Usage: uv run python scripts/scoop_robust_candidate.py [--procs 12] [--evals 2000] [--seed 6001]
"""

from __future__ import annotations

import argparse
import copy
import pathlib

from biogripper.search.brick_qd import run_brick_qd
from biogripper.sim import bench as B

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "experiments/bricks/_candidates"
ROBUST = {"push_steps": 1400, "press_ladder_n": [0.5, 1.0, 1.5, 2.0]}


def robust_cfg(cfg: dict | None = None) -> dict:
    cfg = copy.deepcopy(cfg or B.load_bench_config())
    cfg["groups"]["tips"]["scoop"].update(copy.deepcopy(ROBUST))
    return cfg


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--procs", type=int, default=12)
    ap.add_argument("--evals", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=6001)
    ap.add_argument("--only", choices=["baseline", "robust"], default=None)
    a = ap.parse_args()
    if a.only in (None, "baseline"):
        run_brick_qd("tip_nail_scoop", evals=a.evals, seed=a.seed, processes=a.procs,
                     out_dir=OUT / "tip_nail_scoop-single-1n", cfg=B.load_bench_config())
    if a.only in (None, "robust"):
        run_brick_qd("tip_nail_scoop", evals=a.evals, seed=a.seed, processes=a.procs,
                     out_dir=OUT / "tip_nail_scoop-robust", cfg=robust_cfg())


if __name__ == "__main__":
    main()
