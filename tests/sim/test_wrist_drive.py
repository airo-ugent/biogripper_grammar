"""The `wrist` tendon pair's drive in the bench and the MJCF (docs/decisions/2026-10-21-wrist-drive-sim.md):
the wrist's own servo on its drum (`WristCAD.drive`), not an XL330 on a 10 mm spool or 30 N."""

import copy
import json
import pathlib

import mujoco
import pytest

from biogripper.compiler.cad.wrist import WristCAD
from biogripper.compiler.mjcf.build_mjcf import build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim.bench import bench, load_bench_config, wrist_tendon_drive

DRUM = {"xl330_m288": 7.0, "xc330_m288": 7.0, "xm430_w350": 11.5}
STALL = {"xl330_m288": 0.52, "xc330_m288": 0.93, "xm430_w350": 4.1}


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


@pytest.mark.parametrize("servo", sorted(DRUM))
def test_bench_drive_reads_the_wrist_servo_and_drum(reg, cal, servo):
    f, arm, rec = wrist_tendon_drive({"servo": servo}, reg, cal)
    assert rec["drive_servo"] == servo and rec["drum_radius_mm"] == DRUM[servo]
    assert f == pytest.approx(STALL[servo] / (DRUM[servo] / 1000))
    g = WristCAD().drive({**{k: v.default for k, v in reg["wrist"].params.items()}, "servo": servo,
                          "hub_diameter_mm": 74.0})
    assert 1000 * arm == pytest.approx(g["arm_mm"]) and f * arm == pytest.approx(g["moment_nm"])


def test_default_drive_is_the_xl330_on_7_mm(reg, cal):
    f, _, rec = wrist_tendon_drive({}, reg, cal)
    assert rec["drive_servo"] == "xl330_m288" and f == pytest.approx(74.2857, rel=1e-4)


def test_bench_yaml_has_no_tendon_drive():
    assert "tendon_drive" not in load_bench_config()["groups"]["wrists"]


@pytest.mark.parametrize("servo,holds", [("xl330_m288", False), ("xc330_m288", True), ("xm430_w350", True)])
def test_bench_vertebra_wrist_under_the_d5_load(reg, cal, servo, holds):
    r = bench("wrist", {"servo": servo}, cal, reg=reg, cfg=load_bench_config())
    assert r.valid
    m = r.metrics
    assert m["moment_available_nm"] == pytest.approx(STALL[servo] / (DRUM[servo] / 1000) * m["tendon_arm_mm"] / 1000)
    assert (m["load_margin"] >= 1.0) == holds
    assert (m["tilt_under_load_deg"] > 0) == holds and r.d2 == pytest.approx(max(0.0, m["tilt_under_load_deg"]))


def _wrist_design(servo: str | None, fam: str = "vertebra") -> Design:
    raw = json.loads(pathlib.Path("tests/fixtures/vertebral_3finger.json").read_text())
    raw.pop("design_id", None)
    raw["wrist"] = {"type": "wrist", "params": {"family": fam, **({"servo": servo} if servo else {})}}
    return Design.model_validate(raw)


@pytest.mark.parametrize("servo", [None, *sorted(DRUM)])
def test_mjcf_wrist_tendon_pull(reg, cal, servo):
    m = mujoco.MjModel.from_xml_string(build_mjcf(_wrist_design(servo), reg, cal))
    s = servo or "xl330_m288"
    for side in "ab":
        a = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, f"w_act_{side}")
        assert -m.actuator_gear[a, 0] == pytest.approx(STALL[s] / (DRUM[s] / 1000), rel=1e-6)


def test_params_yaml_entry_overrides_the_drive(reg, cal):
    data = copy.deepcopy(cal.data)
    data["wrist_tendon_force_n"] = {"value": 40.0, "source": "fitted 2026-10-21"}
    c2 = CalibParams(data, cal.servo_data)
    assert c2.wrist_tendon_force("xm430_w350", 11.5) == 40.0
    assert cal.wrist_tendon_force("xm430_w350", 11.5) == pytest.approx(4.1 / 0.0115)
    assert cal._get("wrist_tendon_force_n") is None
