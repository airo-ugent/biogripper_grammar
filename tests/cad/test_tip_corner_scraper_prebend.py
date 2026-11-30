"""`tip_corner_scraper` `form: tooth_prebent` (docs/decisions/2026-11-17-scraper-lip-prebend.md).

The tooth's keyhole, neck and slit with the crown drawn turned dorsally about the neck by
`prebend_deg`, so the press that closes the slit leaves the wedge outline. `form: tooth` and
designs without `form` build as before: their STLs and corner-run MJCF are pinned by sha256 to
main (b0dd39f) before the change.
"""

from __future__ import annotations

import hashlib
import itertools
import pathlib

import numpy as np
import pytest
import trimesh

from biogripper.compiler.cad.base import export_part
from biogripper.compiler.cad.tips import (
    CORNER_MIN_GAP_MM,
    NECK_KEY_MM,
    NECK_SLIT_MM,
    NECK_STOP_MAX_DEG,
    TipCornerScraperCAD,
)
from biogripper.grammar.bricks import check_params, load_registry, with_defaults
from biogripper.grammar.schema import Brick
from biogripper.grammar.validate import _geometry_is_warning

REG = load_registry()
NAME = "tip_corner_scraper"
SPEC = REG[NAME]
CAD = TipCornerScraperCAD()
E3 = {"length_mm": 29.937, "lip_width_mm": 14.139, "lip_mm": 2.901, "wedge_deg": 51,
      "lip_radius_mm": 0.402, "material": "tpu95a", "neck_mm": 1.185}
# sha256 on main b0dd39f (before 2026-11-17), 10 mm section, YAML defaults plus the overrides
LEGACY_STL = {
    "wedge": ({}, "46d3ef5314b82c9e2f85a3f2772f6bf932a576d95adb5b32faa909b7186a6474"),
    "tooth": ({"form": "tooth"}, "a98c2287d2b95a358316b08f2ce5a0f37eea8ae3dd3226104118d89e9b063556"),
    "tooth_neck08": ({"form": "tooth", "neck_mm": 0.8}, "0a5d9e9eb120f6abf8874934ac56680880b5df57767fb0b411870988d7adaf41"),
    "tooth_neck20": ({"form": "tooth", "neck_mm": 2.0}, "0bab98706b26adabe92fab1c2b2c34a0c157638a3730d72c61ecf37c7ffe4bd7"),
    "tooth_petg": ({"form": "tooth", "material": "petg"}, "a98c2287d2b95a358316b08f2ce5a0f37eea8ae3dd3226104118d89e9b063556"),
    "e3": ({**E3, "form": "tooth"}, "aa1a877d80483adb0adde170fa3e4180a050d8ebaba7572080928c60856a2209"),
}
# the corner-run model (bench corner_model at +10 deg, mj_saveLastXML) on main b0dd39f
LEGACY_MJCF = {
    "wedge": ({}, "086c99c93aaf3b3e95a8ecc58bcd1ee9097ded6599bda3fbc7e665dedc29975d"),
    "tooth": ({"form": "tooth"}, "3ea8c5876e1b003da1f700e9707d4df31894ba81092413f933396cc371d265d6"),
    "e3": ({**E3, "form": "tooth"}, "d29fc2cf5fef4f30131357c8ebf5ae8e2cd0725c6abca99417888834d13f69b9"),
}
RANGES = {k: (s.min, s.max) for k, s in SPEC.params.items() if s.min is not None}
CORNERS = [dict(zip(RANGES, c, strict=True)) for c in itertools.product(*RANGES.values())]


def params(form: str | None = "tooth_prebent", **over) -> dict:
    p = with_defaults(Brick(type=NAME, params={} if form is None else {"form": form}), SPEC)
    p["height_mm"] = 10.0
    p.update(over)
    return p


def _hard(p) -> list[str]:
    return [m for m in CAD.check(p) if not _geometry_is_warning(m)]


def _sha(path) -> str:
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


# ------------------------------------------------------------------ legacy, byte for byte


@pytest.mark.parametrize("tag", list(LEGACY_STL))
def test_legacy_stl_byte_identical(tag, tmp_path):
    over, sha = LEGACY_STL[tag]
    p = {**with_defaults(Brick(type=NAME, params=over), SPEC), "height_mm": 10.0}
    stl, _ = export_part(CAD.build(p), tag, tmp_path)
    assert _sha(stl) == sha


@pytest.mark.parametrize("tag", list(LEGACY_MJCF))
def test_legacy_corner_model_byte_identical(tag, tmp_path):
    import mujoco

    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.sim import bench as B

    over, sha = LEGACY_MJCF[tag]
    m, _ = B.corner_model(NAME, over, REG, CalibParams.load(), B.load_bench_config(), 10.0)
    f = tmp_path / f"{tag}.xml"
    mujoco.mj_saveLastXML(str(f), m)
    assert _sha(f) == sha


def test_tooth_neck_geometry_has_no_prebend():
    ng = CAD.neck_geometry(params("tooth"))
    assert "prebend_deg" not in ng and CAD.prebend_deg(ng) == 0.0
    assert CAD.rest_extents(params("tooth"))["nose_overshoot_mm"] == 0.0


# ------------------------------------------------------------------ the pre-bent lip


def test_prebend_at_the_defaults():
    p = params()
    ng = CAD.neck_geometry(p)
    tooth = CAD.neck_geometry(params("tooth"))
    # same keyhole, neck and hinge as the tooth
    for k in ("s_k", "x_k", "z_k", "hinge", "neck", "k_nmm_per_rad"):
        assert ng[k] == tooth[k], k
    assert ng["theta_slit_deg"] == pytest.approx(tooth["theta_stop_deg"])
    assert ng["prebend_deg"] == ng["theta_stop_deg"] == pytest.approx(7.02, abs=0.02)
    assert ng["prebend_deg"] < ng["theta_slit_deg"] <= NECK_STOP_MAX_DEG
    # the body's slit corner B, turned with the crown, lands on the crown's slit face
    bx, _bz = CAD.turn(ng["stop_corner"], ng["hinge"], -ng["prebend_deg"])
    assert bx == pytest.approx(ng["x_k"] + NECK_SLIT_MM / 2, abs=1e-9)
    assert CAD.check(p) == []


@pytest.mark.parametrize("over", [{}, E3])
def test_pressed_pose_is_the_wedge_outline(over):
    """On its stop the pre-bent lip has the wedge's corner gaps exactly (the gap model the sim
    matched to 0.03 mm), and its crown points are the wedge outline's."""
    p, w = params(**over), params(None, **over)
    th = CAD.neck_geometry(p)["theta_stop_deg"]
    for tilt in (-10.0, -5.0, 0.0, 5.0, 10.0):
        assert CAD.corner_gap(p, tilt, th) == CAD.corner_gap(w, tilt)
    lip, _body = CAD._pose(p, th)
    lip_w = [q for q in CAD.profile(w, arc_n=48) if q[0] > CAD.geometry(w)["L"] / 2 - CAD.geometry(w)["s_b"] + 1e-9]
    assert lip == lip_w
    # the as-drawn pose is the tooth's pose turned back by the pre-bend
    tooth = params("tooth", **over)
    for tilt in (0.0, 10.0):
        assert CAD.corner_gap(p, tilt, 0.0) == pytest.approx(CAD.corner_gap(tooth, tilt, -th), abs=1e-12)


def test_gap_restored_at_ten_degrees():
    p = params()
    th = CAD.neck_geometry(p)["theta_stop_deg"]
    assert CAD.corner_gap(p, 10.0, th) == pytest.approx(1.21, abs=0.01)
    tooth = params("tooth")
    assert CAD.corner_gap(tooth, 10.0, CAD.neck_geometry(tooth)["theta_stop_deg"]) == pytest.approx(0.45, abs=0.01)
    assert CAD.tilt_tolerance_deg(p, bend_deg=th) == pytest.approx(11.0)
    assert CAD.edge_seats(p, th) and CAD.edge_seats(p, 0.0)


def test_built_part_is_the_rest_pose(tmp_path):
    p = params()
    ng = CAD.neck_geometry(p)
    pre = ng["prebend_deg"]
    part = CAD.build(p)
    assert part.is_valid and len(part.solids()) == 1
    stl, _ = export_part(part, "prebent", tmp_path)
    m = trimesh.load(stl)
    assert m.is_watertight and m.body_count == 1
    bb = part.bounding_box()
    ext = CAD.rest_extents(p)
    assert bb.max.X - 9.0 == pytest.approx(ext["nose_overshoot_mm"], abs=0.01)
    assert 0.15 <= ext["nose_overshoot_mm"] <= 0.4
    assert bb.min.X == pytest.approx(-9.0, abs=1e-6)
    assert abs(bb.size.Y - 16.0) < 1e-6 and abs(bb.size.Z - 10.0) < 1e-6
    # the crown's outline as drawn: points just inside / outside the wedge crown, turned
    g = CAD.geometry(p)
    for s in (0.5, 1.5, 3.0):
        x = g["L"] / 2 - s
        h = CAD._h(g, s)
        for z, inside in ((h - 0.1, True), (-h + 0.1, True), (h + 0.1, False), (-h - 0.1, False)):
            q = CAD.turn((x, z), ng["hinge"], -pre)
            assert part.is_inside((q[0], 0.0, q[1])) is inside, (s, z)
    # the slit as drawn: 0.6 mm wide over its height, parallel faces
    xk, zk = ng["x_k"], ng["z_k"]
    for z in (zk + NECK_KEY_MM / 2 + 0.3, 1.5, 2.8):
        assert not part.is_inside((xk - NECK_SLIT_MM / 2 + 0.05, 0.0, z))
        assert not part.is_inside((xk + NECK_SLIT_MM / 2 - 0.05, 0.0, z))
        assert part.is_inside((xk - NECK_SLIT_MM / 2 - 0.05, 0.0, z))
        assert part.is_inside((xk + NECK_SLIT_MM / 2 + 0.05, 0.0, z))
    assert not part.is_inside((xk, 0.0, zk))                         # the keyhole
    # the neck keeps its thickness to within 1 % (the turn thins it by (r + t/2)(1 - cos))
    hx, hz = ng["hinge"]
    assert part.is_inside((hx, 0.0, hz))


def test_volume_close_to_the_tooth():
    a, b = CAD.build(params()).volume, CAD.build(params("tooth")).volume
    assert abs(a - b) / b < 0.02


@pytest.mark.parametrize("corner", range(len(CORNERS)))
def test_range_corners_same_verdict_as_the_tooth(corner):
    p, t = params(**CORNERS[corner]), params("tooth", **CORNERS[corner])
    assert bool(_hard(p)) == bool(_hard(t)), (CORNERS[corner], _hard(p), _hard(t))
    if not _hard(p):
        ng = CAD.neck_geometry(p)
        assert 2.5 <= ng["prebend_deg"] <= ng["theta_slit_deg"] + 1e-9
        assert CAD.corner_gap(p, 0.0, ng["theta_stop_deg"]) >= CORNER_MIN_GAP_MM
        assert CAD.corner_gap(p, 0.0, 0.0) >= CORNER_MIN_GAP_MM
        e = CAD.rest_extents(p)
        assert 0.05 <= e["nose_overshoot_mm"] <= 0.4
        assert e["dorsal_overshoot_mm"] <= 0.1 and e["top_overshoot_mm"] <= 0.2


@pytest.mark.parametrize("corner", [c for c in range(64) if CORNERS[c]["length_mm"] == 30.0][::4])
def test_range_corners_build(corner):
    p = params(**CORNERS[corner])
    part = CAD.build(p)
    assert part.is_valid and len(part.solids()) == 1
    bb = part.bounding_box().size
    e = CAD.rest_extents(p)
    assert abs(bb.X - p["length_mm"] - e["nose_overshoot_mm"]) < 0.02
    assert abs(bb.Y - p["lip_width_mm"]) < 1e-6
    assert abs(bb.Z - p["height_mm"] - e["dorsal_overshoot_mm"] - e["top_overshoot_mm"]) < 0.02


# ------------------------------------------------------------------ PETG and the validator


def test_petg_is_refused_and_the_sampler_repairs_it():
    m = _hard(params(material="petg"))
    assert len(m) == 1 and "tooth_prebent needs material tpu95a" in m[0] and "use form tooth" in m[0]
    from biogripper.grammar.rules import _couple_corner_scraper
    from biogripper.grammar.schema import Finger

    seg = Brick(type="vertebra", params={"pitch_mm": 14.0, "height_mm": 10.0, "width_mm": 16.0})
    f = Finger(root=Brick(type="finger_root"), taper=Brick(type="taper", params={"kind": "sequence"}),
               segments=[seg.model_copy(deep=True) for _ in range(3)],
               tip=Brick(type=NAME, params={"form": "tooth_prebent", "material": "petg"}))
    _couple_corner_scraper(np.random.default_rng(1), REG, f)
    assert f.tip.params["form"] == "tooth"
    f.tip.params.update({"form": "tooth_prebent", "material": "tpu95a"})
    _couple_corner_scraper(np.random.default_rng(1), REG, f)
    assert f.tip.params["form"] == "tooth_prebent"


def test_validator_accepts_the_form_without_a_new_rule():
    """No requirement or warning to pre-bend: both forms are offered; an agent design with
    tooth_prebent passes check_params, and the validator's legacy rule is unchanged."""
    import json

    from biogripper.grammar.schema import Design
    from biogripper.grammar.validate import LEGACY_ABSENT, validate

    assert check_params(Brick(type=NAME, params={"form": "tooth_prebent"}), SPEC) == []
    assert LEGACY_ABSENT == {(NAME, "form"): "tooth"}
    d = json.loads(pathlib.Path("tests/cad/data/corner_scraper_lip_f4f2785dc162.json").read_text())
    d["provenance"] = {"agent": "team", "worker": "w1", "round": 3, "parent": None}
    for fi in d["fingers"]:
        fi["tip"]["params"]["form"] = "tooth_prebent"
    d["fingers"][1]["tip"]["params"]["material"] = "tpu95a"
    r = validate(Design.model_validate(d), REG)
    assert r.errors == ["finger 0 tip: tip_corner_scraper has status template"]
    assert not [w for w in r.warnings if "prebent" in w or "form" in w]
    d["fingers"][1]["tip"]["params"]["material"] = "petg"
    r = validate(Design.model_validate(d), REG)
    assert any("tooth_prebent needs material" in e for e in r.errors)
