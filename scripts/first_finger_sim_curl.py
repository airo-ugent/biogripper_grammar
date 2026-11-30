"""Simulated bench curl of the first finger, design cfd08e0de7ef finger 0 (plan Task 17 reference).

Bench configuration (hardware/assembly/first-finger-cfd08e0de7ef.md): one finger, root screwed
to a plate (the root is fixed to the world, finger pointing up), XL330-M288-T at 5 V in position
mode on a 10 mm spool, no palm, no loops, return strip glued at the root and the tip. The MJCF is
`build_mjcf` on `select_fingers(design, [0])` with `spool_mode="position"`; the strip is modelled
two ways: (a) `strip_model="bending"` (the MJCF default) and (b) `strip_model="tension"` with
pretension 0 N and 15 N.

Body masses (since 2026-10-20, docs/research/2026-10-20-mjcf-masses.md): the compiled parts'
masses (`build_mjcf.body_masses`) of a fresh compile of cfd08e0de7ef (`--compile-dir`, compiled
there when it has no compile.json), without the link loops (the bench has none); the return strip
spread over the segments. `--box-mass` gives the box estimate of the 2026-10-19 table.

Full travel: the flexor tendon's length with every joint straight minus its length with every
joint at its upper stop (the chain's flexion-side path difference at full curl, MJCF geometry).
The spool target goes in 10 % steps of that travel, each held 1 s; the state at the end of each
hold is one row of the CSV.

  uv run python scripts/first_finger_sim_curl.py            # CSV and the reconciliation numbers
  uv run python scripts/first_finger_sim_curl.py --video    # plus the 2x side-view video of (b)
  uv run python scripts/first_finger_sim_curl.py --box-mass --csv-out x.csv   # the box masses
  uv run python scripts/first_finger_sim_curl.py --v3       # v3 finger ac1f4f7a1a4c on the AX-12A

v3 mode (2026-11-04, experiments/calibration/first-finger-v3-sim-curl.md): finger 0 of design
ac1f4f7a1a4c (one-piece TPU chain, `tests/cad/data/first_finger_v3_ac1f4f7a1a4c.json`), body
masses from a compile into the git-ignored `build/first-finger-v3/`, the MJCF's one-piece joints
(bridge stiffness, hinge at the bridge axis, gap extension stops; the root joint's stop 0 deg as
for v2), AX-12A in position mode on the 11.5 mm drum with Torque Limit 205 / 1023: force cap
205 / 1023 x 1.5 N m / 11.5 mm, kp = params.yaml kp x 205 / 1023 (the compliance slope ramps to
the Torque Limit). Same steps, holds and strip models as v2; rows to
`experiments/calibration/first-finger-v3-sim-curl.csv`, a side-view PNG at 50 and 100 % with `--png`.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import pathlib

import mujoco
import numpy as np

from biogripper.compiler.mjcf.build_mjcf import body_masses, build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design

ROOT = pathlib.Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/vertebral_3finger.json"
DESIGN_ID = "cfd08e0de7ef"
CSV_OUT = ROOT / "experiments/calibration/first-finger-sim-curl.csv"
COMPILE_DIR = ROOT / "build/first-finger-sim"   # git-ignored; fresh compile for the part masses
HOLD_S = 1.0
STEPS = 11
LOCK_TOL_DEG = 1.0          # a joint within this of its upper stop counts as at its lock
MOUNT_Z = 0.05              # plate top; the finger points up (+z)
EXTENSION_STOP_DEG = 0.0    # bench chain: dorsal end faces abut when straight (MJCF default -5 deg)
VARIANTS = [("a_bending", "bending", None), ("b_tension_0N", "tension", 0.0), ("b_tension_15N", "tension", 15.0)]


def _r(x: float, n: int) -> float:
    return round(x, n) + 0.0   # no "-0.0" in the CSV


def bench_design() -> Design:
    """cfd08e0de7ef: the fixture with PLA roots (build/first-finger-v2/design.json)."""
    raw = json.loads(FIXTURE.read_text())
    for f in raw["fingers"]:
        f["root"]["params"]["material"] = "pla"
    d = Design.model_validate(raw)
    assert d.design_id == DESIGN_ID, d.design_id
    return d


def single_finger(d: Design) -> Design:
    return d.model_copy(update={"fingers": [d.fingers[0]]})


def bench_masses(reg=None, folder: pathlib.Path = COMPILE_DIR) -> dict[str, float]:
    """Body masses of finger 0 from the compiled parts (compiled into `folder` if needed),
    without the link loops: the bench finger has none."""
    from biogripper.compiler.cad.assemble import compile_design

    cj = folder / DESIGN_ID / "compile.json"
    if not cj.exists():
        compile_design(bench_design(), reg or load_registry(), root=folder)
    parts = [p for p in json.loads(cj.read_text())["parts"]
             if p["name"].startswith("f0_") and p["name"] != "f0_loops"]
    return body_masses(parts)


def bench_model(strip_model: str, pretension: float | None, reg=None, cal=None, meshes=None,
                extension_stop_deg: float | None = EXTENSION_STOP_DEG,
                part_masses: dict[str, float] | None = None) -> mujoco.MjModel:
    reg = reg or load_registry()
    cal = cal or CalibParams.load()
    xml = build_mjcf(single_finger(bench_design()), reg, cal, mount_pos=(0.0, 0.0, MOUNT_Z),
                     mount_quat=(1.0, 0.0, 0.0, 0.0), strip_model=strip_model,
                     strip_pretension_n=pretension, spool_mode="position", meshes=meshes,
                     part_masses=part_masses)
    m = mujoco.MjModel.from_xml_string(xml)
    if extension_stop_deg is not None:
        # the vertebrae's dorsal end faces abut in the straight pose (compiler/cad/vertebra.py):
        # the bench chain cannot hyperextend; the MJCF default keeps LOWER_DEG = -5 deg
        for j in range(11):
            jid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f0_j{j}")
            m.jnt_range[jid, 0] = math.radians(extension_stop_deg)
    return m


class Bench:
    def __init__(self, m: mujoco.MjModel, cal: CalibParams):
        self.m, self.d = m, mujoco.MjData(m)
        ids = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f0_j{j}") for j in range(11)]
        self.qadr = np.array([m.jnt_qposadr[i] for i in ids])
        self.hi = np.array([m.jnt_range[i, 1] for i in ids])
        self.ten = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_tendon")
        self.strip = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_strip")
        self.act = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_act")
        self.tip = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, "f0_tip")
        self.root = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_root")
        sv = cal.servo("xl330_m288")
        self.r = 0.010
        self.stall = sv.stall_torque_nm
        # straight and fully curled flexor lengths (kinematics only)
        mujoco.mj_forward(m, self.d)
        self.L0 = float(self.d.ten_length[self.ten])
        self.tip0 = self.d.site_xpos[self.tip].copy()
        self.d.qpos[self.qadr] = self.hi
        mujoco.mj_forward(m, self.d)
        self.L1 = float(self.d.ten_length[self.ten])
        self.d.qpos[:] = 0
        mujoco.mj_forward(m, self.d)
        self.travel = self.L0 - self.L1

    def strip_tension(self) -> float:
        if self.strip < 0:
            return float("nan")
        L = self.d.ten_length[self.strip]
        hi = self.m.tendon_lengthspring[self.strip, 1]
        return float(self.m.tendon_stiffness[self.strip] * max(0.0, L - hi))

    def row(self, k: int) -> dict:
        d = self.d
        q = d.qpos[self.qadr]
        F = -float(d.actuator_force[self.act])
        # tip in the root frame: x ventral (the curl side), z along the straight finger
        tip = d.xmat[self.root].reshape(3, 3).T @ (d.site_xpos[self.tip] - d.xpos[self.root])
        locked = [j for j in range(11) if q[j] >= self.hi[j] - math.radians(LOCK_TOL_DEG)]
        return {
            "step": k, "pull_pct": 10 * k,
            "spool_deg": _r(math.degrees(k / 10 * self.travel / self.r), 1),
            "tendon_target_mm": _r(1000 * k / 10 * self.travel, 2),
            "tendon_shortening_mm": _r(1000 * (self.L0 - d.ten_length[self.ten]), 2),
            "curl_deg": _r(math.degrees(float(q.sum())), 1),
            "tip_x_mm": _r(1000 * float(tip[0]), 1), "tip_z_mm": _r(1000 * float(tip[2]), 1),
            "tendon_force_n": _r(F, 2), "servo_torque_nm": _r(F * self.r, 3),
            "torque_of_stall": _r(F * self.r / self.stall, 2),
            "stalled": int(F >= 0.995 * self.stall / self.r),
            "strip_tension_n": _r(self.strip_tension(), 2),
            "joints_at_lock": len(locked), "locked_joints": " ".join(f"j{j}" for j in locked),
            "max_joint_speed_deg_s": _r(math.degrees(float(np.abs(d.qvel[self.qadr]).max())), 2),
            "joint_deg": " ".join(f"{_r(math.degrees(x), 1):.1f}" for x in q),
        }

    def run(self, each=None) -> list[dict]:
        rows = []
        n = round(HOLD_S / self.m.opt.timestep)
        for k in range(STEPS):
            self.d.ctrl[self.act] = self.L0 - k / 10 * self.travel
            for i in range(n):
                mujoco.mj_step(self.m, self.d)
                if each is not None:
                    each(k, i)
            rows.append(self.row(k))
        return rows


def smoke_curl_fixture() -> dict:
    """"About 180 degrees per finger" (Research Plan line 29, Task 14): `mjcf_smoke.curl_run` on
    the 3-finger fixture (PETG roots, design a460bbd39fbb), hand hanging, every spool in current
    mode ramped to 0.6 of its maximum pull over 0.5 s, 2 s in all; curl per finger."""
    from biogripper.sim.mjcf_smoke import curl_run

    reg, cal = load_registry(), CalibParams.load()
    d = Design.model_validate_json(FIXTURE.read_text())
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    data = mujoco.MjData(m)
    res = curl_run(m, data=data)
    per = [math.degrees(sum(data.qpos[m.jnt_qposadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f{i}_j{j}")]]
                            for j in range(11))) for i in range(3)]
    return {"design_id": d.design_id, "mean_abs_per_finger_deg": math.degrees(res.sum_abs_finger_q_rad) / 3,
            "per_finger_deg": [round(x, 1) for x in per]}


def video_curl() -> dict:
    """"190 degrees at 30 % pull" (scratchpad/render/curl_cfd08e0de7ef_f0.mp4): `rollout.curl` on
    finger 0 of cfd08e0de7ef with g_max 0.3 (current mode, 30 % of 52 N), hand hanging tool-down
    on the free-floating mount, 6 s clip (ramp 0.6 to 2.7 s, hold to 3.3 s, release)."""
    from biogripper.viz import rollout
    from biogripper.viz.geoms import MeshCache

    reg, cal = load_registry(), CalibParams.load()
    dm = rollout.select_fingers(bench_design(), [0])
    trace: list[float] = []

    def snapper(sc, cache, materials, subject):
        ids = [sc.model.jnt_qposadr[mujoco.mj_name2id(sc.model, mujoco.mjtObj.mjOBJ_JOINT, f"f0_j{j}")]
               for j in range(11)]
        return lambda: trace.append(math.degrees(float(sc.data.qpos[ids].sum()))) or []

    orig = rollout._snapper
    rollout._snapper = snapper
    try:
        rollout.curl(dm, reg, cal, cache=MeshCache(ROOT / "scratchpad/render/_curl_probe"), g_max=0.3)
    finally:
        rollout._snapper = orig
    fps, sec = 24, 6.0
    return {"max_deg": round(max(trace), 1), "at_hold_end_deg": round(trace[int(0.55 * sec * fps) - 1], 1)}


def strip_modulus_sensitivity(reg, cal, factors=(0.5, 0.25), part_masses=None) -> list[dict]:
    """Model (b) at 0 N pretension with the strip stiffness scaled (E x factor)."""
    out = []
    for fac in factors:
        m = bench_model("tension", 0.0, reg, cal, part_masses=part_masses)
        s = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_strip")
        m.tendon_stiffness[s] *= fac
        m.tendon_damping[s] *= fac
        rows = Bench(m, cal).run()
        out.append({"E_mpa": round(cal.modulus_mpa("tpu95a") * fac, 1),
                    "rows": [(r["step"], r["curl_deg"], r["tendon_force_n"], r["strip_tension_n"], r["joints_at_lock"])
                             for r in rows]})
    return out


# ------------------------------------------------------------------ v3 (2026-11-04)
V3_FILE = ROOT / "tests/cad/data/first_finger_v3_ac1f4f7a1a4c.json"
V3_ID = "ac1f4f7a1a4c"
V3_COMPILE_DIR = ROOT / "build/first-finger-v3"   # git-ignored
V3_CSV = ROOT / "experiments/calibration/first-finger-v3-sim-curl.csv"
V3_PNG = ROOT / "docs/decisions/fig/2026-11-04-first-finger-v3-sim-curl.png"
V3_SERVO = "ax12a"
V3_DRUM_M = 0.0115
V3_TORQUE_LIMIT = 205            # AX-12A Torque Limit (address 34) and Max Torque (14), of 1023
AX_TORQUE_LIMIT_FULL = 1023
V3_ROOT_EXTENSION_STOP_DEG = 0.0  # root and seg00 are two parts whose dorsal faces abut; the bridged
                                  # joints keep the MJCF's print-gap stops (2.1 to 6.0 deg)


def v3_design() -> Design:
    d = Design.model_validate_json(V3_FILE.read_text())
    assert d.design_id == V3_ID, d.design_id
    return d


def v3_masses(reg=None, folder: pathlib.Path = V3_COMPILE_DIR) -> dict[str, float]:
    """Body masses of v3 finger 0 from its compiled parts (compiled into `folder` if needed)."""
    from biogripper.compiler.cad.assemble import compile_design

    cj = folder / V3_ID / "compile.json"
    if not cj.exists():
        compile_design(v3_design(), reg or load_registry(), root=folder, finger=0)
    parts = [p for p in json.loads(cj.read_text())["parts"] if p["name"].startswith("f0_")]
    return body_masses(parts)


def v3_cap(cal: CalibParams, torque_limit: int = V3_TORQUE_LIMIT) -> tuple[float, float]:
    """(tendon force cap N, servo kp N m/rad) at the AX-12A Torque Limit `torque_limit`."""
    sv = cal.servo(V3_SERVO)
    frac = torque_limit / AX_TORQUE_LIMIT_FULL
    return frac * sv.stall_torque_nm / V3_DRUM_M, frac * sv.kp_nm_per_rad


def v3_model(strip_model: str, pretension: float | None, reg=None, cal=None,
             part_masses: dict[str, float] | None = None, torque_limit: int = V3_TORQUE_LIMIT,
             bridge_factor: float = 1.0) -> mujoco.MjModel:
    from biogripper.compiler.mjcf.build_mjcf import one_piece_bridges

    reg = reg or load_registry()
    cal = cal or CalibParams.load()
    d = v3_design()
    xml = build_mjcf(single_finger(d), reg, cal, mount_pos=(0.0, 0.0, MOUNT_Z),
                     mount_quat=(1.0, 0.0, 0.0, 0.0), strip_model=strip_model,
                     strip_pretension_n=pretension, spool_mode="position", part_masses=part_masses)
    m = mujoco.MjModel.from_xml_string(xml)
    j0 = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_j0")
    m.jnt_range[j0, 0] = math.radians(V3_ROOT_EXTENSION_STOP_DEG)
    if bridge_factor != 1.0:   # sensitivity only: scale the bridges' share of each joint's stiffness
        for j, e in one_piece_bridges(d.fingers[0], reg, cal.modulus_mpa("tpu95a")).items():
            if j != "tip":
                jid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f0_j{j}")
                m.jnt_stiffness[jid] += (bridge_factor - 1.0) * e["stiffness_nmm_per_rad"] / 1000
    cap, kp = v3_cap(cal, torque_limit)
    a = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_act")
    m.actuator_gainprm[a, 0] = kp / V3_DRUM_M ** 2
    m.actuator_biasprm[a, 1] = -kp / V3_DRUM_M ** 2
    m.actuator_forcerange[a] = (-cap, 0.0)
    return m


class BenchV3(Bench):
    """The v2 bench on the AX-12A: drum 11.5 mm, force cap at the Torque Limit."""

    def __init__(self, m: mujoco.MjModel, cal: CalibParams, torque_limit: int = V3_TORQUE_LIMIT):
        super().__init__(m, cal)
        sv = cal.servo(V3_SERVO)
        self.r = V3_DRUM_M
        self.stall = sv.stall_torque_nm
        self.cap, self.kp = v3_cap(cal, torque_limit)

    def row(self, k: int) -> dict:
        r = super().row(k)
        F = r["tendon_force_n"]
        r["servo_deg"] = r.pop("spool_deg")
        r["ax12a_units"] = round(k / 10 * self.travel / self.r / math.radians(300 / 1023))
        r["torque_of_cap"] = _r(F / self.cap, 2)
        r["stalled"] = int(F >= 0.995 * self.cap)
        return r


V3_VARIANTS = VARIANTS


def v3_rows(reg, cal, masses, bridge_factor: float = 1.0) -> tuple[list[dict], dict]:
    rows, info = [], {}
    for name, sm, pre in V3_VARIANTS:
        b = BenchV3(v3_model(sm, pre, reg, cal, part_masses=masses, bridge_factor=bridge_factor), cal)
        info[name] = {"L0_mm": 1000 * b.L0, "L1_mm": 1000 * b.L1, "travel_mm": 1000 * b.travel,
                      "spool_deg": math.degrees(b.travel / b.r), "stops_deg": math.degrees(b.hi.sum()),
                      "cap_n": b.cap, "kp_nm_per_rad": b.kp}
        if b.strip >= 0:
            info[name]["strip_k_n_per_m"] = float(b.m.tendon_stiffness[b.strip])
        for r in b.run():
            rows.append({"model": name, **r})
    return rows, info


def v3_main(args) -> None:
    reg, cal = load_registry(), CalibParams.load()
    masses = v3_masses(reg, pathlib.Path(args.compile_dir if args.compile_dir != str(COMPILE_DIR) else V3_COMPILE_DIR))
    print("body masses (g):", {k: round(1000 * v, 3) for k, v in masses.items()})
    cap, kp = v3_cap(cal)
    print(f"AX-12A Torque Limit {V3_TORQUE_LIMIT}/1023: torque {cap * V3_DRUM_M:.4f} N m, tendon cap {cap:.2f} N "
          f"on {1000 * V3_DRUM_M} mm, kp {kp:.3f} N m/rad ({kp / V3_DRUM_M ** 2:.0f} N/m on the tendon)")
    rows, info = v3_rows(reg, cal, masses)
    for k, v in info.items():
        print(k, {a: round(b, 3) for a, b in v.items()})
    for r in rows:
        print(r["model"], {k: r[k] for k in ("step", "servo_deg", "curl_deg", "tip_x_mm", "tip_z_mm", "tendon_force_n",
                                             "torque_of_cap", "stalled", "strip_tension_n", "locked_joints",
                                             "max_joint_speed_deg_s", "joint_deg")})
    out = pathlib.Path(args.csv_out if args.csv_out != str(CSV_OUT) else V3_CSV)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {out}")
    for fac in (0.0, 2.0):
        rs, _ = v3_rows(reg, cal, masses, bridge_factor=fac)
        print(f"bridges x {fac:g}: (model, step, curl, tendon N, stalled)",
              [(r["model"], r["step"], r["curl_deg"], r["tendon_force_n"], r["stalled"]) for r in rs if r["step"] in (3, 5, 10)])
    if args.png:
        v3_png(pathlib.Path(args.png_out), reg, cal, masses)


def v3_png(out: pathlib.Path, reg, cal, masses) -> None:
    """Side view (the hinge axis out of the page) of the MJCF primitives at the end of the 50 % and
    100 % holds, models (a) and (b) 0 N: boxes, flexor (blue) and strip (red) paths."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon

    panels = [("a_bending", "bending", None), ("b_tension_0N", "tension", 0.0)]
    fig, axes = plt.subplots(1, 4, figsize=(16, 5.2))
    col = 0
    for name, sm, pre in panels:
        b = BenchV3(v3_model(sm, pre, reg, cal, part_masses=masses), cal)
        n = round(HOLD_S / b.m.opt.timestep)
        states = {}
        nseg = len(v3_design().fingers[0].segments)
        flexor = ["f0_s_root"] + [f"f0_s{j}{e}" for j in range(nseg) for e in ("p", "")]
        strip = ["f0_r_root"] + [f"f0_r{j}{e}" for j in range(nseg) for e in ("p", "d")] + ["f0_r_tip"]
        for k in range(STEPS):
            b.d.ctrl[b.act] = b.L0 - k / 10 * b.travel
            for _ in range(n):
                mujoco.mj_step(b.m, b.d)
            if k in (5, 10):
                # everything in the root frame: x to the flexion side, z along the straight finger
                R0, p0 = b.d.xmat[b.root].reshape(3, 3), b.d.xpos[b.root]
                to_root = lambda w, R0=R0, p0=p0: R0.T @ (w - p0)   # noqa: E731
                boxes = []
                for g in range(b.m.ngeom):
                    gname = mujoco.mj_id2name(b.m, mujoco.mjtObj.mjOBJ_GEOM, g) or ""
                    if not gname.startswith("f0_") or b.m.geom_type[g] != mujoco.mjtGeom.mjGEOM_BOX:
                        continue
                    hx, _, hz = b.m.geom_size[g]
                    R = b.d.geom_xmat[g].reshape(3, 3)
                    boxes.append((gname, [to_root(b.d.geom_xpos[g] + R @ np.array([sx * hx, 0.0, sz * hz]))
                                          for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1))]))
                paths = {}
                for tag, names in (("flexor", flexor), ("strip", strip)):
                    ids = [mujoco.mj_name2id(b.m, mujoco.mjtObj.mjOBJ_SITE, x) for x in names]
                    if all(i >= 0 for i in ids):
                        paths[tag] = np.array([to_root(b.d.site_xpos[i]) for i in ids])
                states[k] = (boxes, paths, b.row(k))
        for k in (5, 10):
            ax = axes[col]
            col += 1
            boxes, paths, row = states[k]
            for gname, corners in boxes:
                face = "#f2a65a" if "_seg" in gname else ("#6fa8dc" if "tip" in gname else "#cccccc")
                ax.add_patch(Polygon([(c[0] * 1000, c[2] * 1000) for c in corners], closed=True,
                                     facecolor=face, edgecolor="#333333", lw=0.6))
            for tag, colr in (("flexor", "#1f3fbf"), ("strip", "#c0392b")):
                if tag in paths:
                    ax.plot(paths[tag][:, 0] * 1000, paths[tag][:, 2] * 1000, color=colr, lw=1.2)
            ax.set_aspect("equal")
            ax.set_xlim(-50, 115)
            ax.set_ylim(-40, 140)
            ax.axhline(0, color="#888888", lw=0.8, ls=":")
            label = "(a) strip as bending spring" if name == "a_bending" else "(b) strip as tension member, 0 N"
            ax.set_title(f"{label}\n{10 * k} % travel: curl {row['curl_deg']:.0f} deg, tendon {row['tendon_force_n']:.1f} N"
                         + (" (cap)" if row["stalled"] else ""), fontsize=10)
            ax.set_xlabel("x to the flexion side (mm, root frame)")
            if col == 1:
                ax.set_ylabel("z along the straight finger (mm, root origin)")
    fig.suptitle(f"v3 finger {V3_ID} f0, AX-12A position mode, 11.5 mm drum, Torque Limit {V3_TORQUE_LIMIT}/1023 "
                 f"(MJCF primitives; blue flexor, red return strip)", fontsize=11)
    fig.tight_layout()
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=110)
    print(f"wrote {out}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", action="store_true")
    ap.add_argument("--video-out", default=str(ROOT / "scratchpad/render/curl_bench_cfd08e0de7ef.mp4"))
    ap.add_argument("--box-mass", action="store_true", help="box mass estimate (the 2026-10-19 table)")
    ap.add_argument("--compile-dir", default=str(COMPILE_DIR))
    ap.add_argument("--csv-out", default=str(CSV_OUT))
    ap.add_argument("--v3", action="store_true", help="v3 finger ac1f4f7a1a4c on the AX-12A (2026-11-04)")
    ap.add_argument("--png", action="store_true", help="with --v3: the side-view PNG at 50 and 100 %%")
    ap.add_argument("--png-out", default=str(V3_PNG))
    args = ap.parse_args()
    if args.v3:
        v3_main(args)
        return
    reg, cal = load_registry(), CalibParams.load()
    masses = None if args.box_mass else bench_masses(reg, pathlib.Path(args.compile_dir))
    if masses:
        print("body masses (g):", {k: round(1000 * v, 3) for k, v in masses.items()})
    csv_out = pathlib.Path(args.csv_out)
    out_rows = []
    for name, sm, pre in VARIANTS:
        b = Bench(bench_model(sm, pre, reg, cal, part_masses=masses), cal)
        if name == VARIANTS[0][0]:
            print(f"flexor straight {1000 * b.L0:.2f} mm, all joints at the stop {1000 * b.L1:.2f} mm: "
                  f"full travel {1000 * b.travel:.2f} mm = {math.degrees(b.travel / b.r):.1f} deg of spool "
                  f"({b.travel / b.r / (2 * math.pi):.3f} turns); stops sum {math.degrees(b.hi.sum()):.1f} deg")
        if b.strip >= 0:
            m = b.m
            print(f"{name}: strip k {m.tendon_stiffness[b.strip]:.0f} N/m, slack length "
                  f"{1000 * m.tendon_lengthspring[b.strip, 1]:.2f} mm")
        for r in b.run():
            out_rows.append({"model": name, **r})
            print(name, {k: r[k] for k in ("step", "spool_deg", "curl_deg", "tip_x_mm", "tip_z_mm",
                                           "tendon_force_n", "torque_of_stall", "strip_tension_n",
                                           "joints_at_lock", "max_joint_speed_deg_s", "joint_deg")})
    csv_out.parent.mkdir(parents=True, exist_ok=True)
    with csv_out.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out_rows[0]))
        w.writeheader()
        w.writerows(out_rows)
    print(f"wrote {csv_out}")
    print("Task 14 smoke run (fixture, 3 fingers, current mode 0.6):", smoke_curl_fixture())
    print("curl video (cfd08e0de7ef f0, current mode g_max 0.3):", video_curl())
    for r in strip_modulus_sensitivity(reg, cal, part_masses=masses):
        print("model (b) 0 N, strip E", r["E_mpa"], "MPa: (step, curl, tendon N, strip N, locks)", r["rows"])
    if args.video:
        render(pathlib.Path(args.video_out), reg, cal)


def render(out: pathlib.Path, reg, cal, fps: int = 24, speed: float = 2.0, spp: int = 32,
           pretension: float = 0.0) -> None:
    """Model (b) at `pretension` (0 N: the bench's "just taut" at rest), side view along the
    hinge axis, `speed` x real time, step number and pull in the overlay; the frames at the end
    of the 50 % and 100 % holds as JPGs next to the MP4."""
    from PIL import Image, ImageDraw, ImageFont

    from biogripper.compiler.mjcf.build_mjcf import meshes_from_dir
    from biogripper.viz import mitsuba_render as MR
    from biogripper.viz.geoms import (
        MeshCache,
        extract,
        gripper_materials,
        materials_from_compile,
        subject_points,
    )

    mesh_dir = pathlib.Path("/home/biobricks/projects/biogripper_grammar/build/first-finger-v2/cfd08e0de7ef")
    meshes = {k: v for k, v in meshes_from_dir(mesh_dir).items() if k.startswith("f0_")} if mesh_dir.exists() else None
    m = bench_model("tension", pretension, reg, cal, meshes=meshes)
    b = Bench(m, cal)
    materials = gripper_materials(single_finger(bench_design()), reg)
    if mesh_dir.exists():
        materials.update(materials_from_compile(mesh_dir / "compile.json"))
    work = out.parent / f"{out.stem}_frames"
    cache = MeshCache(work / "meshes")
    frames, labels, steps = [], [], []
    every = round(speed / fps / m.opt.timestep)   # sim steps per video frame

    def each(k, i):
        if i % every == every - 1:
            mujoco.mj_kinematics(b.m, b.d)
            frames.append(extract(b.m, b.d, cache, materials, subject_bodies=("mount",)))
            q = math.degrees(float(b.d.qpos[b.qadr].sum()))
            F = -float(b.d.actuator_force[b.act])
            labels.append(f"step {k}: spool {10 * k} % of travel | curl {q:5.1f} deg | tendon {F:4.1f} N | "
                          f"t = {k * HOLD_S + (i + 1) * m.opt.timestep:4.1f} s, shown at {speed:g}x")
            steps.append(k)

    rows = b.run(each)
    pts = subject_points(frames)
    hinge = b.d.xmat[b.root].reshape(3, 3)[:, 1]
    cam = MR.fit_camera(pts, azimuth_deg=0.0, elevation_deg=5.0, aspect=16 / 9, view_axis=hinge, margin=1.2)
    size = float(np.ptp(pts, 0).max())
    MR.render_frames(frames, work, processes=8, threads=8, log=print, cam=cam, width=1280, height=720,
                     spp=spp, scale=size, ground="floor", ground_z=MOUNT_Z - 0.0005)
    files = sorted(work.glob("frame_*.png"))
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 24)
    except OSError:
        font = ImageFont.load_default()
    title = f"cfd08e0de7ef finger 0, bench model (b): return strip as tension member, {pretension:g} N pretension"
    for p, lab in zip(files, labels):
        im = Image.open(p).convert("RGB")
        dr = ImageDraw.Draw(im)
        dr.text((24, 16), title, fill=(20, 20, 20), font=font)
        dr.text((24, 48), lab, fill=(20, 20, 20), font=font)
        im.save(p)
    MR.encode_mp4(work, out, fps)
    for k, tag in ((5, "50"), (10, "100")):
        idx = max(n for n, s in enumerate(steps) if s == k)   # last frame of the hold of step k
        Image.open(files[idx]).convert("RGB").save(out.with_name(f"{out.stem}_{tag}pct.jpg"), quality=92)
    out.with_suffix(".json").write_text(json.dumps(
        {"design_id": DESIGN_ID, "model": f"b_tension_{pretension:g}N", "speed": speed, "fps": fps, "spp": spp,
         "frames": len(frames), "rows": rows, "script": "scripts/first_finger_sim_curl.py --video"}, indent=1))
    print(f"wrote {out} ({len(frames)} frames)")


if __name__ == "__main__":
    main()
