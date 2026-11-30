"""tip_bistable bench candidates (sim-engineer, 2026-10-20; report
docs/research/2026-10-20-bistable-bench.md).

    uv run python scripts/bistable_bench_candidates.py [--procs 12] [--variants locked v5-today hinge-inversion]

MAP-Elites at 2,000 evaluations, seed 6001, on the tips bench with `tips.options` set per
variant, into experiments/bricks/_candidates/tip_bistable-<variant>/ (the committed archive in
experiments/bricks/tip_bistable/ is not touched):

- locked: `pitch_lock_exempt` on (the pad welded to the press slide, crown face flat) and
  `bistable_leaf_travel: inversion` (2 x rise, hard stops), the variant proposed for version 6;
- v5-today: the version-5 bench as committed in bench.yaml (options off), with today's cost law
  (the committed archive predates the per-material default infill);
- hinge-inversion: the pitch hinge as in version 5, the leaf travel fixed.
"""

from __future__ import annotations

import argparse
import copy
import pathlib

import yaml

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.search.brick_qd import run_brick_qd
from biogripper.sim import bench as B

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "experiments" / "bricks" / "_candidates"
LOCKED = {"pitch_lock_exempt": {"enabled": True}, "bistable_leaf_travel": "inversion"}
VARIANTS = {   # (tips.options, search.frozen for tip_bistable)
    "locked": (LOCKED, []),
    "v5-today": ({}, []),
    "hinge-inversion": ({"bistable_leaf_travel": "inversion"}, []),
    # the leaf in TPU 95A only: the bench's snap force does not depend on the material, the printed
    # leaf's does (E 26 to 3500 MPa at the same thickness)
    "locked-tpu": (LOCKED, ["material"]),
}


def variant_cfg(name: str) -> dict:
    cfg = copy.deepcopy(B.load_bench_config())
    opts, frozen = VARIANTS[name]
    cfg["groups"]["tips"].setdefault("options", {}).update(copy.deepcopy(opts))
    if frozen:
        cfg["search"].setdefault("frozen", {})["tip_bistable"] = list(frozen)
    return cfg


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--procs", type=int, default=12)
    ap.add_argument("--variants", nargs="*", default=list(VARIANTS))
    a = ap.parse_args()
    reg, cal = load_registry(), CalibParams.load()
    for name in a.variants:
        cfg = variant_cfg(name)
        out = OUT / f"tip_bistable-{name}"
        arc = run_brick_qd("tip_bistable", evals=2000, seed=6001, cal=cal, out_dir=out, processes=a.procs,
                           cfg=cfg, reg=reg)
        (out / "options.yaml").write_text(yaml.safe_dump(
            {"variant": name, "tips_options": cfg["groups"]["tips"]["options"], "bench_version": cfg["version"],
             "frozen": (cfg["search"].get("frozen") or {}).get("tip_bistable", [])}, sort_keys=False))
        print(name, out)
        del arc


if __name__ == "__main__":
    main()
