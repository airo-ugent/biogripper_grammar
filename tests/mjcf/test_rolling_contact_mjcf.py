"""`rolling_contact` in the MJCF: two hinges at the cam centres coupled by an equality
(`_Builder.rolling`), against `RollingContactCAD.joint_model` (decision
docs/decisions/2026-10-19-rolling_contact-template.md)."""

import math
import pathlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.cad.rolling import RollingContactCAD
from biogripper.compiler.mjcf.build_mjcf import build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick, Design, Finger, Provenance, Tendon

FIX = pathlib.Path("tests/fixtures/rolling_contact_finger.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def _design(params: dict, n: int = 1) -> Design:
    segs = [Brick(type="rolling_contact", params=dict(params)) for _ in range(n)]
    f = Finger(root=Brick(type="finger_root"), taper=Brick(type="taper", params={"ratio": 1.0}),
               segments=segs, tip=Brick(type="pad_plain"),
               tendons=[Tendon(actuator=Brick(type="spool"), anchor_segment=n - 1, route=Brick(type="route"))])
    return Design(mount=Brick(type="iso50"), fingers=[f], provenance=Provenance(agent="human", round=0))


def _model(reg, cal, params: dict, **kw) -> mujoco.MjModel:
    return mujoco.MjModel.from_xml_string(build_mjcf(_design(params), reg, cal, **kw))


def _cad_end(p: dict, theta: float) -> np.ndarray:
    """Distal face centre of the module in the chain frame (x along, z toward flexion, origin
    on the proximal face at mid-height) after a flexion `theta`, from the CAD joint model."""
    jm = RollingContactCAD().joint_model(p)
    R1, R2, L = jm["R1"], jm["R2"], float(p["pitch_mm"])
    c1 = np.array([jm["c1"][0], 0.0])
    a = theta * R2 / (R1 + R2)
    c2 = c1 + (R1 + R2) * np.array([math.cos(a), math.sin(a)])
    return c2 + (L - jm["c2"][0]) * np.array([math.cos(theta), math.sin(theta)])


def _end_in_module_frame(m, d) -> np.ndarray:
    """f0_tip body origin (the module's distal face centre) in f0_seg0's frame, mm, as (x along
    the finger, z toward flexion): body z is along the finger, body x the flexion side."""
    b0, bt = m.body("f0_seg0").id, m.body("f0_tip").id
    R = d.xmat[b0].reshape(3, 3)
    loc = R.T @ (d.xpos[bt] - d.xpos[b0]) * 1000
    return np.array([loc[2], loc[0]])


def _set_flexion(m, d, theta: float, model: str, p: dict) -> None:
    jm = RollingContactCAD().joint_model(p)
    s1 = jm["R2"] / (jm["R1"] + jm["R2"])
    d.qpos[:] = 0
    if model == "two_hinge":
        d.qpos[m.jnt_qposadr[m.joint("f0_j0_c1").id]] = theta * s1
        d.qpos[m.jnt_qposadr[m.joint("f0_j0_c2").id]] = theta * (1 - s1)
    else:
        d.qpos[m.jnt_qposadr[m.joint("f0_j0_c").id]] = theta
    mujoco.mj_kinematics(m, d)


def test_two_hinges_and_the_coupling(reg, cal):
    p = with_defaults(Brick(type="rolling_contact"), reg["rolling_contact"])
    m = _model(reg, cal, p)
    names = [m.joint(j).name for j in range(m.njnt)]
    assert names == ["f0_j0_c1", "f0_j0_c2"]          # no neighbour joint after the flat root face
    assert m.neq == 1 and m.eq_type[0] == mujoco.mjtEq.mjEQ_JOINT
    assert m.eq_data[0, 1] == pytest.approx(1.0)       # q2 = (R1 / R2) q1 at cam_ratio 1
    s1 = 0.5
    assert m.jnt_range[m.joint("f0_j0_c1").id, 1] == pytest.approx(math.radians(60.0) * s1)


@pytest.mark.parametrize("model", ["two_hinge", "single_hinge"])
def test_chain_length_at_rest_matches_the_cad(reg, cal, model):
    p = with_defaults(Brick(type="rolling_contact"), reg["rolling_contact"])
    m = _model(reg, cal, p, rolling_model=model)
    d = mujoco.MjData(m)
    _set_flexion(m, d, 0.0, model, p)
    end = _end_in_module_frame(m, d)
    assert end == pytest.approx([float(p["pitch_mm"]), 0.0], abs=1e-6)


@pytest.mark.parametrize("over", [{}, {"cam_ratio": 0.75}, {"range_deg": 90.0, "cam_d_mm": 18.0, "pitch_mm": 20.0}])
def test_tip_position_at_the_range_matches_the_cad(reg, cal, over):
    p = with_defaults(Brick(type="rolling_contact", params=over), reg["rolling_contact"])
    m = _model(reg, cal, p)
    d = mujoco.MjData(m)
    th = math.radians(float(p["range_deg"]))
    _set_flexion(m, d, th, "two_hinge", p)
    assert np.linalg.norm(_end_in_module_frame(m, d) - _cad_end(p, th)) < 0.5


def test_single_hinge_fallback_is_off_by_the_template_error(reg, cal):
    p = with_defaults(Brick(type="rolling_contact"), reg["rolling_contact"])
    m = _model(reg, cal, p, rolling_model="single_hinge")
    d = mujoco.MjData(m)
    th = math.radians(float(p["range_deg"]))
    _set_flexion(m, d, th, "single_hinge", p)
    err = float(np.linalg.norm(_end_in_module_frame(m, d) - _cad_end(p, th)))
    # the distal block is rigid: its end is off by as much as its cam centre (2.1 mm at the defaults)
    assert err == pytest.approx(RollingContactCAD().joint_model(p)["single_hinge_error_mm"], abs=0.05)
    assert err > 0.5


@pytest.mark.parametrize("ratio", [1.0, 0.75])
def test_coupling_holds_under_the_tendon(reg, cal, ratio):
    """Pulled to the stop by the spool, each cam turns by its share of the flexion: half and
    half for equal cams, R2 / (R1 + R2) and R1 / (R1 + R2) otherwise; the distal face lands
    where the CAD's rolling law puts it."""
    p = with_defaults(Brick(type="rolling_contact", params={"cam_ratio": ratio}), reg["rolling_contact"])
    m = _model(reg, cal, p)
    d = mujoco.MjData(m)
    a = m.actuator("f0_act").id
    for k in range(2000):
        d.ctrl[a] = 0.6 * min(1.0, (k + 1) / 500)
        mujoco.mj_step(m, d)
    q1 = float(d.qpos[m.jnt_qposadr[m.joint("f0_j0_c1").id]])
    q2 = float(d.qpos[m.jnt_qposadr[m.joint("f0_j0_c2").id]])
    th = q1 + q2
    assert math.degrees(th) > 30.0
    assert math.degrees(th) < float(p["range_deg"]) + 1.0
    s1 = ratio / (1 + ratio)                         # R2 / (R1 + R2)
    assert math.degrees(abs(q1 - s1 * th)) < 0.5
    assert math.degrees(abs(q2 - (1 - s1) * th)) < 0.5
    if ratio == 1.0:
        assert math.degrees(abs(q1 - q2)) < 0.5
    assert np.linalg.norm(_end_in_module_frame(m, d) - _cad_end(p, th)) < 0.5


def test_neighbour_joints_in_the_fixture(reg, cal):
    """Vertebra, module, vertebra, module, vertebra: a module after a vertebra gets the
    vertebra's half-notch as a separate hinge; two modules in a row abut stiffly."""
    d = Design.model_validate_json(FIX.read_text())
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    f0 = [m.joint(j).name for j in range(m.njnt) if m.joint(j).name.startswith("f0_")]
    assert f0 == ["f0_j0", "f0_j1", "f0_j1_c1", "f0_j1_c2", "f0_j2", "f0_j3", "f0_j3_c1", "f0_j3_c2", "f0_j4"]
    f1 = [m.joint(j).name for j in range(m.njnt) if m.joint(j).name.startswith("f1_")]
    assert all(n.endswith(("_c1", "_c2")) for n in f1)    # four modules: no neighbour hinges
    from biogripper.grammar.effective import segment_params
    sp = segment_params(d.fingers[0], reg)
    assert m.jnt_range[m.joint("f0_j1").id, 1] == pytest.approx(math.radians(float(sp[0]["wedge_deg"]) / 2))
    data = mujoco.MjData(m)
    data.ctrl[:] = 0.6
    for _ in range(1000):
        mujoco.mj_step(m, data)
    assert np.isfinite(data.qpos).all()
    assert not any(w.number for w in data.warning)


def test_unknown_rolling_model_is_refused(reg, cal):
    with pytest.raises(ValueError):
        build_mjcf(_design({}), reg, cal, rolling_model="three_hinge")
