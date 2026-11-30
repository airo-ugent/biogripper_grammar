"""Bench-curl measurement helpers and the quasi-static curl model used to fit it.

Sim-engineer, 2026-11-11 (`docs/decisions/2026-11-11-first-finger-bench-curl-fit.md`). Two parts:

Measurement helpers (used by `scripts/bench_curl_measure.py`): chord angle against the root
block, strip bow from a centre line, the AX-12A log's step intervals, the video-to-log offset.

Quasi-static chain model (used by `scripts/first_finger_curl_fit.py`): the v3 finger in the
bench MJCF (`scripts/first_finger_sim_curl.py`, `v3_model`) is, below the 30 deg stops and at
the bench's speeds, a linear chain: joint i with stiffness K_i (law + bridges + the strip's
bending term) and flexor moment arm r_i, the servo a spring kp on the tendon. With tendon force F

    theta_i = F r_i / K_i,   tendon shortening at the finger s_f = F sum(r_i^2 / K_i),
    servo take-up u = s_f + F / kp.

`Chain.from_model` reads K_i, r_i (tendon Jacobian at the straight pose), kp, the force cap and
the planar hinge geometry from the MjModel, so this model is the MJCF's, not a copy of it; a
test pins it to the MuJoCo rows of `experiments/calibration/first-finger-v3-sim-curl.csv`
(22.1 deg at step 1). The mechanisms fitted to the bench enter as parameters here, never in the
geometry:

    s0        dead band (mm): take-up lost before the tendon carries load (slack, bedding)
    c_series  series compliance (mm/N): tendon stretch, braid bedding into the drum or the TPU,
              axial shortening of the chain (`c_axial`) and root translation all add here
    rho       moment-arm factor (all flexor arms x rho)
    dr        moment-arm reduction (mm, every arm minus dr; braid riding low in the channel)
    k_scale   joint stiffness factor (all joints)
    strip     factor on the strip's bending share of K_i (0 = strip carries no bending)
    k0_scale  root joint (j0) stiffness factor (root compliance)
"""

from __future__ import annotations

import csv
import math
import pathlib
from dataclasses import dataclass, field

import numpy as np

# ------------------------------------------------------------------ measurement helpers


def chord_angle_deg(base_xy, tip_xy, roll_deg: float = 0.0) -> tuple[float, float]:
    """Angle (deg) of base -> tip against the image vertical, positive when the tip is to the
    right (+x) of the base, with the camera roll (deg, positive clockwise in image coordinates,
    y down) removed; and the chord length (px)."""
    dx = float(tip_xy[0] - base_xy[0])
    dy = float(base_xy[1] - tip_xy[1])          # image y points down
    return math.degrees(math.atan2(dx, dy)) - roll_deg, math.hypot(dx, dy)


def polyline_bow(P: np.ndarray) -> tuple[float, float, float]:
    """Bow of a polyline P (n x 2, x and y, ordered): (largest perpendicular distance from the
    end-to-end chord, signed positive to the left (-x side) of the chord seen from the first
    point's end; chord length; polyline length)."""
    P = np.asarray(P, float)
    a, b = P[0], P[-1]
    d = b - a
    L = float(np.hypot(*d))
    n = np.array([d[1], -d[0]]) / L          # unit normal; for a chord pointing in -y (up) it is -x
    dist = (P - a) @ n
    i = int(np.argmax(np.abs(dist)))
    length = float(np.hypot(*np.diff(P, axis=0).T).sum())
    return float(dist[i]), L, length


def read_log(path: pathlib.Path) -> dict[int, list[dict]]:
    """The AX-12A protocol log (run, phase, step, goal, t, pos, ...) by run."""
    out: dict[int, list[dict]] = {}
    with pathlib.Path(path).open() as fh:
        for r in csv.DictReader(fh):
            row = {"run": int(r["run"]), "phase": r["phase"], "step": int(r["step"]), "goal": int(r["goal"]),
                   "t": float(r["t"]), "pos": int(r["pos"]), "load": int(r["load"])}
            out.setdefault(row["run"], []).append(row)
    return out


def step_intervals(log: dict[int, list[dict]], run: int) -> list[tuple[int, float, float, int]]:
    """(step, t first row, t last row, goal) per step of `run`: step 0 the P0 rows, steps 1 to 10
    the move and hold rows, step -1 the return rows. The servo moves in the unlogged gap before a
    step's first row (the move row is written once the goal is reached)."""
    rows = log[run]
    out = []
    for step, phases in [(0, ("P0",))] + [(k, ("move", "hold")) for k in range(1, 11)] + [(-1, ("return",))]:
        sel = [r for r in rows if r["phase"] in phases and (r["step"] == step or step <= 0)]
        if sel:
            out.append((step, min(r["t"] for r in sel), max(r["t"] for r in sel), sel[0]["goal"]))
    return out


def hold_window(t: np.ndarray, t_end: float, tail_s: float) -> np.ndarray:
    """Mask of the samples in (t_end - tail_s, t_end]."""
    return (t > t_end - tail_s) & (t <= t_end)


def fit_time_offset(t: np.ndarray, x: np.ndarray, intervals, lo: float = 4.0, hi: float = 9.0,
                    dt: float = 1 / 30, tol: float = 0.05) -> float:
    """Video time minus log time: the mean of the offsets in [lo, hi] (step dt) whose mean
    within-interval variance of the video signal x(t) over the log's step intervals is within
    `tol` (relative) of the least. The servo moves in the unlogged gaps between the intervals,
    so the least-variance offsets form a plateau about one gap wide (0.7 to 0.8 s here); its
    centre is returned."""
    offs, costs = [], []
    for off in np.arange(lo, hi + 1e-9, dt):
        sse, n = 0.0, 0
        for _step, t0, t1, _g in intervals:
            m = (t >= t0 + off) & (t <= t1 + off)
            v = x[m]
            v = v[~np.isnan(v)]
            if len(v) > 1:
                sse += float(((v - v.mean()) ** 2).sum())
                n += len(v)
        if n:
            offs.append(float(off))
            costs.append(sse / n)
    offs_a, costs_a = np.array(offs), np.array(costs)
    sel = costs_a <= costs_a.min() * (1 + tol)
    return float(offs_a[sel].mean())


def window_stats(x: np.ndarray, w: np.ndarray, w_shift: np.ndarray, x_alt: np.ndarray | None) -> dict:
    """Mean of x over mask w; random part = standard error and the change of the mean when the
    window moves (w_shift: the alignment error); `shifted` = the mean of x_alt (a systematic
    variant, e.g. another base point) over w, or None."""
    v = x[w]
    v = v[~np.isnan(v)]
    mean = float(v.mean()) if len(v) else float("nan")
    sem = float(v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 1 else 0.0
    v2 = x[w_shift]
    v2 = v2[~np.isnan(v2)]
    d_off = abs(float(v2.mean()) - mean) if len(v2) else 0.0
    alt = None
    if x_alt is not None:
        a = x_alt[w]
        a = a[~np.isnan(a)]
        alt = float(a.mean()) if len(a) else None
    return {"mean": mean, "rand": math.hypot(sem, d_off), "sys": abs(alt - mean) if alt is not None else 0.0,
            "shifted": alt}


# ------------------------------------------------------------------ quasi-static chain model


@dataclass
class Chain:
    """Linear quasi-static stand-in of the bench MJCF (SI units)."""
    K: np.ndarray            # N m / rad per joint (law + bridges + strip bending)
    K_strip: np.ndarray      # N m / rad, the strip's bending share of K
    r: np.ndarray            # m, flexor moment arm per joint (straight pose)
    kp: float                # N / m, servo stiffness on the tendon
    cap: float               # N, tendon force at the Torque Limit
    anchors: np.ndarray = field(default_factory=lambda: np.zeros((0, 2)))   # (x, z) m per joint hinge
    tip: np.ndarray = field(default_factory=lambda: np.zeros(2))           # (x, z) m, tip top
    pin: np.ndarray = field(default_factory=lambda: np.zeros(2))           # (x, z) m, tip pin (dorsal, mid-tip)
    base: np.ndarray = field(default_factory=lambda: np.zeros(2))          # (x, z) m, root top centre

    @classmethod
    def from_model(cls, m, strip_k: np.ndarray | None = None, prefix: str = "f0") -> Chain:
        """From a bench MjModel (`first_finger_sim_curl.v3_model`, strip_model "bending"): K from
        `jnt_stiffness`, r from the tendon Jacobian at qpos 0, kp and cap from the actuator, the
        hinge anchors, the tip site and the root geom's top centre in the root body's x-z plane.
        `strip_k`: the strip's bending share per joint (N m/rad), if known."""
        import mujoco

        d = mujoco.MjData(m)
        mujoco.mj_forward(m, d)
        jids = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f"{prefix}_j{j}") for j in range(11)]
        ten = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_TENDON, f"{prefix}_tendon")
        act = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, f"{prefix}_act")
        root = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, f"{prefix}_root")
        tip = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, f"{prefix}_tip")
        rg = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, f"{prefix}_root_geom")
        J = np.array(d.ten_J).reshape(m.ntendon, m.nv)
        R0 = d.xmat[root].reshape(3, 3)
        p0 = d.xpos[root]

        def xz(w):
            v = R0.T @ (np.asarray(w) - p0)
            return np.array([v[0], v[2]])

        K = np.array([m.jnt_stiffness[j] for j in jids])
        r = np.array([-J[ten, m.jnt_dofadr[j]] for j in jids])
        anchors = np.array([xz(d.xanchor[j]) for j in jids])
        top = d.geom_xpos[rg] + d.geom_xmat[rg].reshape(3, 3) @ np.array([0.0, 0.0, m.geom_size[rg][2]])
        tg = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, f"{prefix}_tip_geom")
        pin = d.geom_xpos[tg] + d.geom_xmat[tg].reshape(3, 3) @ np.array([-m.geom_size[tg][0], 0.0, 0.0])
        return cls(K=K, K_strip=np.zeros_like(K) if strip_k is None else np.asarray(strip_k, float), r=r,
                   kp=float(m.actuator_gainprm[act, 0]), cap=float(-m.actuator_forcerange[act, 0]),
                   anchors=anchors, tip=xz(d.site_xpos[tip]), pin=xz(pin), base=xz(top))

    # -- statics
    def arms(self, rho: float = 1.0, dr_mm: float = 0.0) -> np.ndarray:
        return np.clip(rho * self.r - dr_mm / 1000.0, 0.0, None)

    def stiffness(self, k_scale: float = 1.0, strip: float = 1.0, k0_scale: float = 1.0) -> np.ndarray:
        K = k_scale * (self.K - self.K_strip + strip * self.K_strip)
        K = K.copy()
        K[0] *= k0_scale
        return K

    def solve(self, u_mm: float, *, s0_mm: float = 0.0, c_series_mm_per_n: float = 0.0, rho: float = 1.0,
              dr_mm: float = 0.0, k_scale: float = 1.0, strip: float = 1.0, k0_scale: float = 1.0
              ) -> tuple[np.ndarray, float, float]:
        """Joint angles (rad), tendon force (N) and tendon shortening at the finger (mm) for a
        servo take-up of u_mm (drum radius x horn angle)."""
        r = self.arms(rho, dr_mm)
        K = self.stiffness(k_scale, strip, k0_scale)
        C = float((r ** 2 / K).sum())                         # m / N
        u = max(0.0, u_mm - s0_mm) / 1000.0
        F = u / (C + 1.0 / self.kp + c_series_mm_per_n / 1000.0) if u > 0 else 0.0
        F = min(F, self.cap)
        theta = F * r / K
        return theta, F, 1000.0 * F * C

    # -- kinematics
    def tip_xz(self, theta: np.ndarray, point: str = "pin") -> np.ndarray:
        """`point` ("pin" or "tip": the tip top) in the root frame after rotating joint j about
        its straight-pose anchor by theta_j (positive to the flexion side, +x), distal first."""
        p = (self.pin if point == "pin" else self.tip).copy()
        for a, th in zip(self.anchors[::-1], np.asarray(theta)[::-1]):
            c, s = math.cos(th), math.sin(th)
            v = p - a
            p = a + np.array([c * v[0] + s * v[1], -s * v[0] + c * v[1]])
        return p

    def chord(self, theta: np.ndarray, axial_mm: float = 0.0, point: str = "pin") -> tuple[float, float]:
        """(chord angle deg from the root top centre to `point`, chord length mm), the chord
        shortened by `axial_mm` (axial shortening of the chain, along the chord)."""
        v = self.tip_xz(theta, point) - self.base
        L = 1000.0 * float(np.hypot(*v)) - axial_mm
        return math.degrees(math.atan2(v[0], v[1])), L


def predict(chain: Chain, u_mm: np.ndarray, p: dict) -> dict[str, np.ndarray]:
    """Per take-up: total curl (deg, = tip rotation), chord angle (deg), chord length (mm),
    tendon force (N), joint angles (deg). `p` keys: the `Chain.solve` keywords plus `c_axial`
    (mm/N: the part of c_series that is axial shortening of the chain, shortens the chord)."""
    kw = {k: v for k, v in p.items() if k != "c_axial"}
    out = {"curl": [], "chord": [], "chord_len": [], "F": [], "joints": []}
    for u in np.atleast_1d(u_mm):
        th, F, _ = chain.solve(float(u), **kw)
        a, L = chain.chord(th, axial_mm=F * p.get("c_axial", 0.0))
        out["curl"].append(math.degrees(th.sum()))
        out["chord"].append(a)
        out["chord_len"].append(L)
        out["F"].append(F)
        out["joints"].append(np.degrees(th))
    return {k: np.array(v) for k, v in out.items()}


# Candidate models: name -> (free parameter names, bounds, fixed values, mechanism letter(s)).
# Dead bands are per run (`s0_1`, `s0_2`, `s0_3`); the rest are shared by the three runs.
MODELS: dict[str, dict] = {
    "M0_sim_default": {"free": [], "mech": "none"},
    "a1_deadband": {"free": ["s0_1", "s0_2", "s0_3"], "mech": "a"},
    "a2_series": {"free": ["c_series_mm_per_n"], "mech": "a/b/e"},
    "a3_deadband_series": {"free": ["s0_1", "s0_2", "s0_3", "c_series_mm_per_n"], "mech": "a/b/e"},
    "c_strip_off_deadband": {"free": ["s0_1", "s0_2", "s0_3"], "fixed": {"strip": 0.0}, "mech": "c"},
    "c_strip_off_series": {"free": ["s0_1", "s0_2", "s0_3", "c_series_mm_per_n"], "fixed": {"strip": 0.0},
                           "mech": "c+a"},
    "d_arm_factor": {"free": ["rho"], "mech": "d"},
    "d_arm_factor_deadband": {"free": ["s0_1", "s0_2", "s0_3", "rho"], "mech": "d+a"},
    "d_arm_minus_channel": {"free": ["s0_1", "s0_2", "s0_3"], "fixed": {"dr_mm": 0.68}, "mech": "d (bounded)"},
    "e_root_soft_deadband": {"free": ["s0_1", "s0_2", "s0_3", "k0_scale"], "mech": "e"},
    # with the AX-12A load reading as a second data set: separates k_scale from c_series
    "a3_series_kscale_load": {"free": ["s0_1", "s0_2", "s0_3", "c_series_mm_per_n", "k_scale"], "mech": "a/b/e",
                              "load": True},
}
BOUNDS = {"s0_1": (0.0, 19.6), "s0_2": (0.0, 19.6), "s0_3": (0.0, 19.6), "c_series_mm_per_n": (0.0, 200.0),
          "rho": (0.01, 1.0), "k0_scale": (0.01, 1.0), "dr_mm": (0.0, 0.68), "k_scale": (0.1, 30.0)}
X0 = {"s0_1": 1.0, "s0_2": 4.0, "s0_3": 8.0, "c_series_mm_per_n": 5.0, "rho": 0.2, "k0_scale": 0.3,
      "dr_mm": 0.3, "k_scale": 3.0}


def params_for_run(model: str, x: dict, run: int) -> dict:
    spec = MODELS[model]
    p = dict(spec.get("fixed", {}))
    for k, v in x.items():
        if k.startswith("s0_"):
            if int(k[3:]) == run:
                p["s0_mm"] = v
        else:
            p[k] = v
    return p


def residuals(chain: Chain, model: str, x: dict, data: list[dict], key: str = "chord",
              load: list[dict] | None = None) -> np.ndarray:
    """(model - measured) / uncertainty over the data rows (dicts with run, u_mm, value, unc),
    then, for models with `load`, over the load rows (run, u_mm, F, unc in N)."""
    res = []
    for run in sorted({d["run"] for d in data}):
        rows = [d for d in data if d["run"] == run]
        pr = predict(chain, np.array([d["u_mm"] for d in rows]), params_for_run(model, x, run))
        ref = predict(chain, np.array([0.0]), params_for_run(model, x, run))[key][0]
        for d, v in zip(rows, pr[key]):
            res.append((v - ref - d["value"]) / d["unc"])
    if load and MODELS[model].get("load"):
        for d in load:
            F = predict(chain, np.array([d["u_mm"]]), params_for_run(model, x, d["run"]))["F"][0]
            res.append((F - d["F"]) / d["unc"])
    return np.array(res)


def fit(chain: Chain, model: str, data: list[dict], key: str = "chord", load: list[dict] | None = None) -> dict:
    """Weighted least squares of `model` against the measured deltas (relative to each run's
    step 0). Returns the parameters, chi2, the RMSE in degrees, n, k and AIC = chi2 + 2k."""
    from scipy.optimize import least_squares

    free = MODELS[model]["free"]
    data = sorted(data, key=lambda d: d["run"])   # the order `residuals` returns
    if not free:
        r = residuals(chain, model, {}, data, key, load)
        x = {}
    else:
        lo = [BOUNDS[k][0] for k in free]
        hi = [BOUNDS[k][1] for k in free]
        best = None
        starts = [[X0[k] for k in free]]
        starts += [[lo[i] + f * (hi[i] - lo[i]) for i in range(len(free))] for f in (0.05, 0.3, 0.6)]
        for x0 in starts:
            sol = least_squares(lambda v: residuals(chain, model, dict(zip(free, v)), data, key, load),
                                np.clip(x0, lo, hi), bounds=(lo, hi), diff_step=1e-3)
            if best is None or sol.cost < best.cost:
                best = sol
        x = dict(zip(free, (float(v) for v in best.x)))
        r = residuals(chain, model, x, data, key, load)
    unc = np.array([d["unc"] for d in data])
    rc = r[:len(data)]                               # the curl rows (load rows follow)
    chi2 = float((rc ** 2).sum())
    rmse = float(np.sqrt(np.mean((rc * unc) ** 2)))
    out = {"model": model, "mech": MODELS[model]["mech"], "params": x, "chi2": chi2, "rmse_deg": rmse,
           "n": len(rc), "k": len(free), "aic": chi2 + 2 * len(free)}
    if len(r) > len(data):
        out["chi2_load"] = float((r[len(data):] ** 2).sum())
    return out
