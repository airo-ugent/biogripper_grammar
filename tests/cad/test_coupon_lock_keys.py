"""The `vertebra_e*_lock` coupons predict with the MJCF's joint key rule.

docs/decisions/2026-11-06-segment-bench-noise-floor.md (part B): `predict` gives every joint after
an intervertebral lock the half_round_lock key, through the helper the MJCF builder's segment
loop calls (`build_mjcf.joint_stiffness_key`), so the `_lock` coupons are a held-out check of the
half_round_lock factor, not a fit. The coupons the factor is fitted on are named from the coupon list
(`lock_check`, docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md).
"""

import copy
import re

import mujoco
import pytest

from biogripper.compiler.cad.coupons import (
    HRL_KEY,
    Coupon,
    _bench_seg_design,
    expand,
    lock_check,
    predict,
)
from biogripper.compiler.mjcf.build_mjcf import (
    build_mjcf,
    finger_joint_keys,
    joint_stiffness_key,
)
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import segment_params
from biogripper.grammar.schema import Brick, Lock
from biogripper.sim import bench as B

REG = load_registry()
CAL = CalibParams.load()
HRL = CAL.data["joint_stiffness_law"]["vertebra"]["half_round_lock"]["value"]


@pytest.fixture(scope="module")
def coupons():
    cs, _ = expand(reg=REG)
    return {c.id: c for c in cs}


def _mjcf_stiffness(d) -> list[float]:
    """Joint stiffness of finger 0's hinges as compiled (N m/rad)."""
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, REG, CAL))
    out = []
    for j in range(m.njnt):
        if re.fullmatch(r"f0_j\d+", mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j) or ""):
            out.append(float(m.jnt_stiffness[j]))
    return out


def test_helper_rule():
    hr, fw = {"joint": "half_round_lock"}, {"joint": "full_width"}
    assert joint_stiffness_key("vertebra", fw, 0, set()) == "default"
    assert joint_stiffness_key("vertebra", hr, 0, set()) == "half_round_lock"
    assert joint_stiffness_key("vertebra", fw, 1, {0}) == "half_round_lock"
    assert joint_stiffness_key("vertebra", fw, 0, {0}) == "default"          # the lock sits after joint 0
    assert joint_stiffness_key("rolling_contact", hr, 2, set()) == "default"  # rolling: the lock only
    assert joint_stiffness_key("rolling_contact", {}, 2, {1}) == "half_round_lock"


@pytest.mark.parametrize("k", [1, 2, 3])
def test_lock_coupon_predicts_half_round_lock_after_the_lock(coupons, k):
    c = coupons[f"vertebra_e{k}_lock"]
    # the elite's bench params; a half_round_lock elite's lock variant is built full_width
    # (`_bench_seg_design`: the lock replaces the half-round band), since the 2026-11-09 re-run
    # vertebra_e1 and e3 are half_round_lock elites
    assert c.params.get("joint") in ("full_width", "half_round_lock")
    elite_key = joint_stiffness_key("vertebra", c.params, 0, set())
    p = predict(c, REG, CAL)
    assert "prediction_error" not in p, p.get("prediction_error")
    n = len(p["joint_keys"])
    assert p["joint_keys"] == ["default"] + ["half_round_lock"] * (n - 1)
    ks = p["joint_stiffness_nmm_per_rad_by_joint"]
    assert ks[1] == pytest.approx(HRL * ks[0], rel=1e-3)
    assert p["joint_stiffness_nmm_per_rad_after_lock"] == ks[-1]
    # joint 0 (no lock before it): the default key; for a full_width elite that is the elite's value
    pe = predict(coupons[f"vertebra_e{k}"], REG, CAL)["joint_stiffness_nmm_per_rad"]
    if elite_key == "default":
        assert p["joint_stiffness_nmm_per_rad"] == pe
    else:
        assert p["joint_stiffness_nmm_per_rad"] * HRL == pytest.approx(pe, rel=1e-3)
    assert p["check"] == lock_check(list(coupons.values()), f"vertebra_e{k}") and HRL_KEY in c.note
    assert c.note.endswith(p["check"])
    assert HRL_KEY not in c.fits                            # a check, not a fit (fit_coupons skips it)
    assert p["method"] in ("thread_mass", "ur_press", "tendon_curl")


def test_lock_tip_stiffness_reduces_to_the_elite_at_factor_one(coupons):
    """With the half_round_lock factor at 1 the locked design's rest tip stiffness is the stored
    bench d1 of a full_width elite (same model path as the bench); at the params.yaml factor it is
    higher. A half_round_lock elite's bench d1 already has the factor on every joint; its lock
    variant (joint 0 default, the others half_round_lock) lies between the factor-1 value and it."""
    cal1 = CalibParams(copy.deepcopy(CAL.data), CAL.servo_data)
    cal1.data["joint_stiffness_law"]["vertebra"]["half_round_lock"]["value"] = 1.0
    for k in (1, 2, 3):
        c = coupons[f"vertebra_e{k}_lock"]
        stored = coupons[f"vertebra_e{k}"].prediction["tip_stiffness_n_per_mm"]
        at1 = predict(c, REG, cal1)["tip_stiffness_n_per_mm"]
        now = predict(c, REG, CAL)["tip_stiffness_n_per_mm"]
        if c.params.get("joint") == "half_round_lock":
            assert at1 < now <= stored * (1 + 1e-4)
        else:
            assert at1 == pytest.approx(stored, rel=1e-4)
            assert now > stored


def test_non_lock_coupons_unchanged(coupons):
    """The elite and vertebra_hrl predictions keep their keys (the coupon's own joint) and values."""
    for cid in ("vertebra_e1", "vertebra_e2", "vertebra_e3", "vertebra_hrl_fit", "vertebra_fw_check", "vertebra_hrl_check"):
        if cid not in coupons:   # the archive coupons exist only while the elites lack that role
            continue
        c = coupons[cid]
        key = "half_round_lock" if c.params.get("joint") == "half_round_lock" else "default"
        p = predict(c, REG, CAL)
        assert "joint_keys" not in p and "check" not in p
        bp = B.bench_parts("vertebra", c.params, REG)[0]
        assert p["joint_stiffness_nmm_per_rad"] == pytest.approx(
            round(CAL.segment_stiffness("vertebra", bp, key, c.params), 4))


@pytest.mark.parametrize("lock_after,joint", [((), "full_width"), ((0, 1, 2, 3, 4), "full_width"),
                                              ((1, 3), "full_width"), ((), "half_round_lock"),
                                              ((2,), "half_round_lock")])
def test_mjcf_and_predict_agree_on_a_chain(coupons, lock_after, joint):
    """The keys `finger_joint_keys` gives (predict's rule) are the keys the MJCF compiles: per
    joint, the compiled stiffness minus the return strip's equals the law with that key."""
    d = B.bench_design("vertebra", {**coupons["vertebra_e3"].params, "joint": joint})
    f = d.fingers[0]
    f.locks = [Lock(type="intervertebral", after=j) for j in lock_after]
    ps = segment_params(f, REG)
    keys = finger_joint_keys(f, ps)
    want = [(j - 1) in lock_after or joint == "half_round_lock" for j in range(len(f.segments))]
    assert keys == ["half_round_lock" if w else "default" for w in want]
    no_strip = copy.deepcopy(d)
    no_strip.fingers[0].antagonist = None
    got = _mjcf_stiffness(no_strip)
    law = [CAL.segment_stiffness(s.type, p, k, s.params) / 1000 for s, p, k in zip(f.segments, ps, keys)]
    assert got == pytest.approx(law, rel=1e-6)


def test_lock_design_is_the_coupon_build(coupons):
    """predict builds the same locked design as the coupon CAD (`_bench_seg_design`)."""
    d = _bench_seg_design(coupons["vertebra_e1_lock"], REG)
    assert [lk.after for lk in d.fingers[0].locks] == list(range(len(d.fingers[0].segments) - 1))
    assert all(isinstance(s, Brick) for s in d.fingers[0].segments)


def test_lock_check_text_follows_the_coupon_list(coupons):
    """The text names exactly the coupons that fit or hold out the half_round_lock key, never a
    coupon the selection does not make (it said vertebra_hrl after the 2026-11-09 re-run)."""
    ids = set(coupons)
    for k in (1, 2, 3):
        chk = coupons[f"vertebra_e{k}_lock"].prediction["check"]
        named = set(re.findall(r"vertebra_[a-z0-9_]+", chk))
        assert named <= ids, named - ids
        fit = {c.id for c in coupons.values() if c.fits == HRL_KEY and not c.held_out}
        held = {c.id for c in coupons.values() if c.fits == HRL_KEY and c.held_out}
        assert fit | held <= named
    # synthetic lists: the fitting coupon and the held-out one, the same-geometry flag, none at all
    a = Coupon(id="vertebra_e1", family="vertebra", source="elite", test="press", fits=HRL_KEY)
    b = Coupon(id="vertebra_e3", family="vertebra", source="elite", test="press", fits=HRL_KEY, held_out=True)
    h = Coupon(id="vertebra_hrl", family="vertebra", source="archive", test="press", fits=HRL_KEY)
    t = lock_check([a, b], "vertebra_e1")
    assert "fitted on vertebra_e1; its held-out coupon vertebra_e3" in t and "geometry it was fitted on" in t
    assert "geometry" not in lock_check([a, b], "vertebra_e3")
    assert "fitted on vertebra_hrl" in lock_check([h]) and "vertebra_e1" not in lock_check([h])
    assert "no coupon fits it" in lock_check([])
