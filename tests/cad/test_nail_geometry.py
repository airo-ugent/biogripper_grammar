"""`tip_nail_scoop` check messages name the clause that failed, with its numbers
(docs/decisions/2026-10-20-tip-template-fixes.md, item 1), and the hinge shift
(docs/decisions/2026-10-20-nail-scoop-hinge-shift.md)."""

import json
import pathlib

import pytest

from biogripper.compiler.cad.nail_geometry import (
    CHANNEL_DEPTH,
    MIN_TANG,
    PIN_ZONE,
    TAIL,
    nail_scoop_geometry,
)
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick
from biogripper.grammar.validate import _geometry_is_warning

REG = load_registry()
BENCH = {"width_mm": 18.0, "height_mm": 20.0, "channel_mm": 1.5}   # the tips bench's vertebra


def _msgs(**over) -> list[str]:
    p = {**with_defaults(Brick(type="tip_nail_scoop"), REG["tip_nail_scoop"]), **over}
    return nail_scoop_geometry(p)["messages"]


def _only(msgs: list[str], clause: str) -> str:
    hits = [m for m in msgs if f"{clause} clause:" in m]
    assert len(hits) == 1, msgs
    assert not _geometry_is_warning(hits[0])             # every clause below fails the design
    return hits[0]


def test_defaults_report_nothing():
    assert _msgs() == []
    assert _msgs(**BENCH) == []


ELITE_21 = {"length_mm": 21.913, "nail_width_mm": 15.764, "protrusion_mm": 1.321, "edge_mm": 1.172,
                "wedge_deg": 20, "pad_mm": 3.709, "yield_deg": 30}


def test_relief_clause():
    # a 12.1 mm pad on the bench section (12.8 mm of TPU under the nail): the relief does not fit and the sleeve cannot spare
    # the shortfall, so the relief failure stands (2026-10-20 hinge shift)
    m = _msgs(length_mm=14.938, nail_width_mm=8.949, protrusion_mm=2.794, edge_mm=1.956,
              wedge_deg=17, pad_mm=4.013, yield_deg=27, **BENCH)
    assert len(m) == 1
    r = _only(m, "relief")
    assert "yield_deg 27" in r and "leaves 2.1 mm" in r and "built rigid" in r
    assert "cannot move distally by the 1.9 mm missing" in r and "keep 1.21 mm of nail tang" in r
    assert "needs a pad" not in r                       # the old message quoted the pad length


def test_hinge_shift_rescues_the_relief():
    # elite (2, 1) of the 2026-10-14 archive: 20.6 mm of pad, relief 5.5 mm, room 2.1 mm
    base = {**with_defaults(Brick(type="tip_nail_scoop"), REG["tip_nail_scoop"]), **ELITE_21}
    g = nail_scoop_geometry({**base, **BENCH})
    (m,) = g["messages"]
    assert _geometry_is_warning(m) and "relief clause:" in m
    assert "hinge moved distally by 3.4 mm" in m and "8.6 mm of nail tang" in m
    h = g["hinge"]
    assert h is not None and h["shift"] == pytest.approx(3.371, abs=1e-3)
    # the relief now ends at the pin zone; the pocket and the nail's tail follow the hinge
    assert h["x_c"] - h["slit"] / 2 - h["relief"] == pytest.approx(g["x0"] + PIN_ZONE)
    assert h["pocket_x0"] == pytest.approx(g["x0"] + PIN_ZONE + h["shift"])
    assert h["x_c"] - g["x_s0"] == pytest.approx(TAIL)
    assert g["x_p"] - (h["x_c"] + h["slit"] / 2) >= MIN_TANG
    # the same part on the standalone section needs no shift; the tail end clearance is kept
    g0 = nail_scoop_geometry(base)
    assert g0["hinge"]["shift"] == 0.0
    assert g["x_s0"] - h["pocket_x0"] == pytest.approx(g0["x_s0"] - g0["hinge"]["pocket_x0"])


def test_hinge_shift_leaves_the_stop_clause():
    # the stop depends on pad_mm only: after the shift a thin pad still fails the stop clause
    m = _msgs(length_mm=23.635, nail_width_mm=10.85, protrusion_mm=4.67, edge_mm=1.992,
              wedge_deg=38, pad_mm=1.816, yield_deg=27, **BENCH)
    assert any("hinge moved distally" in x for x in m)
    r = _only(m, "stop")
    assert "22.2 deg" in r
    assert not any("relief clause" in x and not _geometry_is_warning(x) for x in m)


def test_hinge_shift_builds_one_pad_and_keeps_the_tendon_channel():
    from biogripper.compiler.cad.tips import TipNailScoopCAD

    p = {**with_defaults(Brick(type="tip_nail_scoop"), REG["tip_nail_scoop"]), **ELITE_21, **BENCH}
    cad = TipNailScoopCAD()
    g = cad.geometry(p)
    for _, part in cad.parts(p):
        assert part.is_valid and len(part.solids()) == 1
    bb = cad.pad(p).bounding_box()
    assert bb.size.X == pytest.approx(g["x_p"] - g["x0"], abs=0.3)
    assert bb.size.Z == pytest.approx(20.0, abs=0.3)
    (port,) = cad.channel_ports(p)
    # the blind channel ends before the pin zone ends, so before the shifted pocket and relief
    h = g["hinge"]
    assert port["blind_mm"] == pytest.approx(CHANNEL_DEPTH)
    assert g["x0"] + port["blind_mm"] < h["pocket_x0"]
    assert g["x0"] + port["blind_mm"] < h["x_c"] - h["slit"] / 2 - h["relief"]


def test_pad_length_clause_of_the_hinge():
    m = _msgs(length_mm=12.0, yield_deg=30)
    r = _only(m, "pad length")
    assert "at least 11.3 mm" in r and "length_mm 12 - protrusion_mm 2 is 10.0" in r
    assert "built rigid" in r
    assert not any("relief clause" in x for x in m)


def test_pad_length_clause_of_the_tang():
    r = _only(_msgs(length_mm=12.0, protrusion_mm=6.0), "pad length")
    assert "length_mm 12 - protrusion_mm 6" in r and "only 2.0 mm of nail tang" in r


def test_both_hinge_clauses_are_reported():
    # a short pad on a tall section fails both the sleeve and the relief
    m = _msgs(length_mm=12.0, protrusion_mm=1.5, pad_mm=3.7, yield_deg=30, **BENCH)
    assert any("pad length clause" in x for x in m) and any("relief clause" in x for x in m)


def test_stop_clause():
    r = _only(_msgs(pad_mm=1.5, yield_deg=30), "stop")
    assert "14.1 deg" in r and "yield_deg 30" in r


def test_height_clause():
    r = _only(_msgs(height_mm=6.0, pad_mm=4.5), "height")
    assert "height 6.0 mm" in r and "reduced to 3.2 mm" in r
    # under nail + two skins: a failing message since 2026-10-21, not an exception
    # (docs/decisions/2026-10-21-nail-scoop-unbuildable.md; tests/cad/test_nail_scoop_unbuildable.py)
    m = _msgs(height_mm=3.5)
    assert any("cannot hold a 2.0 mm nail" in x and not _geometry_is_warning(x) for x in m)


def test_wedge_clause():
    with pytest.raises(ValueError, match="wedge clause: wedge_deg 0"):
        _msgs(wedge_deg=0)


def test_nail_width_has_no_failing_clause():
    # a nail wider than the section grows the pad (the bounding box is the pad); no message
    g = nail_scoop_geometry({**with_defaults(Brick(type="tip_nail_scoop"), REG["tip_nail_scoop"]),
                             "nail_width_mm": 25.0, **BENCH})
    assert g["messages"] == [] and g["pad_grown_mm"] == pytest.approx(9.4)


REFERENCE = pathlib.Path(__file__).parent / "data" / "nail_scoop_reference.json"


def test_parts_valid_before_the_shift_are_unchanged():
    # the 20 archive elites (the calibration elites among them) on the coupon and validator
    # sections and the four coupons.yaml variants, built at ed94c72 before the hinge shift
    from biogripper.compiler.cad.tips import TipNailScoopCAD

    ref = json.loads(REFERENCE.read_text())["cases"]
    assert len(ref) == 44
    cad = TipNailScoopCAD()
    for cid, c in ref.items():
        g = nail_scoop_geometry(c["params"])
        assert not g["messages"] and (g["hinge"] is not None) == c["hinge"], cid
        if g["hinge"] is not None:
            assert g["hinge"]["shift"] == 0.0, cid
        for sfx, part in cad.parts(c["params"]):
            want = c["parts"][sfx or "pad"]
            bb = part.bounding_box()
            got = [bb.min.X, bb.min.Y, bb.min.Z, bb.max.X, bb.max.Y, bb.max.Z]
            assert got == pytest.approx(want["bbox"], abs=1e-6), cid
            assert part.volume == pytest.approx(want["volume"], rel=1e-9), cid
