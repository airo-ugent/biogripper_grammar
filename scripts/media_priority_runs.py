"""M1 to M4 (pick and place of the media) with the media contact priority off and on
(sim-engineer, 2026-10-17; docs/research/2026-10-17-pad-size.md).

`tasks.MEDIA_CONTACT_PRIORITY` gives the cloth (M1, M2) and the sponge (M3) the pad's contact
rule (docs/research/2026-10-16-wipe-slip-diagnosis.md): with 1 their own friction, solref and
solimp govern their contacts with the gripper; with 0 MuJoCo averages them with the gripper
geoms' defaults (the state before 2026-10-17). M4 (the brush) is a rigid body and is run as the
unchanged reference. The priority is set inside each worker (the forkserver workers import the
module afresh). MuJoCo on the CPU, at most 16 processes.

    uv run python scripts/media_priority_runs.py --design tests/fixtures/vertebral_3finger.json \
        --out experiments/sim/2026-10-17-pad-size/media-priority-a460bbd39fbb.json
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict

os.environ.setdefault("OMP_NUM_THREADS", "1")


def _job(args):
    design_json, prio, pair, pose_idx, g_star, info = args
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim import tasks as T
    from biogripper.sim.backend import MujocoBackend

    T.MEDIA_CONTACT_PRIORITY = prio
    d = Design.model_validate_json(design_json)
    task = T.get_task(pair)
    r = P.run_trial(d, load_registry(), CalibParams.load(), task, task.poses[pose_idx], MujocoBackend(), g_star, info)
    return {"priority": prio, **asdict(r)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--design", default="tests/fixtures/vertebral_3finger.json")
    ap.add_argument("--pairs", default="M1,M2,M3,M4")
    ap.add_argument("--poses", type=int, default=5)
    ap.add_argument("--jobs", type=int, default=16)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.jobs > 16:
        raise SystemExit("stay at or below 16 processes (dispatch budget)")
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim.backend import MujocoBackend

    dj = pathlib.Path(a.design).read_text()
    d = Design.model_validate_json(dj)
    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend()
    calib = P.design_calibration(d, reg, cal, be)
    jobs = [(dj, prio, pair, k, calib["g_star"], calib["info"])
            for prio in (0, 1) for pair in a.pairs.split(",") for k in range(a.poses)]
    t0 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=min(a.jobs, len(jobs)), mp_context=P._mp_context()) as ex:
        rows = list(ex.map(_job, jobs))
    print(f"design {d.design_id}, g* {calib['g_star']:.4f}, {len(rows)} trials, {time.perf_counter() - t0:.0f} s wall")
    print(f"{'prio':4s} {'pair':4s} {'pose':4s} {'succ':4s} {'held':4s} {'margin N':>8s} {'peak N':>7s} {'wall s':>6s} reason")
    for r in rows:
        print(f"{r['priority']:4d} {r['task_id']:4s} {r['pose_idx']:4d} {'yes' if r['success'] else 'no':4s} "
              f"{'yes' if r['retained'] else 'no':4s} {r['hold_margin_n'] or 0:8.1f} {r['peak_force_n']:7.1f} "
              f"{r['wall_s']:6.1f} {r['reason'][:50]}")
    p = pathlib.Path(a.out)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"design": a.design, "design_id": d.design_id, "g_star": calib["g_star"],
                             "rows": rows}, indent=1, default=float) + "\n")


if __name__ == "__main__":
    main()
