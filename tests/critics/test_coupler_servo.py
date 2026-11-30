"""Readiness `servo` row of the coupler (docs/decisions/2026-10-21-readiness-coupler-servo.md): one
servo and one spool shared by the coupled tendons, limit 0.6 x stall / (r n) per tendon (the MJCF's
stall / (r n), docs/decisions/2026-10-21-coupler-mjcf.md), the pending rule of `wrist_drive_servo`."""

import json
import pathlib

import pytest

from biogripper.critics.readiness import load_servo_specs, rule_servo
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def specs():
    return load_servo_specs()


def coupled(name: str = "vertebral_3finger", n: int | None = None, **params) -> Design:
    """The coupled fixture of tests/mjcf/test_coupler_mjcf.py: the first n tendons (all by
    default) on one coupler with `params`."""
    raw = json.loads(pathlib.Path(f"tests/fixtures/{name}.json").read_text())
    raw.pop("design_id", None)
    k = 0
    for f in raw["fingers"]:
        for t in f.get("tendons", []):
            if n is None or k < n:
                t["actuator"] = {"type": "coupler", "params": dict(params)}
            k += 1
    return Design.model_validate(raw)


def bom(servo: str, spools: list[int] = ()) -> dict:
    rows = [{"part": "hub_coupler_servo", "brick": "coupler", "qty": 1, "material": servo, "mass_g": 18.0}]
    rows += [{"part": f"f{i}_servo0", "brick": "spool", "qty": 1, "material": "xl330_m288", "mass_g": 18.0}
             for i in spools]
    return {"bom": rows}


CASES = [({}, "xl330_m288", 0.52, 10.0), ({"spool_radius_mm": 7.0}, "xl330_m288", 0.52, 7.0),
         ({"servo": "xm430_w350", "spool_radius_mm": 15.0}, "xm430_w350", 4.1, 15.0)]


@pytest.mark.parametrize("params,servo,stall,r", CASES)
@pytest.mark.parametrize("name,n", [("vertebral_3finger", 3), ("core_finger", 2)])
def test_limit_is_the_share_per_tendon_and_the_simulated_force_decides(reg, specs, params, servo, stall, r, name, n):
    d = coupled(name, **params)
    limit = 0.6 * stall / (r / 1000) / n
    ok = rule_servo(bom(servo), {"tendon_force_n": 0.9 * limit}, specs, d, reg)
    bad = rule_servo(bom(servo), {"tendon_force_n": 1.1 * limit}, specs, d, reg)
    assert [x.status for x in ok] == ["pass"] and [x.status for x in bad] == ["fail"]
    assert ok[0].limit == pytest.approx(limit, abs=0.01)
    assert f"shared by {n} tendons" in ok[0].detail


def test_per_finger_forces_take_the_largest_coupled_finger(reg, specs):
    d = coupled()   # XL330, r 10 mm, 3 tendons: limit 10.4 N
    sim = {"tendon_force_n": {"f0": 4.0, "f1": 11.0, "f2": 6.0}}
    (row,) = rule_servo(bom("xl330_m288"), sim, specs, d, reg)
    assert row.status == "fail" and row.value == pytest.approx(11.0) and "(f1)" in row.detail
    assert row.limit == pytest.approx(10.4, abs=0.01)


def test_mixed_design_coupler_and_spool_rows(reg, specs):
    """Two tendons coupled (limit 0.6 x 0.52 / 0.010 / 2 = 15.6 N), the third on its own spool
    (0.6 x 52 = 31.2 N): f2's force does not load the coupler."""
    d = coupled(n=2)
    sim = {"tendon_force_n": {"f0": 10.0, "f1": 12.0, "f2": 20.0}}
    rows = rule_servo(bom("xl330_m288", spools=[2]), sim, specs, d, reg)
    by = {r.detail.split()[0]: r for r in rows}
    assert by["hub_coupler_servo"].status == "pass" and by["hub_coupler_servo"].value == pytest.approx(12.0)
    assert by["hub_coupler_servo"].limit == pytest.approx(15.6, abs=0.01)
    assert by["f2_servo0"].status == "pass" and by["f2_servo0"].value == pytest.approx(20.0)


@pytest.mark.parametrize("params,servo,side", [({}, "xl330_m288", "OVER"),
                                               ({"servo": "xm430_w350", "spool_radius_mm": 15.0}, "xm430_w350", "under")])
def test_static_estimate_is_pending(reg, specs, params, servo, side):
    d = coupled(**params)
    (row,) = rule_servo(bom(servo), None, specs, d, reg)
    assert row.status == "pending" and row.value > 0 and f"({side} the limit" in row.detail
    assert (row.value < row.limit) == (side == "under")


def test_without_design_yaml_defaults_and_pending(reg, specs):
    (row,) = rule_servo(bom("xl330_m288"), None, specs, None, reg)
    assert row.status == "pending" and row.value is None
    assert row.limit == pytest.approx(0.6 * 0.52 / 0.010 / 3, abs=0.01) and "YAML defaults" in row.detail
