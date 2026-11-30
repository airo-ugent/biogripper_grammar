"""b3 probe survey: force target and the 5 N probe for the fixture, the control and the first N
blind samples of seed 1001, with the unclipped displacements, so that any cap or edge can be
applied afterwards (experiments/archive/b3-bin-analysis.md).

    uv run python scripts/b3_probe_survey.py 40 experiments/archive/b3-probe-2026-10-19.json
"""
import json
import pathlib
import sys
import time
from concurrent.futures import ProcessPoolExecutor

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
OUT = pathlib.Path(sys.argv[2])
ROOT = pathlib.Path.cwd()


def job(args):
    label, dj = args
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.search.descriptors import b1_class
    from biogripper.sim import protocol as P
    from biogripper.sim.backend import MujocoBackend

    reg = load_registry()
    d = Design.model_validate_json(dj)
    t0 = time.perf_counter()
    c = P.design_calibration(d, reg, CalibParams.load(), MujocoBackend(), 0.75)
    restricted = any(getattr(reg[s.type], "restricted", False) for f in d.fingers for s in f.segments)
    return {"label": label, "design_id": d.design_id, "b1": b1_class(d), "restricted": bool(restricted),
            "g_star": c["g_star"], "probe_held": c["probe_held"], "raw_mm": c["probe_disp_raw_mm"],
            "b3_cap50": c["lateral_stiffness_n_per_mm"], "wall_s": time.perf_counter() - t0}


if __name__ == "__main__":
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.sampler import sample_blind

    reg = load_registry()
    jobs = [("fixture", (ROOT / "tests/fixtures/vertebral_3finger.json").read_text()),
            ("control", (ROOT / "tests/sim/data/rq85_pinch_control.json").read_text())]
    jobs += [(f"blind1001_{i}", d.model_dump_json()) for i, d in enumerate(sample_blind(N, 1001, reg))]
    with ProcessPoolExecutor(16) as ex:
        rows = list(ex.map(job, jobs))
    OUT.write_text(json.dumps(rows, indent=1))
    for r in rows:
        print(r["label"], r["design_id"], r["b1"], r["restricted"], r["probe_held"],
              [round(x, 2) for x in r["raw_mm"]], round(r["b3_cap50"], 4), round(r["wall_s"], 1))
