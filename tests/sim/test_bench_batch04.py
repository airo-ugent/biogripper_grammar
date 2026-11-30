"""Tips bench follow-ups of promotion batch 4 (2026-10-21; docs/decisions/2026-10-21-pad-miura-bench.md,
2026-10-21-bistable-frame-bench.md, 2026-10-21-bristle-rake-bench.md): pad_miura as a box tip with the
media runs (pick, wipe hold) and the hinged-panel switch, tip_bistable `frame`, pad_bristle `rake_deg`.
The two merge variants are read with defaults that leave every earlier result unchanged; the
registry here adds them as the cad-engineer's YAML change will."""

import copy
import math

import mujoco
import numpy as np
import pytest

from biogripper.compiler.mjcf import miura
from biogripper.compiler.mjcf.build_mjcf import build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import ParamSpec, load_registry
from biogripper.grammar.schema import Brick, Design, Finger, Provenance
from biogripper.sim import bench as B
from biogripper.sim import bench_media as M
from biogripper.sim import tasks as T


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def vreg(reg):
    """The registry with the batch-4 merge variants (frame, rake_deg) as their YAML will carry them."""
    out = {k: v.model_copy(deep=True) for k, v in reg.items()}
    out["pad_bristle"].params["rake_deg"] = ParamSpec(min=0.0, max=40.0, default=0.0)
    out["tip_bistable"].params["frame"] = ParamSpec(enum=["none", "pla", "petg"], default="none")
    return out


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


@pytest.fixture(scope="module")
def cfg():
    return B.load_bench_config()


def _v5(cfg):
    """bench.yaml with the question-21 options off (bench v6, 2026-10-23, turned them on): the pins below
    are values of the version-5 bench."""
    c = copy.deepcopy(cfg)
    op = c["groups"]["tips"]["options"]
    op["stall"] = {**op["stall"], "enabled": False}
    op["pitch_hold_off"] = {**op["pitch_hold_off"], "enabled": False}
    op["pitch_lock_exempt"], op["bistable_leaf_travel"] = {"enabled": False}, "pad_plus_rise"
    return c


def _panels(cfg):
    c = copy.deepcopy(cfg)
    c["groups"]["tips"]["miura"]["model"] = "panels"
    return c


# ------------------------------------------------------------------ pad_miura


def test_miura_on_the_tips_bench_with_pad_plains_friction(cfg, cal):
    gc = cfg["groups"]["tips"]
    assert "pad_miura" in gc["families"] and cfg["version"] >= 6   # 7 (2026-10-26): tip_corner_scraper only
    assert gc["miura"]["model"] == "box" and miura.MIURA_MODEL == "box"   # the switch is off
    # the group rule; the media terms wait behind options.media_fitness (off)
    assert "pad_miura" not in gc["fitness_by_family"]
    assert B.fitness_weights("pad_miura", gc) == gc["fitness"]
    mf = gc["options"]["media_fitness"]
    assert mf["enabled"] is False
    assert mf["weights"]["pad_miura"] == {"cells": 0.35, "pick": 0.175, "hold": 0.175, "cost": 0.3}
    on = copy.deepcopy(gc)
    on["options"]["media_fitness"]["enabled"] = True
    assert B.fitness_weights("pad_miura", on) == mf["weights"]["pad_miura"]
    assert B.fitness_weights("pad_plain", on) == gc["fitness"]
    assert "pad_miura" in gc["pick"]["families"] and "pad_miura" in gc["wipe_hold"]["families"]
    node = cal.data["pad_friction"]["pad_miura"]
    assert node["source"] == "default" and node["value"] == cal.data["pad_friction"]["pad_plain"]["value"]
    assert cal.pad_friction("pad_miura", {}) == 0.6


def test_miura_box_tip_is_flat_cells_over_the_stub_length(reg, cal, cfg):
    m, bed = B.tip_model("pad_miura", {}, reg, cal, cfg)
    assert (bed["L"], bed["W"], bed["H"]) == (36.0, 16.0, 10.0)   # length_mm default x the bench section
    assert len(bed["cells"]) == 18 * 8 and all(c["recess"] == 0.0 for c in bed["cells"])
    assert "miura" not in bed
    g = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "cg0")
    assert m.geom_friction[g][0] == pytest.approx(0.6)
    assert not any((mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j) or "").startswith("mr") for j in range(m.njnt))


def test_miura_rows_and_hinge_law(cal):
    rs = miura.rows({"length_mm": 36.0, "panel_mm": 12.0, "hinge_mm": 1.2})
    assert rs == [pytest.approx((-7.2, 4.8)), pytest.approx((6.0, 18.0))]   # from the distal end
    assert miura.rows_ok(rs) and not miura.rows_ok(miura.rows({"length_mm": 20.0, "panel_mm": 18.0, "hinge_mm": 0.8}))
    assert miura.chain(rs)[0] == (0, None, 0.0) and miura.chain(rs)[1] == (1, 0, pytest.approx(5.4))
    # E W t^3 / (12 l): 26 MPa x 16 mm x 0.6^3 / (12 x 1.2) = 6.24 N mm/rad
    k = miura.hinge_nmm({"hinge_t_mm": 0.6, "hinge_mm": 1.2}, 16.0, cal.modulus_mpa("tpu95a"))
    assert k == pytest.approx(cal.modulus_mpa("tpu95a") * 16 * 0.216 / 14.4)
    assert miura.hinge_factor(cal) == 1.0
    assert cal.data["pad_miura_hinge_law"]["factor"]["source"] == "default"


def test_miura_panels_hinge_on_the_creases(reg, cal, cfg):
    p = {"length_mm": 50.0, "panel_mm": 8.0}   # five rows
    m, bed = B.tip_model("pad_miura", p, reg, cal, _panels(cfg))
    rs = bed["miura"]["rows"]
    assert len(rs) == 5 and bed["miura"]["folds"]
    joints = [j for j in range(m.njnt) if (mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j) or "").startswith("mr")]
    assert len(joints) == 4
    q = B.bench_parts("pad_miura", p, reg, cfg)[0]
    k = miura.hinge_nmm(q, 16.0, cal.modulus_mpa("tpu95a")) / 1000
    assert all(m.jnt_stiffness[j] == pytest.approx(k, rel=1e-5) for j in joints)
    # stops from the template (2026-10-21, PadMiuraCAD.geometry: concave 25.1 deg where panel
    # edges meet, convex 9.9 deg where the TPU pedestals meet): a row distal of the anchor turns
    # away from the backing up to the concave stop and into it up to the convex stop
    a = miura.anchor_row(rs)
    cc, cv = (math.radians(s) for s in miura.fold_stops(q))
    assert 0.0 < cv < cc < math.radians(miura.FOLD_RANGE_DEG)
    for j in joints:
        kk = int(mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j)[2:-2])
        want = (-cv, cc) if kk > a else (-cc, cv)
        assert tuple(m.jnt_range[j]) == pytest.approx(want, abs=1e-6)
    # every cell sits on a row: none over a hinge gap
    assert all(any(a - 1e-9 <= c["x"] <= b + 1e-9 for a, b in rs) for c in bed["cells"])
    # the cells keep their face positions at rest
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    pad = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "pad")
    for i in (0, len(bed["cells"]) - 1):
        g = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, f"cg{i}")
        loc = (d.geom_xpos[g] - d.xpos[pad]) @ d.xmat[pad].reshape(3, 3)
        c = bed["cells"][i]
        assert loc == pytest.approx([c["x"] / 1000, c["y"] / 1000, c["r"] / 1000], abs=1e-9)


def test_miura_mjcf_box_by_default_and_panels_behind_the_switch(reg, cal):
    tip = Brick(type="pad_miura", params={"length_mm": 50.0, "panel_mm": 8.0})
    f = Finger(root=Brick(type="finger_root"), taper=Brick(type="taper"), segments=[Brick(type="vertebra")], tip=tip)
    d = Design(mount=Brick(type="iso50"), fingers=[f], provenance=Provenance(agent="human"))
    box = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    assert mujoco.mj_name2id(box, mujoco.mjtObj.mjOBJ_JOINT, "f0_tip_crease0") < 0
    g = mujoco.mj_name2id(box, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_geom")
    assert box.geom_friction[g][0] == pytest.approx(0.6)
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal, miura_model="panels"))
    creases = [j for j in range(m.njnt) if (mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j) or "").startswith("f0_tip_crease")]
    assert len(creases) == 4
    dd = mujoco.MjData(m)
    for _ in range(200):
        mujoco.mj_step(m, dd)
    assert np.isfinite(dd.qpos).all()
    with pytest.raises(ValueError):
        build_mjcf(d, reg, cal, miura_model="origami")


def test_miura_stand_in_cost_until_the_template(reg, cal, cfg):
    p = B.bench_parts("pad_miura", {}, reg, cfg)[0]
    c = B.cad_part("pad_miura", p, reg)
    if reg["pad_miura"].cad:
        pytest.skip("the template exists: the CAD prices the part")
    assert "standin" in c and c["pieces"] == []
    face = miura.face_mm(p)
    rows = sum(b - a for a, b in miura.rows(p))
    want = {"tpu95a": 36 * 16 * (10 - face) + 36 * 16 * 0.6, "pla": rows * 16 * (2.4 + 0.2)}
    assert c["volume_by_material"] == pytest.approx(want)
    assert B.cost_ref_g("pad_miura", reg, cal, cfg) > B.print_grams("pad_miura", [p], reg, cal, {})
    reasons, _ = B.quick_dfm("pad_miura", B.bench_parts("pad_miura", {"length_mm": 20.0, "panel_mm": 18.0}, reg, cfg),
                             reg, cfg)
    assert any(r.startswith("rows:") for r in reasons)


def test_fold_profile_keeps_the_arc_length():
    s = np.linspace(-0.03, 0.03, 11)
    x, z = M.fold_profile(s, 0.03, math.radians(60.0), 0.001)
    seg = np.hypot(np.diff(x), np.diff(z))
    assert seg == pytest.approx(np.full(10, 0.006), rel=1e-9)   # every edge at its rest length
    assert z.min() == pytest.approx(0.001, abs=1e-4) and z.max() > 0.005


def test_media_keep_their_contact_priority(reg, cal, cfg):
    for med in M.MEDIA:
        m, _ = M.pick_model("pad_miura", {}, reg, cal, cfg, med)
        assert list(m.flex_priority) == [T.MEDIA_CONTACT_PRIORITY]
    for s in M.SURFACES:
        m, info = M.hold_model("pad_miura", {}, reg, cal, cfg, s)
        assert list(m.flex_priority) == [T.PAD_CONTACT_PRIORITY] and info["pad_model"] == T.PAD_MODEL


def test_media_runs_reject_leaf_spine_and_core_cells(reg, cal, cfg):
    for fam in ("tip_bistable", "pad_microspine", "pad_core"):
        with pytest.raises(ValueError):
            M.pick_model(fam, {}, reg, cal, cfg, "sponge")


def test_miura_bench_media_metrics_and_the_fitness_option(reg, cal, cfg):
    r = B.bench("pad_miura", {}, cal, reg=reg, cfg=cfg)
    assert r.valid, r.reason
    mt = r.metrics
    for k in ("pick", "hold", "pick_flat_cloth_share", "pick_crumpled_cloth_share", "pick_sponge_share",
              "hold_pipe_hold", "hold_bowl_hold"):
        assert 0.0 <= mt[k] <= 1.0, k
    assert mt["pick"] == pytest.approx(np.mean([mt[f"pick_{m}_share"] for m in M.MEDIA]))
    phases = cfg["groups"]["tips"]["pick"]["fold_phases"]
    assert mt["pick_crumpled_cloth_share"] == pytest.approx(
        np.mean([mt[f"pick_crumpled_cloth_share_phase_{ph:g}"] for ph in phases]))
    assert mt["pick_sponge_share"] > 0.9    # 2 x 0.8 x 10 N against a 12 g sponge
    gc = cfg["groups"]["tips"]
    w = gc["fitness"]                        # options.media_fitness off: the group rule
    assert r.fitness == pytest.approx(w["cells"] * mt["cells_term"] + w["cost"] * (1 - mt["cost_norm"]), abs=2e-6)
    assert r.d1 == mt["patch_area_mm2"] and r.d2 == mt["lateral_to_normal_textured"]
    assert mt["miura_model"] == "box" and mt["miura_rows"] == 2 and mt["miura_rows_source"] in ("stand-in", "template")
    on = copy.deepcopy(cfg)
    on["groups"]["tips"]["options"]["media_fitness"]["enabled"] = True
    wm = on["groups"]["tips"]["options"]["media_fitness"]["weights"]["pad_miura"]
    r2 = B.bench("pad_miura", {}, cal, reg=reg, cfg=on)
    want = (wm["cells"] * mt["cells_term"] + wm["pick"] * mt["pick"] + wm["hold"] * mt["hold"]
            + wm["cost"] * (1 - mt["cost_norm"]))
    assert r2.fitness == pytest.approx(want, abs=2e-6)
    assert (r2.d1, r2.d2) == (r.d1, r.d2)


# ------------------------------------------------------------------ tip_bistable frame


def test_bistable_absent_frame_is_none_and_unchanged(reg, vreg, cal, cfg):
    a6 = B.bench("tip_bistable", {"snap_n": 4, "material": "tpu95a"}, cal, reg=reg, cfg=cfg)
    b6 = B.bench("tip_bistable", {"snap_n": 4, "material": "tpu95a", "frame": "none"}, cal, reg=vreg, cfg=cfg)
    assert (a6.fitness, a6.d1, a6.d2) == (b6.fitness, b6.d1, b6.d2)     # bench v6 (locked, inversion)
    cfg = _v5(cfg)
    a = B.bench("tip_bistable", {"snap_n": 4, "material": "tpu95a"}, cal, reg=reg, cfg=cfg)
    b = B.bench("tip_bistable", {"snap_n": 4, "material": "tpu95a", "frame": "none"}, cal, reg=vreg, cfg=cfg)
    # the value of main before 2026-10-21 (bench.py and bench.yaml at 2547884)
    assert (a.fitness, a.d1, a.d2) == (0.725009, pytest.approx(34.516129032258064, abs=1e-12),
                                       pytest.approx(0.7556069267337774, abs=1e-12))
    assert (a.fitness, a.d1, a.d2) == (b.fitness, b.d1, b.d2)
    assert a.metrics["bistable_frame"] == "none" and a.metrics["bistable_snaps"] is False
    assert a.metrics["bistable_flag"] == "does not snap"
    c = B.bench("tip_bistable", {"snap_n": 8, "material": "petg"}, cal, reg=reg, cfg=cfg)
    assert (c.fitness, c.d1, c.d2) == (0.793669, 32.0, pytest.approx(0.8659223812399744, abs=1e-12))
    assert c.metrics["bistable_snaps"] and c.metrics["bistable_survives_trials"] is True


def test_bistable_frame_blocks_and_hard_rest_stop(vreg, cal, cfg):
    # bench v6 (inversion travel): both ends of the leaf travel are hard stops whatever the frame
    for fr in ("none", "pla"):
        m6, _ = B.tip_model("tip_bistable", {"snap_n": 4, "frame": fr}, vreg, cal, cfg)
        assert m6.jnt_solref[mujoco.mj_name2id(m6, mujoco.mjtObj.mjOBJ_JOINT, "leaf_j")][0] == pytest.approx(0.002)
    cfg = _v5(cfg)   # the version-5 travel (pad + rise): the frame makes the rest stop hard
    none_m, bed0 = B.tip_model("tip_bistable", {"snap_n": 4, "frame": "none"}, vreg, cal, cfg)
    pla_m, bed1 = B.tip_model("tip_bistable", {"snap_n": 4, "frame": "pla"}, vreg, cal, cfg)
    blocks = [i for i, c in enumerate(bed1["cells"]) if not c["leaf"]]
    assert blocks and all(bed1["cells"][i]["frame"] == "pla" for i in blocks)
    assert not any("frame" in c for c in bed0["cells"])
    for m, mu in ((none_m, cal.pad_friction("tip_bistable")), (pla_m, cal.segment_friction("pla"))):
        g = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, f"cg{blocks[0]}")
        assert m.geom_friction[g][0] == pytest.approx(mu)
    j0 = mujoco.mj_name2id(none_m, mujoco.mjtObj.mjOBJ_JOINT, "leaf_j")
    j1 = mujoco.mj_name2id(pla_m, mujoco.mjtObj.mjOBJ_JOINT, "leaf_j")
    assert pla_m.jnt_solref[j1][0] == pytest.approx(0.002) and none_m.jnt_solref[j0][0] == pytest.approx(0.02)
    with pytest.raises(ValueError):
        B.bistable_frame({"frame": "abs"})


def test_bistable_snap_evidence():
    assert B.bistable_snap({"material": "petg", "snap_n": 5})["bistable_cycles_lo"] == 210
    assert B.bistable_snap({"material": "petg"})["bistable_survives_trials"] is True
    assert B.bistable_snap({"material": "pla"})["bistable_survives_trials"] is False
    framed = B.bistable_snap({"material": "tpu95a", "frame": "petg", "snap_n": 4})
    assert framed["bistable_snaps"] and framed["bistable_snap_in_source_range"] and framed["bistable_snap_back_n"] == 2.0
    assert not B.bistable_snap({"material": "tpu95a", "frame": "pla", "snap_n": 8})["bistable_snap_in_source_range"]
    assert B.bistable_snap({"material": "tpu95a", "frame": "pla"})["bistable_cycles_lo"] is None


def test_bistable_framed_runs(vreg, cal, cfg):
    r = B.bench("tip_bistable", {"snap_n": 4, "material": "tpu95a", "frame": "petg"}, cal, reg=vreg, cfg=cfg)
    assert r.valid and r.metrics["bistable_snaps"] and r.metrics["bistable_frame"] == "petg"


# ------------------------------------------------------------------ pad_bristle rake


def test_bristle_hinge_and_raked_cells(reg, cal, cfg):
    assert B.bristle_hinge_nmm(26.0, 0.8, 5.0) == pytest.approx(3 * 26.0 * math.pi * 0.8 ** 4 / 64 / 5.0)
    gc = cfg["groups"]["tips"]
    p = {**B.bench_parts("pad_bristle", {}, reg, cfg)[0], "rake_deg": 30.0}
    bed = B._bristle_rake_cells(p, gc, cal)
    plain = B._pad_cells("pad_bristle", p, gc, cal)
    sp = [c for c in bed["cells"] if "spine" in c]
    assert len(sp) == len(plain["cells"]) and bed["spines"]["rake_deg"] == pytest.approx(30.0)
    s = sp[0]["spine"]
    assert s["x_root"] - s["x_tip"] == pytest.approx(5.0 * math.sin(math.radians(30)))
    assert s["h"] == pytest.approx(5.0 * math.cos(math.radians(30)))
    assert bed["H"] == pytest.approx(plain["H"] - 5.0)
    assert B.bristle_rake_deg({}) == 0.0


def test_bristle_rake_absent_or_zero_keeps_the_results(reg, vreg, cal, cfg):
    a6 = B.bench("pad_bristle", {}, cal, reg=reg, cfg=cfg)
    b6 = B.bench("pad_bristle", {"rake_deg": 0.0}, cal, reg=vreg, cfg=cfg)
    assert (a6.fitness, a6.d1, a6.d2) == (b6.fitness, b6.d1, b6.d2)     # bench v6 (hold-off on)
    cfg = _v5(cfg)
    a = B.bench("pad_bristle", {}, cal, reg=reg, cfg=cfg)
    b = B.bench("pad_bristle", {"rake_deg": 0.0}, cal, reg=vreg, cfg=cfg)
    # 0.823798 before the template's `rake_deg` (2026-10-21): the cost normaliser is the heaviest
    # corner of the parameter box, and the 40 deg corner weighs 2.686 g instead of 2.796 g (the
    # rake is reduced to fit at the long, thin corner); the printed mass itself is unchanged
    assert (a.fitness, a.d1, a.d2) == (0.816556, 28.0, pytest.approx(0.6199720242129574, abs=1e-12))
    assert a.metrics["print_g"] == pytest.approx(1.6421567461664512) and a.metrics["cost_ref_g"] == pytest.approx(2.6855, abs=1e-3)
    assert (a.fitness, a.d1, a.d2) == (b.fitness, b.d1, b.d2)
    assert a.metrics["bristle_rake_deg"] == 0.0
    assert a.metrics["anisotropy_bristle_plane"] == pytest.approx(1.0, abs=1e-6)
    assert a.metrics["anisotropy_bristle_textured"] == pytest.approx(1.0, abs=1e-3)


def test_bristle_rake_moves_the_ridge_anisotropy_only(vreg, cal, cfg):
    # stiff bristles (3 mm, 1.2 mm: the lumped field holds 43 N, the 5 N press does not lay it down).
    # With the template (2026-10-21) a leaning bristle is longer, so the printed mass and the cost
    # term move with the rake while the descriptors do not; at 30 deg and above the 1.2 mm bristle
    # thins below the 0.8 mm TPU wall across the lean and DfM rejects it, so the test rakes 20 deg.
    base = {"bristle_h_mm": 3, "bristle_d_mm": 1.2}
    z = B.bench("pad_bristle", {**base, "rake_deg": 0.0}, cal, reg=vreg, cfg=cfg)
    r = B.bench("pad_bristle", {**base, "rake_deg": 20.0}, cal, reg=vreg, cfg=cfg)
    assert (z.d1, z.d2) == (r.d1, r.d2) and r.fitness > 0.0
    assert r.metrics["print_g"] > z.metrics["print_g"]
    assert abs(r.fitness - z.fitness) < 0.01
    assert r.metrics["anisotropy_bristle_textured"] > z.metrics["anisotropy_bristle_textured"] + 0.05
    bad = B.bench("pad_bristle", {**base, "rake_deg": 40.0}, cal, reg=vreg, cfg=cfg)
    assert bad.fitness == 0.0 and bad.metrics["dfm"]["parts"][0]["min_thickness_mm"] < 0.8
