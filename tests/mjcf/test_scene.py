import pathlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.compiler.mjcf.scene import build_scene
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Brick, Design

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def _design() -> Design:
    return Design.model_validate_json(FIX.read_text())


def _home(m):
    data = mujoco.MjData(m)
    mujoco.mj_resetDataKeyframe(m, data, mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_KEY, "home"))
    mujoco.mj_forward(m, data)
    return data


def _id(m, kind, name):
    return mujoco.mj_name2id(m, kind, name)


def test_gripper_on_ur5e_on_platform_loads_and_holds_pose(reg, cal):
    d = _design()
    m = mujoco.MjModel.from_xml_string(build_scene(d, reg, cal))
    plat = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "platform")
    assert plat >= 0
    assert m.body_dofnum[plat] == 0                                   # static base
    # Deviation from the plan's test: start from the scene's `home` key (Menagerie home pose).
    # At qpos = 0 the UR5e is stretched out and the shoulder P controller (kp 2000) sags
    # 0.027 rad under 54 N m of gravity, which exceeds the 0.02 rad bound with or without a gripper.
    data = _home(m)
    q0 = data.qpos[:6].copy()
    for _ in range(500):
        mujoco.mj_step(m, data)
    assert np.max(np.abs(data.qpos[:6] - q0)) < 0.02                  # arm holds under gravity with the gripper


@pytest.mark.parametrize("height", [0.6, 0.75, 0.9])
def test_platform_box_top_and_arm_base(reg, cal, height):
    m = mujoco.MjModel.from_xml_string(build_scene(_design(), reg, cal, platform_height_m=height))
    data = _home(m)
    g = _id(m, mujoco.mjtObj.mjOBJ_GEOM, "platform_geom")
    assert m.geom_size[g].tolist() == pytest.approx([0.2, 0.2, height / 2])
    assert data.geom_xpos[g][2] + m.geom_size[g][2] == pytest.approx(height)
    base = _id(m, mujoco.mjtObj.mjOBJ_BODY, "ur5e/base")
    assert data.xpos[base].tolist() == pytest.approx([0, 0, height])


@pytest.mark.parametrize("arm,site", [("ur5e", "ur5e/attachment_site"), ("gen3", "iso50_site")])
def test_gripper_hangs_at_the_flange(reg, cal, arm, site):
    m = mujoco.MjModel.from_xml_string(build_scene(_design(), reg, cal, arm=arm))
    data = _home(m)
    s = _id(m, mujoco.mjtObj.mjOBJ_SITE, site)
    mount = _id(m, mujoco.mjtObj.mjOBJ_BODY, "mount")
    assert s >= 0 and mount >= 0
    assert data.xpos[mount] == pytest.approx(data.site_xpos[s], abs=1e-9)
    assert data.xmat[mount] == pytest.approx(data.site_xmat[s], abs=1e-9)
    if arm == "ur5e":
        assert m.body_parentid[mount] == _id(m, mujoco.mjtObj.mjOBJ_BODY, "ur5e/wrist_3_link")
    else:
        assert m.body_parentid[mount] == _id(m, mujoco.mjtObj.mjOBJ_BODY, "iso50_adapter")
    # gripper names are kept, arm actuators come first
    assert _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_act") >= 6
    assert m.ntendon == 3


def test_scene_none_and_scene_xml(reg, cal):
    xml = build_scene(_design(), reg, cal, arm="none",
                      scene_xml='<body name="sink" pos="0.3 0 0.8"><geom type="box" size="0.1 0.1 0.05"/></body>')
    m = mujoco.MjModel.from_xml_string(xml)
    assert m.njnt == 33
    assert _id(m, mujoco.mjtObj.mjOBJ_BODY, "sink") >= 0 and _id(m, mujoco.mjtObj.mjOBJ_BODY, "platform") >= 0


def test_rq85_finger_design_rides_on_the_robotiq(reg, cal):
    fin = Brick(type="fin_ray", params={"length_mm": 80.0, "base_mm": 25.0, "pitch_mm": 10.0})
    d = Design.model_validate({"mount": {"type": "rq85_finger"}, "fingers": [{"root": {"type": "finger_root"}, "taper": {"type": "taper"}, "segments": [fin.model_dump()] * 8, "tip": {"type": "pad_plain"}}] * 2, "provenance": {"agent": "human"}})
    m = mujoco.MjModel.from_xml_string(build_scene(d, reg, cal))
    assert _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "jaw_act") < 0
    act = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "rq85/fingers_actuator")
    assert act >= 0
    assert _id(m, mujoco.mjtObj.mjOBJ_GEOM, "rq85/right_pad1") < 0           # pads replaced
    assert m.body_parentid[_id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_root")] == _id(m, mujoco.mjtObj.mjOBJ_BODY, "rq85/right_pad")
    assert m.body_parentid[_id(m, mujoco.mjtObj.mjOBJ_BODY, "f1_root")] == _id(m, mujoco.mjtObj.mjOBJ_BODY, "rq85/left_pad")
    data = _home(m)
    tips = [_id(m, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_tip") for i in (0, 1)]
    gap0 = np.linalg.norm(data.site_xpos[tips[0]] - data.site_xpos[tips[1]])
    data.ctrl[act] = 255
    for _ in range(1500):
        mujoco.mj_step(m, data)
    gap1 = np.linalg.norm(data.site_xpos[tips[0]] - data.site_xpos[tips[1]])
    assert gap1 < gap0 - 0.02                                                # the host closes the printed fingers
    assert not any(data.warning[i].number for i in range(len(data.warning)))


def test_rq85_fingers_face_each_other_and_two_tendon_fingers_compile(reg, cal):
    """Finger roots on the 2F-85 pads: ventral (+x) towards the other finger, hinge (+y) across
    the closing line (Task 20 fix: the roots' `euler` used to override PAD_QUAT). Two fingers
    with tendons compile (each finger is attached from its own parse of the gripper spec)."""
    seg = {"type": "flexure", "params": {"pitch_mm": 16.0}}
    tendon = {"actuator": {"type": "spool", "params": {}}, "anchor_segment": 3,
              "route": {"type": "route", "params": {}}}
    finger = {"root": {"type": "finger_root"}, "taper": {"type": "taper"}, "segments": [seg] * 4,
              "tip": {"type": "pad_plain"}, "tendons": [tendon]}
    d = Design.model_validate({"mount": {"type": "rq85_finger"}, "fingers": [finger] * 2,
                               "provenance": {"agent": "human"}})
    m = mujoco.MjModel.from_xml_string(build_scene(d, reg, cal))
    assert {m.actuator(i).name for i in range(m.nu)} >= {"f0_act", "f1_act", "rq85/fingers_actuator"}
    data = _home(m)
    s = _id(m, mujoco.mjtObj.mjOBJ_SITE, "ur5e/attachment_site")
    Rf = data.site_xmat[s].reshape(3, 3)
    roots = [_id(m, mujoco.mjtObj.mjOBJ_BODY, f"f{i}_root") for i in (0, 1)]
    p = [(data.xpos[b] - data.site_xpos[s]) @ Rf for b in roots]
    for i, b in enumerate(roots):
        R = Rf.T @ data.xmat[b].reshape(3, 3)
        to_other = (p[1 - i] - p[i]) / np.linalg.norm(p[1 - i] - p[i])
        assert R[:, 0] @ to_other > 0.99                                      # ventral faces the other finger
        assert abs(R[:, 1] @ to_other) < 0.01                                 # hinge across the closing line


def test_rq85_fingers_with_visual_meshes_compile(reg, cal, tmp_path):
    """Visual meshes on a 2F-85 host (the protocol renders): the mount's mesh is not attached
    once per finger (it was: 'repeated name m_mount'), each finger keeps its own, and the
    degrees of freedom equal those of the scene without meshes."""
    import trimesh

    d = Design.model_validate_json(pathlib.Path("tests/sim/data/rq85_pinch_control.json").read_text())
    meshes = {}
    for name in ("mount", "f0_root", "f0_tip", "f1_root", "f1_tip"):
        p = tmp_path / f"{name}.stl"
        trimesh.creation.box((10, 10, 10)).export(p)
        meshes[name] = str(p)
    m = mujoco.MjModel.from_xml_string(build_scene(d, reg, cal, meshes=meshes))
    names = {m.mesh(i).name for i in range(m.nmesh)}
    assert {"m_f0_root", "m_f1_root", "m_f0_tip", "m_f1_tip"} <= names
    assert m.nq == mujoco.MjModel.from_xml_string(build_scene(d, reg, cal)).nq
