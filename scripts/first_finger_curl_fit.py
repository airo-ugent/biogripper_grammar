"""Fit the v3 bench curl (2026-11-10) with the bench MJCF's quasi-static chain model.

Sim-engineer, 2026-11-11 (`docs/decisions/2026-11-11-first-finger-bench-curl-fit.md`). Inputs:
`experiments/calibration/first-finger-v3-bench-curl-2026-11-10/bench-curl-angles.csv` (from
`scripts/bench_curl_measure.py`) and the AX-12A log next to it. The model is
`biogripper.sim.curl_fit.Chain` read from `first_finger_sim_curl.v3_model` (the code path of
`first-finger-v3-sim-curl.*`); the candidate mechanisms are its parameters (`curl_fit.MODELS`).
The best fit is re-run in MuJoCo (`BenchV3`, actuator kp in series with the fitted compliance,
target shifted by the dead band) as a check of the linear stand-in.

  uv run python scripts/first_finger_curl_fit.py [--no-mujoco]

Writes `experiments/calibration/first-finger-v3-curl-fit.csv` (one row per model) and
`experiments/calibration/first-finger-v3-curl-fit-steps.csv` (per run and step: measured and
modelled), and the figure `docs/decisions/fig/2026-11-11-first-finger-bench-curl-fit.png`.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import first_finger_sim_curl as FS

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.sim import curl_fit as CF

RECORD = ROOT / "experiments/calibration/first-finger-v3-bench-curl-2026-11-10"
ANGLES = RECORD / "bench-curl-angles.csv"
LOG = RECORD / "ax12_protocol_1745.csv"
SIM_CSV = ROOT / "experiments/calibration/first-finger-v3-sim-curl.csv"
OUT = ROOT / "experiments/calibration/first-finger-v3-curl-fit.csv"
OUT_STEPS = ROOT / "experiments/calibration/first-finger-v3-curl-fit-steps.csv"
FIG = ROOT / "docs/decisions/fig/2026-11-11-first-finger-bench-curl-fit.png"
FIG_SHOW = ROOT / "docs/decisions/fig/2026-11-11-first-finger-bench-curl-vs-sim.png"
UNIT_DEG = 300 / 1023
# AX-12A Present Load at the hold ends (last hold row of each step): -64 of 1023 (6.3 % of
# 1.5 N m on 11.5 mm = 8.2 N) in run 1 steps 8 to 10, 0 at every other hold end (runs 2 and 3
# step 10 included; run 2 step 10 reads -64 earlier in its hold). Taken as 8.2 N +- 4.1 N (50 %)
# at the three run-1 rows; the zeros are not used (the reading's resolution and offset are not
# known).
LOAD_N = 64 / 1023 * 1.5 / 0.0115


def chain_from_mjcf(reg, cal) -> CF.Chain:
    mb = FS.v3_model("bending", None, reg, cal)
    mt = FS.v3_model("tension", 0.0, reg, cal)
    ch = CF.Chain.from_model(mb)
    kt = CF.Chain.from_model(mt).K          # no strip bending term in the tension model
    ch.K_strip = ch.K - kt
    return ch


def bench_data(angles: pathlib.Path = ANGLES, log: pathlib.Path = LOG) -> tuple[list[dict], list[dict], list[dict]]:
    """Curl rows (run, step, u_mm from the logged position at the hold end minus the run's P0
    position, value = d_chord_pin_deg, unc), length rows (d_chord_pin_len_mm) and load rows."""
    lg = CF.read_log(log)
    pos_end = {}
    for run, rows in lg.items():
        p0 = [r["pos"] for r in rows if r["phase"] == "P0"][-1]
        for k in range(11):
            sel = [r for r in rows if (r["phase"] == "P0" if k == 0 else (r["phase"] == "hold" and r["step"] == k))]
            pos_end[(run, k)] = (sel[-1]["pos"] - p0, sel[-1]["load"])
    curl, length, load = [], [], []
    with angles.open() as fh:
        for r in csv.DictReader(fh):
            run, step = int(r["run"]), int(r["step"])
            if step == 0:
                continue
            du, ld = pos_end[(run, step)]
            u = math.radians(du * UNIT_DEG) * FS.V3_DRUM_M * 1000
            curl.append({"run": run, "step": step, "u_mm": u, "value": float(r["d_chord_pin_deg"]),
                         "unc": float(r["unc_d_chord_pin_deg"])})
            length.append({"run": run, "step": step, "u_mm": u, "value": float(r["d_chord_pin_len_mm"]),
                           "unc": float(r["unc_d_chord_pin_len_mm"]), "view": int(r["view"]),
                           "prox": float(r["d_prox_axis_deg"]) if r["d_prox_axis_deg"] not in ("", "nan") else float("nan"),
                           "unc_prox": float(r["unc_d_prox_axis_deg"])})
            if ld <= -64:
                load.append({"run": run, "step": step, "u_mm": u, "F": LOAD_N * (-ld / 64), "unc": 0.5 * LOAD_N})
    return curl, length, load


def check_against_sim(ch: CF.Chain) -> list[tuple]:
    """The linear stand-in against the MuJoCo rows of model (a) (steps 1 to 6, below the stops)."""
    out = []
    with SIM_CSV.open() as fh:
        for r in csv.DictReader(fh):
            if r["model"] != "a_bending" or not 1 <= int(r["step"]) <= 6:
                continue
            th, F, _ = ch.solve(float(r["tendon_target_mm"]))
            out.append((int(r["step"]), float(r["curl_deg"]), round(math.degrees(th.sum()), 1),
                        float(r["tendon_force_n"]), round(F, 2)))
    return out


def sim_default_rows(ch: CF.Chain) -> dict[int, dict]:
    """Model (a) as simulated (MuJoCo rows of first-finger-v3-sim-curl.csv, joint stops included):
    per step the total curl, the chord angle to the tip pin (from the CSV's joint angles) and the
    tendon force."""
    zero = ch.chord(np.zeros(11))[0]
    out = {}
    with SIM_CSV.open() as fh:
        for r in csv.DictReader(fh):
            if r["model"] == "a_bending":
                q = np.radians([float(x) for x in r["joint_deg"].split()])
                out[int(r["step"])] = {"curl": float(r["curl_deg"]), "chord": ch.chord(q)[0] - zero,
                                       "F": float(r["tendon_force_n"])}
    return out


def mujoco_check(ch: CF.Chain, reg, cal, p: dict, u_list: list[float]) -> list[tuple]:
    """Run the bench MJCF (model a) with the actuator kp in series with c_series and the target
    shifted by s0; chord angle to the pin from the MuJoCo joint angles, per take-up."""
    import mujoco

    m = FS.v3_model("bending", None, reg, cal)
    b = FS.BenchV3(m, cal)
    if p.get("k_scale", 1.0) != 1.0:
        for j in range(11):
            jid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f0_j{j}")
            m.jnt_stiffness[jid] *= p["k_scale"]
    kp = m.actuator_gainprm[b.act, 0]
    c = p.get("c_series_mm_per_n", 0.0) / 1000
    keff = 1.0 / (1.0 / kp + c)
    m.actuator_gainprm[b.act, 0] = keff
    m.actuator_biasprm[b.act, 1] = -keff
    n = round(FS.HOLD_S / m.opt.timestep)
    out = []
    for u in u_list:
        b.d.ctrl[b.act] = b.L0 - max(0.0, u - p.get("s0_mm", 0.0)) / 1000
        for _ in range(3 * n):               # 3 s per step: the softer actuator settles slower
            mujoco.mj_step(b.m, b.d)
        q = b.d.qpos[b.qadr].copy()
        a, _ = ch.chord(q)
        th, F, _ = ch.solve(u, **p)
        out.append((round(u, 2), round(a - ch.chord(np.zeros(11))[0], 2), round(ch.chord(th)[0] - ch.chord(np.zeros(11))[0], 2),
                    round(math.degrees(q.sum()), 2), round(math.degrees(th.sum()), 2),
                    round(-float(b.d.actuator_force[b.act]), 2), round(F, 2)))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-mujoco", action="store_true")
    args = ap.parse_args()
    reg, cal = load_registry(), CalibParams.load()
    ch = chain_from_mjcf(reg, cal)
    print("K N mm/rad", np.round(ch.K * 1000, 1).tolist())
    print("strip share", np.round(ch.K_strip * 1000, 1).tolist())
    print("arms mm", np.round(ch.r * 1000, 3).tolist(), "kp N/mm", round(ch.kp / 1000, 2), "cap N", round(ch.cap, 2))
    print("C = sum r^2/K mm/N", round(1000 * float((ch.r ** 2 / ch.K).sum()), 3),
          "curl per N deg", round(math.degrees(float((ch.r / ch.K).sum())), 2))
    print("linear stand-in vs MuJoCo (step, curl MJ, curl lin, F MJ, F lin):", check_against_sim(ch))
    curl, length, load = bench_data()
    print("load rows:", [(d["run"], d["step"], round(d["F"], 1)) for d in load])
    results = []
    for name in CF.MODELS:
        r = CF.fit(ch, name, curl, load=load)
        u10 = next(d["u_mm"] for d in curl if d["run"] == 1 and d["step"] == 10)
        r["F_r1s10"] = float(CF.predict(ch, np.array([u10]), CF.params_for_run(name, r["params"], 1))["F"][0])
        r["chi2_load_all"] = float(sum(((CF.predict(ch, np.array([d["u_mm"]]), CF.params_for_run(name, r["params"], 1))["F"][0]
                                         - d["F"]) / d["unc"]) ** 2 for d in load))
        results.append(r)
        print(f"{name:26s} k={r['k']} chi2={r['chi2']:8.1f} rmse={r['rmse_deg']:5.2f} deg aic={r['aic']:8.1f} "
              + json.dumps({k: round(v, 3) for k, v in r["params"].items()})
              + f" F(r1 s10)={r['F_r1s10']:.2f} N chi2_load={r['chi2_load_all']:.1f}")
    # per-step table for the models of the figure
    zero = ch.chord(np.zeros(11))[0]
    zero_len = ch.chord(np.zeros(11))[1]
    show = ["M0_sim_default", "a1_deadband", "a3_deadband_series", "d_arm_factor_deadband", "e_root_soft_deadband",
            "a3_series_kscale_load"]
    by = {r["model"]: r for r in results}
    # M0 from the MuJoCo rows themselves (the linear stand-in has no joint stops)
    sd = sim_default_rows(ch)
    m0 = by["M0_sim_default"]
    res = np.array([sd[d["step"]]["chord"] - d["value"] for d in curl])
    m0.update(chi2=float(((res / np.array([d["unc"] for d in curl])) ** 2).sum()), rmse_deg=float(np.sqrt(np.mean(res ** 2))),
              F_r1s10=sd[10]["F"])
    m0["aic"] = m0["chi2"]
    m0["chi2_load_all"] = float(sum(((sd[d["step"]]["F"] - d["F"]) / d["unc"]) ** 2 for d in load))
    print(f"M0 from the MuJoCo rows: rmse {m0['rmse_deg']:.2f} deg, chi2 {m0['chi2']:.0f}, F(step 10) {sd[10]['F']} N")
    steps_rows = []
    for d, L in zip(curl, length):
        row = {"run": d["run"], "step": d["step"], "u_mm": round(d["u_mm"], 3), "meas_chord_deg": d["value"],
               "unc_chord_deg": d["unc"], "meas_chord_len_mm": L["value"], "unc_chord_len_mm": L["unc"],
               "meas_prox_deg": L["prox"], "unc_prox_deg": L["unc_prox"]}
        for name in show:
            p = CF.params_for_run(name, by[name]["params"], d["run"])
            pr = CF.predict(ch, np.array([d["u_mm"]]), p)
            row[f"{name}_chord_deg"] = round(pr["chord"][0] - zero, 2)
            row[f"{name}_curl_deg"] = round(pr["curl"][0], 2)
            if name == "M0_sim_default":    # as simulated in MuJoCo (stops included), not the linear stand-in
                row[f"{name}_chord_deg"] = round(sd[d["step"]]["chord"], 2)
                row[f"{name}_curl_deg"] = sd[d["step"]]["curl"]
                row[f"{name}_F_n"] = sd[d["step"]]["F"]
            row[f"{name}_F_n"] = round(pr["F"][0], 2)
            row[f"{name}_chord_len_mm"] = round(pr["chord_len"][0] - zero_len, 2)
            j = pr["joints"][0]    # mean tilt of seg00 to seg02 (what the edge line through them measures)
            row[f"{name}_prox_deg"] = round(float(j[0] + 2 / 3 * j[1] + 1 / 3 * j[2]), 2)
        steps_rows.append(row)
    with OUT_STEPS.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(steps_rows[0]))
        w.writeheader()
        w.writerows(steps_rows)
    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["model", "mechanism", "k", "n", "chi2", "rmse_deg", "aic", "F_run1_step10_n",
                                           "chi2_load_3rows", "params"])
        w.writeheader()
        for r in results:
            w.writerow({"model": r["model"], "mechanism": r["mech"], "k": r["k"], "n": r["n"], "chi2": round(r["chi2"], 2),
                        "rmse_deg": round(r["rmse_deg"], 3), "aic": round(r["aic"], 2),
                        "F_run1_step10_n": round(r["F_r1s10"], 2), "chi2_load_3rows": round(r["chi2_load_all"], 2),
                        "params": json.dumps({k: round(v, 4) for k, v in r["params"].items()})})
    print(f"wrote {OUT} and {OUT_STEPS}")
    # axial-shortening budget: measured chord-length change minus the rigid-chain change of the fit
    best = by["a3_deadband_series"]
    for run in (1, 2, 3):
        rows = next(r for r in steps_rows if r["run"] == run and r["step"] == 10)
        print(f"run {run} step 10: chord {rows['meas_chord_deg']} +- {rows['unc_chord_deg']} deg; chord length "
              f"{rows['meas_chord_len_mm']} +- {rows['unc_chord_len_mm']} mm measured, "
              f"{rows['a3_deadband_series_chord_len_mm']} mm from curl alone (a3); prox {rows['meas_prox_deg']} deg, "
              f"model seg00-02 mean tilt {rows['a3_deadband_series_prox_deg']} deg; a3 F {rows['a3_deadband_series_F_n']} N; "
              f"load fit F {rows['a3_series_kscale_load_F_n']} N")
    if not args.no_mujoco:
        p = CF.params_for_run("a3_deadband_series", best["params"], 1)
        us = [d["u_mm"] for d in curl if d["run"] == 1]
        print("MuJoCo check of a3 run 1 (u, chord MJ, chord lin, curl MJ, curl lin, F MJ, F lin):")
        for r in mujoco_check(ch, reg, cal, p, us):
            print("  ", r)
        pl = CF.params_for_run("a3_series_kscale_load", by["a3_series_kscale_load"]["params"], 1)
        print("MuJoCo check of a3_series_kscale_load run 1:")
        for r in mujoco_check(ch, reg, cal, pl, us):
            print("  ", r)
    figure(ch, steps_rows, by, sd)


def figure(ch: CF.Chain, steps_rows: list[dict], by: dict, sd: dict) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    zero = ch.chord(np.zeros(11))[0]
    fig, axes = plt.subplots(1, 3, figsize=(16, 5.2))
    us = np.linspace(0, 19.63, 60)
    ks = sorted(sd)
    cols = {1: "#c0392b", 2: "#2471a3", 3: "#229954"}
    ax = axes[0]
    ax.plot(ks, [sd[k]["curl"] for k in ks], "s-", ms=3, color="#555555", lw=1.5,
            label="sim default (MuJoCo, strip as spring): total curl")
    ax.plot(ks, [sd[k]["chord"] for k in ks], "s--", ms=3, color="#555555", lw=1.5,
            label="sim default: chord angle to the tip pin")
    for run in (1, 2, 3):
        rows = [r for r in steps_rows if r["run"] == run]
        ax.errorbar([r["step"] for r in rows], [r["meas_chord_deg"] for r in rows], [r["unc_chord_deg"] for r in rows],
                    fmt="o", ms=4, color=cols[run], capsize=2, label=f"bench run {run}: chord angle to the tip pin")
    ax.set_ylim(-2, 230)
    ax.set_xlabel("step (33 AX-12A units = 9.8 deg of horn, 1.96 mm of tendon)")
    ax.set_ylabel("deg")
    ax.set_title("Measured vs simulated, sim defaults")
    ax.legend(fontsize=7.5, loc="upper left")
    ax.grid(alpha=0.3)
    for i, name in enumerate(("a3_deadband_series", "d_arm_factor_deadband")):
        ax = axes[1 + i]
        r = by[name]
        for run in (1, 2, 3):
            rows = [x for x in steps_rows if x["run"] == run]
            ax.errorbar([x["step"] for x in rows], [x["meas_chord_deg"] for x in rows], [x["unc_chord_deg"] for x in rows],
                        fmt="o", ms=4, color=cols[run], capsize=2, label=f"bench run {run}")
            p = CF.params_for_run(name, r["params"], run)
            pr = CF.predict(ch, us, p)
            ax.plot(us / 1.963, pr["chord"] - zero, color=cols[run], lw=1.2)
            ax.plot(us / 1.963, pr["curl"], color=cols[run], lw=0.8, ls=":")
        par = ", ".join(f"{k} {v:.3g}" for k, v in r["params"].items())
        ax.set_title(f"{name}: RMSE {r['rmse_deg']:.2f} deg, chi2 {r['chi2']:.0f} (n {r['n']}, k {r['k']})\n{par}",
                     fontsize=8.5)
        ax.set_xlabel("step")
        ax.set_ylim(-2, 30)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=7.5, loc="upper left", title="line: chord fit, dotted: total curl", title_fontsize=7.5)
    fig.suptitle("First finger v3 (13b4990c960c), AX-12A bench curl 2026-11-10: chord angle root top to tip pin, "
                 "change from each run's start", fontsize=11)
    fig.tight_layout()
    FIG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG, dpi=110)
    print(f"wrote {FIG}")
    # one panel for a post: measured vs simulated per step
    fig, ax = plt.subplots(figsize=(7.5, 5.0))
    ax.plot(ks, [sd[k]["curl"] for k in ks], "s-", ms=4, color="#555555", lw=1.5, label="simulation (sim defaults): total curl")
    ax.plot(ks, [sd[k]["chord"] for k in ks], "s--", ms=4, color="#555555", lw=1.2,
            label="simulation: angle root to tip pin")
    for run in (1, 2, 3):
        rows = [r for r in steps_rows if r["run"] == run]
        ax.errorbar([0] + [r["step"] for r in rows], [0] + [r["meas_chord_deg"] for r in rows],
                    [0] + [r["unc_chord_deg"] for r in rows], fmt="o-", ms=4, lw=0.8, color=cols[run], capsize=2,
                    label=f"bench run {run}: angle root to tip pin (video)")
    ax.set_xlabel("servo step (9.8 deg of horn, 1.96 mm of tendon each)")
    ax.set_ylabel("deg")
    ax.set_xticks(range(11))
    ax.set_ylim(-3, 230)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8, loc="upper left")
    ax.set_title("First finger v3 on the AX-12A, 2026-11-10: bench vs simulation", fontsize=10.5)
    fig.tight_layout()
    fig.savefig(FIG_SHOW, dpi=120)
    print(f"wrote {FIG_SHOW}")


if __name__ == "__main__":
    main()
