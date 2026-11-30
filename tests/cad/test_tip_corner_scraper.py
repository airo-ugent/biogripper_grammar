"""`tip_corner_scraper` without `form`: the solid wedge of 2026-10-26 (prereg question 19), kept
byte for byte for the designs drawn before 2026-11-14 (the lip, `form: tooth`, is in
test_tip_corner_scraper_lip.py).

Decision docs/decisions/2026-10-26-tip-corner-scraper.md. One part; bounding box `length_mm` x
`lip_width_mm` x the last segment's `height_mm`; the body behind the lip keeps
`CORNER_CLEAR_MM` off both walls of a 90 degree corner with the edge seated, and `check()`
names the combinations that cannot keep `CORNER_MIN_GAP_MM`.
"""

import itertools
import math
import pathlib

import numpy as np
import pytest
import trimesh

from biogripper.compiler.cad.base import export_part, load_cad
from biogripper.compiler.cad.tips import (
    CORNER_CLEAR_MM,
    CORNER_MIN_GAP_MM,
    CORNER_PIN_ZONE_MM,
    CORNER_TILT_DEG,
    PIN_EDGE,
    TipCornerScraperCAD,
)
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick, Finger
from biogripper.grammar.validate import _geometry_is_warning

REG = load_registry()
NAME = "tip_corner_scraper"
SPEC = REG[NAME]
TOL = 0.3
# the wedge's five numeric ranges (neck_mm belongs to the tooth form; the wedge ignores it)
RANGES = {k: (s.min, s.max) for k, s in SPEC.params.items() if s.min is not None and k != "neck_mm"}
CORNERS = [dict(zip(RANGES, c, strict=True)) for c in itertools.product(*RANGES.values())]


def params(**over) -> dict:
    p = with_defaults(Brick(type=NAME), SPEC)
    p.update(over)
    return p


def _hard(cad, p) -> list[str]:
    return [m for m in cad.check(p) if not _geometry_is_warning(m)]


def _ok(p: dict):
    cad = load_cad(SPEC)
    part = cad.build(p)
    assert part.is_valid and len(part.solids()) == 1 and part.volume > 1.0
    bb = part.bounding_box().size
    want = (p["length_mm"], p["lip_width_mm"], p.get("height_mm", 10.0))
    for got, w, axis in zip((bb.X, bb.Y, bb.Z), want, "XYZ", strict=True):
        assert abs(got - w) < TOL, (axis, got, w, p)
    return cad, part


def test_yaml_is_a_template_tip_with_the_wedge_by_absence():
    assert SPEC.family == "tip" and SPEC.status == "template" and not SPEC.restricted
    assert SPEC.ports == {"mech_in": "pin2"}
    # the engineering cards stay as design hints after the biological ones (2026-11-14)
    assert SPEC.sources[-2:] == ["blk_compliant_bowl_rim_inside_corner_wedge",
                                 "blk_conformal_inside_corner_wedge_tip"]
    assert SPEC.params["material"].enum == ["tpu95a", "petg"]
    # no form: the wedge (with_defaults leaves it out, the template reads it as wedge)
    assert "form" not in params() and TipCornerScraperCAD.form(params()) == "wedge"
    assert TipCornerScraperCAD().neck_geometry(params()) is None
    assert SPEC.printability["orientation"] == "edge_flat"
    assert isinstance(load_cad(SPEC), TipCornerScraperCAD)


def test_builds_clean_at_the_defaults():
    p = params()
    cad, _ = _ok(p)
    assert cad.check(p) == []
    g = cad.geometry(p)
    # the edge: a land plus two fillets add up to lip_mm at the edge plane
    assert 2 * g["zc"] + 2 * g["T"] == pytest.approx(p["lip_mm"])
    prof = cad.profile(p)
    assert max(x for x, _ in prof) == pytest.approx(p["length_mm"] / 2)
    # the full section stands at least the pin zone behind the proximal face
    assert p["length_mm"] - g["s_full"] >= CORNER_PIN_ZONE_MM - 1e-9


@pytest.mark.parametrize("corner", range(len(CORNERS)))
@pytest.mark.parametrize("height", [6.0, 10.0, 20.0])
def test_builds_at_every_range_corner(corner, height):
    assert len(CORNERS) == 2 ** 5                    # five numeric ranges
    _ok(params(**CORNERS[corner], height_mm=height))


@pytest.mark.parametrize("material", ["tpu95a", "petg"])
def test_one_part_in_its_material(material):
    cad = load_cad(SPEC)
    assert not hasattr(cad, "parts") and not hasattr(cad, "part_materials")
    _ok(params(material=material))
    with pytest.raises(ValueError, match="material"):
        cad.build(params(material="pla"))


def test_body_clears_both_walls_with_the_edge_seated():
    cad = load_cad(SPEC)
    p = params()
    # aligned: the shoulder runs CORNER_CLEAR_MM off each wall; the nose is the only contact
    assert cad.corner_gap(p) == pytest.approx(CORNER_CLEAR_MM, abs=0.01)
    assert cad.tilt_tolerance_deg(p) >= CORNER_TILT_DEG
    # a tilt the body cannot clear: the shoulder at 35 deg meets the near wall
    assert cad.corner_gap(p, 20.0) < CORNER_MIN_GAP_MM
    # the 20 N load shortens a TPU lip by well under the gap, a PETG lip by far less
    tpu, petg = cad.lip_compression_mm(p), cad.lip_compression_mm(params(material="petg"))
    assert 0 < petg < tpu < 0.5 * CORNER_CLEAR_MM


def test_wedge_sets_reach_and_tilt():
    cad = load_cad(SPEC)
    narrow, wide = params(wedge_deg=20), params(wedge_deg=60)
    assert cad.geometry(narrow)["sJ"] < cad.geometry(wide)["sJ"]
    assert cad.tilt_tolerance_deg(narrow) > cad.tilt_tolerance_deg(wide)


def test_check_names_the_limits():
    cad = load_cad(SPEC)
    # nose radius above the full round of a thin lip: built at the full round, a warning
    m = cad.check(params(lip_mm=0.8, lip_radius_mm=1.5))
    assert m and all(_geometry_is_warning(x) for x in m) and "reduced to fit" in m[0]
    g = cad.geometry(params(lip_mm=0.8, lip_radius_mm=1.5))
    assert g["r"] == pytest.approx(g["r_max"]) and g["zc"] == pytest.approx(0.0, abs=1e-9)
    _ok(params(lip_mm=0.8, lip_radius_mm=1.5))       # the full-round nose builds
    # a short tip on a tall section: the stepped block comes into the walls
    tall = params(length_mm=12.0, height_mm=20.0)
    hard = _hard(cad, tall)
    assert hard and "raise length_mm" in hard[0]
    assert cad.corner_gap(tall) < CORNER_MIN_GAP_MM
    assert _hard(cad, params(length_mm=16.0, height_mm=20.0)) == []
    # a wide, thick lip on a low section
    low = _hard(cad, params(wedge_deg=60, lip_mm=3.0, height_mm=6.0))
    assert low and "lower wedge_deg or lip_mm" in low[0]
    assert _hard(cad, params(wedge_deg=20, lip_mm=3.0, height_mm=6.0)) == []


def test_ports_and_pin():
    cad = load_cad(SPEC)
    p = params()
    ports = cad.channel_ports(p)
    assert [q["name"] for q in ports] == ["tendon_in"]
    g = cad.geometry(p)
    assert ports[0]["blind_mm"] == pytest.approx(min(p["length_mm"] / 2, p["length_mm"] - g["s_full"]))
    assert ports[0]["diameter_mm"] == pytest.approx(1.5)
    h = cad.pin_holes(p)
    assert h["pins"] == [[PIN_EDGE, -10.0 + PIN_EDGE]]
    assert (h["L"], h["W"], h["H"]) == (p["length_mm"], p["lip_width_mm"], 10.0)
    # the channel stays in the full section: a point on its axis at its blind end is inside
    part = cad.build(p)
    x_end = -p["length_mm"] / 2 + ports[0]["blind_mm"] + 0.6
    assert part.is_inside((x_end, 0.0, 10.0 / 2 - 1.2 - 0.75))


def test_tip_is_pin_linked():
    from biogripper.grammar.effective import PIN_LINKED, parts_of

    assert NAME in PIN_LINKED
    assert parts_of(NAME, params()) == 1


def test_coupling_repairs_a_short_tip_on_a_tall_section():
    from biogripper.grammar.rules import _couple_corner_scraper, _tip_section

    seg = Brick(type="vertebra", params={"pitch_mm": 14.0, "height_mm": 24.0, "width_mm": 16.0})
    for tip_p in ({"length_mm": 12.0}, {"length_mm": 12.0, "wedge_deg": 60, "lip_mm": 3.0}):
        f = Finger(root=Brick(type="finger_root"), taper=Brick(type="taper", params={"kind": "sequence"}),
                   segments=[seg.model_copy(deep=True) for _ in range(3)],
                   tip=Brick(type=NAME, params=dict(tip_p)))
        _, h = _tip_section(f, REG)
        cad = load_cad(SPEC)
        assert _hard(cad, {**with_defaults(f.tip, SPEC), "height_mm": h})
        _couple_corner_scraper(np.random.default_rng(1), REG, f)
        q = {**with_defaults(f.tip, SPEC), "height_mm": h}
        assert _hard(cad, q) == [], (tip_p, f.tip.params)
        assert SPEC.params["length_mm"].min <= q["length_mm"] <= SPEC.params["length_mm"].max


def test_stl_is_watertight(tmp_path):
    cad = load_cad(SPEC)
    for over in ({}, {"lip_mm": 0.8, "lip_radius_mm": 1.5}, {"length_mm": 12.0, "height_mm": 20.0}):
        stl, _ = export_part(cad.build(params(**over)), f"{NAME}_{len(over)}", tmp_path)
        assert trimesh.load(stl).is_watertight, over


def test_fixture_design_validates_compiles_and_builds_mjcf(tmp_path):
    """tests/fixtures/corner_scraper_finger.json: the coupon carrier (2F-85, six PETG flexures)
    with a TPU default tip and the blunt PETG tip; the only validator error is the status."""
    import json
    import pathlib

    from biogripper.compiler.cad.assemble import compile_design
    from biogripper.compiler.mjcf.build_mjcf import build_mjcf
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.schema import Design
    from biogripper.grammar.validate import validate

    d = Design.model_validate(json.loads(pathlib.Path("tests/fixtures/corner_scraper_finger.json").read_text()))
    r = validate(d, REG)
    assert r.errors and all("tip_corner_scraper has status template" in e for e in r.errors), r.errors
    res = compile_design(d, REG, tmp_path)
    assert not res.geometry and not res.missing
    tips = {p.name: p for p in res.parts if p.brick == NAME}
    assert set(tips) == {"f0_tip", "f1_tip"}
    assert tips["f0_tip"].material == "tpu95a" and tips["f1_tip"].material == "petg"
    assert {p.orientation for p in tips.values()} == {"edge_flat"}
    xml = build_mjcf(d, REG, CalibParams.load())
    assert 'name="f0_tip_geom"' in xml and 'name="f1_tip_geom"' in xml
    assert math.isfinite(tips["f0_tip"].mass_g) and tips["f0_tip"].mass_g > 0


def test_coupon_entry_expands_and_builds_pairs(tmp_path):
    from biogripper.compiler.cad.coupons import build_coupon, expand

    cs, skipped = expand(reg=REG)
    got = {c.id: c for c in cs if c.note == "coupons.yaml coupons.tip_corner_scraper"}
    # 2026-11-14: the lip variants; the wedge variants (csc_tpu_*, csc_petg_default) withdrawn;
    # 2026-11-17: csl_tpu_prebent (docs/decisions/2026-11-17-coupon-tranches-2-3-reslice-prebend.md)
    assert set(got) == {"csl_tpu_default", "csl_tpu_neck08", "csl_tpu_neck20", "csl_petg_default",
                        "csl_tpu_prebent", "csc_ref_pad_plain"}
    assert {c.test for c in got.values()} == {"corner_wipe"}
    assert [c.id for c in got.values() if c.held_out] == ["csl_tpu_neck20"]
    assert got["csc_ref_pad_plain"].family == "pad_plain"
    # the four tooth variants keep form tooth (their geometry is pinned in test_tip_corner_scraper_prebend.py)
    assert {cid for cid, c in got.items() if c.family == NAME and c.params.get("form") == "tooth"} == {
        "csl_tpu_default", "csl_tpu_neck08", "csl_tpu_neck20", "csl_petg_default"}
    assert got["csl_tpu_prebent"].params == {"form": "tooth_prebent"}
    # the wedge elites of the 2026-10-26 archive were skipped; the archive of 2026-11-17 (pre-bent lip,
    # docs/decisions/2026-11-17-scraper-prebend-archive-rerun.md) gives three lip elites, none skipped
    el = [c for c in cs if c.family == NAME and c.source == "elite"]
    assert {c.id for c in el} == {f"{NAME}_e{k}" for k in (1, 2, 3)}
    assert all(c.params.get("form") in ("tooth", "tooth_prebent") for c in el)
    assert not [s for s in skipped if s["family"] == NAME]
    recs = build_coupon(got["csl_tpu_default"], REG, tmp_path)
    assert [r.name for r in recs] == ["csl_tpu_default__tip_1", "csl_tpu_default__tip_2"]
    assert {r.material for r in recs} == {"tpu95a"}


# Calibration elites of the committed archive (experiments/bricks/tip_corner_scraper/elites.yaml,
# 2026-11-17), as the sim-engineer listed them for the coupons
ARCHIVE_COUPONS = {
    "e1": ([0, 0], {"length_mm": 24.266, "lip_width_mm": 8.0, "lip_mm": 1.394, "wedge_deg": 45,
                    "lip_radius_mm": 1.386, "material": "petg", "form": "tooth", "neck_mm": 1.146}, False),
    "e2": ([6, 0], {"length_mm": 30.0, "lip_width_mm": 22.988, "lip_mm": 1.659, "wedge_deg": 49,
                    "lip_radius_mm": 0.776, "material": "petg", "form": "tooth", "neck_mm": 1.737}, False),
    "e3": ([3, 1], {"length_mm": 29.103, "lip_width_mm": 12.207, "lip_mm": 2.76, "wedge_deg": 60,
                    "lip_radius_mm": 1.217, "material": "tpu95a", "form": "tooth_prebent", "neck_mm": 1.36}, True),
}


def test_archive_elite_coupons_are_the_listed_elites():
    """`coupons.expand` picks the three elites of 2026-11-17 (not Monday's), PETG ones fit nothing
    (their geom takes segment_friction.petg), the TPU pre-bent one is held out."""
    from biogripper.compiler.cad.coupons import expand

    cs, _ = expand(reg=REG)
    el = {c.id: c for c in cs if c.family == NAME and c.source == "elite"}
    for k, (cell, params, held) in ARCHIVE_COUPONS.items():
        c = el[f"{NAME}_{k}"]
        assert c.prediction["cell"] == cell and c.params == params and c.held_out is held, k
        if params["material"] == "petg":
            assert c.fits.startswith("none: a PETG lip takes segment_friction.petg"), c.fits
        else:
            assert c.fits == "pad_friction.tip_corner_scraper"


def test_prebent_coupon_builds_two_tpu_tips_in_tranche_2(tmp_path):
    from biogripper.compiler.cad.coupons import build_coupon, expand, tranche_of

    cs, _ = expand(reg=REG)
    c = next(c for c in cs if c.id == "csl_tpu_prebent")
    recs = build_coupon(c, REG, tmp_path)
    assert [r.name for r in recs] == ["csl_tpu_prebent__tip_1", "csl_tpu_prebent__tip_2"]
    assert {r.material for r in recs} == {"tpu95a"} and {r.orientation for r in recs} == {"edge_flat"}
    # TPU 95A, a family outside tranche 1: tranche 2, the tranche of csl_tpu_default
    dflt = next(c for c in cs if c.id == "csl_tpu_default")
    assert tranche_of(c, tpu_g=0.0, reg=REG) == tranche_of(dflt, tpu_g=0.0, reg=REG) == "t2"


def test_committed_manifest_carries_the_new_scraper_coupons():
    """The coupon manifest lists e1 to e3 of the 2026-11-17 archive as coupons (no stale
    'legacy elite without form' skip) and csl_tpu_prebent in tranche 2."""
    import yaml

    m = yaml.safe_load(pathlib.Path("hardware/calibration/coupon-plates/manifest.yaml").read_text())
    assert not [s for s in m["skipped"] if s["family"] == NAME]
    assert not [s for s in m["skipped"] if "legacy elite" in s["reason"]]
    for k, (cell, params, held) in ARCHIVE_COUPONS.items():
        c = m["coupons"][f"{NAME}_{k}"]
        assert c["params"] == params and c["prediction"]["cell"] == cell and c["held_out"] is held
        assert c["group"] == ("t2" if params["material"] == "tpu95a" else "t3")
    pb = m["coupons"]["csl_tpu_prebent"]
    assert pb["params"] == {"form": "tooth_prebent"} and pb["group"] == "t2" and pb["parts"] == 2
    assert pb["test"] == "corner_wipe" and not pb["held_out"]
