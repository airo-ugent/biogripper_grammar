"""No `tpu_strip` tendon on a bead chain (2026-10-21,
docs/decisions/2026-10-21-strip-on-bead-chain.md): `jamming_string` beads thread their own
string through a hole of string_mm + 0.3 mm (0.8 to 1.3 mm), which no strip passes, and the
brick's jamming needs a thin inextensible string. The validator rejects the combination;
`derive`, the `tendon` and the `swap_family` operators turn such a route into a nylon route
with the channel mapped from the strip range onto the nylon range, with no random draw."""

import copy
import pathlib

import numpy as np
import pytest

from biogripper.grammar import rules
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.sampler import classes_for
from biogripper.grammar.schema import Brick, Design, Provenance
from biogripper.grammar.validate import STRIP_FORBIDDEN, validate

REG = load_registry()
FIX = pathlib.Path("tests/fixtures/core_finger.json")
MSG = "tendon tpu_strip cannot run through jamming_string"


def _design(fam: str, tendon: str, channel: float) -> Design:
    d = Design.model_validate_json(FIX.read_text())
    for f in d.fingers:
        if fam == "jamming_string":
            f.segments = [Brick(type="jamming_string",
                                params={"pitch_mm": 9.0, "bead_mm": 8.0, "bead_count": 8,
                                        "string_mm": 0.7, "material": "pla", "collar": "none"})
                          for _ in range(2)]
            f.locks = []
            for t in f.tendons:
                t.anchor_segment = 1
        for t in f.tendons:
            t.route.params.update(tendon=tendon, channel_mm=channel)
    return d


def _strip_errors(d: Design) -> list[str]:
    return [e for e in validate(d, REG).errors if MSG in e]


def _routes(d: Design) -> list[dict]:
    return [with_defaults(t.route, REG["route"]) for f in d.fingers for t in f.tendons]


def test_validator_rejects_a_strip_on_a_bead_chain_with_a_clear_message():
    errs = _strip_errors(_design("jamming_string", "tpu_strip", 4.5))
    assert len(errs) == 2 and "use route.tendon nylon_0_7" in errs[0]
    assert errs[0].startswith("finger 0: ")


def test_validator_accepts_nylon_on_beads_and_strips_elsewhere():
    assert not _strip_errors(_design("jamming_string", "nylon_0_7", 1.5))
    assert not _strip_errors(_design("vertebra", "tpu_strip", 4.5))
    assert STRIP_FORBIDDEN == {"jamming_string"}


@pytest.mark.parametrize(("strip", "nylon"), [(4.0, 1.0), (4.25, 1.5), (4.5, 2.0), (5.0, 3.0)])
def test_strip_channel_maps_onto_the_nylon_range(strip, nylon):
    d = _design("jamming_string", "tpu_strip", strip)
    rules._couple_route(d.fingers[0], REG)
    r = _routes(d)[0]
    assert r["tendon"] == "nylon_0_7" and r["channel_mm"] == pytest.approx(nylon)
    errs = _strip_errors(d)               # finger 1 keeps its strip
    assert len(errs) == 1 and errs[0].startswith("finger 1:")


def test_other_families_and_nylon_routes_are_untouched():
    for fam, tendon, ch in (("vertebra", "tpu_strip", 4.5), ("jamming_string", "nylon_0_7", 2.2)):
        d = _design(fam, tendon, ch)
        before = d.design_id
        for f in d.fingers:
            rules._couple_route(f, REG)
        assert d.design_id == before


def test_the_coupling_draws_no_random_number():
    rng = np.random.default_rng(7)
    state = copy.deepcopy(rng.bit_generator.state)
    d = _design("jamming_string", "tpu_strip", 4.8)
    rules._couple_route(d.fingers[0], REG)
    assert rng.bit_generator.state == state and _routes(d)[0]["tendon"] == "nylon_0_7"


def test_blind_derivations_put_no_strip_on_beads():
    rng = np.random.default_rng(1001)
    classes = classes_for(("iso50", "rq85_finger"))
    jam = strips = 0
    for _ in range(300):
        _, ms, k = classes[int(rng.integers(len(classes)))]
        mount = ms[int(rng.integers(len(ms)))]
        d = rules.derive(rng, REG, mount, Provenance(agent="blind"), finger_count=k)
        assert not _strip_errors(d), d.design_id
        for f in d.fingers:
            for t in f.tendons:
                r = with_defaults(t.route, REG["route"])
                if f.segments[0].type == "jamming_string":
                    jam += 1
                    assert r["tendon"] == "nylon_0_7" and 1.0 <= r["channel_mm"] <= 3.0
                else:
                    strips += r["tendon"] == "tpu_strip"
    assert jam > 20 and strips > 100      # strips are still drawn for every other family


@pytest.mark.parametrize("op", ("tendon", "swap_family"))
def test_mutations_put_no_strip_on_beads(op):
    rng = np.random.default_rng(31)
    hit = 0
    for _ in range(60):
        m = _design("jamming_string" if op == "tendon" else "vertebra", "tpu_strip"
                    if op == "swap_family" else "nylon_0_7", 4.5 if op == "swap_family" else 1.5)
        m.fingers = m.fingers[:1]                      # the operator picks this finger
        rules._apply(op, m, rng, REG)
        f = m.fingers[0]
        if f.segments[0].type == "jamming_string" and f.tendons:
            hit += 1
            assert _routes(m)[0]["tendon"] == "nylon_0_7", (op, m.design_id)
            assert not _strip_errors(m)
    assert hit >= 5
