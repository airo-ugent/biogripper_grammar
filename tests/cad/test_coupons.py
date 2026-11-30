"""Calibration coupons (plan Task 18): fixtures, expansion, a small build.

Decision docs/decisions/2026-10-20-calibration-coupons.md. Nothing restricted is built or
exported here (a restricted family is skipped by `expand`).
"""

import json
import pathlib

import pytest

from biogripper.compiler.cad import fixtures as F
from biogripper.compiler.cad.coupons import build_coupons, expand, press_method
from biogripper.grammar.bricks import load_registry

REG = load_registry()
TOL = 0.3


@pytest.mark.parametrize("kind", sorted(F.FIXTURES))
@pytest.mark.parametrize("over", [{}, "alt"])
def test_fixture_builds_and_bbox(kind, over):
    alt = {"root_clamp": {"length_mm": 25, "height_mm": 30}, "tip_holder": {"tip_w_mm": 20, "tip_h_mm": 12},
           "scale_link": {"length_mm": 50, "hole_mm": 3.4}, "mass_hanger": {"diameter_mm": 50},
           "wrist_lever": {"arm_mm": 80, "disk_d_mm": 60}, "press_plate": {"disk_d_mm": 70},
           "pin_lever": {"block_w_mm": 12, "block_h_mm": 10, "arm_mm": 30},
           "tensile_strip": {"gauge_mm": 50, "thickness_mm": 3.0}, "clearance_bar": {"width_mm": 24},
           "ridge_plate": {"length_mm": 80, "pitch_mm": 5}}
    p = alt[kind] if over == "alt" else {}
    part = F.FIXTURES[kind]().build(p)
    assert part.is_valid and len(part.solids()) == 1 and part.volume > 0
    bb = part.bounding_box().size
    ex = F.expected_bbox(kind, p)
    if kind == "pin_lever":   # the 8 mm arm may stand above a low block
        ex = (ex[0], ex[1], max(ex[2], 8.0))
    for got, want in zip((bb.X, bb.Y, bb.Z), ex, strict=True):
        assert abs(got - want) <= TOL, (kind, p, (bb.X, bb.Y, bb.Z), ex)


def test_expand_covers_every_archive_family():
    cs, skipped = expand(reg=REG)
    ids = [c.id for c in cs]
    assert len(ids) == len(set(ids))
    by_fam = {}
    for c in cs:
        if c.source == "elite" and not c.id.endswith("_lock"):
            by_fam.setdefault(c.family, []).append(c)
    for fam in ("vertebra", "fin_ray", "flexure", "log_spiral", "jamming_string", "rolling_contact",
                "pad_plain", "pad_scales", "pad_pocket", "pad_bristle", "pad_microspine",
                "tip_nail_scoop", "wrist_cross_flexure", "wrist_buckle_ring",
                "dxl_joint", "dxl_wrist"):
        # up to three coupon cells per family (the archive's calibration elites); an archive with few
        # elites, like jamming_string after the 2026-10-20 re-run, has fewer
        assert 1 <= len(by_fam[fam]) <= 3, fam
        assert sum(c.held_out for c in by_fam[fam]) == (1 if len(by_fam[fam]) >= 2 else 0), fam
    # the extra pieces and the fixed entries
    for cid in ("fx_h04", "fx_h06", "fx_h08", "js_b8", "ratchet_default", "strip_tensile",
                "wipe_pinch", "clearance_pla", "ll_c47_cl05", "cf1_t12", "br_w16",
                "rc_tpu_t12", "ms_rake30_h15", "nail_rigid_pla", "vertebra_e1_lock"):
        assert cid in ids
    # retired bricks (2026-11-14, docs/decisions/2026-11-14-retire-waterbomb-miura.md): their coupons
    # are skipped with the reason; mi_plain_reference too since Raman's tranche-1 answer of 2026-11-17
    # (docs/decisions/2026-11-17-tranche-1-tpu-on-p1s.md)
    skip_ids = {s["id"] for s in skipped}
    for cid in ("wrist_waterbomb_e1", "wrist_waterbomb_e2", "wrist_waterbomb_e3", "wb_default",
                "wb_d225_t3", "wb_crease043", "wb_p3", "mi_default", "mi_petg", "mi_flat_face",
                "mi_soft_hinge", "mi_tread_reference", "mi_plain_reference"):
        assert cid not in ids and cid in skip_ids, cid
    assert not {c.family for c in cs} & {"wrist_waterbomb", "pad_miura"}
    # restricted: never built here
    assert not [c for c in cs if REG.get(c.family) is not None and REG[c.family].restricted]
    # the Dynamixel housings wait for the drawings
    assert {c.group for c in cs if c.family.startswith("dxl_")} == {"hold"}


def test_press_method_threshold():
    assert press_method(0.6) == "ur_press"
    assert press_method(0.01) == "thread_mass"
    assert press_method(0.001) == "tendon_curl"


def test_small_build(tmp_path):
    m = build_coupons(tmp_path, only={"pad_plain_e1", "fx_h06", "strip_tensile", "clearance_tpu95a",
                                      "rc_tpu_t08", "cf1_t12"}, reg=REG)
    assert not m["failed"], m["failed"]
    got = {c["id"]: c for c in m["coupons"]}
    assert set(got) == {"pad_plain_e1", "fx_h06", "strip_tensile", "clearance_tpu95a", "rc_tpu_t08", "cf1_t12"}
    assert got["fx_h06"]["design_id"] and len(got["fx_h06"]["parts"]) >= 8   # root, six flexures, tip, loops
    assert not [n for n in got["fx_h06"]["parts"] if "_spool" in n]
    assert got["strip_tensile"]["prediction"]["modulus_mpa"] == pytest.approx(26.0)
    assert got["cf1_t12"]["prediction"]["tilt_stiffness_nmm_per_rad"] == pytest.approx(921.6, rel=0.01)
    assert got["pad_plain_e1"]["prediction"]["pad_friction"] == pytest.approx(0.6)
    comps = {g: json.loads((tmp_path / g / "compile.json").read_text())["parts"] for g in m["groups"]}
    parts = [p for ps in comps.values() for p in ps]
    names = [p["name"] for p in parts]
    assert len(names) == len(set(names))
    assert {p["material"] for p in parts} <= {"pla", "petg", "tpu95a"}
    assert any(n.startswith("fix_rc_lever_t08") for n in names)
    assert all(not p["restricted"] for p in parts)
    assert all("assets/restricted" not in p["stl"] for p in parts)
    # tranches: tranche 1 has no PETG (the petg finger roots print in PLA), PETG goes to t3
    assert set(comps) <= {"t1", "t2", "t3", "hold"}
    assert {p["material"] for p in comps["t1"]} <= {"pla", "tpu95a"}
    assert {p["material"] for p in comps.get("t3", [])} == {"petg"}
    assert any(n.endswith("f0_root") for n in m["material_overrides"]["parts"])
    assert got["pad_plain_e1"]["group"] == "t1" and got["cf1_t12"]["group"] in ("t3", "t2+t3")


def test_tranche_rules():
    from biogripper.compiler.cad.coupons import (
        TRANCHE1_MATERIALS,
        coupon_material,
        tranche_of,
    )

    cs = {c.id: c for c in expand(reg=REG)[0]}
    t1 = {cid for cid, c in cs.items() if tranche_of(c, tpu_g=0.0) == "t1"}
    for cid in ("vertebra_e1", "vertebra_e3", "flexure_e1", "fin_ray_e1", "pad_plain_e2", "ll_c47_cl05",
                "strip_tensile", "wipe_pinch", "clearance_tpu95a", "pad_bristle_e1", "pad_scales_e3",
                "ratchet_default", "vertebra_hrl_fit", "vertebra_fw_check"):
        if cid in ("vertebra_hrl_fit", "vertebra_fw_check") and cid not in cs:   # archive coupons: conditional
            continue
        assert cid in t1, cid
    for cid in ("vertebra_e1_lock", "cf1_t12", "pad_scales_e1", "log_spiral_e1", "fx_h04", "fx_h06", "fx_h08"):
        assert cid not in t1, cid
    # the material rule on the committed coupons: an archive coupon of a tranche-1 family is in
    # t1 (before the grams rule) exactly when its own material is PLA or TPU 95A
    for c in cs.values():
        if c.family in ("vertebra", "fin_ray", "flexure") and c.source in ("elite", "archive") \
                and not c.id.endswith("_lock"):
            assert (tranche_of(c, tpu_g=0.0) == "t1") == (coupon_material(c, REG) in TRANCHE1_MATERIALS), c.id
    assert tranche_of(cs["dxl_joint_e1"]) == "hold"
    # the grams rule with the built parts (tpu_grams): the committed fin ray coupons
    from biogripper.compiler.cad.coupons import TRANCHE1_MAX_TPU_G, tpu_grams

    for cid in ("fin_ray_e1", "fin_ray_e3"):
        c = cs[cid]
        if coupon_material(c, REG) in TRANCHE1_MATERIALS:
            g = tpu_grams(c, REG)
            assert g > 0 and not c.parts                               # c itself is not built
            assert tranche_of(c, reg=REG) == ("t2" if g >= TRANCHE1_MAX_TPU_G else "t1"), (cid, g)


def test_tranche_by_rule_not_by_id():
    """docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md: material outside tranche 1,
    or TPU 95A grams at TRANCHE1_MAX_TPU_G (42 g) or more, defers an archive coupon; the fixed
    flexure hinges stay deferred by id; other extras keep their tranche."""
    from biogripper.compiler.cad.coupons import TRANCHE1_MAX_TPU_G, Coupon, tranche_of

    def el(cid, fam, mat, src="elite"):
        return Coupon(id=cid, family=fam, source=src, test="press", params={"material": mat})

    assert TRANCHE1_MAX_TPU_G == 42.0
    assert tranche_of(el("fin_ray_e2", "fin_ray", "tpu95a"), tpu_g=41.9) == "t1"    # the id no longer matters
    assert tranche_of(el("fin_ray_e2", "fin_ray", "tpu95a"), tpu_g=42.0) == "t2"
    assert tranche_of(el("fin_ray_e3", "fin_ray", "tpu95a"), tpu_g=44.0) == "t2"
    assert tranche_of(el("vertebra_e2", "vertebra", "pla"), tpu_g=6.1) == "t1"
    assert tranche_of(el("vertebra_e1", "vertebra", "petg"), tpu_g=0.0) == "t2"
    assert tranche_of(el("vertebra_fw_check", "vertebra", "petg", "archive"), tpu_g=0.0) == "t2"
    # no material parameter: the brick YAML default (vertebra: tpu95a)
    assert tranche_of(Coupon(id="v", family="vertebra", source="elite", test="press"), tpu_g=1.0) == "t1"
    # extras and fixed entries are not judged by the rule
    assert tranche_of(Coupon(id="fx_h06", family="flexure", source="extra", test="press",
                             params={"material": "tpu95a"}), tpu_g=0.0) == "t2"
    assert tranche_of(Coupon(id="clearance_petg", family="interface", source="extra", test="clearance",
                             params={"material": "petg"})) == "t1"   # its PETG bar goes to t3 by part


# --------------------------------------------------------------------------- vertebra_hrl
# docs/decisions/2026-11-05-vertebra-half-round-lock-coupon.md


def _hrl_archive(tmp_path, rows, elite_joint="full_width"):
    """A bricks dir with the real vertebra elites.yaml (joint of e1 set to `elite_joint`) and an
    archive.parquet of `rows` (cell, fitness, eval, material, joint[, tag]); a tag goes into the
    row's params, for a stubbed `key_doubling_response`."""
    import pathlib

    import pandas as pd
    import yaml

    src = yaml.safe_load(pathlib.Path("experiments/bricks/vertebra/elites.yaml").read_text())
    src["calibration_elites"][0]["params"]["joint"] = elite_joint
    for e in src["calibration_elites"][1:]:   # only e1 may carry the joint (bench v9 archive: e1 and e3 do)
        e["params"]["joint"] = "full_width"
    d = tmp_path / "vertebra"
    d.mkdir(parents=True)
    (d / "elites.yaml").write_text(yaml.safe_dump(src))
    base = dict(src["calibration_elites"][1]["params"])
    recs = []
    for row in rows:
        c, f, e, m, j = row[:5]
        extra = {"tag": row[5]} if len(row) > 5 else {}
        recs.append({"cell_d1": c[0], "cell_d2": c[1], "d1": 0.01, "d2": 90.0, "fitness": f, "eval": e,
                     "params": json.dumps({**base, "material": m, "joint": j, **extra})})
    if recs:
        pd.DataFrame(recs).to_parquet(d / "archive.parquet", index=False)
    return tmp_path


def _stub_response(monkeypatch, table):
    """key_doubling_response from a table: by the params' tag, else by (material, joint)."""
    from biogripper.compiler.cad import coupons as C

    def fake(params, key="half_round_lock", reg=None, cal=None):
        if "tag" in params:
            return table[params["tag"]]
        return table[(params.get("material", "tpu95a"), params.get("joint"))]

    monkeypatch.setattr(C, "key_doubling_response", fake)


def test_hrl_coupon_from_committed_archive():
    """Bench v9 archive, revised lock-key rule (orchestrator 2026-11-10): candidates in the
    half_round_lock elites' majority material; the fit is the most responsive candidate, coupon or
    archive; the check the most responsive other coupon at 5 % or more."""
    from collections import Counter

    import pandas as pd

    from biogripper.compiler.cad.coupons import (
        HRL_KEY,
        LOCK_RESPONSE_MIN_PCT,
        key_doubling_response,
        tranche_of,
    )

    cs, skipped = expand(reg=REG)
    by = {c.id: c for c in cs}
    df = pd.read_parquet("experiments/bricks/vertebra/archive.parquet")
    ps = [json.loads(p) for p in df["params"]]
    hrl = [(p, (int(a), int(b))) for p, a, b in zip(ps, df["cell_d1"], df["cell_d2"]) if p["joint"] == "half_round_lock"]
    (mat, n), (_, n2) = Counter(p["material"] for p, _ in hrl).most_common(2)
    assert n > n2 and mat == "tpu95a"
    resp = {cell: key_doubling_response(p, "half_round_lock", REG) for p, cell in hrl if p["material"] == mat}
    best = max(resp, key=resp.get)
    fit = [c for c in cs if c.fits == HRL_KEY and not c.held_out]
    chk = [c for c in cs if c.fits == HRL_KEY and c.held_out]
    assert len(fit) == 1 and len(chk) == 1
    assert tuple(fit[0].prediction["cell"]) == best
    assert chk[0].prediction["doubling_response_pct"] >= LOCK_RESPONSE_MIN_PCT
    # every key coupon in the majority material, none from another material (no PLA (7,0))
    for c in fit + chk:
        assert c.params["material"] == mat
    if fit[0].source == "archive":
        assert fit[0].id == "vertebra_hrl_fit" and tranche_of(fit[0]) == "t1"
        assert not [s for s in skipped if s["id"] == "vertebra_hrl_fit"]
    # the half_round_lock elites that neither fit nor check fit no key and are not held out
    for c in cs:
        if c.source == "elite" and c.family == "vertebra" and not c.id.endswith("_lock") \
                and c.params.get("joint") == "half_round_lock" and c not in fit + chk:
            assert c.fits.startswith("none: not a fitting or check coupon") and not c.held_out
    for c in cs:   # the _lock variants follow their elite
        if c.family == "vertebra" and c.id.endswith("_lock"):
            assert c.held_out == by[c.id[: -len("_lock")]].held_out


def test_hrl_coupon_no_duplicate_when_an_elite_has_the_joint(tmp_path, monkeypatch):
    from biogripper.compiler.cad.coupons import HRL_KEY

    _stub_response(monkeypatch, {("tpu95a", "half_round_lock"): 30.0, "a": 10.0})
    bd = _hrl_archive(tmp_path, [((5, 2), 0.8, 3, "tpu95a", "half_round_lock", "a")], elite_joint="half_round_lock")
    cs, skipped = expand(bricks_dir=bd, reg=REG)
    assert "vertebra_hrl_fit" not in {c.id for c in cs}
    # e1 is the more responsive and fits the key; the archive row is its held-out check
    assert [c.id for c in cs if c.fits == HRL_KEY and not c.held_out] == ["vertebra_e1"]
    assert [c.id for c in cs if c.fits == HRL_KEY and c.held_out] == ["vertebra_hrl_check"]
    (s,) = [s for s in skipped if s["id"] == "vertebra_hrl_fit"]
    assert "vertebra_e1" in s["reason"] and "not needed" in s["reason"]


def test_hrl_coupon_skipped_without_half_round_lock_elites(tmp_path):
    bd = _hrl_archive(tmp_path, [((5, 2), 0.8, 3, "tpu95a", "full_width")])
    cs, skipped = expand(bricks_dir=bd, reg=REG)
    assert "vertebra_hrl_fit" not in {c.id for c in cs}
    (s,) = [s for s in skipped if s["id"] == "vertebra_hrl_fit"]
    assert "no half_round_lock elite in" in s["reason"] and "default-law" in s["reason"]


def test_hrl_coupon_choice_is_deterministic(tmp_path):
    from biogripper.compiler.cad.coupons import half_round_lock_coupon

    rows = [((5, 2), 0.90, 7, "petg", "half_round_lock"),      # best, but PETG: tranche 3
            ((3, 3), 0.70, 9, "tpu95a", "half_round_lock"),
            ((2, 3), 0.70, 4, "pla", "half_round_lock"),       # tie on fitness: lower eval wins
            ((1, 1), 0.99, 1, "tpu95a", "full_width")]
    bd = _hrl_archive(tmp_path, rows)
    c, skip = half_round_lock_coupon([], bd)
    assert skip is None and c.prediction["cell"] == [2, 3] and c.params["material"] == "pla"
    # only PETG half_round_lock elites: the best of them (its segments then print in t3)
    bd2 = _hrl_archive(tmp_path / "petg", [rows[0], ((4, 2), 0.95, 2, "petg", "half_round_lock")])
    c2, _ = half_round_lock_coupon([], bd2)
    assert c2.prediction["cell"] == [4, 2] and "PETG" in c2.note


# --------------------------------------------------------------------------- per-key fit and check
# docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md: every MJCF joint key of the
# vertebra gets a fitting coupon and a held-out check, from the archive when the elites lack one


def test_vertebra_keys_follow_the_mjcf_rule():
    from biogripper.compiler.cad.coupons import vertebra_joint_keys

    keys = vertebra_joint_keys(REG)
    assert keys == {"default": ["full_width", "rectangular", "round"], "half_round_lock": ["half_round_lock"]}


def test_heldout_check_added_when_missing(tmp_path, monkeypatch):
    from biogripper.compiler.cad.coupons import HRL_KEY

    _stub_response(monkeypatch, {("tpu95a", "half_round_lock"): 30.0, "p": 50.0, "t": 10.0})
    rows = [((4, 4), 0.95, 5, "petg", "half_round_lock", "p"),     # most responsive, but PETG
            ((5, 2), 0.80, 3, "tpu95a", "half_round_lock", "t"),
            ((5, 3), 0.99, 2, "tpu95a", "full_width")]
    bd = _hrl_archive(tmp_path, rows, elite_joint="half_round_lock")   # e1 fits the key, no check
    cs, _ = expand(bricks_dir=bd, reg=REG)
    by = {c.id: c for c in cs}
    c = by["vertebra_hrl_check"]
    assert c.held_out and c.fits == HRL_KEY and c.source == "archive" and c.test == "press"
    assert c.prediction["cell"] == [5, 2] and c.params["joint"] == "half_round_lock"
    assert "held-out check" in c.note
    assert [x.id for x in cs if x.fits == HRL_KEY and not x.held_out] == ["vertebra_e1"]
    assert "vertebra_hrl_fit" not in by and "vertebra_fw_check" not in by and "vertebra_fw" not in by
    # the lock coupons' text names the new check
    assert "vertebra_hrl_check" in by["vertebra_e2_lock"].prediction["check"]


def test_heldout_check_not_added_when_present(tmp_path, monkeypatch):
    from biogripper.compiler.cad.coupons import HRL_KEY

    _stub_response(monkeypatch, {"a": 8.0, "b": 12.0})
    bd = _hrl_archive(tmp_path, [((5, 2), 0.8, 3, "tpu95a", "full_width"),
                                 ((5, 3), 0.7, 4, "tpu95a", "half_round_lock", "a"),
                                 ((5, 4), 0.6, 6, "pla", "half_round_lock", "b")])
    cs, skipped = expand(bricks_dir=bd, reg=REG)
    ids = {c.id for c in cs}
    # all three elites full_width: e1, e2 fit the factor, the medoid is its check; nothing added
    assert not ids & {"vertebra_fw", "vertebra_fw_check"}
    reasons = {s["id"]: s["reason"] for s in skipped}
    assert "not needed" in reasons["vertebra_fw"] and "not needed" in reasons["vertebra_fw_check"]
    # the half_round_lock key had neither; one TPU and one PLA elite: no majority, both candidates;
    # the fit the more responsive (PLA, 12 %), the check the other (8 %)
    hrl = {c.id: c for c in cs if c.fits == HRL_KEY}
    assert set(hrl) == {"vertebra_hrl_fit", "vertebra_hrl_check"}
    f, k = hrl["vertebra_hrl_fit"], hrl["vertebra_hrl_check"]
    assert not f.held_out and k.held_out
    assert f.prediction["cell"] == [5, 4] and k.prediction["cell"] == [5, 3]
    assert "no majority material" in f.note


def test_heldout_check_skipped_without_candidate(tmp_path):
    # e1 half_round_lock; the archive's only half_round_lock row is e1's own cell: no candidate
    import yaml

    src = yaml.safe_load(pathlib.Path("experiments/bricks/vertebra/elites.yaml").read_text())
    c1 = tuple(src["calibration_elites"][0]["cell"])
    bd = _hrl_archive(tmp_path, [(c1, 0.9, 1, "tpu95a", "half_round_lock")], elite_joint="half_round_lock")
    cs, skipped = expand(bricks_dir=bd, reg=REG)
    assert "vertebra_hrl_check" not in {c.id for c in cs}
    (s,) = [s for s in skipped if s["id"] == "vertebra_hrl_check"]
    assert "no half_round_lock elite in TPU 95A that is not already a coupon" in s["reason"]
    assert "has no held-out check" in s["reason"]
    # no archive at all
    import shutil

    (bd / "vertebra" / "archive.parquet").unlink()
    _, skipped = expand(bricks_dir=bd, reg=REG)
    (s,) = [s for s in skipped if s["id"] == "vertebra_hrl_check"]
    assert s["reason"].startswith("no vertebra archive")
    shutil.rmtree(bd)


def test_every_vertebra_key_has_fit_and_check_or_a_reason():
    """The committed archives: per MJCF joint key, a fitting coupon and a held-out one, or a skip
    entry saying why; since bench v9 the factor's check is the added vertebra_fw_check."""
    from biogripper.compiler.cad.coupons import (
        VERTEBRA_KEY_LABEL,
        _vertebra_key_target,
        vertebra_joint_keys,
    )

    cs, skipped = expand(reg=REG)
    sk = {s["id"]: s["reason"] for s in skipped}
    for key in vertebra_joint_keys(REG):
        t = _vertebra_key_target(key)
        for held, sfx in ((False, ""), (True, "_check")):
            have = [c for c in cs if c.fits == t and c.held_out == held and not c.id.endswith("_lock")]
            cid = f"vertebra_{VERTEBRA_KEY_LABEL[key]}{sfx}"
            assert have or cid in sk, (key, held)
            assert len([c for c in have if c.source == "archive"]) <= 1
            if cid in sk:
                assert ("not needed" in sk[cid]) == bool(have)
    # no added coupon duplicates an elite's parameters
    vs = [json.dumps(c.params, sort_keys=True) for c in cs if c.family == "vertebra" and not c.id.endswith("_lock")]
    assert len(vs) == len(set(vs))


def test_hrl_coupon_builds_in_tranche_1(tmp_path):
    from biogripper.compiler.cad.coupons import expand as expand_
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.sim.bench import bench_parts
    if "vertebra_hrl_fit" not in {c.id for c in expand_(reg=REG)[0]}:
        pytest.skip("a calibration elite fits the half_round_lock key: no vertebra_hrl_fit")
    m = build_coupons(tmp_path, only={"vertebra_hrl_fit"}, reg=REG)
    assert not m["failed"], m["failed"]
    (c,) = m["coupons"]
    assert c["group"] == "t1" and c["design_id"] and len(c["parts"]) >= 8
    t1 = json.loads((tmp_path / "t1" / "compile.json").read_text())["parts"]
    assert {p["material"] for p in t1} <= {"pla", "tpu95a"}
    # the prediction uses the half_round_lock key: 1.5 x the default law (params.yaml)
    cal = CalibParams.load()
    p = bench_parts("vertebra", c["params"], REG)[0]
    k_def = cal.segment_stiffness("vertebra", p, "default", c["params"])
    assert c["prediction"]["joint_stiffness_nmm_per_rad"] == pytest.approx(
        k_def * cal.data["joint_stiffness_law"]["vertebra"]["half_round_lock"]["value"], rel=1e-3)
    assert c["prediction"]["method"] in ("thread_mass", "ur_press", "tendon_curl")


@pytest.mark.parametrize("kind", sorted(F.FIXTURES))
def test_fixture_mesh_watertight(kind, tmp_path):
    import trimesh

    from biogripper.compiler.cad.base import export_part

    stl, _ = export_part(F.FIXTURES[kind]().build({}), kind, tmp_path)
    assert trimesh.load(stl, force="mesh").is_watertight


# --------------------------------------------------------------------------- ties within the noise
# docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md (bench v9 entry, Open 6)


def test_tie_notes_follow_the_noise_floor_file():
    import csv

    from biogripper.compiler.cad.coupons import NOISE_RANKS

    cs = {c.id: c for c in expand(reg=REG)[0]}
    want = set()
    for r in csv.DictReader(NOISE_RANKS.read_text().splitlines()):
        if r["supported_measured"] == "0":
            cid = r["a"].split()[0]
            if cid in cs and abs(float(r["stored_a"]) - _fitness(cs[cid])) <= 1e-5:
                want.add(cid)
    got = {cid for cid, c in cs.items() if "tie within the measured noise" in c.note}
    assert got == want
    for cid in got:
        assert str(NOISE_RANKS) in cs[cid].note and "kept for determinism" in cs[cid].note


def _fitness(c):
    import yaml

    d = yaml.safe_load(pathlib.Path(f"experiments/bricks/{c.family}/elites.yaml").read_text())
    k = int(c.id.rsplit("_e", 1)[1]) - 1
    return float(d["calibration_elites"][k]["fitness"])


def test_tie_note_not_applied_to_another_elite(tmp_path):
    """A noise-floor row names the elite by family, eval and stored fitness: an archive re-run that
    reuses the eval index for another elite gets no note; no file, no notes."""
    from biogripper.compiler.cad.coupons import NOISE_RANKS, elite_coupons

    base = {c.id: c.note for c in elite_coupons(reg=REG)}
    assert "tie within" in base["fin_ray_e1"]
    import csv

    rows = list(csv.DictReader(NOISE_RANKS.read_text().splitlines()))
    bad = tmp_path / "ranks.csv"
    with open(bad, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({**r, "stored_a": str(float(r["stored_a"]) + 0.01)})
    assert not [c for c in elite_coupons(reg=REG, noise_ranks=bad) if "tie within" in c.note]
    assert not [c for c in elite_coupons(reg=REG, noise_ranks=tmp_path / "none.csv") if "tie within" in c.note]


# --------------------------------------------------------------------------- plate pass v9 rules
# docs/decisions/2026-11-10-coupon-plate-pass-v9.md (orchestrator decisions 1 and 3)


def test_fw_check_is_the_farthest_cell_from_its_fit(tmp_path):
    """The default key's held-out check: among default-key elites in PLA or TPU 95A that are not
    coupons, the farthest in descriptor cells from the fitting coupon; ties by fitness, then cell."""
    import yaml

    src = yaml.safe_load(pathlib.Path("experiments/bricks/vertebra/elites.yaml").read_text())
    fit = tuple(src["calibration_elites"][1]["cell"])        # e2 fits the factor (e1, e3 locks)
    far = (fit[0] - 4 if fit[0] >= 4 else fit[0] + 4, fit[1] + 4)
    rows = [((fit[0], fit[1] + 1), 0.99, 1, "pla", "full_width"),          # best, next door
            (far, 0.40, 9, "tpu95a", "round"),                             # farthest
            ((far[0], far[1] - 4), 0.50, 2, "tpu95a", "rectangular"),       # nearer
            ((far[0] + 1, far[1] + 5), 0.95, 3, "petg", "full_width"),      # farther, PETG
            ((3, 2), 0.7, 4, "tpu95a", "half_round_lock")]
    bd = _hrl_archive(tmp_path, rows, elite_joint="half_round_lock")
    import yaml as _y

    el = _y.safe_load((bd / "vertebra" / "elites.yaml").read_text())
    el["calibration_elites"][2]["params"]["joint"] = "half_round_lock"     # e3 (medoid) a lock elite too
    (bd / "vertebra" / "elites.yaml").write_text(_y.safe_dump(el))
    by = {c.id: c for c in expand(bricks_dir=bd, reg=REG)[0]}
    c = by["vertebra_fw_check"]
    assert c.held_out and c.fits == "joint_stiffness_law.vertebra.factor" and c.source == "archive"
    assert tuple(c.prediction["cell"]) == far and "farthest in descriptor cells" in c.note
    # a tie on distance: the higher fitness, then the lower cell
    from biogripper.compiler.cad.coupons import Coupon, vertebra_key_coupons

    e2 = Coupon(id="vertebra_e2", family="vertebra", source="elite", test="press",
                params={"joint": "full_width", "x": 1}, fits="joint_stiffness_law.vertebra.factor",
                prediction={"cell": [4, 4]})
    tie = [((0, 4), 0.5, 1, "pla", "full_width"), ((8, 4), 0.6, 2, "pla", "full_width"),
           ((4, 0), 0.6, 3, "pla", "full_width")]
    bd2 = _hrl_archive(tmp_path / "tie", tie)
    added, _ = vertebra_key_coupons([e2], bd2, REG)
    (chk,) = [a for a in added if a.id == "vertebra_fw_check"]
    assert chk.prediction["cell"] == [4, 0]          # 0.6 beats 0.5; (4,0) before (8,4)


def test_lock_key_rule_material_fit_and_check(tmp_path, monkeypatch):
    """Revised lock-key rule (orchestrator 2026-11-10): candidates in the joint's majority material;
    the fit is the most responsive candidate, coupon or archive; the check the most responsive other
    coupon at 5 % or more, else the next archive candidate at 5 % or more, else the other coupon
    kept with a note; the remaining coupons fit no key. Responses stubbed per tag."""
    from biogripper.compiler.cad import coupons as C

    assert C.LOCK_RESPONSE_MIN_PCT == 5.0
    resp = {}
    _stub_response(monkeypatch, resp)

    def coupon(cid, tag, cell, held, mat="tpu95a"):
        return C.Coupon(id=cid, family="vertebra", source="elite", test="press",
                        params={"joint": "half_round_lock", "tag": tag, "material": mat}, held_out=held,
                        fits=C.HRL_KEY, prediction={"cell": list(cell)}, note="")

    rows = [((7, 0), 0.19, 5, "pla", "half_round_lock", "a70"),       # most responsive, minority PLA
            ((4, 1), 0.75, 6, "tpu95a", "half_round_lock", "a41"),
            ((2, 5), 0.88, 8, "tpu95a", "half_round_lock", "a25"),
            ((5, 5), 0.90, 7, "petg", "half_round_lock", "a55")]
    bd = _hrl_archive(tmp_path, rows)
    resp.update(e1=1.8, e3=9.9, a70=97.6, a41=20.2, a25=7.0, a55=300.0)

    # today's case: fit from the archive (4,1), check e3, e1 fits nothing, the PLA (7,0) and the
    # PETG row are outside the TPU 95A majority
    e1, e3 = coupon("vertebra_e1", "e1", (1, 5), True), coupon("vertebra_e3", "e3", (3, 2), False)
    added, skips = C.vertebra_key_coupons([e1, e3], bd, REG)
    (fit,) = [a for a in added if a.id == "vertebra_hrl_fit"]
    assert not fit.held_out and fit.fits == C.HRL_KEY and fit.prediction["cell"] == [4, 1]
    assert fit.prediction["doubling_response_pct"] == 20.2 and "majority material" in fit.note
    assert e3.held_out and e3.fits == C.HRL_KEY
    assert not e1.held_out and e1.fits.startswith("none: not a fitting or check coupon")
    assert not [a for a in added if a.id == "vertebra_hrl_check"]
    assert "not needed: vertebra_e3" in next(s["reason"] for s in skips if s["id"] == "vertebra_hrl_check")
    assert C.lock_check([e1, e3, fit]).startswith(f"held-out check of {C.HRL_KEY} (fitted on vertebra_hrl_fit; "
                                                  "its held-out coupon vertebra_e3)")

    # a coupon more responsive than every archive candidate fits; the other coupon checks at 5 %+
    resp.update(e1=5.0, e3=25.0)
    e1, e3 = coupon("vertebra_e1", "e1", (1, 5), True), coupon("vertebra_e3", "e3", (3, 2), True)
    added, _ = C.vertebra_key_coupons([e1, e3], bd, REG)
    assert not added and not e3.held_out and e1.held_out and e1.fits == C.HRL_KEY

    # the other coupon under 5 %: the next archive candidate at 5 %+ checks, the coupon fits nothing
    resp.update(e1=1.8, e3=25.0)
    e1, e3 = coupon("vertebra_e1", "e1", (1, 5), True), coupon("vertebra_e3", "e3", (3, 2), False)
    added, _ = C.vertebra_key_coupons([e1, e3], bd, REG)
    (chk,) = added
    assert chk.id == "vertebra_hrl_check" and chk.held_out and chk.prediction["cell"] == [4, 1]
    assert not e3.held_out and e3.fits == C.HRL_KEY and e1.fits.startswith("none:") and not e1.held_out

    # nothing reaches 5 % besides the fit: the other coupon stays the check, flagged
    resp.update(e1=1.8, e3=25.0, a41=3.0, a25=2.0)
    e1, e3 = coupon("vertebra_e1", "e1", (1, 5), True), coupon("vertebra_e3", "e3", (3, 2), False)
    added, _ = C.vertebra_key_coupons([e1, e3], bd, REG)
    assert not added and e1.held_out and e1.fits == C.HRL_KEY and "weak check" in e1.note

    # a coupon outside the majority material is no candidate and fits nothing
    resp.update(e1=1.8, e3=9.9, a41=20.2, a25=7.0, pl=60.0)
    e1, e3 = coupon("vertebra_e1", "e1", (1, 5), True), coupon("vertebra_e3", "e3", (3, 2), False)
    pl = coupon("vertebra_e2", "pl", (6, 0), False, mat="pla")
    added, _ = C.vertebra_key_coupons([e1, e3, pl], bd, REG)
    assert pl.fits.startswith("none:") and "outside the key's candidate material TPU 95A" in pl.fits
    assert [a.prediction["cell"] for a in added] == [[4, 1]] and e3.held_out


def test_lock_key_materials_majority_and_tie():
    from biogripper.compiler.cad.coupons import TRANCHE1_MATERIALS, lock_key_materials

    def r(m, j="half_round_lock"):
        return {"params": {"material": m}, "joint": j}

    assert lock_key_materials([r("tpu95a"), r("tpu95a"), r("pla"), r("pla", "round")], ["half_round_lock"])[0] == ("tpu95a",)
    mats, why = lock_key_materials([r("tpu95a"), r("pla")], ["half_round_lock"])
    assert mats == TRANCHE1_MATERIALS and "no majority" in why
    mats, why = lock_key_materials([r("pla", "round")], ["half_round_lock"])
    assert mats == TRANCHE1_MATERIALS and "no archive elite" in why
