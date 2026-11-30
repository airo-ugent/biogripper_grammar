"""Readiness: `strip_strain` (docs/decisions/2026-10-21-strip-strain-warning.md) and the tendon
wrist drive's `servo` row (docs/decisions/2026-10-21-wrist-drive-sim.md)."""

import copy
import json
import pathlib

import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.critics.readiness import (
    STRIP_STRAIN_LIMIT,
    load_servo_specs,
    rule_servo,
    rule_strip_strain,
)
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def specs():
    return load_servo_specs()


def design(name="vertebral_3finger", ch: float | None = None, wrist: dict | None = None) -> Design:
    raw = json.loads(pathlib.Path(f"tests/fixtures/{name}.json").read_text())
    raw.pop("design_id", None)
    if ch is not None:
        for f in raw["fingers"]:
            for t in f.get("tendons", []):
                t["route"]["params"].update(tendon="tpu_strip", channel_mm=ch)
    if wrist is not None:
        raw["wrist"] = {"type": "wrist", "params": wrist}
    return Design.model_validate(raw)


def with_E(E: float, source: str) -> CalibParams:
    cal = CalibParams.load()
    data = copy.deepcopy(cal.data)
    data["materials"]["tpu95a"]["modulus_mpa"] = {"value": E, "source": source}
    return CalibParams(data, cal.servo_data)


def test_cord_routes_pass(reg, specs):
    r = rule_strip_strain(design(), reg, specs)[0]
    assert r.status == "pass" and r.value is None


@pytest.mark.parametrize("ch,w", [(4.0, 3.3), (4.5, 3.9), (5.0, 4.4)])
def test_strain_at_stall_warns_with_the_default_E(reg, specs, ch, w):
    r = rule_strip_strain(design(ch=ch), reg, specs)[0]
    strain = 0.52 / 0.01075 / (26.0 * w * 1.5)
    assert r.status == "pending" and r.value == pytest.approx(strain, abs=1e-4) and r.limit == STRIP_STRAIN_LIMIT
    assert "source: default" in r.detail and "warning" in r.detail


def test_fitted_E_fails_over_and_passes_under_the_limit(reg, specs):
    over = rule_strip_strain(design(ch=4.0), reg, specs, cal=with_E(26.0, "fitted 2026-11-20"))[0]
    assert over.status == "fail"
    under = rule_strip_strain(design(ch=4.0), reg, specs, cal=with_E(400.0, "fitted 2026-11-20"))[0]
    assert under.status == "pass" and under.value < STRIP_STRAIN_LIMIT


def test_xm430_strip_reports_the_worst_finger(reg, specs):
    r = rule_strip_strain(design("blind_long_return_strip", ch=4.0), reg, specs)[0]
    assert r.status == "pending" and r.value > 2.0 and "xm430_w350" in r.detail


def wrist_bom(servo: str) -> dict:
    return {"bom": [{"part": "wrist_drive_servo", "brick": "wrist", "qty": 1, "material": servo}]}


@pytest.mark.parametrize("servo,stall,r", [("xl330_m288", 0.52, 7.0), ("xc330_m288", 0.93, 7.0),
                                           ("xm430_w350", 4.1, 11.5)])
def test_wrist_drive_row_limit_and_simulated_pull(reg, specs, servo, stall, r):
    limit = 0.6 * stall / (r / 1000)
    ok = rule_servo(wrist_bom(servo), {"wrist_tendon_force_n": 0.9 * limit}, specs)
    bad = rule_servo(wrist_bom(servo), {"wrist_tendon_force_n": 1.1 * limit}, specs)
    assert [x.status for x in ok] == ["pass"] and [x.status for x in bad] == ["fail"]
    assert ok[0].limit == pytest.approx(limit, abs=0.01)


@pytest.mark.parametrize("servo,side", [("xl330_m288", "OVER"), ("xm430_w350", "under")])
def test_wrist_drive_static_estimate(reg, specs, servo, side):
    d = design(wrist={"family": "vertebra", "servo": servo})
    (row,) = rule_servo(wrist_bom(servo), None, specs, d, reg)
    assert row.status == "pending" and f"({side} the limit" in row.detail and row.value > 0


def test_without_design_channels_decide(specs):
    cord = {"fingers": [{"finger": 0, "segments": []}]}
    strip = {"fingers": [{"finger": 0, "segments": [], "strip_tendons": [{"tendon": 0, "w_mm": 3.3, "t_mm": 1.5}]}]}
    assert rule_strip_strain(None, None, specs, channels=cord)[0].status == "pass"
    assert rule_strip_strain(None, None, specs, channels=strip)[0].status == "pending"
    assert rule_strip_strain(None, None, specs)[0].status == "pending"
