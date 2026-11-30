"""biogripper.sim.curl_fit: measurement helpers, the quasi-static chain against the bench MJCF,
and the fit (2026-11-11 bench-curl fit of first finger v3)."""

from __future__ import annotations

import csv
import math
import pathlib
import sys

import numpy as np
import pytest

from biogripper.sim import curl_fit as CF

ROOT = pathlib.Path(__file__).resolve().parents[2]
RECORD = ROOT / "experiments/calibration/first-finger-v3-bench-curl-2026-11-10"


def test_chord_angle_sign_and_roll():
    a, L = CF.chord_angle_deg((100, 500), (100, 100))
    assert a == pytest.approx(0.0) and L == pytest.approx(400.0)
    a, _ = CF.chord_angle_deg((100, 500), (200, 400))      # tip up and to the right (flexion side)
    assert a == pytest.approx(45.0)
    a, _ = CF.chord_angle_deg((100, 500), (100, 100), roll_deg=2.0)
    assert a == pytest.approx(-2.0)


def test_polyline_bow_half_sine():
    y = np.linspace(0, 100, 201)
    x = -5.0 * np.sin(np.pi * y / 100)          # bowed to -x
    P = np.c_[x, 500 - y]                        # ordered from the bottom (y image down) upward
    bow, chord, length = CF.polyline_bow(P)
    assert abs(bow) == pytest.approx(5.0, abs=1e-6)
    assert chord == pytest.approx(100.0)
    assert length - chord == pytest.approx(math.pi ** 2 * 25 / 400, rel=0.05)


def test_log_intervals():
    log = CF.read_log(RECORD / "ax12_protocol_1745.csv")
    assert sorted(log) == [1, 2, 3]
    iv = CF.step_intervals(log, 1)
    assert [s for s, *_ in iv] == list(range(11)) + [-1]
    assert iv[0][3] == 99 and iv[10][3] == 433
    assert all(t0 <= t1 for _, t0, t1, _ in iv)


def test_time_offset_recovered():
    log = CF.read_log(RECORD / "ax12_protocol_1745.csv")
    iv = CF.step_intervals(log, 3)
    t = np.arange(0, 90, 1 / 30)
    x = np.zeros_like(t)
    off = 6.9
    for step, t0, t1, _ in iv:                  # the servo reaches each goal by its first logged row
        x[(t >= t0 + off - 0.2) & (t <= t1 + off + 0.6)] = max(step, 0) * 1.5
    x += np.random.default_rng(1).normal(0, 0.1, len(t))
    # the plateau of equally good offsets is about one unlogged gap wide: within 0.4 s
    assert CF.fit_time_offset(t, x, iv) == pytest.approx(off, abs=0.4)


@pytest.fixture(scope="module")
def chain_and_models():
    sys.path.insert(0, str(ROOT / "scripts"))
    import first_finger_curl_fit as FF
    import first_finger_sim_curl as FS

    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry

    reg, cal = load_registry(), CalibParams.load()
    return FF.chain_from_mjcf(reg, cal), FS, reg, cal


def test_chain_reproduces_mujoco_rows(chain_and_models):
    ch, *_ = chain_and_models
    sim = {int(r["step"]): r for r in csv.DictReader((ROOT / "experiments/calibration/first-finger-v3-sim-curl.csv").open())
           if r["model"] == "a_bending"}
    for k in (1, 2, 3):
        th, F, _ = ch.solve(float(sim[k]["tendon_target_mm"]))
        assert math.degrees(th.sum()) == pytest.approx(float(sim[k]["curl_deg"]), abs=1.5)
        assert F == pytest.approx(float(sim[k]["tendon_force_n"]), rel=0.12)
    assert ch.cap == pytest.approx(26.14, abs=0.01)
    assert (ch.K_strip > 0).all() and (ch.K_strip < ch.K).all()


def test_chain_kinematics_match_mujoco(chain_and_models):
    import mujoco

    ch, FS, reg, cal = chain_and_models
    m = FS.v3_model("bending", None, reg, cal)
    d = mujoco.MjData(m)
    q = np.radians([5, 4, 3, 3, 2, 2, 1, 1, 1, 1, 1])
    for j in range(11):
        jid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f0_j{j}")
        d.qpos[m.jnt_qposadr[jid]] = q[j]
    mujoco.mj_kinematics(m, d)
    root = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_root")
    tip = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, "f0_tip")
    v = d.xmat[root].reshape(3, 3).T @ (d.site_xpos[tip] - d.xpos[root])
    assert ch.tip_xz(q, "tip") == pytest.approx(np.array([v[0], v[2]]), abs=2e-4)
    assert v[0] > 0                                   # flexion to +x


def test_fit_recovers_synthetic_parameters(chain_and_models):
    ch, *_ = chain_and_models
    true = {"s0_1": 1.0, "s0_2": 5.0, "s0_3": 8.0, "c_series_mm_per_n": 9.0}
    zero = ch.chord(np.zeros(11))[0]
    data = []
    for run in (1, 2, 3):
        p = CF.params_for_run("a3_deadband_series", true, run)
        for k in range(1, 11):
            u = k * 1.963
            data.append({"run": run, "u_mm": u, "value": CF.predict(ch, np.array([u]), p)["chord"][0] - zero, "unc": 0.5})
    r = CF.fit(ch, "a3_deadband_series", data)
    for k, v in true.items():
        assert r["params"][k] == pytest.approx(v, rel=0.03, abs=0.05)
    assert r["rmse_deg"] < 1e-3


def test_committed_fit_table():
    rows = {r["model"]: r for r in csv.DictReader((ROOT / "experiments/calibration/first-finger-v3-curl-fit.csv").open())}
    assert float(rows["M0_sim_default"]["rmse_deg"]) > 50
    assert float(rows["a3_deadband_series"]["rmse_deg"]) < 1.0
    best = min(rows.values(), key=lambda r: float(r["aic"]))
    assert best["mechanism"].startswith(("a", "c"))
    angles = list(csv.DictReader((RECORD / "bench-curl-angles.csv").open()))
    assert len(angles) == 33
    assert all(float(r["unc_d_chord_pin_deg"]) >= 0.5 for r in angles if r["step"] != "0")
