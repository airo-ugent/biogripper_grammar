"""`tip_nail_scoop` on a section it cannot build (2026-10-21,
docs/decisions/2026-10-21-nail-scoop-unbuildable.md): `nail_scoop_geometry` reports the clause
as a failing message instead of raising, so `check()`, `pin_holes()`, the tip coupling and the
strip context run and the validator rejects the design; `build` and `parts` still refuse."""

import pathlib

import numpy as np
import pytest

from biogripper.compiler.cad.nail_geometry import (
    MIN_SKIN,
    NAIL_BACK,
    nail_scoop_geometry,
)
from biogripper.compiler.cad.tips import TipNailScoopCAD
from biogripper.grammar import rules
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import brick_contexts
from biogripper.grammar.schema import Brick, Design
from biogripper.grammar.validate import _geometry_is_warning, validate

REG = load_registry()
NAIL = {k: (v.model_copy(update={"status": "available"}) if k == "tip_nail_scoop" else v)
        for k, v in REG.items()}
FIX = pathlib.Path("tests/fixtures/core_finger.json")
CAD = TipNailScoopCAD()


def _p(**over) -> dict:
    return {**with_defaults(Brick(type="tip_nail_scoop"), REG["tip_nail_scoop"]), **over}


# the seed-1001 case of docs/decisions/2026-10-21-part-budget-per-tip.md: a 4.51 mm last
# section under a 2.0 mm edge (3.2 mm nail) needs 4.8 mm
LOW = {"width_mm": 4.51, "height_mm": 4.51, "edge_mm": 2.0}


def test_low_section_reports_instead_of_raising():
    g = nail_scoop_geometry(_p(**LOW))
    assert g["unbuildable"] == ["height"]
    hard = [m for m in g["messages"] if not _geometry_is_warning(m)]
    assert any("cannot hold a 3.2 mm nail" in m and "needs 4.8 mm" in m for m in hard)
    assert g["hinge"] is None
    msgs = CAD.check(_p(**LOW))
    assert msgs and all(not _geometry_is_warning(m) for m in msgs)


def test_boundary_of_the_height_clause():
    T = 2.0 + NAIL_BACK
    assert nail_scoop_geometry(_p(**{**LOW, "height_mm": T + 2 * MIN_SKIN + 0.01}))["unbuildable"] == []
    assert nail_scoop_geometry(_p(**{**LOW, "height_mm": T + 2 * MIN_SKIN - 0.01}))["unbuildable"] == ["height"]


def test_no_room_for_the_tang_reports_instead_of_raising():
    g = nail_scoop_geometry(_p(length_mm=10.0, protrusion_mm=6.0))
    assert g["unbuildable"] == ["pad length"]
    assert any("no room for the nail tang" in m for m in g["messages"])


def test_pin_holes_and_ports_lay_out_but_build_refuses():
    p = _p(**LOW, yield_deg=20)
    h = CAD.pin_holes(p)
    assert h["H"] == pytest.approx(4.51) and len(h["pins"]) == 1
    assert CAD.channel_ports(p)
    for call in (CAD.build, CAD.parts, CAD.pad, CAD.nail):
        with pytest.raises(ValueError, match="cannot hold"):
            call(p)


def test_buildable_parts_are_unchanged_by_the_flag():
    p = _p()
    assert nail_scoop_geometry(p)["unbuildable"] == []
    for _, part in CAD.parts(p):
        assert part.is_valid


def _low_design() -> Design:
    d = Design.model_validate_json(FIX.read_text())
    f = d.fingers[0]
    f.segments = [Brick(type="jamming_string",
                        params={"pitch_mm": 9.0, "bead_mm": 4.51, "bead_count": 8,
                                "string_mm": 0.7, "material": "pla", "collar": "none"})
                  for _ in range(2)]
    f.tip = Brick(type="tip_nail_scoop", params={"edge_mm": 2.0, "yield_deg": 12})
    f.tendons[0].anchor_segment = 1
    return d


def test_context_coupling_and_validator_reject_cleanly():
    d = _low_design()
    ctx = brick_contexts(d, NAIL)                     # the strip context reads pin_holes
    assert ctx[id(d.fingers[0].tip)]["height_mm"] == pytest.approx(4.51)
    rules._couple_tip(np.random.default_rng(3), NAIL, d.fingers[0])   # raised before
    assert d.fingers[0].tip.params["yield_deg"] == 0                   # no hinge builds
    rep = validate(d, NAIL)
    assert not rep.ok
    assert any("finger 0 tip" in e and "tip_nail_scoop: height clause" in e for e in rep.errors)
    assert not any("template check raised" in e for e in rep.errors)
