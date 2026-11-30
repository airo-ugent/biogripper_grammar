"""The `coupler` in the MJCF (docs/decisions/2026-10-21-coupler-mjcf.md): one servo and one spool
shared by the coupled tendons through the yoke, stall / (r n) per tendon, not the 235 N host-jaw force."""

import json
import pathlib

import mujoco
import pytest

from biogripper.compiler.mjcf.build_mjcf import build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim.mjcf_smoke import curl_run


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def coupled(name: str, n: int | None = None, **params) -> Design:
    raw = json.loads(pathlib.Path(f"tests/fixtures/{name}.json").read_text())
    raw.pop("design_id", None)
    k = 0
    for f in raw["fingers"]:
        for t in f.get("tendons", []):
            if n is None or k < n:
                t["actuator"] = {"type": "coupler", "params": dict(params)}
            k += 1
    return Design.model_validate(raw)


def gear(m, name: str) -> float:
    return float(-m.actuator_gear[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, name), 0])


@pytest.mark.parametrize("params,stall,r", [({}, 0.52, 0.010),
                                            ({"servo": "xm430_w350", "spool_radius_mm": 15.0}, 4.1, 0.015),
                                            ({"spool_radius_mm": 7.0}, 0.52, 0.007)])
@pytest.mark.parametrize("name,n", [("vertebral_3finger", 3), ("core_finger", 2)])
def test_pull_shared_by_the_coupled_tendons(reg, cal, params, stall, r, name, n):
    xml = build_mjcf(coupled(name, **params), reg, cal)
    m = mujoco.MjModel.from_xml_string(xml)
    w0 = cal.servo(params.get("servo", "xl330_m288")).no_load_speed_rad_s
    for i in range(n):
        assert gear(m, f"f{i}_act") == pytest.approx(stall / r / n, rel=1e-6)
        assert f'name="f{i}_act_speed_m_s"' in xml
        sid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_NUMERIC, f"f{i}_act_speed_m_s")
        assert m.numeric_data[m.numeric_adr[sid]] == pytest.approx(w0 * r, rel=1e-6)


def test_mixed_design_keeps_the_spool_finger(reg, cal):
    m = mujoco.MjModel.from_xml_string(build_mjcf(coupled("vertebral_3finger", n=2), reg, cal))
    assert gear(m, "f0_act") == pytest.approx(0.52 / 0.010 / 2) and gear(m, "f1_act") == pytest.approx(26.0)
    assert gear(m, "f2_act") == pytest.approx(52.0)


@pytest.mark.parametrize("mode", ["current", "position"])
def test_coupler_is_a_motor_in_both_modes_and_curls(reg, cal, mode):
    m = mujoco.MjModel.from_xml_string(build_mjcf(coupled("vertebral_3finger"), reg, cal, spool_mode=mode))
    a = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_act")
    assert m.actuator_gaintype[a] == mujoco.mjtGain.mjGAIN_FIXED and m.actuator_biastype[a] == mujoco.mjtBias.mjBIAS_NONE
    r = curl_run(m, steps=1000)
    assert r.finite and min(r.tip_displacement_mm.values()) > 1.0
