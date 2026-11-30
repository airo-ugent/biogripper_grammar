"""Surface pairs S1 to S4 under the placeholder and the twin fixture geometry (plan Task 19), five
poses each, for one design.

    uv run python scripts/fixtures/twin_protocol.py experiments/sim/2026-10-16-wipe-slip/control_rq85_pinch.json \
        experiments/sim/2026-10-20-fixture-twin/surface-ee87183ac012.json
"""
import json
import sys
import time

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim import tasks as T
from biogripper.sim.backend import MujocoBackend
from biogripper.sim.protocol import run_protocol

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        src = json.load(f)
    d = Design.model_validate({k: src[k] for k in Design.model_fields if k in src})
    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend()
    out = {}
    for geo in ("placeholder", "twin"):
        ts = [T.with_fixture_geometry(t, geo) for t in T.load_tasks("surface")]
        t0 = time.time()
        res = run_protocol(d, reg, cal, ts, be, poses=5, jobs=10)
        out[geo] = [r.__dict__ if hasattr(r, "__dict__") else r._asdict() for r in res]
        print(geo, f"{time.time() - t0:.0f} s")
        for r in res:
            print(" ", r.task_id, r.pose_idx, "succ", r.success, f"cov {r.coverage or 0:.2f}",
                  f"peak {r.peak_force_n:.1f}", "retained", r.retained)
    with open(sys.argv[2], "w") as f:
        json.dump(out, f, default=float, indent=1)
