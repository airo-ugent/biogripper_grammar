"""Tips bench for pad_tread and pad_core (bench.yaml version 5, 2026-10-20): land and groove
cells from the template, the pattern's friction multiplier, the ridge pair that makes
direction_deg matter, the core's profile stiffness as a Winkler bed, and the frozen pad_plain
keys of the search."""

import copy
import math

import mujoco
import numpy as np
import pytest

from biogripper.compiler.cad.tips import PadCoreCAD, PadTreadCAD
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.search.brick_qd import BrickArchive, ParamSpace, frozen_params
from biogripper.sim import bench as B


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


@pytest.fixture(scope="module")
def cfg():
    return B.load_bench_config()


def _bed(family, params, reg, cfg, cal=None):
    gc = cfg["groups"]["tips"]
    return B._pad_cells(family, B.bench_parts(family, params, reg, cfg)[0], gc, cal)


# ------------------------------------------------------------------ pad_tread


def test_tread_in_the_tips_group(cfg):
    assert B.group_of("pad_tread", cfg) == "tips" and B.group_of("pad_core", cfg) == "tips"
    assert cfg["version"] >= 6   # 7 (2026-10-26) added tip_corner_scraper; this family unchanged


@pytest.mark.parametrize("pattern", ["knurl", "hex_channel", "ridge"])
def test_tread_cells_follow_the_land_pattern(pattern, reg, cfg):
    # P 6: grooves (1 - a) P of 1.35 mm (2D patterns, a = sqrt(0.6)) and 2.4 mm (ridge), over one cell
    bed = _bed("pad_tread", {"pattern": pattern, "pitch_mm": 6.0}, reg, cfg)
    tr = bed["tread"]
    assert bed["cell"] == 1.0 and tr["grooves_resolved"]
    cad = PadTreadCAD()
    p = B.bench_parts("pad_tread", {"pattern": pattern, "pitch_mm": 6.0}, reg, cfg)[0]
    # the cells' land fraction over the relief-zone cells (x from -5 to 10 mm on the 20 mm pad)
    # matches the template's land on a 0.1 mm raster of the same window (2.6 pitches: the
    # window, not the cells, moves it off contact_frac)
    xs, ys = np.arange(-4.95, 10.0, 0.1), np.arange(-7.95, 8.0, 0.1)
    fine = np.mean([cad.on_land(p, x, y) for x in xs for y in ys])
    assert abs(tr["land_frac_cells"] - fine) < 0.03
    assert abs(fine - tr["contact_frac_built"]) < 0.1
    land = [c for c in bed["cells"] if c["land"]]
    groove = [c for c in bed["cells"] if not c["land"]]
    assert land and groove
    assert all(c["recess"] == 0.0 for c in land)
    assert all(c["recess"] == pytest.approx(0.8) for c in groove)
    # a cell sampled fully on a land is a land cell
    for c in bed["cells"]:
        if c["w"] == 1.0:
            assert c["land"] and cad.on_land(p, c["x"], c["y"])


def test_fine_tread_stays_on_the_face_with_its_land_area(reg, cfg):
    """Grooves narrower than a cell: every cell on the face; the area weights carry the land."""
    bed = _bed("pad_tread", {"pattern": "hex_channel", "pitch_mm": 1.2}, reg, cfg)
    assert not bed["tread"]["grooves_resolved"]
    assert all(c["recess"] == 0.0 for c in bed["cells"])
    assert abs(bed["tread"]["land_frac_cells"] - bed["tread"]["contact_frac_built"]) < 0.08


def test_tread_friction_takes_the_pattern_multiplier(reg, cal, cfg):
    data = copy.deepcopy(cal.data)
    data["pad_tread_friction_multiplier"]["ridge"]["value"] = 1.5
    cal2 = CalibParams(data, cal.servo_data)
    m, _ = B.tip_model("pad_tread", {"pattern": "ridge"}, reg, cal2, cfg)
    g = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "cg0")
    assert m.geom_friction[g][0] == pytest.approx(0.6 * 1.5)
    m, _ = B.tip_model("pad_tread", {"pattern": "knurl"}, reg, cal2, cfg)
    assert m.geom_friction[g][0] == pytest.approx(0.6)


def test_tread_bench_runs_and_reports_the_ridge_pair(reg, cal, cfg):
    r = B.bench("pad_tread", {}, cal, reg=reg, cfg=cfg)
    assert r.valid, r.reason
    for k in ("lateral_to_normal_ridges_across", "lateral_to_normal_ridges_along", "anisotropy_tread",
              "carriage_travel_ridges_across_mm", "tread_land_frac_cells", "pad_friction"):
        assert k in r.metrics
    assert r.metrics["pad_friction"] == pytest.approx(0.6)
    # the patch area is the land area in contact, not the pad footprint (20 x 16 mm)
    assert r.d1 < 0.8 * 20 * 16


def test_direction_matters_on_ridges_across_the_stroke(reg, cal, cfg):
    """A 4 mm ridge tread across the stroke drops onto 4 mm ridges across the stroke and locks;
    turned along the stroke (direction 0) it slides at the friction coefficient."""
    p = {"pattern": "ridge", "pitch_mm": 4.0}
    a = B.bench("pad_tread", {**p, "direction_deg": 90}, cal, reg=reg, cfg=cfg).metrics
    b = B.bench("pad_tread", {**p, "direction_deg": 0}, cal, reg=reg, cfg=cfg).metrics
    assert a["lateral_to_normal_ridges_across"] > 3 * b["lateral_to_normal_ridges_across"]
    assert b["lateral_to_normal_ridges_across"] == pytest.approx(0.6, abs=0.05)
    assert a["carriage_travel_ridges_across_mm"] < b["carriage_travel_ridges_across_mm"]
    # along the ridges the lands slide in either orientation
    assert a["lateral_to_normal_ridges_along"] == pytest.approx(0.6, abs=0.05)


# ------------------------------------------------------------------ pad_core


def _core(core, E=26.0, **kw):
    p = {"core": core, "length_mm": 18.0, "width_mm": 16.0, "height_mm": 10.0, **kw}
    return B.core_stiffness(p, E), PadCoreCAD().geometry(p)


def test_post_core_is_axial_columns():
    cs, g = _core("buckling_post")
    k_post = 26.0 * g["t"] * g["W"] / g["hc"]
    assert len(cs["inner"]) == g["n"] - 1
    assert cs["inner_nmm"] == pytest.approx((g["n"] - 1) * k_post)
    assert cs["post_buckle_n"] == pytest.approx(4 * math.pi ** 2 * 26.0 * g["W"] * g["t"] ** 3 / 12 / g["hc"] ** 2)


def test_lamellae_bend_and_ribs_sit_between():
    lam, _ = _core("lamella")
    aux, _ = _core("auxetic_rib")
    post, _ = _core("buckling_post")
    assert lam["inner_nmm"] < 0.1 * post["inner_nmm"]
    # since the 2026-10-20 redraw (docs/decisions/2026-10-20-tip-template-fixes.md) the ribs
    # are leaning zigzag beams, softer than a post, and neither core has end blocks
    assert aux["inner"][0] < 0.5 * post["inner"][0] and aux["inner_nmm"] < post["inner_nmm"]
    for cs in (lam, aux):
        assert sum(b[2] for b in cs["blocks"]) == 0.0 and cs["total_nmm"] == pytest.approx(cs["inner_nmm"])


def test_core_stiffness_scales_with_modulus_and_factor():
    a, _ = _core("lamella", E=26.0)
    b, _ = _core("lamella", E=52.0)
    assert b["total_nmm"] == pytest.approx(2 * a["total_nmm"])
    p = {"core": "lamella", "length_mm": 18.0, "width_mm": 16.0, "height_mm": 10.0}
    assert B.core_stiffness(p, 26.0, 0.5)["total_nmm"] == pytest.approx(0.5 * a["total_nmm"])


def test_solid_core_is_one_block():
    cs, g = _core("lamella", height_mm=6.0)
    assert g["solid"] and cs["solid"] and len(cs["blocks"]) == 1


@pytest.mark.parametrize("core", ["lamella", "auxetic_rib", "buckling_post"])
def test_winkler_bed_carries_the_whole_stiffness(core, reg, cal, cfg):
    bed = _bed("pad_core", {"core": core}, reg, cfg, cal)
    assert sum(c["k_nmm"] for c in bed["cells"]) == pytest.approx(bed["core"]["total_nmm"], rel=1e-6)
    m, _ = B.tip_model("pad_core", {"core": core}, reg, cal, cfg)
    j = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, "cc0_j")
    assert j >= 0 and m.jnt_type[j] == mujoco.mjtJoint.mjJNT_SLIDE
    assert m.jnt_stiffness[j] == pytest.approx(bed["cells"][0]["k_nmm"] * 1000, rel=1e-5)


def test_core_changes_the_patch(reg, cal, cfg):
    """The lamella pad is the softer one (no end blocks since 2026-10-20)."""
    lam = B.bench("pad_core", {"core": "lamella"}, cal, reg=reg, cfg=cfg)
    post = B.bench("pad_core", {"core": "buckling_post"}, cal, reg=reg, cfg=cfg)
    assert lam.valid and post.valid, (lam.reason, post.reason)
    assert lam.d1 < post.d1
    assert lam.metrics["core_stiffness_nmm"] < post.metrics["core_stiffness_nmm"]
    assert lam.metrics["core_travel_plane_mm"] > 0


# ------------------------------------------------------------------ frozen keys


def test_pad_plain_infill_and_skin_are_frozen(reg, cfg):
    # material joined on 2026-11-04 (bench.yaml version 8, prereg item 27)
    assert frozen_params("pad_plain", cfg) == ["infill_pct", "skin", "material"]
    sp = ParamSpace.from_spec(reg["pad_plain"], frozen_params("pad_plain", cfg))
    assert "infill_pct" not in sp.names and "skin" not in sp.names and "material" not in sp.names
    assert sp.fixed["infill_pct"] == 15 and sp.fixed["skin"] == "none" and sp.fixed["material"] == "tpu95a"
    for u in (0.0, 0.5, 1.0):
        p = sp.decode(np.full(sp.dim, u))
        assert p["infill_pct"] == 15 and p["skin"] == "none" and p["material"] == "tpu95a"
    assert set(BrickArchive("pad_plain", reg=reg, cfg=cfg).space.names) == set(sp.names)
    # families without an entry keep every parameter
    assert "infill_pct" in BrickArchive("vertebra", reg=reg, cfg=cfg).space.names


def test_frozen_key_must_exist(reg):
    with pytest.raises(KeyError):
        ParamSpace.from_spec(reg["pad_plain"], ["no_such_key"])
