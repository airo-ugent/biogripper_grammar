"""`tip_corner_scraper` `form: tooth`: the catfish-tooth lip of 2026-11-14
(docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md).

The lip keeps the wedge's outline; a keyhole behind the lip leaves `neck_mm` to the dorsal face
and a slit runs to the flexion face, so the crown bends freely toward -Z and closes onto a stop
toward +Z. Old ids keep the solid wedge (no `form`): the fixture 951f5850a4ff and the wedge's
default build are pinned by sha256 to their STLs before the change. The search only offers the
lip: the enum, the sampler, the per-brick genome, the validator's provenance rule.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
import pathlib

import numpy as np
import pytest
import trimesh

from biogripper.compiler.cad.base import export_part
from biogripper.compiler.cad.tips import (
    CORNER_MIN_GAP_MM,
    NECK_KEY_MM,
    NECK_MIN_MM,
    NECK_SLIT_MM,
    NECK_STOP_MAX_DEG,
    TipCornerScraperCAD,
)
from biogripper.grammar.bricks import check_params, load_registry, with_defaults
from biogripper.grammar.schema import Brick, Design
from biogripper.grammar.validate import _geometry_is_warning, validate

REG = load_registry()
NAME = "tip_corner_scraper"
SPEC = REG[NAME]
CAD = TipCornerScraperCAD()
TOL = 0.3
DATA = pathlib.Path(__file__).parent / "data"
FIXTURE = pathlib.Path("tests/fixtures/corner_scraper_finger.json")
NEW = DATA / "corner_scraper_lip_f4f2785dc162.json"
# sha256 of the STLs compiled before 2026-11-14 (commit 7256f29), wedge, no `form`
FIXTURE_ID = "951f5850a4ff"
FIXTURE_SHA = {"f0_tip": "3ec88678ac6876929ebd3b681a02b89a199b9b203bbcb004f7fbf3b31adfd526",
               "f1_tip": "5d499185c45f6c649cdfe65506dd15b1eebeb8384a5db116aef29cf537100b26"}
# the wedge's first calibration elite of experiments/bricks/tip_corner_scraper (seed 6001), 10 mm section
ELITE_SHA = "88c8245754cbeeedc10674d49a5fabbf16f5d89730c424e334d8bd10a48e241e"
ELITE = {"length_mm": 22.445, "lip_width_mm": 8.0, "lip_mm": 3.0, "wedge_deg": 49,
         "lip_radius_mm": 1.164, "material": "petg"}
RANGES = {k: (s.min, s.max) for k, s in SPEC.params.items() if s.min is not None}
CORNERS = [dict(zip(RANGES, c, strict=True)) for c in itertools.product(*RANGES.values())]


def tooth(**over) -> dict:
    p = with_defaults(Brick(type=NAME, params={"form": "tooth"}), SPEC)
    p["height_mm"] = 10.0
    p.update(over)
    return p


def _hard(p) -> list[str]:
    return [m for m in CAD.check(p) if not _geometry_is_warning(m)]


def _sha(path) -> str:
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


# ------------------------------------------------------------------ old ids, byte for byte


def test_fixture_keeps_its_id_and_its_wedge_stls(tmp_path):
    from biogripper.compiler.cad.assemble import compile_design

    d = Design.model_validate(json.loads(FIXTURE.read_text()))
    assert d.design_id == FIXTURE_ID
    res = compile_design(d, REG, tmp_path)
    tips = {p.name: p for p in res.parts if p.brick == NAME}
    assert {k: _sha(v.stl) for k, v in tips.items()} == FIXTURE_SHA
    assert not res.geometry


def test_archive_elite_keeps_its_wedge(tmp_path):
    p = {**with_defaults(Brick(type=NAME, params=ELITE), SPEC), "height_mm": 10.0}
    stl, _ = export_part(CAD.build(p), "elite", tmp_path)
    assert _sha(stl) == ELITE_SHA


def test_wedge_ignores_neck_mm(tmp_path):
    a, _ = export_part(CAD.build({**tooth(), "form": None}), "a", tmp_path)
    b, _ = export_part(CAD.build({**tooth(neck_mm=2.0), "form": None}), "b", tmp_path)
    assert _sha(a) == _sha(b)


# ------------------------------------------------------------------ the lip


def test_lip_at_the_defaults():
    p = tooth()
    ng = CAD.neck_geometry(p)
    g = CAD.geometry(p)
    assert ng["fits"] and CAD.check(p) == []
    assert ng["neck"] == pytest.approx(1.2)
    # the keyhole starts right behind the lip; the crown is the lip
    assert ng["s_k"] - NECK_KEY_MM / 2 == pytest.approx(g["s_b"], abs=0.06)
    assert ng["crown_len"] == pytest.approx(4.72, abs=0.05)
    assert ng["theta_stop_deg"] == pytest.approx(7.8, abs=0.2)
    assert ng["theta_stop_deg"] <= NECK_STOP_MAX_DEG
    assert ng["k_nmm_per_rad"] == pytest.approx(37.4, abs=0.5)
    assert ng["yield_deg"] is None
    assert CAD.neck_geometry(tooth(material="petg"))["yield_deg"] == pytest.approx(6.1, abs=0.1)
    # unbent: the wedge's corner numbers; on the stop the body still clears both walls
    assert CAD.corner_gap(p) == pytest.approx(2.0, abs=0.01)
    assert CAD.corner_gap(p, 0.0, ng["theta_stop_deg"]) == pytest.approx(1.39, abs=0.03)
    assert CAD.edge_seats(p, ng["theta_stop_deg"])
    assert CAD.tilt_tolerance_deg(p, bend_deg=ng["theta_stop_deg"]) == pytest.approx(4.0)


def test_lip_is_one_watertight_body_of_the_driving_size(tmp_path):
    for over in ({}, {"neck_mm": 0.8}, {"neck_mm": 2.0}, {"material": "petg"},
                 {"length_mm": 30.0, "lip_width_mm": 25.0, "height_mm": 20.0}):
        p = tooth(**over)
        part = CAD.build(p)
        assert part.is_valid and len(part.solids()) == 1, over
        bb = part.bounding_box().size
        for got, want in zip((bb.X, bb.Y, bb.Z), (p["length_mm"], p["lip_width_mm"], p["height_mm"]), strict=True):
            assert abs(got - want) < TOL, (over, got, want)
        stl, _ = export_part(part, f"lip_{len(over)}_{p['neck_mm']}", tmp_path)
        m = trimesh.load(stl)
        assert m.is_watertight and m.body_count == 1, over
    # the cuts remove the keyhole and the slit over the whole width, nothing else
    wedge = CAD.build({**tooth(), "form": None})
    ng = CAD.neck_geometry(tooth())
    r, a = NECK_KEY_MM / 2, NECK_SLIT_MM / 2
    overlap = 2 * (a * math.sqrt(r * r - a * a) + r * r * math.asin(a / r)) / 2   # slit inside the keyhole's upper half
    cut = (math.pi * r * r + NECK_SLIT_MM * (CAD._h(CAD.geometry(tooth()), ng["s_k"]) - ng["z_k"])
           - overlap)
    assert wedge.volume - CAD.build(tooth()).volume == pytest.approx(cut * 16.0, rel=0.03)


def test_neck_keyhole_and_slit_in_the_part():
    p = tooth()
    part = CAD.build(p)
    ng = CAD.neck_geometry(p)
    xk, zk, rk = ng["x_k"], ng["z_k"], NECK_KEY_MM / 2
    def inside(x, z, y=0.0):
        return part.is_inside((x, y, z))

    for y in (-7.5, 0.0, 7.5):                               # across the whole width
        assert not inside(xk, zk, y)                         # the keyhole
        assert not inside(xk, zk + rk + 0.5, y)              # the slit above it
        assert not inside(xk, CAD._h(CAD.geometry(p), ng["s_k"]) - 0.05, y)   # open to the flexion face
        assert inside(xk + NECK_SLIT_MM / 2 + 0.2, zk + rk + 0.5, y)          # crown beside the slit
        assert inside(xk - NECK_SLIT_MM / 2 - 0.2, zk + rk + 0.5, y)          # body beside the slit
    # the neck: material from the keyhole to the dorsal face, neck_mm thick
    hx, hz = ng["hinge"]
    assert inside(hx, hz)
    d, _ = CAD._dist_low(CAD._lower(p), (xk, zk))
    assert d - rk == pytest.approx(p["neck_mm"], abs=0.01)


@pytest.mark.parametrize("neck", [0.8, 1.2, 2.0])
def test_neck_thickness_follows_the_parameter(neck):
    p = tooth(neck_mm=neck)
    ng = CAD.neck_geometry(p)
    d, _ = CAD._dist_low(CAD._lower(p), (ng["x_k"], ng["z_k"]))
    assert d - NECK_KEY_MM / 2 == pytest.approx(neck, abs=0.01)
    # a thicker neck is stiffer by the cube
    assert ng["k_nmm_per_rad"] == pytest.approx(26.0 * 16.0 * neck ** 3 / (12 * NECK_KEY_MM))


def test_profile_is_the_wedge_outline():
    """The MJCF meshes and the tips bench read profile(): the lip has the wedge's outline (the
    crown on its stop is modelled rigid until the sim adds the hinge)."""
    assert CAD.profile(tooth()) == CAD.profile({**tooth(), "form": None})
    from biogripper.compiler.mjcf.build_mjcf import corner_meshes

    lip, body = corner_meshes(CAD, tooth())
    assert len(lip) >= 3 and len(body) >= 3


@pytest.mark.parametrize("corner", range(len(CORNERS)))
def test_range_corners_on_the_10_mm_section(corner):
    assert len(CORNERS) == 2 ** 6
    p = tooth(**CORNERS[corner])
    hard = _hard(p)
    if p["length_mm"] == 30.0:
        assert hard == [], (CORNERS[corner], hard)
    for m in hard:   # a short tip: no room for the neck, and the message names the fix
        assert "no neck fits" in m and "raise length_mm" in m, m
    if not hard:
        ng = CAD.neck_geometry(p)
        th = ng["theta_stop_deg"]
        assert CAD.corner_gap(p) >= CORNER_MIN_GAP_MM
        assert CAD.corner_gap(p, 0.0, th) >= CORNER_MIN_GAP_MM
        assert CAD.edge_seats(p, th) and th <= NECK_STOP_MAX_DEG + 1e-9
        assert ng["neck"] >= NECK_MIN_MM


@pytest.mark.parametrize("corner", [c for c in range(64) if CORNERS[c]["length_mm"] == 30.0][:8])
def test_range_corners_build(corner):
    p = tooth(**CORNERS[corner])
    part = CAD.build(p)
    assert part.is_valid and len(part.solids()) == 1
    bb = part.bounding_box().size
    assert abs(bb.X - p["length_mm"]) < TOL and abs(bb.Y - p["lip_width_mm"]) < TOL
    assert abs(bb.Z - p["height_mm"]) < TOL


def test_check_messages():
    # neck under the wall minimum (outside the YAML range: a hand-written design)
    m = _hard(tooth(neck_mm=0.6))
    assert any("under the 0.8 mm wall minimum" in x and "raise neck_mm" in x for x in m)
    # no room for the neck between a wide wedge's lip and the pin block of a short tip
    m = _hard(tooth(length_mm=12.0, wedge_deg=60))
    assert m and "no neck fits" in m[0] and "raise length_mm" in m[0]
    assert _hard(tooth(length_mm=18.0, wedge_deg=60)) and _hard(tooth(length_mm=19.0, wedge_deg=60)) == []
    # on its stop the body comes into a wall (a low section, a thin wide wedge)
    p = tooth(length_mm=30.0, lip_width_mm=8.0, lip_mm=0.8, wedge_deg=60, lip_radius_mm=0.4, height_mm=6.0)
    assert CAD.corner_gap(p) >= CORNER_MIN_GAP_MM
    m = _hard(p)
    assert len(m) == 1 and "on its stop" in m[0] and "body stands" in m[0]
    # the edge does not seat once the crown is bent past the flank's angle to the wall
    q = tooth()
    assert CAD.edge_seats(q, 0.0) and CAD.edge_seats(q, 20.0) and not CAD.edge_seats(q, 30.0)
    # the radius warning of the wedge still applies, as a warning
    w = CAD.check(tooth(lip_mm=0.8, lip_radius_mm=1.5))
    assert w and all(_geometry_is_warning(x) for x in w)


def test_check_reports_an_edge_that_does_not_seat(monkeypatch):
    import biogripper.compiler.cad.tips as T

    monkeypatch.setattr(T, "NECK_SLIT_MM", 3.0)          # a slit that closes only after ~30 deg
    monkeypatch.setattr(T, "NECK_STOP_MAX_DEG", 45.0)
    m = _hard(tooth(length_mm=30.0, wedge_deg=60))
    assert any("does not seat" in x for x in m), m


def test_form_must_be_known():
    with pytest.raises(ValueError, match="form"):
        CAD.build(tooth(form="saw"))


# ------------------------------------------------------------------ YAML and search


def test_yaml_offers_the_lip_only():
    # tooth_prebent added 2026-11-17 (docs/decisions/2026-11-17-scraper-lip-prebend.md)
    assert SPEC.params["form"].enum == ["tooth", "tooth_prebent"] and SPEC.params["form"].default is None
    assert (SPEC.params["neck_mm"].min, SPEC.params["neck_mm"].max, SPEC.params["neck_mm"].default) == (0.8, 2.0, 1.2)
    assert len(SPEC.params) <= 8
    assert SPEC.sources[:3] == ["blk_catfish_soft_dentin_bending_scraper",
                                "blk_soft_epithelial_socket_per_scraper_tooth",
                                "blk_fused_parrotfish_beak_scraping_edge"]
    assert "catfish" in SPEC.biology and "engineered" in SPEC.biology and "corner" in SPEC.biology
    # an explicit wedge is refused; the wedge is reached only by leaving `form` out
    assert check_params(Brick(type=NAME, params={"form": "wedge"}), SPEC)
    assert check_params(Brick(type=NAME, params={"form": "tooth"}), SPEC) == []


def test_sampler_and_genome_draw_the_lip():
    from biogripper.grammar.rules import sample_params
    from biogripper.search.brick_qd import ParamSpace

    rng = np.random.default_rng(3)
    for _ in range(20):
        p = sample_params(rng, SPEC)
        assert p["form"] in ("tooth", "tooth_prebent") and 0.8 <= p["neck_mm"] <= 2.0
    ps = ParamSpace.from_spec(SPEC)
    # since 2026-11-17 the form is a genome dimension (tooth or tooth_prebent), never the wedge
    assert "form" not in ps.fixed and "neck_mm" in ps.names and "form" in ps.names
    assert {ps.decode(np.full(ps.dim, x), couple=False)["form"] for x in (0.0, 0.25, 0.75, 1.0)} == {
        "tooth", "tooth_prebent"}
    # since the archive re-run of 2026-11-17 decode() couples by default: a PETG pre-bend (every gene
    # at 0.75 or 1.0 draws petg and tooth_prebent) is decoded as the tooth
    # (docs/decisions/2026-11-17-scraper-prebend-archive-rerun.md, decision b)
    hi = ps.decode(np.full(ps.dim, 0.75))
    assert hi["material"] == "petg" and hi["form"] == "tooth" and ps.coupled(np.full(ps.dim, 0.75))


def test_coupling_repairs_a_short_lip():
    """`rules._couple_corner_scraper` reads check(), so a lip with no room for its neck is
    redrawn longer like a wedge whose body meets a wall."""
    from biogripper.grammar.rules import _couple_corner_scraper, _tip_section
    from biogripper.grammar.schema import Finger

    seg = Brick(type="vertebra", params={"pitch_mm": 14.0, "height_mm": 10.0, "width_mm": 16.0})
    f = Finger(root=Brick(type="finger_root"), taper=Brick(type="taper", params={"kind": "sequence"}),
               segments=[seg.model_copy(deep=True) for _ in range(3)],
               tip=Brick(type=NAME, params={"form": "tooth", "length_mm": 12.0, "wedge_deg": 60}))
    _, h = _tip_section(f, REG)
    assert _hard({**with_defaults(f.tip, SPEC), "height_mm": h})
    _couple_corner_scraper(np.random.default_rng(1), REG, f)
    q = {**with_defaults(f.tip, SPEC), "height_mm": h}
    assert _hard(q) == [] and q["form"] == "tooth" and q["length_mm"] > 12.0


def test_library_summary_shows_no_wedge():
    from biogripper.agents.swarm import library_summary

    row = next(r for r in library_summary(REG) if r["name"] == NAME)
    assert row["params"]["form"] == {"enum": ["tooth", "tooth_prebent"]}
    assert '"wedge"' not in json.dumps(row["params"])


def test_validator_fails_an_agent_design_without_form():
    d = json.loads(FIXTURE.read_text())
    human = validate(Design.model_validate(d), REG)
    assert all("status template" in e for e in human.errors)
    assert sum("without form" in w for w in human.warnings) == 2
    d["provenance"] = {"agent": "team", "worker": "w1", "round": 3, "parent": None}
    team = validate(Design.model_validate(d), REG)
    assert sum("without form" in e and "set form: tooth" in e for e in team.errors) == 2
    # the per-brick bench re-scores the wedge archive as map_elites: a warning, not an error
    d["provenance"] = {"agent": "map_elites", "round": 0, "parent": None}
    me = validate(Design.model_validate(d), REG)
    assert not [e for e in me.errors if "without form" in e]
    assert sum("without form" in w for w in me.warnings) == 2
    new = validate(Design.model_validate(json.loads(NEW.read_text())), REG)
    assert not [x for x in new.errors + new.warnings if "without form" in x]


# ------------------------------------------------------------------ the new design


def test_new_design_validates_compiles_and_builds_mjcf(tmp_path):
    from biogripper.compiler.cad.assemble import compile_design
    from biogripper.compiler.mjcf.build_mjcf import build_mjcf
    from biogripper.compiler.mjcf.calibration import CalibParams

    d = Design.model_validate(json.loads(NEW.read_text()))
    assert d.design_id == "f4f2785dc162" and d.provenance.parent == FIXTURE_ID
    assert d.provenance.agent == "human"
    r = validate(d, REG)
    assert r.errors == ["finger 0 tip: tip_corner_scraper has status template"] and not r.warnings
    res = compile_design(d, REG, tmp_path)
    assert not res.geometry and not res.missing
    tips = {p.name: p for p in res.parts if p.brick == NAME}
    assert tips["f0_tip"].material == "tpu95a" and tips["f1_tip"].material == "petg"
    for t in tips.values():
        m = trimesh.load(t.stl)
        assert m.is_watertight and m.body_count == 1
    # against its parent only the two tips differ
    old = compile_design(Design.model_validate(json.loads(FIXTURE.read_text())), REG, tmp_path / "old")
    a = {p.name: _sha(p.stl) for p in res.parts}
    b = {p.name: _sha(p.stl) for p in old.parts}
    assert {k for k in a if a[k] != b[k]} == {"f0_tip", "f1_tip"}
    xml = build_mjcf(d, REG, CalibParams.load())
    assert 'name="f0_tip_lip_geom"' in xml and 'name="f1_tip_geom"' in xml
