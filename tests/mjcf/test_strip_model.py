"""Return strip as a dorsal tension member (`strip_model="tension"`) and the position-mode spool
(`spool_mode="position"`), 2026-10-19: the bench build of cfd08e0de7ef glues the strip at both ends."""

import json
import math
import pathlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.mjcf.build_mjcf import STRIP_W_MM, build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import segment_params
from biogripper.grammar.schema import Design

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")
UP = {"mount_pos": (0.0, 0.0, 0.05), "mount_quat": (1.0, 0.0, 0.0, 0.0)}


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def one_finger() -> Design:
    raw = json.loads(FIX.read_text())
    raw["fingers"] = raw["fingers"][:1]
    return Design.model_validate(raw)


def model(reg, cal, **kw) -> mujoco.MjModel:
    return mujoco.MjModel.from_xml_string(build_mjcf(one_finger(), reg, cal, **UP, **kw))


def _id(m, kind, name):
    return mujoco.mj_name2id(m, kind, name)


def _qadr(m):
    return np.array([m.jnt_qposadr[_id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f0_j{j}")] for j in range(11)])


def test_default_is_unchanged(reg, cal):
    m = model(reg, cal)
    assert _id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_strip") < 0
    a = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_act")
    assert m.actuator_gaintype[a] == mujoco.mjtGain.mjGAIN_FIXED and m.actuator_biastype[a] == mujoco.mjtBias.mjBIAS_NONE
    assert -m.actuator_gear[a, 0] == pytest.approx(52.0)


def test_unknown_models_are_refused(reg, cal):
    with pytest.raises(ValueError):
        build_mjcf(one_finger(), reg, cal, strip_model="glued")
    with pytest.raises(ValueError):
        build_mjcf(one_finger(), reg, cal, spool_mode="velocity")


def test_tension_strip_stiffness_and_pretension(reg, cal):
    m = model(reg, cal, strip_model="tension", strip_pretension_n=15.0)
    s = _id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_strip")
    assert s >= 0
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    L = d.ten_length[s]
    k = m.tendon_stiffness[s]
    # E A / L: 26 MPa (materials.tpu95a.modulus_mpa), 6 mm x 3.5 mm
    assert k == pytest.approx(cal.modulus_mpa("tpu95a") * 1e6 * STRIP_W_MM / 1000 * 0.0035 / L, rel=1e-4)
    lo, hi = m.tendon_lengthspring[s]
    assert lo == 0.0
    assert k * (L - hi) == pytest.approx(15.0, rel=1e-4)        # carries the pretension when straight
    # without the override the brick's pretension_n (15 N in the fixture) is used
    m2 = model(reg, cal, strip_model="tension")
    assert m2.tendon_lengthspring[s, 1] == pytest.approx(hi, abs=1e-9)
    m0 = model(reg, cal, strip_model="tension", strip_pretension_n=0.0)
    assert m0.tendon_lengthspring[s, 1] == pytest.approx(L, abs=1e-9)


def test_tension_model_drops_the_bending_term(reg, cal):
    mb, mt = model(reg, cal), model(reg, cal, strip_model="tension")
    p0 = segment_params(one_finger().fingers[0], reg)[0]
    j = _id(mt, mujoco.mjtObj.mjOBJ_JOINT, "f0_j0")
    assert mt.jnt_stiffness[j] == pytest.approx(cal.segment_stiffness("vertebra", p0, "half_round_lock") / 1000)
    assert mb.jnt_stiffness[j] > mt.jnt_stiffness[j]


def test_strip_runs_dorsal_and_matches_the_planar_length(reg, cal):
    from biogripper.compiler.mjcf.build_mjcf import (
        STRIP_INSET,
        planar_path_length,
        seg_dims,
    )

    m = model(reg, cal, strip_model="tension", strip_pretension_n=0.0)
    s = _id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_strip")
    d = mujoco.MjData(m)
    qa = _qadr(m)
    mujoco.mj_forward(m, d)
    L0 = d.ten_length[s]
    d.qpos[qa[0]] = 0.3                     # flexion opens the dorsal side: the strip stretches
    mujoco.mj_forward(m, d)
    assert d.ten_length[s] - L0 > 0.003
    d.qpos[qa[0]] = -0.05
    mujoco.mj_forward(m, d)
    assert d.ten_length[s] < L0
    # the builder's planar path length equals MuJoCo's tendon length at a curled pose
    f = one_finger().fingers[0]
    dims = [seg_dims(sg.type, p) for sg, p in zip(f.segments, segment_params(f, reg))]
    t, base_h = 0.0035, 0.020
    xd = [-(H / 2 + t / 2) for (_, _, H) in dims]
    pts = [(0, xd[0], base_h * 0.5)]
    for j, (L, _, _) in enumerate(dims):
        pts += [(j + 1, xd[j], STRIP_INSET * L), (j + 1, xd[j], (1 - STRIP_INSET) * L)]
    tip_len = float(with_defaults(f.tip, reg[f.tip.type]).get("length_mm", 15.0)) / 1000
    pts.append((len(dims), xd[-1], dims[-1][0] + 0.5 * tip_len))
    q = list(np.linspace(0.05, 0.4, 11))
    d.qpos[qa] = q
    mujoco.mj_forward(m, d)
    assert planar_path_length(pts, [base_h] + [L for (L, _, _) in dims[:-1]], q) == pytest.approx(
        d.ten_length[s], abs=1e-6)


def test_position_spool_carries_the_servo(reg, cal):
    m = model(reg, cal, spool_mode="position")
    a = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_act")
    sv = cal.servo("xl330_m288")
    assert m.actuator_gainprm[a, 0] == pytest.approx(sv.kp_nm_per_rad / 0.01**2)
    assert -m.actuator_biasprm[a, 2] == pytest.approx(sv.back_emf_damping / 0.01**2)
    assert tuple(m.actuator_forcerange[a]) == pytest.approx((-52.0, 0.0))


def _bench_curl(m, pull_m: float, seconds: float = 1.5) -> tuple[float, float, float]:
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    t = _id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_tendon")
    d.ctrl[0] = d.ten_length[t] - pull_m
    for _ in range(int(seconds / m.opt.timestep)):
        mujoco.mj_step(m, d)
    qa = _qadr(m)
    assert np.isfinite(d.qpos).all()
    return math.degrees(d.qpos[qa].sum()), -float(d.actuator_force[0]), math.degrees(np.abs(d.qvel[qa]).max())


def test_tension_strip_resists_more_than_the_bending_model(reg, cal):
    bend = _bench_curl(model(reg, cal, spool_mode="position"), 0.010)
    ten = _bench_curl(model(reg, cal, spool_mode="position", strip_model="tension", strip_pretension_n=0.0), 0.010)
    assert bend[0] > 80.0 and bend[1] < 10.0          # (a): curls far on a few newton
    assert ten[1] > 3 * bend[1]                       # (b): the strip takes the tendon force
    assert ten[2] < 5.0 and bend[2] < 5.0             # both held still after 1.5 s (deg/s)
