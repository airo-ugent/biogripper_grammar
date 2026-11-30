"""Brick benches (plan Task 14b): every bench builds and steps without MuJoCo warnings for the
family defaults and for two random valid parameter sets, and its descriptors land in range."""

import math
import zlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.search.brick_qd import ParamSpace
from biogripper.sim import bench as B

FAMILIES = B.families()


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


@pytest.fixture(scope="module")
def cfg():
    return B.load_bench_config()


def _random_valid(family, reg, cfg, seed, n=2, tries=60):
    """`n` random parameter sets that pass the bench constraints."""
    space = ParamSpace.from_spec(reg[family])
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(tries):
        p = space.decode(rng.random(max(1, space.dim)))
        if B.brick_errors(family, p, reg, cfg):
            continue
        if B.quick_dfm(family, B.bench_parts(family, p, reg, cfg), reg, cfg)[0]:
            continue
        out.append(p)
        if len(out) == n:
            break
    return out


def _check(r: B.BenchResult, family, cfg):
    assert r.valid, f"{family}: {r.reason}"
    assert r.reason == ""
    assert math.isfinite(r.d1) and math.isfinite(r.d2)
    assert 0.0 <= r.fitness <= 1.0
    gc = cfg["groups"][B.group_of(family, cfg)]
    bins = cfg["search"]["grid"]
    assert 0 <= B.descriptor_bin(r.d1, gc["d1"], bins[0]) < bins[0]
    assert 0 <= B.descriptor_bin(r.d2, gc["d2"], bins[1]) < bins[1]


def test_every_bench_family_has_a_yaml_and_a_group(reg, cfg):
    assert set(FAMILIES) == {"vertebra", "fin_ray", "flexure", "log_spiral", "jamming_string",
                             "dxl_joint", "pad_plain", "pad_scales", "pad_pocket", "pad_bristle", "tip_bistable",
                             "tip_nail_scoop", "wrist", "dxl_wrist", "wrist_cross_flexure", "wrist_waterbomb",
                             # bench.yaml version 4 (2026-10-20)
                             "rolling_contact", "pad_microspine", "wrist_buckle_ring",
                             # bench.yaml version 5 (2026-10-20)
                             "pad_tread", "pad_core",
                             # added under version 5 on 2026-10-21 (docs/decisions/2026-10-21-pad-miura-bench.md)
                             "pad_miura",
                             # bench.yaml version 7 (2026-10-26, docs/decisions/2026-10-26-tip-corner-scraper-bench.md)
                             "tip_corner_scraper"}
    for f in FAMILIES:
        assert f in reg
    for f in ("spool", "intervertebral", "return_strip", "palm", "iso50"):
        with pytest.raises(KeyError):
            B.group_of(f, cfg)


@pytest.mark.parametrize("family", FAMILIES)
def test_bench_defaults_and_two_random_sets(family, reg, cal, cfg):
    _check(B.bench(family, {}, cal, reg=reg, cfg=cfg), family, cfg)
    sets = _random_valid(family, reg, cfg, seed=zlib.crc32(family.encode()))
    assert len(sets) == 2, f"{family}: fewer than two valid random parameter sets in 60 draws"
    for p in sets:
        _check(B.bench(family, p, cal, reg=reg, cfg=cfg), family, cfg)


def test_segment_bench_steps_without_warnings(reg, cal, cfg):
    m = B.segment_model("vertebra", {}, reg, cal, cfg)
    d = mujoco.MjData(m)
    acts, tgt = B._ramp_targets(m, 0.6)
    B._run_ramp(m, d, acts, tgt, 500, 500)
    assert not B._warnings(d) and np.isfinite(d.qpos).all()
    assert mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "bench_cyl") >= 0


def test_descriptor_bins_log_and_edges():
    spec = {"range": [0.001, 1000.0], "scale": "log"}
    assert B.descriptor_bin(1e-9, spec, 8) == 0
    assert B.descriptor_bin(1e9, spec, 8) == 7
    assert B.descriptor_bin(0.0011, spec, 6) == 0 and B.descriptor_bin(0.011, spec, 6) == 1
    assert B.descriptor_bin(180.0, {"range": [0, 360]}, 8) == 4


def test_invalid_parameters_are_reported_not_raised(reg, cal, cfg):
    r = B.bench("vertebra", {"pitch_mm": 99.0}, cal, reg=reg, cfg=cfg)
    assert not r.valid and "above maximum" in r.reason
    r = B.bench("vertebra", {"pitch_mm": 3.0, "height_mm": 30.0}, cal, reg=reg, cfg=cfg)
    assert not r.valid and "brick_geometry" in r.reason


def test_stiffness_laws_reach_the_descriptor(reg, cal, cfg):
    """The geometry laws move d1: a thicker flexure hinge and a stiffer vertebra web."""
    thin = B.bench("flexure", {"hinge_mm": 0.8}, cal, reg=reg, cfg=cfg)
    thick = B.bench("flexure", {"hinge_mm": 1.2}, cal, reg=reg, cfg=cfg)
    assert thin.valid and thick.valid and thick.d1 > 2 * thin.d1
    soft = B.bench("vertebra", {"material": "tpu95a"}, cal, reg=reg, cfg=cfg)
    hard = B.bench("vertebra", {"material": "pla"}, cal, reg=reg, cfg=cfg)
    assert hard.d1 > 2 * soft.d1


def test_tip_ratio_comes_from_the_textured_plane(reg, cal, cfg):
    r = B.bench("pad_plain", {}, cal, reg=reg, cfg=cfg)
    assert r.d2 == r.metrics["lateral_to_normal_textured"]
    assert r.metrics["lateral_to_normal_plane"] == pytest.approx(cal.pad_friction("pad_plain"), abs=0.05)
    assert r.fitness == pytest.approx(0.7 * r.metrics["frac_cells_above_half_mean"] + 0.3 * (1 - r.metrics["cost_norm"]),
                                      abs=1e-5)


def test_wrist_margin_is_graded(reg, cal, cfg):
    w = B.bench("wrist", {}, cal, reg=reg, cfg=cfg)
    m = w.metrics
    assert 0 < m["load_margin"] < 1
    assert m["load_margin"] == pytest.approx(m["moment_available_nm"] / m["moment_needed_nm"])
    assert m["tendon_pull_n"] == pytest.approx(0.52 / 0.007)    # XL330 at 5 V on its 7 mm drum (2026-10-21)
    xl = B.bench("dxl_wrist", {"servo": "xl330_m288"}, cal, reg=reg, cfg=cfg)
    xm = B.bench("dxl_wrist", {"servo": "xm430_w350"}, cal, reg=reg, cfg=cfg)
    assert xm.metrics["load_margin"] > xl.metrics["load_margin"]


# ------------------------------------------------------------------ batch-1 bricks (2026-10-14)

SCOOPER = {"protrusion_mm": 5.0, "pad_mm": 4.0, "length_mm": 24.0}   # the edge meets the table first


def test_nail_scoop_cells_follow_the_template(cfg):
    from biogripper.compiler.cad.nail_geometry import nail_scoop_geometry

    gc = cfg["groups"]["tips"]
    p = {"length_mm": 18.0, "protrusion_mm": 4.0, "pad_mm": 3.0, "nail_width_mm": 10.0, "edge_mm": 0.8,
         "wedge_deg": 25, "yield_deg": 0, "width_mm": 16.0, "height_mm": 10.0}
    bed = B._pad_cells("tip_nail_scoop", p, gc)
    g = nail_scoop_geometry(p)
    blade = [c for c in bed["cells"] if c["x"] - 1.0 >= g["x_p"]]
    assert blade and all(c["recess"] == pytest.approx(3.0) for c in blade)     # nail top pad_mm under the face
    assert all(abs(c["y"]) <= 5.0 for c in blade)                               # only over the nail width
    assert min(c["recess"] for c in bed["cells"]) == 0.0                        # the pad face
    assert bed["W"] == pytest.approx(g["Wp"])


def test_nail_scoop_in_the_tips_bench(reg, cal, cfg):
    w = cfg["groups"]["tips"]["fitness_by_family"]["tip_nail_scoop"]
    assert "tip_nail_scoop" in cfg["groups"]["tips"]["scoop"]["families"]
    r = B.bench("tip_nail_scoop", {}, cal, reg=reg, cfg=cfg)
    _check(r, "tip_nail_scoop", cfg)
    m = r.metrics
    assert r.d1 == m["patch_area_mm2"] and r.d2 == m["lateral_to_normal_textured"]
    # the cells term (bench v6: with the pitch hold-off; equal to frac_cells_above_half_mean with it off)
    assert r.fitness == pytest.approx(w["cells"] * m["cells_term"] + w["scoop"] * m["scoop_lift_fraction"]
                                      + w["cost"] * (1 - m["cost_norm"]), abs=1e-5)
    # defaults: protrusion 2 mm over 6.2 mm of TPU and nail back, tan 35 deg = 0.70 > 0.32, so the
    # pad's dorsal corner meets the table first and the cloth is pushed, not lifted
    assert m["scoop_edge_clearance_mm"] < 0 and m["scoop_lift_fraction"] == 0.0
    s = B.bench("tip_nail_scoop", SCOOPER, cal, reg=reg, cfg=cfg)
    _check(s, "tip_nail_scoop", cfg)
    assert s.metrics["scoop_edge_clearance_mm"] > 0


@pytest.mark.xfail(strict=False, reason=(
    "knife-edge scoop run: SCOOPER's lift fraction flips between 0 and 1 as the TPU pad's infill "
    "goes from 8 to 15 % (lifts at 10, 13, 15; not at 8, 9, 11, 12); since the pad is modelled at "
    "the profile's 8 % it does not lift (with the shell-area mass model of 2026-10-20 it lifts again: "
    "the single 1 N press sits on SCOOPER's threshold between 1 and 1.5 N). "
    "docs/decisions/2026-10-20-default-infill.md, docs/research/2026-10-20-mass-model.md"))
def test_nail_scoop_scooper_lifts(reg, cal, cfg):
    r = B.bench("tip_nail_scoop", {}, cal, reg=reg, cfg=cfg)
    s = B.bench("tip_nail_scoop", SCOOPER, cal, reg=reg, cfg=cfg)
    assert s.metrics["scoop_lift_fraction"] > 0.9 and s.metrics["scoop_rise_push_mm"] > 1.0
    assert s.fitness > r.fitness


def test_nail_scoop_robust_measure_does_not_flip_with_pad_infill(reg, cal, cfg, monkeypatch):
    """The scoop run at 10 mm/s over the press ladder 0.5 to 2 N (the candidate default,
    scripts/scoop_robust_candidate.py): SCOOPER lifts at 1.5 and 2 N and not below, at every
    pad infill from 8 to 15 %, where the single 1 N run at 20 mm/s flips."""
    import copy

    from biogripper.grammar import effective

    rc = copy.deepcopy(cfg)
    rc["groups"]["tips"]["scoop"].update(push_steps=1400, press_ladder_n=[0.5, 1.0, 1.5, 2.0])
    sc = rc["groups"]["tips"]["scoop"]
    out = {}
    for infill in (8, 10, 11, 15):
        monkeypatch.setattr(effective, "profile_infill_pct",
                            lambda m, i=infill: float(i) if m == "tpu95a" else 15.0)
        m, start = B.scoop_model("tip_nail_scoop", SCOOPER, reg, cal, rc)
        r = B._scoop_ladder(m, start, sc)
        out[infill] = (r["lift_at_0.5n"], r["lift_at_1n"], round(r["lift_at_1.5n"]), round(r["lift_at_2n"]))
        assert r["scoop"] == pytest.approx(np.mean([r[f"lift_at_{p:g}n"] for p in (0.5, 1, 1.5, 2)]))
    assert set(out.values()) == {(0.0, 0.0, 1, 1)}, out


def test_nail_scoop_cost_takes_each_part_material(reg, cal, cfg):
    from biogripper.compiler.cad.base import load_cad

    parts = B.bench_parts("tip_nail_scoop", {"material": "pla"}, reg, cfg)
    cad = load_cad(reg["tip_nail_scoop"])
    va = {n: (pt.volume, pt.area) for n, pt in cad.parts(parts[0])}
    # each piece at its own material's profile (TPU 95A 8 % and 3 walls, PLA 15 % and 2), its
    # shell from its own surface area
    want = (va[""][0] * cal.density("tpu95a") * B._fill("tpu95a", None, *va[""])
            + va["nail"][0] * cal.density("pla") * B._fill("pla", None, *va["nail"])) * 1e-6
    assert B._fill("tpu95a", None, *va[""]) > B._fill("tpu95a")   # thin pad: more shell than 0.35
    assert B.print_grams("tip_nail_scoop", parts, reg, cal) == pytest.approx(want, rel=1e-6)
    rows = B.cad_part("tip_nail_scoop", parts[0], reg)["pieces"]
    assert {(r["piece"], r["material"]) for r in rows} == {("", "tpu95a"), ("nail", "pla")}


@pytest.mark.parametrize("family", ["wrist_cross_flexure", "wrist_waterbomb"])
def test_passive_wrists_in_the_wrist_bench(family, reg, cal, cfg):
    r = B.bench(family, {}, cal, reg=reg, cfg=cfg)
    _check(r, family, cfg)
    m = r.metrics
    assert m["kind"] == "passive"
    assert r.d1 == pytest.approx(m["lateral_compliance_mm_per_n"]) and r.d2 == m["max_bend_deg"]
    assert m["load_margin"] == pytest.approx(min(1.0, m["moment_available_nm"] / m["moment_needed_nm"]), rel=1e-6)
    assert m["moment_available_nm"] == pytest.approx(m["tilt_stiffness_nm_per_rad"] * np.radians(m["tilt_stop_deg"]))
    assert 0 < r.d2 <= m["tilt_stop_deg"] + 0.1
    assert r.fitness == pytest.approx(0.7 * m["load_margin"] + 0.3 * (1 - m["cost_norm"]), abs=1e-5)
    if family == "wrist_waterbomb":
        law = cal.wrist_axial_law(family)
        assert m["axial_plateau_n"] == pytest.approx(law["plateau_n"]) and m["axial_band_pct"] < 1e-6
    else:
        assert "axial_plateau_n" not in m


def test_passive_wrist_descriptors_move_with_depth_and_stop(reg, cal, cfg):
    """The lateral compliance at the TCP grows with the wrist's depth and with longer blades
    (8 E I / L per pivot), and a wider stop raises the margin and the bend."""
    short = B.bench("wrist_cross_flexure", {"axes": 1, "blade_len_mm": 12.0}, cal, reg=reg, cfg=cfg)
    long_ = B.bench("wrist_cross_flexure", {"axes": 2, "blade_len_mm": 30.0}, cal, reg=reg, cfg=cfg)
    assert short.valid and long_.valid and long_.d1 > short.d1
    narrow = B.bench("wrist_cross_flexure", {"range_deg": 15}, cal, reg=reg, cfg=cfg)
    wide = B.bench("wrist_cross_flexure", {"range_deg": 40}, cal, reg=reg, cfg=cfg)
    assert wide.metrics["load_margin"] > narrow.metrics["load_margin"] and wide.d2 > narrow.d2
