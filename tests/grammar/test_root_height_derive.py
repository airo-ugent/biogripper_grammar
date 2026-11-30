"""`rules.derive`'s palm coupling (`_couple_palm`) reads the first segment's built proximal face,
as the compiler's root and the palm's pocket do (2026-10-27,
docs/decisions/2026-10-27-root-height-built-section.md). The coupling keeps its 20 mm floor (the
template defaults the validator checks with), so a first flexure under 20 mm draws as before and
one over 20 mm, or a first dxl_joint, spaces the roots for the real depth."""

from __future__ import annotations

import numpy as np
import pytest

from biogripper.compiler.cad.hub import PalmCAD, min_spacing
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import hub_context
from biogripper.grammar.rules import MARGIN_MM, _couple_palm
from biogripper.grammar.schema import Brick, Design, Finger, Provenance

REG = load_registry()


def _fingers(n: int, family: str, params: dict) -> list[Finger]:
    return [Finger(root=Brick(type="finger_root"), taper=Brick(type="taper", params={"ratio": 1.0}),
                   segments=[Brick(type=family, params=dict(params)) for _ in range(2)],
                   tip=Brick(type="pad_plain")) for _ in range(n)]


@pytest.mark.parametrize("family,params,depth", [
    ("dxl_joint", {}, 38.9),               # XL330 housing (was read as 20)
    ("flexure", {"width_mm": 24.0}, 24.0),  # built 24 (was read as 20)
])
def test_couple_palm_spaces_two_roots_for_the_built_depth(family, params, depth):
    for seed in range(5):
        fingers = _fingers(2, family, params)
        hub = Brick(type="palm", params={"finger_count": 2, "angle_deg": 0})
        _couple_palm(np.random.default_rng(seed), REG, hub, fingers, "iso50")
        s = float(hub.params["spacing_mm"])
        assert s >= min_spacing(2, depth, 18.0, 0.0) + MARGIN_MM - 1e-6
        d = Design(mount=Brick(type="iso50"), hub=hub, fingers=fingers,
                   provenance=Provenance(agent="human", round=0))
        ctx = hub_context(d, REG)
        assert ctx["root_depth_mm"] == pytest.approx(depth)
        msgs = PalmCAD().check({**hub.params, **ctx})
        assert not any("overlap" in m or "past the" in m for m in msgs), msgs


def test_couple_palm_keeps_the_20_mm_floor_for_a_16_mm_flexure():
    """A default flexure (16 mm) draws the palm as a 20 mm root did: same spacing and diameter
    for the same seed as a first vertebra of 20 mm."""
    out = []
    for fam in ("flexure", "vertebra"):
        hub = Brick(type="palm", params={"finger_count": 3, "angle_deg": 0})
        _couple_palm(np.random.default_rng(3), REG, hub, _fingers(3, fam, {}), "iso50")
        out.append((hub.params["spacing_mm"], hub.params["diameter_mm"]))
    assert out[0] == out[1]
