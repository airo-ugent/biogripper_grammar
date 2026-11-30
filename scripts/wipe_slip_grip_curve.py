"""Grip force on the protocol's fixed 30 mm test cylinder against the grip level g (2026-10-16).

Companion of scripts/wipe_slip_diagnosis.py: relates the grip levels tried on the wipe pad to the
force-target scale (g* = 10 N on this cylinder, `protocol.force_at`). One process per level, at
most 16.

    uv run python scripts/wipe_slip_grip_curve.py tests/fixtures/vertebral_3finger.json 0.04,0.1,0.546875
"""

from __future__ import annotations

import os
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")


def _force(args):
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim.backend import MujocoBackend

    path, g = args
    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend()
    d = Design.model_validate_json(pathlib.Path(path).read_text())
    info = P.rest_info(d, reg, cal, be)
    return g, P.force_at(d, reg, cal, be, info, g)


if __name__ == "__main__":
    path = sys.argv[1]
    gs = [float(x) for x in sys.argv[2].split(",")]
    with ProcessPoolExecutor(min(16, len(gs))) as ex:
        for g, f in ex.map(_force, [(path, g) for g in gs]):
            print(f"g {g:.3f}: grip force on the fixed 30 mm cylinder {f:.2f} N")
