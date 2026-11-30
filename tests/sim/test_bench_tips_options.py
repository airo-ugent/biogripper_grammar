"""Tips bench options for question 21 (2026-10-20): stall detection with the d2 cap and the
elite flag, the minimum contact-area condition and the pitch-hinge hold-off. bench.yaml version 6
(2026-10-23, docs/decisions/2026-10-23-bench-v6-tips.md) turns the stall cap and the hold-off on;
`_v5` turns every option off again, which reproduces the version-5 numbers."""

import copy

import numpy as np
import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.search.brick_qd import BrickArchive, _elite_doc, elite_flags, frozen_params, pick_calibration_elites
from biogripper.sim import bench as B

# a committed pad_bristle elite (cell (3, 7), seed 6001) that locks on the ridge grid
BRISTLE_STALL = {"material": "tpu95a", "length_mm": 30.0, "bristle_pitch_mm": 2.197, "bristle_h_mm": 7,
                 "bristle_d_mm": 0.896}
SHORT = {"length_mm": 8.0, "material": "tpu95a"}   # pad_plain's best elite: tips onto its distal edge


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


@pytest.fixture(scope="module")
def cfg():
    return B.load_bench_config()


def _with(cfg, **opts):
    c = copy.deepcopy(cfg)
    op = c["groups"]["tips"]["options"]
    for k, v in opts.items():
        op[k] = {**op[k], **v} if isinstance(v, dict) else v
    return c


def _v5(cfg):
    """bench.yaml with the question-21 options off: the version-5 tips bench."""
    c = copy.deepcopy(cfg)
    op = c["groups"]["tips"]["options"]
    op["stall"] = {**op["stall"], "enabled": False}
    op["pitch_hold_off"] = {**op["pitch_hold_off"], "enabled": False}
    op["min_contact_fraction"] = None
    op["pitch_lock_exempt"] = {"enabled": False}
    op["bistable_leaf_travel"] = "pad_plus_rise"
    return c


def test_version_6_has_the_stall_cap_and_the_hold_off_on(cfg):
    """Prereg item 21 (decided by silence 2026-10-23): stall cap (travel 0.5 of 50 mm, ratio 2.0) and
    hold-off (2 deg) on, no minimum contact fraction, tip_bistable locked with the inversion travel and
    its material frozen. Version 7 (2026-10-26) added tip_corner_scraper, version 8 (2026-11-04) froze the
    pad materials and version 9 (2026-11-09) changed the segment bench only; all left these options as they are."""
    assert cfg["version"] in (6, 7, 8, 9)
    op = cfg["groups"]["tips"]["options"]
    assert op["stall"] == {"enabled": True, "travel_fraction": 0.5, "ratio_cap": 2.0}
    assert op["pitch_hold_off"] == {"enabled": True, "stop_margin_deg": 2.0}
    assert op["min_contact_fraction"] is None
    assert op["pitch_lock_exempt"] == {"enabled": True} and op["bistable_leaf_travel"] == "inversion"
    assert frozen_params("tip_bistable", cfg) == ["material"]
    for fam in ("pad_scales", "pad_pocket"):   # version 8, prereg item 27
        assert frozen_params(fam, cfg) == ["material"]


def _fake_archive(pts):
    """A pad_plain archive with elites at `pts`: (cell, fitness, stalled)."""
    arc = BrickArchive("pad_plain")
    for k, (cell, fit, stalled) in enumerate(pts):
        arc.grid.add(np.zeros((1, arc.space.dim)), objective=np.array([fit]),
                     measures=np.array([[cell[0] + 0.5, cell[1] + 0.5]]))   # grid in bin coordinates
        arc._meta[cell] = {"params": {}, "d1": 0.0, "d2": 0.0, "fitness": fit, "eval": k,
                           "metrics": {"stalled": stalled}}
    return arc


def test_a_stalled_elite_is_never_a_coupon():
    # the best elite stalls: it is dropped, the 0.7 ratio runs against the best unflagged (0.8)
    arc = _fake_archive([((0, 7), 1.0, True), ((1, 1), 0.8, False), ((7, 0), 0.6, False),
                         ((4, 4), 0.55, False), ((7, 7), 0.9, True)])
    el = pick_calibration_elites(arc, k=3)
    assert [tuple(e["cell"]) for e in el] == [(1, 1), (7, 0)]          # 0.55 < 0.7 x 0.8
    assert not any(elite_flags(e) for e in el)
    # an archive of stalled elites only gives no coupon
    assert pick_calibration_elites(_fake_archive([((0, 7), 1.0, True)]), k=3) == []


def test_stall_rule():
    gc = {"drag_mm": 50.0, "options": {"stall": {"travel_fraction": 0.5, "ratio_cap": 2.0}}}
    assert B.stall_of({"carriage_travel_mm": 6.0, "ratio": 0.6}, gc)        # carriage held back
    assert B.stall_of({"carriage_travel_mm": 46.5, "ratio": 17.3}, gc)      # ratio above the cap
    assert not B.stall_of({"carriage_travel_mm": 46.5, "ratio": 0.62}, gc)


def test_stall_caps_d2_and_flags_the_elite(reg, cal, cfg):
    off = B.bench("pad_bristle", BRISTLE_STALL, cal, reg=reg, cfg=_v5(cfg))
    assert off.valid and off.metrics["stalled"] is True
    assert off.d2 > 2.0 and off.metrics["carriage_travel_textured_mm"] < 25.0
    on = B.bench("pad_bristle", BRISTLE_STALL, cal, reg=reg, cfg=_with(_v5(cfg), stall={"enabled": True}))
    v6 = B.bench("pad_bristle", BRISTLE_STALL, cal, reg=reg, cfg=cfg)      # the committed bench caps it too
    assert v6.d2 == pytest.approx(2.0) and v6.metrics["stalled"] is True
    assert on.d2 == pytest.approx(2.0) and on.fitness == pytest.approx(off.fitness)
    assert on.metrics["lateral_to_normal_textured"] == pytest.approx(off.d2)   # the raw ratio stays a metric
    e = {"cell": (3, 7), "fitness": on.fitness, "d1": on.d1, "d2": on.d2, "params": BRISTLE_STALL,
         "metrics": on.metrics}
    assert elite_flags(e) == ["stalled"] and _elite_doc(e)["flags"] == ["stalled"]
    a = BrickArchive("pad_bristle", reg=reg, cfg=cfg)
    a.add(a.space.encode(BRISTLE_STALL), BRISTLE_STALL, on, 0, 0)
    assert a.summary()["n_flagged_stalled"] == 1


def test_tread_pair_reports_the_lock(reg, cal, cfg):
    m = B.bench("pad_tread", {"pattern": "ridge", "pitch_mm": 4.0, "direction_deg": 90}, cal, reg=reg, cfg=cfg).metrics
    assert m["stalled_ridges_across"] is True and m["stalled_ridges_along"] is False


def test_cells_term_gates():
    run = {"steps": {"frac_mean": np.array([1.0, 1.0, 0.5, 0.5]), "loaded": np.array([0.2, 0.2, 0.3, 0.3]),
                     "on_stop": np.array([1.0, 0.0, 0.0, 0.0])}}
    assert B.cells_term(run, None, False) == pytest.approx(0.75)
    assert B.cells_term(run, 0.25, False) == pytest.approx(0.75)    # mean loaded 0.25 meets f = 0.25
    assert B.cells_term(run, 0.3, False) == 0.0
    assert B.cells_term(run, None, True) == pytest.approx(0.5)      # the step on the stop counts zero


def test_short_pad_loses_its_term_with_the_hold_off(reg, cal, cfg):
    v5 = B.bench("pad_plain", SHORT, cal, reg=reg, cfg=_v5(cfg))
    assert v5.fitness == pytest.approx(0.949938, abs=1e-6)            # the committed best elite under the fitted mass model (2026-10-20; 0.968474 before it)
    assert v5.metrics["on_stop_fraction"] > 0.9 and v5.metrics["loaded_fraction"] == pytest.approx(0.25)
    held = B.bench("pad_plain", SHORT, cal, reg=reg, cfg=_with(_v5(cfg), pitch_hold_off={"enabled": True}))
    assert held.fitness == pytest.approx(0.3 * (1 - v5.metrics["cost_norm"]), abs=1e-6)
    v6 = B.bench("pad_plain", SHORT, cal, reg=reg, cfg=cfg)                # version 6 is the held score
    assert v6.fitness == pytest.approx(held.fitness)
    assert held.metrics["fitness_hold"] == pytest.approx(held.fitness)
    assert v5.metrics["fitness_f025_hold"] == pytest.approx(held.fitness)


def test_long_flat_pad_keeps_its_term_at_f025_not_at_f050(reg, cal, cfg):
    p = {"length_mm": 29.878, "material": "tpu95a"}
    r = B.bench("pad_plain", p, cal, reg=reg, cfg=_with(cfg, min_contact_fraction=0.25,
                                                      pitch_hold_off={"enabled": True}))
    assert r.metrics["on_stop_fraction"] == 0.0 and 0.25 < r.metrics["loaded_fraction"] < 0.5
    assert r.fitness == pytest.approx(r.metrics["fitness_f025_hold"]) and r.metrics["cells_term"] > 0.8
    assert r.metrics["fitness_f050"] == pytest.approx(0.3 * (1 - r.metrics["cost_norm"]), abs=1e-6)


TIP_ARCHIVES = ["pad_plain", "pad_scales", "pad_pocket", "pad_bristle", "tip_bistable", "tip_nail_scoop",
                "pad_microspine", "pad_tread", "pad_core"]
PAD_MATERIAL_FROZEN = {"pad_plain", "pad_scales", "pad_pocket"}


@pytest.mark.parametrize("family", TIP_ARCHIVES)
def test_committed_tip_archive_is_version_6_without_stalled_coupons(family):
    """The nine committed tip archives were re-run under bench.yaml version 6 (seed 6001, 2026-10-23);
    no calibration elite stalled, and tip_bistable's elites are pitch-locked TPU 95A leaves."""
    import pathlib

    import yaml

    doc = yaml.safe_load(pathlib.Path(f"experiments/bricks/{family}/elites.yaml").read_text())
    # pad_plain, pad_scales and pad_pocket re-ran under version 8 (material frozen, prereg item 27, 2026-11-04)
    assert doc["bench_version"] == (8 if family in PAD_MATERIAL_FROZEN else 6)
    assert doc["seed"] == 6001 and doc["evals"] == 2000
    if family in PAD_MATERIAL_FROZEN:
        assert all(e["params"]["material"] == "tpu95a" for e in doc["elites"])
    assert doc["calibration_elites"]
    assert not any(e.get("flags") or (e.get("metrics") or {}).get("stalled") for e in doc["calibration_elites"])
    assert doc.get("n_flagged_stalled", 0) == sum(bool(e.get("flags")) for e in doc["elites"])
    if family == "tip_bistable":
        assert all(e["metrics"]["pitch_locked"] and e["params"]["material"] == "tpu95a"
                   and e["metrics"]["leaf_travel_mode"] == "inversion" for e in doc["elites"])
