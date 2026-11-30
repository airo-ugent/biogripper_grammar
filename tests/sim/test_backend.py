import pathlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim.backend import MujocoBackend
from biogripper.sim.ik import ArmIK
from biogripper.sim.tasks import get_task

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")


@pytest.fixture(scope="module")
def setup():
    return Design.model_validate_json(FIX.read_text()), load_registry(), CalibParams.load()


def test_build_s1_contacts_and_unknown_actuator(setup):
    d, reg, cal = setup
    be = MujocoBackend()
    t = get_task("S1")
    sc = be.build(d, reg, cal, t, t.poses[0])
    f = mujoco.mj_name2id(sc.model, mujoco.mjtObj.mjOBJ_FLEX, "pad")
    v = sc.data.flexvert_xpos[sc.model.flex_vertadr[f]:sc.model.flex_vertadr[f] + sc.model.flex_vertnum[f]]
    # the loose pad lies on the tray (PAD_START "tray", request 10), its own contact parameters
    # govern its contacts (PAD_CONTACT_PRIORITY 1, docs/research/2026-10-16-wipe-slip-diagnosis.md)
    assert abs(v[:, 2].min() - 0.75) < 0.002
    assert sc.model.flex_priority[f] == 1
    ti = get_task("I1")
    si = be.build(d, reg, cal, ti, ti.poses[0])
    be.step(si, 100)
    cs = be.contacts(si)
    assert isinstance(cs, list) and any({"table", "target_geom"} == {c.geom_a, c.geom_b} for c in cs)
    jx, jy = ti.poses[0].jitter_m                               # the jitter moved the tube
    assert np.allclose(be.body_pos(si, "target")[:2], [0.45 + jx, jy], atol=1e-3)
    assert sc.model.opt.integrator == mujoco.mjtIntegrator.mjINT_DISCRETE   # elastic flex
    assert sc.model.opt.cone == mujoco.mjtCone.mjCONE_ELLIPTIC
    with pytest.raises(KeyError, match="no_such_act"):
        be.set_ctrl(sc, "no_such_act", 1.0)
    be.set_ctrl(sc, "f0_act", 0.5)
    assert sc.data.ctrl[mujoco.mj_name2id(sc.model, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_act")] == 0.5


def test_ik_frame_matches_scene_and_move_tcp_converges(setup):
    d, reg, cal = setup
    be = MujocoBackend()
    sc = be.build(d, reg, cal, None, None, scene_xml="")
    q = np.array([2.9, -1.2, 1.9, -2.3, -1.57, 0.2])
    be.set_arm_q(sc, q)
    p, R = be.flange_pose(sc)
    p2, R2 = ArmIK(0.75).fk(q)
    assert np.allclose(p, p2, atol=1e-9) and np.allclose(R, R2, atol=1e-9)
    target = p + np.array([0.02, -0.01, -0.03])
    for _ in range(800):
        be.move_flange(sc, target, R)
        be.step(sc)
    assert np.linalg.norm(be.flange_pose(sc)[0] - target) < 2e-3
    assert sc.limit_steps == 0


def test_grip_bookkeeping_and_arm_none_mocap(setup):
    d, reg, cal = setup
    be = MujocoBackend(arm="none")
    sc = be.build(d, reg, cal, None, None, scene_xml="")
    assert {a.kind for a in sc.grip_acts} == {"tendon"} and len(sc.grip_acts) == 3
    be.set_grip(sc, 0.5)
    be.step(sc, 200)
    assert sc.effort_int > 0
    assert sc.peak_act[[a.id for a in sc.grip_acts]].max() == pytest.approx(0.5 * 52.0, rel=0.05)  # N on the tendon
    be.set_mocap(sc, be.flange_pose(sc)[0] + [0, 0, 0.05], [0, 1, 0, 0])
    z0 = be.flange_pose(sc)[0][2]
    be.step(sc, 300)
    assert be.flange_pose(sc)[0][2] > z0 + 0.03
    with pytest.raises(ValueError):
        MujocoBackend(arm="kuka")
