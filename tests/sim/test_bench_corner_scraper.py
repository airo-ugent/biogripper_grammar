"""tip_corner_scraper in MJCF and on the tips bench (bench.yaml version 7, 2026-10-26;
docs/decisions/2026-10-26-tip-corner-scraper-bench.md): the two convex meshes of its profile, the
corner run (cloth strips pressed into a 90 degree inside corner, dragged along it, body-touch steps
at zero), the bench version and the committed archive."""

import csv
import json
import math
import pathlib

import mujoco
import numpy as np
import pytest
import yaml

from biogripper.compiler.cad.tips import CORNER_MIN_GAP_MM, CORNER_TILT_DEG, TipCornerScraperCAD
from biogripper.compiler.mjcf.build_mjcf import corner_meshes
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.compiler.mjcf.scene import build_scene
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim import bench as B

FIXTURE = pathlib.Path("tests/fixtures/corner_scraper_finger.json")
BLUNT = {"wedge_deg": 60, "lip_mm": 2.0, "lip_radius_mm": 1.0}


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


@pytest.fixture(scope="module")
def cfg():
    return B.load_bench_config()


def _convex(poly) -> bool:
    q = np.asarray(poly)
    e = np.roll(q, -1, axis=0) - q
    cr = e[:, 0] * np.roll(e, -1, axis=0)[:, 1] - e[:, 1] * np.roll(e, -1, axis=0)[:, 0]
    return bool(np.all(cr >= -1e-9) or np.all(cr <= 1e-9))


def _mesh_box_body_frame(m, name):
    g = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, name)
    mid = m.geom_dataid[g]
    v = m.mesh_vert[m.mesh_vertadr[mid]:m.mesh_vertadr[mid] + m.mesh_vertnum[mid]]
    R = np.zeros(9)
    mujoco.mju_quat2Mat(R, m.geom_quat[g])
    w = m.geom_pos[g] + v @ R.reshape(3, 3).T
    return w.min(0) * 1000, w.max(0) * 1000


# ------------------------------------------------------------------ MJCF


@pytest.fixture(scope="module")
def fixture_model(reg, cal):
    d = Design.model_validate(json.loads(FIXTURE.read_text()))
    xml = build_scene(d, reg, cal, arm="ur5e")
    return d, mujoco.MjModel.from_xml_string(xml)


def test_fixture_builds_with_the_ur5e_and_two_meshes_per_tip(fixture_model):
    d, m = fixture_model
    assert (m.nq, m.nu) == (26, 7)
    for i in (0, 1):
        for name in (f"f{i}_tip_geom", f"f{i}_tip_lip_geom"):
            g = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, name)
            assert g >= 0 and m.geom_type[g] == mujoco.mjtGeom.mjGEOM_MESH
        assert mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_tip") >= 0
    data = mujoco.MjData(m)
    for _ in range(300):
        mujoco.mj_step(m, data)
    assert not B._warnings(data) and np.isfinite(data.qpos).all()


def test_meshes_are_convex_and_sized_to_the_profile(fixture_model, reg, cal):
    """Each mesh is a convex polygon of the profile extruded over lip_width_mm (the vertices passed
    are the hull's), lip plus body cover the profile's area, and the two meshes together span
    length_mm x lip_width_mm x the section within 0.3 mm in the tip body frame (z along the finger)."""
    d, m = fixture_model
    cad = TipCornerScraperCAD()
    for i, f in enumerate(d.fingers):
        p = {**cad_defaults(reg), **f.tip.params}
        lo_b, hi_b = _mesh_box_body_frame(m, f"f{i}_tip_geom")
        lo_l, hi_l = _mesh_box_body_frame(m, f"f{i}_tip_lip_geom")
        lo, hi = np.minimum(lo_b, lo_l), np.maximum(hi_b, hi_l)
        H = hi[0] - lo[0]   # the last segment's section (the compiler's height_mm)
        p["height_mm"] = H
        g = cad.geometry(p)
        lip, body = corner_meshes(cad, p)
        assert _convex(lip) and _convex(body)
        area = 0.5 * abs(sum(x0 * z1 - x1 * z0 for (x0, z0), (x1, z1) in zip(cad.profile(p), cad.profile(p)[1:] + cad.profile(p)[:1])))
        a2 = sum(0.5 * abs(sum(x0 * z1 - x1 * z0 for (x0, z0), (x1, z1) in zip(q, q[1:] + q[:1]))) for q in (lip, body))
        assert a2 == pytest.approx(area, rel=1e-9)
        size = hi - lo
        assert size[2] == pytest.approx(g["L"], abs=0.3) and size[1] == pytest.approx(g["W"], abs=0.3)
        assert lo[2] == pytest.approx(0.0, abs=0.3) and hi[2] == pytest.approx(g["L"], abs=0.3)
        # the lip ends where the body begins, s_b behind the edge
        assert lo_l[2] == pytest.approx(g["L"] - g["s_b"], abs=0.3) and hi_b[2] == pytest.approx(g["L"] - g["s_b"], abs=0.3)
        # the edge land: the lip's half-thickness at the edge plane is lip_mm / 2 (nose fillets included)
        assert max(abs(z) for x, z in lip if x > g["L"] / 2 - 1e-6) <= g["t"] / 2 + 1e-6


def cad_defaults(reg):
    return {k: ps.default for k, ps in reg["tip_corner_scraper"].params.items()}


def test_tip_friction_by_material(cal):
    assert cal.pad_friction("tip_corner_scraper", {"material": "tpu95a"}) == 0.6
    assert cal.pad_friction("tip_corner_scraper", {"material": "petg"}) == cal.segment_friction("petg")
    assert cal.pad_friction("tip_corner_scraper") == 0.6


# ------------------------------------------------------------------ corner run


@pytest.mark.parametrize("params,tilt", [({}, 0.0), ({}, CORNER_TILT_DEG), (BLUNT, CORNER_TILT_DEG)])
def test_corner_run_reproduces_the_gap_model(params, tilt, reg, cal, cfg):
    """The body gap of the run (body mesh to wall minus lip mesh to wall, the cloth seating the tip)
    equals TipCornerScraperCAD.corner_gap at the bench section within 0.05 mm."""
    m, info = B.corner_model("tip_corner_scraper", params, reg, cal, cfg, tilt)
    r = B._corner(m, info, cfg["groups"]["tips"])
    assert isinstance(r, dict), r
    p = B.bench_parts("tip_corner_scraper", params, reg, cfg)[0]
    assert r["body_gap_mm"] == pytest.approx(TipCornerScraperCAD().corner_gap(p, tilt), abs=0.05)


def test_default_tip_loads_corner_row_cells(reg, cal, cfg):
    m, info = B.corner_model("tip_corner_scraper", {}, reg, cal, cfg, 0.0)
    assert info["cloth_mm"] == pytest.approx(1.4) and len(info["strips"]) > 10
    assert any(s["lip"] for s in info["strips"]) and not all(s["lip"] for s in info["strips"])
    r = B._corner(m, info, cfg["groups"]["tips"])
    assert r["corner"] > 0.05 and r["touch_fraction"] == 0.0 and not r["stalled"]
    assert 0 < r["reach_mm"] < 2.0           # the cloth is pressed within 2 mm of the corner line
    assert r["body_force_n"] == 0.0           # the rigid body never meets a wall
    # five newton down the bisector: two walls at 45 degrees carry about sqrt(2) x 5 N
    assert r["wall_normal_n"] == pytest.approx(5 * math.sqrt(2), rel=0.1)


def test_body_touch_is_penalised(reg, cal, cfg):
    """The 60 deg wedge keeps 0.65 mm at the 10 deg tilt (decision entry: 7 deg tolerance): every
    step of that run is a body touch and scores zero though its strips load the corner row."""
    m, info = B.corner_model("tip_corner_scraper", BLUNT, reg, cal, cfg, CORNER_TILT_DEG)
    r = B._corner(m, info, cfg["groups"]["tips"])
    assert r["body_gap_mm"] < CORNER_MIN_GAP_MM
    assert r["touch_fraction"] == 1.0 and r["corner"] == 0.0 and r["cover_raw"] > 0.05
    full = B.bench("tip_corner_scraper", BLUNT, cal, reg=reg, cfg=cfg)
    assert full.valid and full.metrics["corner_body_touch"]
    ladder = [full.metrics[f"corner_corner_{t:g}deg"] for t in cfg["groups"]["tips"]["corner"]["tilt_ladder_deg"]]
    assert full.metrics["corner_row_fraction"] == pytest.approx(np.mean(ladder))
    assert full.metrics["corner_corner_10deg"] == 0.0


def test_fitness_is_the_family_rule(reg, cal, cfg):
    r = B.bench("tip_corner_scraper", {}, cal, reg=reg, cfg=cfg)
    m = r.metrics
    w = B.fitness_weights("tip_corner_scraper", cfg["groups"]["tips"])
    assert w == {"cells": 0.35, "corner": 0.35, "cost": 0.3}
    assert r.fitness == pytest.approx(0.35 * m["cells_term"] + 0.35 * m["corner_row_fraction"]
                                      + 0.3 * (1 - m["cost_norm"]), abs=1e-6)
    assert m["contact_cells"] == 8 * 9   # 16 mm lip width x 18 mm over 2 mm cells


# ------------------------------------------------------------------ form tooth_prebent in the search
# (2026-11-17, docs/decisions/2026-11-17-scraper-prebend-archive-rerun.md)


def test_genome_coupling_maps_a_petg_prebend_to_the_tooth(reg, cal, cfg):
    """The per-brick genome has 8 dimensions (form has two values; 7 on 2026-11-16). A PETG genome on the
    tooth_prebent half decodes to form tooth, as the grammar sampler draws it; TPU keeps the
    pre-bend; bench() itself stays strict."""
    from biogripper.search.brick_qd import ParamSpace

    sp = ParamSpace.from_spec(reg["tip_corner_scraper"])
    assert sp.dim == 8 and sp.choices[sp.names.index("form")] == ["tooth", "tooth_prebent"]
    x = np.full(sp.dim, 0.5)
    x[sp.names.index("form")] = 0.9
    for mat, u in (("tpu95a", 0.1), ("petg", 0.9)):
        x[sp.names.index("material")] = u
        raw = sp.decode(x, couple=False)
        assert raw["form"] == "tooth_prebent" and raw["material"] == mat
        p = sp.decode(x)
        assert p["form"] == ("tooth_prebent" if mat == "tpu95a" else "tooth")
        assert sp.coupled(x) == (mat == "petg")
        assert {k: v for k, v in p.items() if k != "form"} == {k: v for k, v in raw.items() if k != "form"}
    assert B.couple_params("vertebra", {"form": "tooth_prebent", "material": "petg"}) == (
        {"form": "tooth_prebent", "material": "petg"}, False)
    bad = B.bench("tip_corner_scraper", {"form": "tooth_prebent", "material": "petg"}, cal, reg=reg, cfg=cfg)
    assert not bad.valid and "needs material tpu95a" in bad.reason


def test_cost_reference_is_the_heaviest_offered_design(reg, cal, cfg):
    """The normaliser weighs the PETG pre-bend (refused) as the PETG tooth: 8.524 g, the reference
    of the archive of 2026-11-16, not 8.609 g of a part the library does not offer."""
    spec = reg["tip_corner_scraper"]
    base = {k: float(ps.max) for k, ps in spec.params.items() if ps.enum is None and ps.max is not None}

    def grams(p):
        parts = B.bench_parts("tip_corner_scraper", p, reg, cfg)
        for q in parts:
            q["infill_pct"] = 100
        return B.print_grams("tip_corner_scraper", parts, reg, cal, {"infill_pct": 100})

    g = {(m, f): grams({**base, "material": m, "form": f}) for m in ("tpu95a", "petg")
         for f in ("tooth", "tooth_prebent")}
    assert g[("petg", "tooth_prebent")] > g[("petg", "tooth")] > g[("tpu95a", "tooth_prebent")]
    B._REF_CACHE.pop(B.cost_ref_key("tip_corner_scraper", cal), None)
    ref = B.cost_ref_g("tip_corner_scraper", reg, cal, cfg)
    assert ref == pytest.approx(g[("petg", "tooth")], rel=1e-12)
    assert ref == pytest.approx(8.524, abs=0.001)


def test_plane_cells_read_the_pressed_outline(reg, cfg):
    """The plane and textured runs build the pre-bent lip's cells from the wedge outline, the
    same cells as the tooth's (kept on review 2026-11-17: the as-drawn crown changes fitness by
    at most 0.004 and d1 by 2.3 mm2 over 15 TPU genomes, scripts/tip_corner_scraper_prebend_archive.py
    plane-ab)."""
    gc = cfg["groups"]["tips"]
    for extra in ({}, {"length_mm": 29.9, "wedge_deg": 51, "lip_mm": 2.9, "neck_mm": 1.19}):
        pp = B.bench_parts("tip_corner_scraper", {**extra, "form": "tooth_prebent"}, reg, cfg)[0]
        pt = B.bench_parts("tip_corner_scraper", {**extra, "form": "tooth"}, reg, cfg)[0]
        assert B._pad_cells("tip_corner_scraper", pp, gc)["cells"] == B._pad_cells("tip_corner_scraper", pt, gc)["cells"]


# ------------------------------------------------------------------ version and archive


def test_bench_version_7_adds_the_family_and_its_corner_run(cfg):
    assert cfg["version"] >= 7   # 8 (2026-11-04): pad materials frozen; this family unchanged
    gc = cfg["groups"]["tips"]
    assert gc["families"][-1] == "tip_corner_scraper"
    cc = gc["corner"]
    assert cc["families"] == ["tip_corner_scraper"]
    assert cc["tilt_ladder_deg"] == [0.0, 5.0, CORNER_TILT_DEG]
    assert cc["row_mm"] == 20.0 and cc["min_gap_mm"] == CORNER_MIN_GAP_MM
    assert gc["d1"]["name"] == "patch_area_mm2" and gc["d2"]["name"] == "lateral_to_normal_textured"


def test_committed_archive_is_the_lip_with_its_hinge():
    """Re-run 2026-11-17 (docs/decisions/2026-11-17-scraper-prebend-archive-rerun.md): bench version 9,
    the 8-dimensional genome with form tooth | tooth_prebent; every elite is a lip with a neck_mm and
    reports its neck angle; the pre-bend only in TPU 95A (a PETG pre-bend genome is evaluated as the
    PETG tooth and logged as coupled). The archive of 2026-11-16 (form tooth only) is in git at
    f86ff8b, the wedge archive of 2026-10-26 (bench version 7) at 5676b5c."""
    folder = pathlib.Path("experiments/bricks/tip_corner_scraper")
    doc = yaml.safe_load((folder / "elites.yaml").read_text())
    assert doc["bench_version"] == 9 and doc["seed"] == 6001 and doc["evals"] == 2000
    assert doc["fitness"] == {"cells": 0.35, "corner": 0.35, "cost": 0.3}
    assert doc["cost_ref_g"] == pytest.approx(8.524, abs=0.001)   # the PETG tooth, as on 2026-11-16
    assert len(doc["calibration_elites"]) == 3
    assert not any(e.get("flags") for e in doc["calibration_elites"])
    assert all("corner_row_fraction" in e["metrics"] for e in doc["elites"])
    assert all(e["params"].get("form") in ("tooth", "tooth_prebent") and "neck_mm" in e["params"] for e in doc["elites"])
    assert all(e["params"]["material"] == "tpu95a" for e in doc["elites"] if e["params"]["form"] == "tooth_prebent")
    assert any(e["params"]["form"] == "tooth_prebent" for e in doc["elites"])
    assert all("corner_neck_deg_0deg" in e["metrics"] for e in doc["elites"])
    assert (folder / "heatmap.png").exists()
    rows = list(csv.DictReader((folder / "evals.csv").read_text().splitlines()))
    assert len(rows) == 2000 and sum(r["valid"] == "0" for r in rows) == doc["invalid"]
    coupled = [json.loads(r["params"]) for r in rows if r["coupled"] == "1"]
    assert len(coupled) == doc["n_coupled"] > 0
    assert all(p["form"] == "tooth" and p["material"] == "petg" for p in coupled)
    assert not any(json.loads(r["params"]) == {**json.loads(r["params"]), "form": "tooth_prebent", "material": "petg"}
                   for r in rows)
