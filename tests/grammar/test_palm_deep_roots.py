"""Palm deep-root case (docs/decisions/2026-10-21-palm-deep-roots.md).

1. `PalmCAD.check` measures the root footprints' farthest corner (`hub.root_reach`, the same
   footprints as the overlap test) instead of the triangle bound rc + hypot(rd, rw) / 2, which
   overstated it by up to 1.45 mm: the recorded fixtures' palms hold their roots.
2. `rules._couple_palm` narrows the finger roots (`base_w_mm`) of a three-finger palm whose
   deep first segments fit the 90 mm disc at no yaw, without a random draw.
"""

import copy
import json
import math
import pathlib

import numpy as np
import pytest

from biogripper.compiler.cad.hub import (
    ROOT_GAP_MM,
    PalmCAD,
    finger_radius,
    root_footprints,
    root_gap,
    root_reach,
)
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import hub_context
from biogripper.grammar.rules import _couple_palm
from biogripper.grammar.schema import Brick, Design, Finger, Provenance, Tendon
from biogripper.grammar.validate import validate

REG = load_registry()
FIXTURES = ("vertebral_3finger", "first_finger_cfd08e0de7ef", "blind_long_return_strip")
IDS = {"vertebral_3finger": "a460bbd39fbb", "first_finger_cfd08e0de7ef": "cfd08e0de7ef",
       "blind_long_return_strip": "2ea185969dba"}


def _palm(d: Design) -> dict:
    return {**with_defaults(d.hub, REG["palm"]), **hub_context(d, REG)}


@pytest.mark.parametrize("name", FIXTURES)
def test_recorded_fixtures_hold_their_roots_with_the_same_design_id(name):
    d = Design.model_validate_json(pathlib.Path(f"tests/fixtures/{name}.json").read_text())
    assert d.design_id == IDS[name]
    p = _palm(d)
    assert not any("past the" in m for m in PalmCAD().check(p)), PalmCAD().check(p)
    assert not any("palm" in e for e in validate(d, REG).errors), validate(d, REG).errors


def test_reach_is_the_farthest_footprint_corner_and_never_above_the_bound():
    rng = np.random.default_rng(21)
    for _ in range(300):
        n = int(rng.integers(2, 4))
        rd, rw = float(rng.uniform(12, 40)), float(rng.uniform(17.6, 25))
        yaw, s = float(rng.uniform(0, 30)), float(rng.uniform(20, 62))
        corners = [c for f in root_footprints(n, s, rd, rw, yaw) for c in f]
        exact = max(math.hypot(x, y) for x, y in corners)
        assert root_reach(n, s, rd, rw, yaw) == pytest.approx(exact)
        assert exact <= finger_radius(n, s) + math.hypot(rd, rw) / 2 + 1e-9


def test_a_root_past_the_disc_still_fails():
    p = {"finger_count": 3, "diameter_mm": 68, "spacing_mm": 40, "angle_deg": 0,
         "root_depth_mm": 24.0, "root_width_mm": 18.0}
    reach = root_reach(3, 40, 24.0, 18.0, 0.0)
    assert reach > 34
    assert any(f"reach r = {reach:.1f} mm, past the 68 mm disc" in m for m in PalmCAD().check(p))


def _deep_finger(height: float, base_w: float) -> Finger:
    seg = Brick(type="vertebra", params={"pitch_mm": 12.0, "height_mm": height, "width_mm": 20.0})
    return Finger(root=Brick(type="finger_root", params={"base_w_mm": base_w}),
                  taper=Brick(type="taper", params={"kind": "sequence"}), segments=[seg] * 6,
                  tip=Brick(type="pad_plain"),
                  tendons=[Tendon(actuator=Brick(type="spool"), anchor_segment=5,
                                  route=Brick(type="route", params={"channel_mm": 1.5}))])


@pytest.mark.parametrize("height,widths,yaw", [(39.6, (23.0, 21.0, 19.0), 3), (37.0, (24.0, 25.0, 18.0), 25),
                                               (40.0, (25.0, 25.0, 25.0), 0)])
def test_deep_three_finger_roots_are_narrowed_without_a_draw(height, widths, yaw):
    fingers = [_deep_finger(height, w) for w in widths]
    hub = Brick(type="palm", params={"finger_count": 3, "spacing_mm": 40.0, "angle_deg": yaw,
                                     "diameter_mm": 74.0, "material": "pla"})
    rng = np.random.default_rng(7)
    state = copy.deepcopy(rng.bit_generator.state)
    _couple_palm(rng, REG, hub, fingers, "iso50")
    assert rng.bit_generator.state == state                  # no random number consumed
    d = Design(mount=Brick(type="iso50"), hub=hub, fingers=fingers, provenance=Provenance(agent="blind"))
    p = _palm(d)
    assert PalmCAD().check(p) == [] or all("bay" in m for m in PalmCAD().check(p)), PalmCAD().check(p)
    assert p["diameter_mm"] == 90.0
    lo = REG["finger_root"].params["base_w_mm"].min
    assert all(lo <= f.root.params["base_w_mm"] <= w for f, w in zip(fingers, widths, strict=True))
    assert root_gap(3, p["spacing_mm"], p["root_depth_mm"], p["root_width_mm"],
                    p["angle_deg"]) >= ROOT_GAP_MM - 1e-6


def test_fitting_palms_are_drawn_as_before():
    """A palm that fits its roots at some yaw is untouched by the narrowing (same draws, same
    parameters as the coupling of 2026-10-20)."""
    fingers = [_deep_finger(24.5, 18.0) for _ in range(3)]
    hub = Brick(type="palm", params={"finger_count": 3, "spacing_mm": 40.0, "angle_deg": 0,
                                     "diameter_mm": 74.0, "material": "pla"})
    _couple_palm(np.random.default_rng(7), REG, hub, fingers, "iso50")
    assert all(f.root.params["base_w_mm"] == 18.0 for f in fingers)
    assert hub.params["diameter_mm"] < 90.0


def test_fixture_files_are_unchanged():
    # the fix is the check, not the files: the palms keep 74 and 68 mm discs
    for name, dia in (("vertebral_3finger", 74), ("first_finger_cfd08e0de7ef", 74),
                      ("blind_long_return_strip", 68)):
        d = json.loads(pathlib.Path(f"tests/fixtures/{name}.json").read_text())
        assert d["hub"]["params"]["diameter_mm"] == dia
