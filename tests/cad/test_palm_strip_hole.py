"""Palm tendon hole follows the route (docs/decisions/2026-10-21-palm-strip-hole.md): 3.0 mm for
a cord route (cord palms unchanged), the strip's diagonal plus 2 x 0.15 mm for a `tpu_strip`."""

import json
import math
import pathlib

import pytest

from biogripper.compiler.cad.hub import TENDON_HOLE_MM, PalmCAD
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import (
    STRIP_PLAY_MM,
    hub_context,
    strip_hole_mm,
    strip_section_mm,
    with_context,
)
from biogripper.grammar.schema import Design

REG = load_registry()
FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")


def _design(ch: float | None) -> Design:
    raw = json.loads(FIX.read_text())
    if ch is not None:
        for f in raw["fingers"]:
            for t in f["tendons"]:
                t["route"]["params"].update(tendon="tpu_strip", channel_mm=ch)
    return Design.model_validate(raw)


def _palm(d: Design) -> dict:
    return with_context(d.hub, REG, hub_context(d, REG))


@pytest.mark.parametrize("ch,want", [(4.0, 3.93), (4.5, 4.48), (5.0, 4.95)])
def test_strip_hole_is_the_diagonal_plus_play(ch, want):
    assert strip_hole_mm({"tendon": "tpu_strip", "channel_mm": ch}) == pytest.approx(want)
    w, t = strip_section_mm(ch)
    assert want >= math.hypot(w, t) + 2 * STRIP_PLAY_MM > want - 0.01
    p = _palm(_design(ch))
    assert p["root_tendon_hole_mm"] == [want] * 3
    assert [PalmCAD().tendon_hole_mm(p, i) for i in range(3)] == [want] * 3


def test_cord_hubs_get_no_hole_context():
    for path in sorted(pathlib.Path("tests/fixtures").glob("*.json")):
        d = Design.model_validate_json(path.read_text())
        if d.hub is None:
            continue
        p = _palm(d)
        assert "root_tendon_hole_mm" not in p, path
        assert all(PalmCAD().tendon_hole_mm(p, i) == TENDON_HOLE_MM for i in range(len(d.fingers)))
    assert strip_hole_mm({"tendon": "nylon_0_7", "channel_mm": 4.5}) is None


def test_strip_palm_cuts_the_wider_hole_and_keeps_its_walls():
    p = _palm(_design(4.5))
    cord = PalmCAD().build(_palm(_design(None)))
    strip = PalmCAD().build(p)
    assert strip.is_valid
    T = PalmCAD().dims(p)["T"]
    removed = sum(math.pi / 4 * (d * d - TENDON_HOLE_MM ** 2) * T for _, d in PalmCAD().tendon_holes(p))
    assert cord.volume - strip.volume == pytest.approx(removed, rel=0.02)
    walls = PalmCAD().tendon_hole_walls(p)
    assert len(walls) == 3 * (2 + (0 if PalmCAD().dims(p)["bay"] else 4)) and min(w for _, w in walls) >= 0.8
    nobay = {**p, "spool_count": 0}            # 14 mm plate: the mount inserts share it
    assert len(PalmCAD().tendon_hole_walls(nobay)) == 3 * (2 + 4)
    assert not any("tendon hole" in m for m in PalmCAD().check(p))


def test_a_hole_into_its_neighbours_fails_the_wall_rule():
    p = {**_palm(_design(4.5)), "root_tendon_hole_mm": [18.0, 18.0, 18.0]}
    assert any("tendon hole to" in m and "under 0.8 mm" in m for m in PalmCAD().check(p))
