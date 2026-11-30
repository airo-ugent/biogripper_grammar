"""Return-strip yoke coupled to the strip's width (2026-10-21,
docs/decisions/2026-10-21-strip-yoke-coupling.md): a `jamming_string` chain's tip takes the
bead's section and carries no link loops, so its yoke is bead_mm + 2 LOOP_GAP_MM; `derive` and
the mutation operators map a bead that leaves the yoke under the 6 mm strip onto the buildable
part of the bead range, with no random draw."""

import copy
import pathlib

import numpy as np
import pytest

from biogripper.compiler.cad.links import LOOP_GAP_MM
from biogripper.compiler.cad.tendon import STRIP_W_MM
from biogripper.grammar import rules
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.sampler import classes_for
from biogripper.grammar.schema import Brick, Design, Provenance
from biogripper.grammar.validate import validate

REG = load_registry()
FIX = pathlib.Path("tests/fixtures/core_finger.json")
FLOOR = STRIP_W_MM - 2 * LOOP_GAP_MM + rules.MARGIN_MM          # 5.8 mm
LO, HI = rules._range(REG["jamming_string"], "bead_mm")
YOKE = "yoke narrower than the strip"


def _jamming(bead: float, tip: str = "pad_plain") -> Design:
    d = Design.model_validate_json(FIX.read_text())
    for f in d.fingers:
        f.segments = [Brick(type="jamming_string",
                            params={"pitch_mm": 9.0, "bead_mm": bead, "bead_count": 8,
                                    "string_mm": 0.7, "material": "pla", "collar": "none"})
                      for _ in range(2)]
        f.tip = Brick(type=tip, params={})
        for t in f.tendons:
            t.anchor_segment = 1
    return d


def _yoke_errors(d: Design) -> list[str]:
    return [e for e in validate(d, REG).errors if YOKE in e]


def test_narrow_bead_fails_and_the_coupling_fixes_it():
    d = _jamming(4.5)
    assert _yoke_errors(d)                                # the regression of 2026-10-21
    assert min(rules._strip_yokes(d.fingers[0], REG)) == pytest.approx(4.5 + 2 * LOOP_GAP_MM)
    for f in d.fingers:
        rules._couple_strip(f, REG)
    beads = {s.params["bead_mm"] for f in d.fingers for s in f.segments}
    assert len(beads) == 1 and FLOOR <= beads.pop() <= HI
    assert min(rules._strip_yokes(d.fingers[0], REG)) >= STRIP_W_MM
    assert not _yoke_errors(d)


@pytest.mark.parametrize("bead", (LO, 4.75, 5.0, 5.5, 5.59))
def test_affine_map_onto_the_buildable_range(bead):
    d = _jamming(bead)
    rules._couple_strip(d.fingers[0], REG)
    want = round(FLOOR + (bead - LO) / (FLOOR - LO) * (HI - FLOOR), 2)
    assert d.fingers[0].segments[0].params["bead_mm"] == pytest.approx(want)


@pytest.mark.parametrize("bead", (5.6, 6.0, 8.0, 12.0))
def test_a_fitting_yoke_is_left_as_drawn(bead):
    d = _jamming(bead)
    before = d.design_id
    rules._couple_strip(d.fingers[0], REG)
    assert d.design_id == before and not _yoke_errors(d)


def test_other_families_and_strip_free_fingers_are_untouched():
    d = Design.model_validate_json(FIX.read_text())
    before = d.design_id
    for f in d.fingers:
        rules._couple_strip(f, REG)
    assert d.design_id == before
    j = _jamming(4.5)
    j.fingers[0].antagonist = None
    rules._couple_strip(j.fingers[0], REG)
    assert j.fingers[0].segments[0].params["bead_mm"] == 4.5


def test_the_coupling_draws_no_random_number():
    rng = np.random.default_rng(7)
    state = copy.deepcopy(rng.bit_generator.state)
    d = _jamming(4.2)
    rules._couple_strip(d.fingers[0], REG)
    assert rng.bit_generator.state == state and d.fingers[0].segments[0].params["bead_mm"] > 4.2


def test_blind_derivations_have_no_narrow_yoke():
    rng = np.random.default_rng(1001)
    classes = classes_for(("iso50", "rq85_finger"))
    jam = 0
    for _ in range(300):
        _, ms, k = classes[int(rng.integers(len(classes)))]
        mount = ms[int(rng.integers(len(ms)))]
        d = rules.derive(rng, REG, mount, Provenance(agent="blind"), finger_count=k)
        jam += sum(f.segments[0].type == "jamming_string" for f in d.fingers)
        assert not _yoke_errors(d), d.design_id
    assert jam > 20


@pytest.mark.parametrize("op", ("param", "swap_family", "retip"))
def test_mutations_keep_the_yoke(op):
    rng = np.random.default_rng(31)
    for _ in range(40):
        m = _jamming(4.1 if op == "param" else 6.0)   # a mutated bead can land under the floor
        m.fingers = m.fingers[:1]                      # the operator picks this finger
        rules._apply(op, m, rng, REG)
        assert not _yoke_errors(m), (op, m.design_id)
