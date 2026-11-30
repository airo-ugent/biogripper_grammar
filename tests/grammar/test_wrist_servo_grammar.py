"""`wrist` servo parameter in the grammar (docs/decisions/2026-10-21-wrist-servo.md)."""

import collections

import numpy as np

from biogripper.grammar.bricks import load_registry, wrist_kind
from biogripper.grammar.effective import part_count, parts_of
from biogripper.grammar.rules import _apply, _wrist, _wrist_reserve, derive
from biogripper.grammar.schema import Brick, Design, Provenance
from biogripper.grammar.validate import validate

REG = load_registry()


def test_the_tendon_wrist_stays_a_tendon_wrist():
    # a `servo` parameter alone no longer makes a wrist a servo wrist; the ports decide
    assert wrist_kind(REG["wrist"]) == "tendon"
    assert wrist_kind(REG["dxl_wrist"]) == "servo"
    assert wrist_kind(REG["wrist_cross_flexure"]) == "passive"


def test_derive_draws_the_servo_as_an_enum():
    rng = np.random.default_rng(1001)
    seen = collections.Counter(_wrist(rng, REG, "wrist").params["servo"] for _ in range(300))
    assert set(seen) == {"xl330_m288", "xc330_m288", "xm430_w350"}
    assert min(seen.values()) > 60


def test_derived_designs_carry_a_servo_on_every_tendon_wrist():
    rng = np.random.default_rng(5)
    n = 0
    for _ in range(80):
        d = derive(rng, REG, "iso50", Provenance(agent="blind"))
        if d.wrist is not None and d.wrist.type == "wrist":
            n += 1
            assert d.wrist.params["servo"] in REG["wrist"].params["servo"].enum
    assert n > 0


def test_wrist_mutation_draws_a_servo():
    rng = np.random.default_rng(9)
    d = derive(rng, REG, "iso50", Provenance(agent="blind"))
    for _ in range(40):
        _apply("wrist", d, rng, REG)
        if d.wrist is not None and d.wrist.type == "wrist":
            assert "servo" in d.wrist.params
            return
    raise AssertionError("no tendon wrist in 40 wrist mutations")


def _with_wrist(servo: str) -> Design:
    rng = np.random.default_rng(3)
    d = derive(rng, REG, "iso50", Provenance(agent="blind"), finger_count=2)
    d.wrist = Brick(type="wrist", params={"segments": 2, "family": "vertebra", "pitch_mm": 10.0,
                                         "servo": servo})
    return d


def test_the_drive_counts_one_part_and_the_servo_mass():
    d = _with_wrist("xl330_m288")
    no = d.model_copy(deep=True)
    no.wrist = None
    assert part_count(d, REG) - part_count(no, REG) == parts_of("wrist", d.wrist.params) + 1
    light = validate(d, REG).mass_total_g
    heavy = validate(_with_wrist("xm430_w350"), REG).mass_total_g
    # 82 - 18 g servo, plus the larger XM430 drum (11.5 against 7 mm)
    assert 64.0 < heavy - light < 70.0


def test_the_wrist_reserve_and_the_finger_allowances_are_unchanged():
    # the drum is one part outside the template's parts(); the allowances (60 - top) // k for
    # k in {2, 3} are the same with a reserve of 5 or 6, so the chains draw as before
    from biogripper.grammar.rules import _finger_allowance

    assert _wrist_reserve(REG) == 5
    for k in (2, 3):
        assert (60 - (1 + 1 + 5)) // k == (60 - (1 + 1 + 6)) // k == _finger_allowance(k, True, REG)
