"""`tpu_strip` flexor in the MJCF (docs/decisions/2026-10-21-strip-tendon-mjcf.md): moment arm
r + t / 2 on the flat drum, axial stiffness E w t / L in series between the spool and the
finger; cord routes unchanged."""

import json
import math
import pathlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.mjcf.build_mjcf import REEL_RANGE_M, build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.compiler.mjcf.scene import build_scene
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import strip_section_mm
from biogripper.grammar.schema import Design

FIX = pathlib.Path("tests/fixtures/core_finger.json")
FIXTURES = sorted(pathlib.Path("tests/fixtures").glob("*.json"))


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def strip_design(ch: float, path: pathlib.Path = FIX) -> Design:
    raw = json.loads(path.read_text())
    for f in raw["fingers"]:
        for t in f.get("tendons", []):
            t["route"]["params"]["tendon"] = "tpu_strip"
            t["route"]["params"]["channel_mm"] = ch
    raw.pop("design_id", None)
    return Design.model_validate(raw)


def _id(m, kind, name):
    return mujoco.mj_name2id(m, kind, name)


def _spool(d: Design, reg, i: int = 0):
    ap = with_defaults(d.fingers[i].tendons[0].actuator, reg["spool"])
    return float(ap["spool_radius_mm"]) / 1000, str(ap["servo"])


@pytest.mark.parametrize("path", FIXTURES, ids=lambda p: p.stem)
def test_cord_routes_have_no_reel_and_no_tendon_spring(reg, cal, path):
    d = Design.model_validate_json(path.read_text())
    xml = build_mjcf(d, reg, cal)
    assert "_reel" not in xml and "_drive" not in xml and "__strip_flexor" not in xml
    m = mujoco.MjModel.from_xml_string(xml)
    for i, f in enumerate(d.fingers):
        if not f.tendons:
            continue
        t = _id(m, mujoco.mjtObj.mjOBJ_TENDON, f"f{i}_tendon")
        assert m.tendon_stiffness[t] == 0
        a = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, f"f{i}_act")
        assert m.actuator_trnid[a, 0] == t                       # the motor pulls the finger path
        r, servo = _spool(d, reg, i)
        assert -m.actuator_gear[a, 0] == pytest.approx(cal.servo(servo).stall_torque_nm / r, rel=1e-7)


@pytest.mark.parametrize("ch", [4.0, 4.5, 5.0])
def test_strip_moment_arm_and_axial_stiffness(reg, cal, ch):
    d = strip_design(ch)
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    data = mujoco.MjData(m)
    mujoco.mj_forward(m, data)
    w, t = strip_section_mm(ch)
    E = cal.modulus_mpa("tpu95a") * 1e6
    for i in range(len(d.fingers)):
        r, servo = _spool(d, reg, i)
        sv = cal.servo(servo)
        ten = _id(m, mujoco.mjtObj.mjOBJ_TENDON, f"f{i}_tendon")
        drive = _id(m, mujoco.mjtObj.mjOBJ_TENDON, f"f{i}_drive")
        a = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, f"f{i}_act")
        # the pull acts at the strip's centre line on the flat drum: r + t / 2
        assert m.actuator_trnid[a, 0] == drive
        assert -m.actuator_gear[a, 0] == pytest.approx(sv.stall_torque_nm / (r + t / 2000), rel=1e-7)
        assert m.numeric(f"f{i}_act_speed_m_s").data[0] == pytest.approx(sv.no_load_speed_rad_s * (r + t / 2000), rel=1e-6)
        # spring: tension only from the straight length L, stiffness E w t / L
        lo, hi = m.tendon_lengthspring[ten]
        L = float(data.ten_length[ten])
        assert lo == 0 and hi == pytest.approx(L, rel=1e-6)
        assert m.tendon_stiffness[ten] == pytest.approx(E * (w / 1000) * (t / 1000) / L, rel=1e-6)
        assert 0.06 < L < 0.2


def test_strip_carries_the_pull_in_series(reg, cal):
    """Current mode at half pull: the strip holds that pull (to its frictionloss) and stretches
    by pull / k; the finger curls."""
    d = strip_design(4.5)
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    data = mujoco.MjData(m)
    a = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_act")
    for k in range(2000):
        data.ctrl[a] = 0.5 * min(1.0, (k + 1) / 500)
        mujoco.mj_step(m, data)
    ten = _id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_tendon")
    k_s, L0 = m.tendon_stiffness[ten], m.tendon_lengthspring[ten, 1]
    tension = k_s * (data.ten_length[ten] - L0)
    pull = 0.5 * -m.actuator_gear[a, 0]
    assert np.all(np.isfinite(data.qpos))
    assert tension == pytest.approx(pull, abs=0.05 * pull + 0.5)
    joints = [j for j in range(m.njnt) if (mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j) or "").startswith("f0_j")]
    assert math.degrees(sum(data.qpos[m.jnt_qposadr[j]] for j in joints)) > 10


def test_slack_strip_pushes_nothing(reg, cal):
    d = strip_design(4.0)
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    data = mujoco.MjData(m)
    for j in range(m.njnt):
        if (mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j) or "").startswith("f0_j"):
            data.qpos[m.jnt_qposadr[j]] = 0.2
    mujoco.mj_forward(m, data)
    ten = _id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_tendon")
    assert data.ten_length[ten] < m.tendon_lengthspring[ten, 1]     # in the deadband: no force
    mujoco.mj_fwdVelocity(m, data)
    reel = _id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_reel")
    assert data.qfrc_passive[m.jnt_dofadr[reel]] == pytest.approx(0.0, abs=1e-9)


def test_strip_position_mode(reg, cal):
    d = strip_design(4.5)
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal, spool_mode="position"))
    a = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_act")
    r, servo = _spool(d, reg)
    sv = cal.servo(servo)
    r_eff = r + strip_section_mm(4.5)[1] / 2000
    assert tuple(m.actuator_ctrlrange[a]) == pytest.approx((-REEL_RANGE_M, 0.0))
    assert m.actuator_gainprm[a, 0] == pytest.approx(sv.kp_nm_per_rad / r_eff ** 2, rel=1e-7)
    assert m.actuator_forcerange[a, 0] == pytest.approx(-sv.stall_torque_nm / r_eff, rel=1e-7)


def test_strip_design_on_the_ur5e_scene(reg, cal):
    m = mujoco.MjModel.from_xml_string(build_scene(strip_design(4.5), reg, cal))
    assert _id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_reel") >= 0 or _id(m, mujoco.mjtObj.mjOBJ_JOINT, "gripper/f0_reel") >= 0
    data = mujoco.MjData(m)
    mujoco.mj_step(m, data, 200)
    assert np.all(np.isfinite(data.qpos))
