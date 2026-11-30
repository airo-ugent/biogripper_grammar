"""A `tpu_strip` on the coupler in the MJCF (2026-11-04, docs/decisions/2026-11-04-stale-archive-reruns.md
section 3): the strip is an elastic member E w t / L in series between the yoke input and the finger
(w from `coupler_context(...)["input_strip_w_mm"]`, L from the yoke input through the palm hole to
the anchor), the moment arm on the drum stays r (the output to the round drum is the cord), the
pull per input stall / (r n). Before, the strip was an inextensible cord at stall / (r n).
Readiness `coupler_stretch` compares the stretch difference across the inputs with `equalise_mm`."""

import json
import math
import pathlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.mjcf.build_mjcf import (COUPLER_YOKE_DROP_M, HUB_THICKNESS_M, build_mjcf,
                                                 coupler_strip_springs)
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.critics.readiness import rule_coupler_stretch
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import coupler_context
from biogripper.grammar.schema import Design
from biogripper.sim.mjcf_smoke import reset_home, tendon_actuators

DESIGN = pathlib.Path("tests/cad/data/coupler_strip_3finger_16a9aed2c916.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


@pytest.fixture(scope="module")
def design():
    return Design.model_validate_json(DESIGN.read_text())


@pytest.fixture(scope="module")
def model(design, reg, cal):
    return mujoco.MjModel.from_xml_string(build_mjcf(design, reg, cal))


def _id(m, kind, name):
    return mujoco.mj_name2id(m, kind, name)


def test_strip_section_and_spring_from_the_coupler_context(design, reg, cal, model):
    ws = coupler_context(design, reg)["input_strip_w_mm"]
    assert ws == [4.0, 3.4, 3.6]
    E = cal.modulus_mpa("tpu95a") * 1e6
    springs = coupler_strip_springs(design, reg, cal)
    assert sorted(springs) == [0, 1, 2]
    for i, w in enumerate(ws):
        t = _id(model, mujoco.mjtObj.mjOBJ_TENDON, f"f{i}_tendon")
        L = float(model.tendon_lengthspring[t, 1])
        assert model.tendon_stiffness[t] == pytest.approx(E * w / 1000 * 1.5e-3 / L, rel=1e-6)
        assert springs[i]["w_mm"] == pytest.approx(w)
        assert springs[i]["L_m"] == pytest.approx(L)
    assert [round(springs[i]["k_n_per_m"]) for i in range(3)] == [1046, 883, 691]


def test_moment_arm_stays_r_and_share_is_stall_over_r_n(design, reg, cal, model):
    tq = cal.servo("xl330_m288").stall_torque_nm
    for i in range(3):
        a = _id(model, mujoco.mjtObj.mjOBJ_ACTUATOR, f"f{i}_act")
        assert -model.actuator_gear[a, 0] == pytest.approx(tq / 0.010 / 3, rel=1e-8)   # r, not r + t / 2 (XML at 9 digits)
        assert model.actuator_trntype[a] == mujoco.mjtTrn.mjTRN_TENDON
        assert mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_TENDON, model.actuator_trnid[a, 0]) == f"f{i}_drive"
    assert -model.actuator_gear[0, 0] == pytest.approx(17.333, abs=1e-3)


def test_strip_runs_from_the_yoke_input_through_the_palm_hole(design, reg, cal, model):
    data = mujoco.MjData(model)
    mujoco.mj_forward(model, data)
    for i in range(3):
        hole = data.site_xpos[_id(model, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_s_hole")]
        yoke = data.site_xpos[_id(model, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_s_spool")]
        mount = data.xpos[_id(model, mujoco.mjtObj.mjOBJ_BODY, "hub")]
        # the yoke input sits on the 6 mm pitch circle about the palm axis, 12 mm under the palm
        # (the mount hangs upside down, so "under" is +z in the world)
        axis_dist = np.linalg.norm((yoke - mount)[:2])
        assert axis_dist == pytest.approx(0.006, abs=1e-6)
        assert (yoke - hole)[2] == pytest.approx(COUPLER_YOKE_DROP_M, abs=1e-6)
        assert np.linalg.norm((hole - mount)[:2]) > axis_dist + 0.005   # the strip leans inward
    # the free length includes the lean: L minus the path above the hole equals hole-to-yoke
    for i in range(3):
        t = _id(model, mujoco.mjtObj.mjOBJ_TENDON, f"f{i}_tendon")
        hole = data.site_xpos[_id(model, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_s_hole")]
        yoke = data.site_xpos[_id(model, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_s_spool")]
        root = data.site_xpos[_id(model, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_s_root")]
        lean = float(np.linalg.norm(hole - yoke))
        assert lean > COUPLER_YOKE_DROP_M
        assert float(data.ten_length[t]) > lean + float(np.linalg.norm(root - hole))


def _hold(m, frac: float, steps: int = 3000, ramp: int = 1000):
    data = mujoco.MjData(m)
    reset_home(m, data)
    acts = tendon_actuators(m)
    for k in range(steps):
        data.ctrl[acts] = frac * min(1.0, (k + 1) / ramp)
        mujoco.mj_step(m, data)
    out = []
    for i in range(3):
        js = [j for j in range(m.njnt) if (mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j) or "").startswith(f"f{i}_j")]
        t = _id(m, mujoco.mjtObj.mjOBJ_TENDON, f"f{i}_tendon")
        tension = m.tendon_stiffness[t] * max(0.0, data.ten_length[t] - m.tendon_lengthspring[t, 1])
        reel = data.qpos[m.jnt_qposadr[_id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f{i}_reel")]]
        out.append({"curl": math.degrees(sum(data.qpos[m.jnt_qposadr[j]] for j in js)), "tension": float(tension),
                    "stretch": float(tension / m.tendon_stiffness[t]), "reel": float(reel)})
    assert np.isfinite(data.qpos).all()
    return out


# the curl per finger (sum of the joint angles, deg) after a 1 s ramp and a 2 s hold, ctrl 0.5 and 1.0
# of stall / (r n); the inextensible model (bf58fc0) gave 34.8 / 15.9 / 31.7 and 42.5 / 16.8 / 45.0
AFTER = {0.5: (35.5, 16.3, 34.9), 1.0: (43.3, 17.1, 47.1)}


@pytest.mark.parametrize("frac", [0.5, 1.0])
def test_curl_and_stretch_at_half_and_full_travel(model, frac):
    res = _hold(model, frac)
    for r, want in zip(res, AFTER[frac], strict=True):
        assert r["curl"] == pytest.approx(want, abs=1.0)
    share = frac * 17.333
    for r in res:
        # the strips lean from the palm hole to the yoke input, so each carries share / cos(lean)
        assert share < r["tension"] < share / math.cos(math.radians(30))
        # the yoke travels the finger's take-up plus the strip's stretch
        assert r["reel"] > r["stretch"] > 0.5 * r["reel"]
    assert max(r["stretch"] for r in res) - min(r["stretch"] for r in res) > 0.004


def test_cord_coupler_has_no_strip_member(reg, cal):
    raw = json.loads(pathlib.Path("tests/fixtures/vertebral_3finger.json").read_text())
    raw.pop("design_id", None)
    for f in raw["fingers"]:
        for t in f.get("tendons", []):
            t["actuator"] = {"type": "coupler", "params": {}}
    d = Design.model_validate(raw)
    xml = build_mjcf(d, reg, cal)
    assert "_reel" not in xml and "_s_hole" not in xml and "_drive" not in xml
    assert coupler_strip_springs(d, reg, cal) == {}
    assert rule_coupler_stretch(d, reg) == []


def test_readiness_coupler_stretch_pending_on_the_render_design(design, reg, cal):
    (r,) = rule_coupler_stretch(design, reg)
    assert r.rule == "coupler_stretch"
    assert r.status == "pending"   # E is a default
    assert r.limit == pytest.approx(4.5, abs=1e-3)   # 1.5 R sin(30 deg), R 6 mm
    assert r.value == pytest.approx(5.11, abs=0.02)   # 15.05 - 9.94 mm at 0.6 x 17.33 N
    assert "source: default" in r.detail


def test_readiness_coupler_stretch_fails_once_e_is_fitted(design, reg, cal, monkeypatch):
    monkeypatch.setattr(CalibParams, "source_of", lambda self, *k: "fitted 2026-11-04")
    (r,) = rule_coupler_stretch(design, reg, cal=cal)
    assert r.status == "fail"


def test_readiness_coupler_stretch_passes_within_the_tilt(design, reg, cal):
    # equal strips on equal fingers stretch alike
    raw = json.loads(DESIGN.read_text())
    raw.pop("design_id", None)
    f0 = raw["fingers"][0]
    raw["fingers"] = [json.loads(json.dumps(f0)) for _ in range(3)]
    (r,) = rule_coupler_stretch(Design.model_validate(raw), reg)
    assert r.status == "pass"
    assert r.value == pytest.approx(0.0, abs=0.05)
