"""Protocol before and after the compiled body masses (docs/research/2026-10-20-mjcf-masses.md):
the fixture a460bbd39fbb and the control ee87183ac012 on S1 and I1, 5 poses, once with the box
mass estimate and once with the compiled parts' masses (`build_mjcf.body_masses` of a fresh
compile), each with its own force target g*.

Usage: uv run python scripts/mjcf_mass_protocol.py --build <compile parent> [--jobs 10]
[--out experiments/sim/2026-10-20-mjcf-masses/protocol.json]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import time
from dataclasses import asdict

from biogripper.compiler.cad.assemble import compile_design
from biogripper.compiler.mjcf.build_mjcf import compile_masses
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim import protocol as P
from biogripper.sim.backend import MujocoBackend
from biogripper.sim.tasks import load_tasks

DESIGNS = {"a460bbd39fbb": "tests/fixtures/vertebral_3finger.json",
           "ee87183ac012": "tests/sim/data/rq85_pinch_control.json"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", required=True)
    ap.add_argument("--jobs", type=int, default=10)
    ap.add_argument("--tasks", default="S1,I1")
    ap.add_argument("--poses", type=int, default=5)
    ap.add_argument("--out", default="experiments/sim/2026-10-20-mjcf-masses/protocol.json")
    a = ap.parse_args()
    reg, cal = load_registry(), CalibParams.load()
    tasks = load_tasks(a.tasks)
    out: dict = {"tasks": a.tasks, "poses": a.poses, "runs": []}
    for did, path in DESIGNS.items():
        d = Design.model_validate_json(pathlib.Path(path).read_text())
        assert d.design_id == did, (d.design_id, did)
        folder = pathlib.Path(a.build) / did
        if not (folder / "compile.json").exists():
            compile_design(d, reg, root=pathlib.Path(a.build))
        masses = compile_masses(folder)
        for state in ("box", "compiled"):
            be = MujocoBackend()
            if state == "compiled":
                be = be.with_part_masses(did, masses)
            t0 = time.perf_counter()
            calib = P.design_calibration(d, reg, cal, be, tasks[0].platform_height_m)
            trials = P.run_protocol(d, reg, cal, tasks, be, poses=a.poses, jobs=a.jobs, calib=calib)
            row = {"design_id": did, "mass": state, "g_star": calib["g_star"],
                   "force_at_g_star_n": calib["force_at_g_star_n"], "b3": calib["lateral_stiffness_n_per_mm"],
                   "wall_s": round(time.perf_counter() - t0, 1),
                   "trials": [{k: v for k, v in asdict(t).items() if k != "peak_actuator"} for t in trials]}
            out["runs"].append(row)
            print(f"{did} {state}: g* {row['g_star']:.4f} F {row['force_at_g_star_n']:.2f} N "
                  f"b3 {row['b3']:.3f} ({row['wall_s']} s)", flush=True)
            for t in trials:
                print(f"  {t.task_id} {t.pose_idx} succ {t.success} q {t.quality:.3f} "
                      f"cov {t.coverage if t.coverage is not None else float('nan'):.3f} "
                      f"peak {t.peak_force_n:.1f} retained {t.retained} {t.reason[:60]}", flush=True)
    p = pathlib.Path(a.out)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(p)


if __name__ == "__main__":
    main()
