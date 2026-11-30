"""Unobstructed close of a gripper in the air at grip level g (2026-10-16, wipe-slip diagnosis).

Prints every 30 ms of the 0.3 s ramp and 0.3 s hold, per finger: the rise of the lowest point of
the tip geom along the tool axis since rest (negative: the tip travels down, as the 2F-85's does)
and the smallest distance of a tip-geom corner from the tool axis. The hand hangs over the
platform on the UR5e at the protocol's calibration pose.

    uv run python scripts/wipe_slip_free_close.py 0.546875 tests/fixtures/vertebral_3finger.json
"""

from __future__ import annotations

import os
import pathlib
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")

import mujoco
import numpy as np

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim import protocol as P
from biogripper.sim.backend import MujocoBackend


def main() -> None:
    g = float(sys.argv[1]) if len(sys.argv) > 1 else 0.546875
    design = sys.argv[2] if len(sys.argv) > 2 else "tests/fixtures/vertebral_3finger.json"
    reg, cal = load_registry(), CalibParams.load()
    d = Design.model_validate_json(pathlib.Path(design).read_text())
    be = MujocoBackend()
    sc = be.build(d, reg, cal, None, None, scene_xml="", platform_height_m=0.75)
    info0 = P.gripper_info(be, sc)
    R = P.tool_rotation([0, 0, -1], [1, 0, 0], info0.phi_ref, 0.0)
    run = P._Run(be, sc)
    fl = P.HAND_AT + np.array([0, 0, 0.75])
    run.start(fl, R)
    run.go(500, lambda k: (fl, R))
    m, dd = sc.model, sc.data
    nf = len(P._finger_roots(m))

    def tip(i):
        gt = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, f"f{i}_tip_geom")
        corners = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]) * m.geom_size[gt]
        pf, Rf = be.flange_pose(sc)
        Q = (dd.geom_xpos[gt] + corners @ dd.geom_xmat[gt].reshape(3, 3).T - pf) @ Rf
        return float(Q[:, 2].max()), float(np.hypot(Q[:, 0], Q[:, 1]).min())

    z0 = [tip(i)[0] for i in range(nf)]
    n = P._n(P.CLOSE_S)
    print(f"design {d.design_id}, g {g:.4f}; t ms: per finger (rise of the lowest tip point mm, "
          f"innermost tip corner from the tool axis mm)")
    for k0 in range(0, 600, 30):
        run.go(30, lambda kk, k0=k0: (be.set_grip(sc, g * min(1.0, (k0 + kk + 1) / n)), (fl, R))[1])
        print(k0 + 30, [(round((z0[i] - tip(i)[0]) * 1e3, 1), round(tip(i)[1] * 1e3, 1)) for i in range(nf)])


if __name__ == "__main__":
    main()
