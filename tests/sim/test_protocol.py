import math
import pathlib

import numpy as np
import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim.backend import MujocoBackend
from biogripper.sim.protocol import (
    force_target,
    probe_compliance,
    rest_info,
    run_protocol,
)
from biogripper.sim.tasks import fold_dims, load_tasks, with_pad

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")
WIDE = pathlib.Path("tests/sim/data/vertebral_3finger_wide.json")
CONTROL = pathlib.Path("tests/sim/data/rq85_pinch_control.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def _d(path=FIX) -> Design:
    return Design.model_validate_json(path.read_text())


def test_protocol_runs_every_family_on_fixture(reg, cal):
    """One pair per primitive: wipe (S1), brush pass (I1), pick and place (M3)."""
    ts = [t for t in load_tasks() if t.id in {"S1", "I1", "M3"}]
    res = run_protocol(_d(), reg, cal, ts, MujocoBackend(), poses=2, seed=0, jobs=6)
    assert len(res) == 6
    s1 = [r for r in res if r.task_id == "S1"]
    assert all(r.coverage is not None and 0 <= r.coverage <= 1 for r in s1)
    assert all(r.coverage is None and r.quality >= 0 for r in res if r.task_id != "S1")
    assert all(r.reached and math.isfinite(r.peak_force_n) and r.effort >= 0 for r in res)
    assert all(r.sim_s > 5 for r in res)       # every primitive ran past its grasp


def test_arm_scene_wipe_tracks_force_through_ik(reg, cal):
    s1 = [t for t in load_tasks() if t.id == "S1"]
    # the fixture at 70 mm spacing: the fixture itself drops the pad, and at a lane change its
    # unloaded tendon fingers curl up, so it descends 46 mm without contact (2.4 s at 0 N)
    res = run_protocol(_d(WIDE), reg, cal, s1, MujocoBackend(arm="ur5e"), poses=1, seed=0)
    assert res[0].force_rms_error_n < 1.5 and not res[0].joint_limit_hit
    assert "raster not completed" not in res[0].reason


def test_force_target_bisection_and_probe(reg, cal):
    be = MujocoBackend()
    d = _d()
    info = rest_info(d, reg, cal, be)
    ft = force_target(d, reg, cal, be, info)
    assert ft["reaches_10n"] and 0 < ft["g_star"] < 1 and ft["force_at_g_star_n"] >= 10.0
    pr = probe_compliance(d, reg, cal, be, g_star=ft["g_star"], mode="step", cap_mm=50.0)
    assert 0.1 <= pr["lateral_stiffness_n_per_mm"] <= 500 and len(pr["probe_disp_mm"]) == 2


def test_probe_cap_default_opens_b3_bin_zero(reg, cal):
    """b3 bin 0 (below 0.1 N/mm) is out of reach with the 50 mm T20 cap and reachable with the
    100 mm default of 2026-10-23 (prereg item 4; experiments/archive/b3-bin-analysis.md). Under
    the "step" probe the fixture loses the cylinder on at least one axis. The control lost it on
    y until 2026-10-28; since its MJCF root boxes take the printed roots' 17.1 mm section instead
    of 18 x 18 mm (docs/decisions/2026-10-28-sim-root-box-height.md) it holds the cylinder with a
    47 mm y displacement, under both caps, so the caps give the same value."""
    from biogripper.search.descriptors import cell_index, load_config
    from biogripper.sim.protocol import PROBE_CAP_MM, PROBE_CAP_OPTION_MM, PROBE_CAP_T20_MM

    edges = load_config()["b3"]["edges"]
    be = MujocoBackend()
    assert PROBE_CAP_MM == 100.0 and PROBE_CAP_T20_MM == PROBE_CAP_OPTION_MM == 50.0
    for path in (FIX, CONTROL):
        d = _d(path)
        info = rest_info(d, reg, cal, be)
        g = force_target(d, reg, cal, be, info)["g_star"]
        old = probe_compliance(d, reg, cal, be, g_star=g, cap_mm=PROBE_CAP_T20_MM, mode="step")
        new = probe_compliance(d, reg, cal, be, g_star=g, mode="step")
        assert old["probe_cap_mm"] == 50.0 and new["probe_cap_mm"] == 100.0
        assert old["probe_disp_raw_mm"] == pytest.approx(new["probe_disp_raw_mm"])   # the cap is post-processing
        if path == CONTROL:
            assert old["probe_lost_axes"] == new["probe_lost_axes"] == 0
            assert 20.0 < max(abs(x) for x in new["probe_disp_raw_mm"]) < PROBE_CAP_T20_MM
            assert old["lateral_stiffness_n_per_mm"] == pytest.approx(new["lateral_stiffness_n_per_mm"])
            assert not old["b3_lost"] and not new["b3_lost"]
            continue
        assert old["probe_lost_axes"] >= 1 and new["probe_lost_axes"] == old["probe_lost_axes"]
        assert old["lateral_stiffness_n_per_mm"] >= 0.1 and cell_index(old["lateral_stiffness_n_per_mm"], edges) >= 1
        assert new["lateral_stiffness_n_per_mm"] < 0.1 and cell_index(new["lateral_stiffness_n_per_mm"], edges) == 0
        assert old["b3_lost"] and new["b3_lost"]


def test_parallel_pinch_keeps_the_loose_pad_through_the_wipe(reg, cal):
    """Regression for the 2026-10-16 wipe-slip diagnosis: a near-rigid parallel pinch (2F-85 host,
    one vertebra per finger) picks the loose pad up from the tray and keeps it within 2 cm of its
    grasp frame through the S1 raster. Before the fix (pad contact parameters averaged with the
    gripper's defaults) it dropped the pad 0.2 s into the lift. Held for the spike pad and the
    cloth folded in eight (50 mm across the jaws); the 100 mm pad folded in four is wider than
    the jaws open (docs/research/2026-10-17-pad-size.md)."""
    s1 = [with_pad(t, *fold_dims(f)) for t in load_tasks() if t.id == "S1" for f in ("spike", "eight")]
    res = run_protocol(_d(CONTROL), reg, cal, s1, MujocoBackend(), poses=1, seed=0, jobs=2)
    for r in res:
        assert r.retained and r.coverage > 0.2 and "raster not completed" not in r.reason


def test_fixture_rests_open(reg, cal):
    """The fixture's return strip holds the fingers straight at rest (rest_curl_deg 0): the
    fingertips stay off the axis, leaving a gap for the 30 mm test cylinder."""
    info = rest_info(_d(), reg, cal, MujocoBackend())
    tips = info.points[info.points[:, 2] > info.d_max - 0.005]
    assert np.hypot(tips[:, 0], tips[:, 1]).min() > 0.012


def test_held_ramp_probe_holds_where_the_step_probe_loses(reg, cal):
    """docs/research/2026-10-20-probe-diagnosis.md: the default "step" probe (5 N at the centre of
    a 20 g cylinder, 12 mm below the fixture's fingertip ring) tips the cylinder out of grasps
    that hold it at rest; "held_ramp" (5 N ramped in at the contact centroid, 88 g, stiff
    contact through solmix) keeps the control's pinch on both axes. The default is "held_ramp"
    since 2026-10-23 (prereg item 4). Since 2026-10-28 (the MJCF root boxes take the printed
    roots' section, docs/decisions/2026-10-28-sim-root-box-height.md) the step probe no longer
    loses the control's cylinder at the cap but still moves it 47 mm on y, against 0.2 mm under
    the held ramp."""
    from biogripper.sim.protocol import PROBE_MODE

    assert PROBE_MODE == "held_ramp"
    be = MujocoBackend()
    d = _d(CONTROL)
    info = rest_info(d, reg, cal, be)
    g = force_target(d, reg, cal, be, info)["g_star"]
    old = probe_compliance(d, reg, cal, be, g_star=g, mode="step")
    new = probe_compliance(d, reg, cal, be, g_star=g)
    assert old["probe_mode"] == "step" and old["probe_grasp"] == "held" and old["probe_lost_axes"] <= 1
    assert max(abs(x) for x in old["probe_disp_raw_mm"]) > 20.0
    assert new["probe_mode"] == "held_ramp" and new["probe_grasp"] == "held" and new["probe_lost_axes"] == 0
    assert max(abs(x) for x in new["probe_disp_raw_mm"]) < 1.0 and new["lateral_stiffness_n_per_mm"] > 10
    assert not new["b3_lost"]


def test_held_check_records_no_grasp_with_the_lost_value(reg, cal):
    """An open hand (g = 0) does not hold the cylinder at rest: "held_ramp" records
    probe_grasp "none", runs no probe and gives b3 the both-axes lost value 5 N / cap."""
    be = MujocoBackend()
    d = _d()
    for cap in (50.0, 100.0):
        pr = probe_compliance(d, reg, cal, be, g_star=0.0, cap_mm=cap, mode="held_ramp")
        assert pr["probe_grasp"] == "none" and pr["probe_lost_axes"] == 2 and not pr["probe_held"]
        assert pr["lateral_stiffness_n_per_mm"] == pytest.approx(5.0 / cap)
        assert all(math.isnan(x) for x in pr["probe_disp_raw_mm"])
        assert pr["b3_lost"]
    with pytest.raises(ValueError):
        probe_compliance(d, reg, cal, be, g_star=0.0, mode="spring")


def test_calib_place_default_is_the_fingertip_gap(reg, cal):
    """Since 2026-10-23 (prereg item 4) the test cylinder of g* and the probe sits "deep_gap" (up
    to 100 mm deep, under the fingertip gap centre); the T20 placement "default" stays an option
    with its g* (control: g* 0.140625, docs/research/2026-10-20-probe-diagnosis.md)."""
    from biogripper.sim.protocol import CALIB_PLACE, PROBE_CAP_MM, PROBE_MODE, design_calibration

    assert (CALIB_PLACE, PROBE_MODE, PROBE_CAP_MM) == ("deep_gap", "held_ramp", 100.0)
    be = MujocoBackend()
    d = _d(CONTROL)
    base = design_calibration(d, reg, cal, be, probe_mode="step", probe_cap_mm=50.0, calib_place="default")
    deep = design_calibration(d, reg, cal, be)
    assert base["calib_place"] == "default" and base["g_star"] == pytest.approx(0.140625)
    assert base["probe_mode"] == "step"
    assert deep["calib_place"] == "deep_gap" and deep["reaches_10n"] and deep["probe_grasp"] == "held"
    assert deep["probe_mode"] == "held_ramp" and deep["probe_cap_mm"] == 100.0
    assert deep["probe_lost_axes"] == 0 and not deep["b3_lost"]
    with pytest.raises(ValueError):
        design_calibration(d, reg, cal, be, calib_place="shallow")



def test_protocol_settings_record_the_full_protocol_state():
    """prereg-v1 draft section 12 item 4: fixture and media geometry, probe mode, cap and
    placement, pad held rule, model and fold, lane clipping and the budget rule; overrides
    replace the defaults and are checked."""
    from biogripper.search.budget import RULES
    from biogripper.sim import protocol as P
    from biogripper.sim import tasks as T

    s = P.protocol_settings()
    for k in ("FIXTURE_GEOMETRY", "MEDIA_GEOMETRY", "PROBE_MODE", "PROBE_CAP_MM", "CALIB_PLACE", "PAD_HELD_RULE",
              "PAD_MODEL", "PAD_FOLD", "BUDGET_RULE", "BUDGET_RULE_TEXT", "CLIP_LANES_TO_RIM"):
        assert k in s, k
    assert (s["FIXTURE_GEOMETRY"], s["MEDIA_GEOMETRY"]) == (T.FIXTURE_GEOMETRY, T.MEDIA_GEOMETRY)
    assert (s["PROBE_MODE"], s["PROBE_CAP_MM"], s["CALIB_PLACE"]) == (P.PROBE_MODE, P.PROBE_CAP_MM, P.CALIB_PLACE)
    assert (s["PAD_MODEL"], s["PAD_FOLD"], s["PAD_HELD_RULE"]) == (T.PAD_MODEL, T.PAD_FOLD, P.PAD_HELD_RULE)
    assert s["BUDGET_RULE"] == "simulated" and s["BUDGET_RULE_TEXT"] == RULES["simulated"]
    assert s["PAD_DIMS_M"] == list(T.fold_dims())
    s1 = next(t for t in load_tasks("S1"))
    o = P.protocol_settings(probe_mode="held_ramp", probe_cap_mm=100, calib_place="deep_gap",
                            pad_task=T.with_pad_model(with_pad(s1, *fold_dims("four")), "sheet"),
                            budget_rule="proposed")
    assert (o["PROBE_MODE"], o["PROBE_CAP_MM"], o["CALIB_PLACE"], o["BUDGET_RULE"]) == \
        ("held_ramp", 100.0, "deep_gap", "proposed")
    assert o["PAD_MODEL"] == "sheet" and o["PAD_FOLD"] == "four" and o["PAD_DIMS_M"] == list(fold_dims("four"))
    assert P.protocol_settings(pad_task=with_pad(s1, 0.03, 0.002))["PAD_FOLD"] == "custom"
    for bad in ({"probe_mode": "poke"}, {"calib_place": "shallow"}, {"budget_rule": "free"}):
        with pytest.raises(ValueError):
            P.protocol_settings(**bad)


def test_sim_json_and_recordings_carry_the_protocol_state(reg, cal, tmp_path):
    """`evaluate_design` writes `protocol` into sim.json with the run's probe options; the
    trial recordings store the same probe settings."""
    import json

    from biogripper.sim import protocol as P
    from biogripper.sim.runner import evaluate_design

    d = _d(CONTROL)
    ts = [t for t in load_tasks("I2")]
    row = evaluate_design(d, reg, cal, ts, MujocoBackend(), poses=1, root=tmp_path, cad=False, slicer=False,
                          write=False, probe_mode="held_ramp", probe_cap_mm=100.0, budget_rule="proposed")
    p = row["protocol"]
    assert (p["PROBE_MODE"], p["PROBE_CAP_MM"], p["BUDGET_RULE"]) == ("held_ramp", 100.0, "proposed")
    assert p == P.protocol_settings(probe_mode="held_ramp", probe_cap_mm=100.0, budget_rule="proposed")
    json.dumps(p)
    calib = {"probe_mode": "held_ramp", "probe_cap_mm": 100.0, "calib_place": "default",
             "g_star": row["g_star"]}
    calib["info"] = P.rest_info(d, reg, cal, MujocoBackend(), 0.75)
    P.run_protocol(d, reg, cal, ts, MujocoBackend(), poses=1, calib=calib, record_every=200, record_dir=tmp_path)
    meta = P.load_recording(tmp_path / P.recording_name("I2", 0))["meta"]
    assert meta["protocol"]["PROBE_MODE"] == "held_ramp" and meta["protocol"]["PROBE_CAP_MM"] == 100.0


def test_b3_sentinel_is_a_flag_with_the_lost_value_in_bin_zero():
    """prereg item 4 (docs/decisions/2026-10-23-b3-probe.md): "no grasp" is the flag
    `probe_grasp` "none" with `b3_lost`, and b3 the both-axes lost value 5 N / 100 mm =
    0.05 N/mm, which the composition archive puts in b3 bin 0 (no schema change); one lost axis
    also lands in bin 0, a held grasp is not flagged."""
    from biogripper.search.descriptors import cell_index, load_config
    from biogripper.sim import protocol as P

    edges = load_config()["b3"]["edges"]
    assert P.B3_LOST_N_PER_MM == pytest.approx(0.05)
    assert cell_index(P.B3_LOST_N_PER_MM, edges) == 0
    none = {"probe_grasp": "none", "probe_lost_axes": 2, "lateral_stiffness_n_per_mm": P.B3_LOST_N_PER_MM}
    one = {"probe_grasp": "held", "probe_lost_axes": 1, "probe_disp_mm": [100.0, 0.01]}
    held = {"probe_grasp": "held", "probe_lost_axes": 0}
    assert P.b3_lost(none) and P.b3_lost(one) and not P.b3_lost(held)
    b3_one = P.PROBE_N / (sum(one["probe_disp_mm"]) / 2)
    assert b3_one < 0.1 and cell_index(b3_one, edges) == 0
