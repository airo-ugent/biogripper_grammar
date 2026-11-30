"""Why the wipe pad leaves the grasp: one cause at a time (sim-engineer, 2026-10-16).

Runs the protocol's own wipe trial (`biogripper.sim.protocol.run_trial`) for the fixture
a460bbd39fbb (or `--design`) with one variant applied at a time and tracks the pad's centre in
the flange frame at every step. Variants change the pad's contact model, the grasp policy or the
finger geometry; everything else stays at the protocol's values. MuJoCo on the CPU only.

    uv run python scripts/wipe_slip_diagnosis.py --variants all --pairs S1,S2,S3,S4 --poses 1 \
        --jobs 16 --out experiments/sim/2026-10-16-wipe-slip/diagnosis.json

Columns: held = pad within 2 cm (protocol SLIP_M) of its grasp frame from the end of the close
to the end of the wipe; steps held = 1 ms steps from the end of the close until it first leaves
2 cm; max disp = largest pad displacement from the grasp frame (mm); lost at = protocol phase
when it left; axial = share of the finger-on-pad normal force along the tool axis at the end of
the close; tip r = smallest fingertip-site distance from the pad centre in the flange xy plane
at the end of the close (pad half side 10 mm for the spike pad, 25 or 50 mm folded); success, coverage and reason as the protocol
reports them. Decision context: docs/decisions/2026-10-16-wiping-loose-pad.md.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import pathlib
import time
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")

import mujoco
import numpy as np

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")

# variant name -> (group, overrides). Keys: pad (contact model overrides for the pad flex),
# g (grip level instead of g*), g_scale (x g*), tip_gap (TIP_GAP["pad"], x pad thickness),
# depth ("press": tips into the pad, protocol PAD_DEPTH_RULE), fold (--fold: tasks.PAD_FOLD),
# start ("hand" or "tray"), regrip (grip level after the lift, protocol PAD_REGRIP_G), fingers (2: drop finger 2 of the fixture, palm finger_count 2).
VARIANTS: dict[str, tuple[str, dict]] = {
    "base": ("-", {}),            # the protocol's defaults (PAD_START, PAD_CONTACT_PRIORITY, TIP_GAP, g*)
    "before_fix": ("-", {"start": "hand", "pad": {"priority": 0}}),   # the protocol before 2026-10-16
    "no_priority": ("contact", {"pad": {"priority": 0}}),   # pad contact averaged with the gripper's defaults
    "hand_spawn": ("policy", {"start": "hand"}),   # the 2026-10-14 start: pad held still in the closing hand
    # a. contact model of the pad
    "mu_1.0": ("contact", {"pad": {"friction": 1.0}}),
    "mass_8g": ("contact", {"pad": {"mass": 0.008}}),
    "tc_4ms": ("contact", {"pad": {"solref": (0.004, 1.0)}}),
    "young_2MPa": ("contact", {"pad": {"young": 2.0e6}}),
    "grid_9x9x5": ("contact", {"pad": {"grid": (9, 5)}}),
    "one_layer": ("contact", {"pad": {"grid": (5, 2)}}),
    "margin_1mm": ("contact", {"pad": {"margin": 0.001}}),
    "radius_1mm": ("contact", {"pad": {"radius": 0.001}}),
    # b. grasp policy
    "g_0.1": ("policy", {"g": 0.1}),
    "g_0.25": ("policy", {"g": 0.25}),
    "g_1.0": ("policy", {"g": 1.0}),
    "tips_at_bottom": ("policy", {"tip_gap": 0.0}),
    "tips_top_20pc": ("policy", {"tip_gap": 0.8}),
    "mid_finger": ("policy", {"start": "hand", "tip_gap": -2.0}),
    "tray_pick": ("policy", {"start": "tray"}),
    # c. finger geometry
    "two_finger": ("geometry", {"fingers": 2}),
    # combinations on the tray pick (the loose pad on the table, request 10)
    "tray_tips_0.1": ("combo", {"start": "tray", "tip_gap": 0.1}),
    "tray_tips_0.2": ("combo", {"start": "tray", "tip_gap": 0.2}),
    "tray_mu_1.0": ("combo", {"start": "tray", "pad": {"friction": 1.0}}),
    "tray_g_0.25": ("combo", {"start": "tray", "g": 0.25}),
    "tray_g_0.02": ("combo", {"start": "tray", "g": 0.02}),
    "tray_g_0.04": ("combo", {"start": "tray", "g": 0.04}),
    "tray_g_0.07": ("combo", {"start": "tray", "g": 0.07}),
    "tray_g_0.10": ("combo", {"start": "tray", "g": 0.10}),
    "tray_g_0.07_regrip_0.2": ("combo", {"start": "tray", "g": 0.07, "regrip": 0.2}),
    "tray_g_0.07_regrip_0.3": ("combo", {"start": "tray", "g": 0.07, "regrip": 0.3}),
    "tray_g_0.07_regrip_g*": ("combo", {"start": "tray", "g": 0.07, "regrip": 0.546875}),
    "tray_g_0.04_regrip_g*": ("combo", {"start": "tray", "g": 0.04, "regrip": 0.546875}),
    "tray_tips_0.1_mu_1.0": ("combo", {"start": "tray", "tip_gap": 0.1, "pad": {"friction": 1.0}}),
    "tray_two_finger": ("combo", {"start": "tray", "fingers": 2}),
    "tray_two_finger_tips_0.1": ("combo", {"start": "tray", "fingers": 2, "tip_gap": 0.1}),
    # with the fix (pad contact priority): carry speed
    "transit_10cm_s": ("policy", {"transit": 0.10}),
    "transit_5cm_s": ("policy", {"transit": 0.05}),
    # pad size (2026-10-17): the planned depth with the tips pressed into the pad's upper 60 %
    "press_in": ("policy", {"depth": "press"}),
}



# ------------------------------------------------------------------ variant application

def _pad_xml_factory(T, over: dict):
    """Replacement for tasks.pad_xml with contact-model overrides (everything else as there)."""

    def pad_xml(center, normal, cal, lane_dir=(0.0, 1.0, 0.0), dims=None):
        dims = T.fold_dims() if dims is None else tuple(dims)
        q = T._quat_from_z(np.asarray(normal), np.asarray(lane_dir))
        E = over.get("young", T.media_param(cal, "pad_young_pa"))
        nu = T.media_param(cal, "pad_poisson")
        mu = over.get("friction", T.media_param(cal, "pad_friction"))
        # "mass" is the 20 x 20 x 5 mm pad's mass (2026-10-16 variants); a folded pad scales its own
        # mass by the same factor over the spike default (8 g: x 4). "grid" halves a folded pad's element (3 layers of vertices).
        mass = T.pad_mass(cal, dims)
        if "mass" in over:
            mass *= over["mass"] / T.media_param(cal, "pad_mass_kg")
        nx, ny, nz = T.pad_grid(dims)
        if "grid" in over:
            gx, gz = over["grid"]
            nx, ny, nz = (gx, gx, gz) if T._is_spike(dims) else (2 * nx - 1, 2 * ny - 1, 3)
        r = over.get("radius", T.PAD_VERT_R)
        sr = over.get("solref", (0.002, 1.0))
        margin = over.get("margin", 0.0)
        prio = over.get("priority", T.PAD_CONTACT_PRIORITY)
        sp = (dims[1] / (ny - 1), dims[0] / (nx - 1), dims[2] / (nz - 1))
        soft = f'solref="{sr[0]} {sr[1]}" solimp="0.99 0.999 0.0001 0.5 2"'
        return (f'<flexcomp name="pad" type="grid" dim="3" dof="trilinear" count="{ny} {nx} {nz}" '
                f'spacing="{sp[0]:.6f} {sp[1]:.6f} {sp[2]:.6f}" pos="{center[0]:.6f} {center[1]:.6f} {center[2]:.6f}" '
                f'quat="{" ".join(f"{x:.7f}" for x in q)}" radius="{r}" mass="{mass}" rgba=".9 .9 .3 1">'
                f'<elasticity young="{E}" poisson="{nu}" damping="0.002"/>'
                f'<contact priority="{prio}" condim="3" friction="{mu} 0.005 0.0001" selfcollide="none" '
                f'margin="{margin}" {soft}/>'
                f'<edge equality="false"/></flexcomp>')

    return pad_xml


_ORIG: dict = {}


def apply_variant(over: dict) -> None:
    """Reset the patched module state, then apply one variant (called in each worker per job)."""
    from biogripper.sim import protocol as P
    from biogripper.sim import tasks as T

    if not _ORIG:
        _ORIG.update(pad_xml=T.pad_xml, tip_gap=dict(P.TIP_GAP), start=T.PAD_START, regrip=P.PAD_REGRIP_G,
                     fold=T.PAD_FOLD, depth=P.PAD_DEPTH_RULE,
                     transit=P.TRANSIT_SPEED)
    T.pad_xml = _ORIG["pad_xml"] if "pad" not in over else _pad_xml_factory(T, over["pad"])
    P.TIP_GAP.clear()
    P.TIP_GAP.update(_ORIG["tip_gap"])
    if "tip_gap" in over:
        P.TIP_GAP["pad"] = over["tip_gap"]
    T.PAD_START = over.get("start", _ORIG["start"])
    T.PAD_FOLD = over.get("fold", _ORIG["fold"])
    P.PAD_DEPTH_RULE = over.get("depth", _ORIG["depth"])
    P.PAD_REGRIP_G = over.get("regrip", _ORIG["regrip"])
    P.TRANSIT_SPEED = over.get("transit", _ORIG["transit"])


def variant_design(design_json: str, over: dict) -> str:
    if over.get("fingers") != 2:
        return design_json
    d = json.loads(design_json)
    d["fingers"] = d["fingers"][:2]
    d["hub"]["params"]["finger_count"] = 2
    d["provenance"] = {**d.get("provenance", {}), "agent": "human", "parent": None}
    return json.dumps(d)


# ------------------------------------------------------------------ one tracked trial

def _job(args):
    try:
        return _job1(args)
    except (ValueError, RuntimeError) as e:   # a variant MuJoCo rejects does not stop the table
        _, name, _, pair, pose_idx, g_star, _ = args
        return {"variant": name, "pair": pair, "pose": pose_idx, "g": g_star, "success": False, "coverage": None,
                "retained": False, "reason": f"error: {e}"[:200], "held": False, "steps_held": 0,
                "max_disp_mm": None, "lost_at": "error", "grasp": None, "peak_force_n": None}


def _job1(args):
    design_json, name, over, pair, pose_idx, g_star, info = args
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim import tasks as T
    from biogripper.sim.backend import MujocoBackend

    apply_variant(over)
    reg, cal = load_registry(), CalibParams.load()
    design = Design.model_validate_json(design_json)
    task = next(t for t in T.load_tasks("surface") if t.id == pair)
    pose = task.poses[pose_idx]
    g = over.get("g", g_star * over.get("g_scale", 1.0))
    trace: list = []
    state: dict = {"run": None}
    orig_init, orig_go = P._Run.__init__, P._Run.go

    def init(self, be, sc):
        orig_init(self, be, sc)
        state["run"] = self

    def go(self, n, target, each=None):
        m, d = self.m, self.d
        f = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "pad")
        va, vn = m.flex_vertadr[f], m.flex_vertnum[f]

        padg = self.be.group(self.sc, flexes=("pad",))
        surf = self.be.group(self.sc, geom_prefixes=("surface", "pipe_block"))

        def each2(k):
            pf, Rf = self.be.flange_pose(self.sc)
            c = d.flexvert_xpos[va:va + vn].mean(0)
            f_s = self.be.force_between(self.sc, padg, surf)[0] if self.peak_pair is not None else 0.0
            trace.append((self.sc.steps, *((c - pf) @ Rf), *c, self.sc.grip_g, self.peak_pair is not None, f_s))
            return each(k) if each is not None else False

        return orig_go(self, n, target, each2)

    P._Run.__init__, P._Run.go = init, go
    snap: dict = {}
    orig_grip = MujocoBackend.set_grip

    def set_grip(self, sc, gg):
        orig_grip(self, sc, gg)
        # end of the close ramp plus the hold: snapshot the grasp once, CLOSE_HOLD_S after g is reached
        if gg >= g - 1e-12 and "k_full" not in snap:
            snap["k_full"] = sc.steps
        if "k_full" in snap and "done" not in snap and sc.steps >= snap["k_full"] + P._n(P.CLOSE_HOLD_S) - 1:
            snap["done"] = _grasp_snapshot(self, sc)

    MujocoBackend.set_grip = set_grip
    t0 = time.perf_counter()
    try:
        res = P.run_trial(design, reg, cal, task, pose, MujocoBackend(), g, info)
    finally:
        P._Run.__init__, P._Run.go = orig_init, orig_go
        MujocoBackend.set_grip = orig_grip
    tr = np.array(trace)
    out = {"variant": name, "pair": pair, "pose": pose_idx, "g": g, "success": res.success,
           "coverage": res.coverage, "retained": res.retained, "reason": res.reason,
           "peak_force_n": res.peak_force_n, "wall_s": time.perf_counter() - t0, "sim_s": res.sim_s}
    out.update(_track(tr, snap, P))
    return out


def _grasp_snapshot(be, sc) -> dict:
    """At the end of the close and hold: finger-on-pad force, its axial share, tip radii."""
    m, d = sc.model, sc.data
    pf, Rf = be.flange_pose(sc)
    f = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "pad")
    va, vn = m.flex_vertadr[f], m.flex_vertnum[f]
    V = (d.flexvert_xpos[va:va + vn] - pf) @ Rf
    c = V.mean(0)
    tot = ax = 0.0
    pen = []
    f6 = np.zeros(6)
    for i in range(d.ncon):
        con = d.contact[i]
        if f not in con.flex or con.efc_address < 0:
            continue
        g = con.geom[0] if con.geom[0] >= 0 else con.geom[1]
        if g < 0 or not sc.gripper.geoms[g]:
            continue
        mujoco.mj_contactForce(m, d, i, f6)
        tot += f6[0]
        ax += f6[0] * abs(con.frame[:3] @ Rf[:, 2])
        pen.append(-con.dist)
    tips, tip_h = [], []
    i = 0
    while (s := mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_tip")) >= 0:
        p = (d.site_xpos[s] - pf) @ Rf
        tips.append(float(np.hypot(*(p[:2] - c[:2]))))
        # lowest point of the tip geom above the pad bottom (tool axis points down: z grows downward)
        gt = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, f"f{i}_tip_geom")
        if gt >= 0:
            Rg = d.geom_xmat[gt].reshape(3, 3)
            corners = np.array([[sx, sy, sz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]) * m.geom_size[gt]
            zc = ((d.geom_xpos[gt] + corners @ Rg.T - pf) @ Rf)[:, 2]
            tip_h.append(round(float(V[:, 2].max() - zc.max()) * 1e3, 1))
        i += 1
    curl = 0.0
    for j in range(m.njnt):
        if m.joint(j).name.startswith("f0_j") and m.jnt_type[j] == mujoco.mjtJoint.mjJNT_HINGE:
            curl += float(d.qpos[m.jnt_qposadr[j]])
    return {"step": int(sc.steps), "finger_pad_n": float(tot), "axial_share": float(ax / tot) if tot > 0 else None,
            "max_pen_mm": float(max(pen) * 1e3) if pen else 0.0, "n_contacts": len(pen),
            "tip_r_mm": [round(t * 1e3, 1) for t in tips], "tip_above_pad_bottom_mm": tip_h,
            "pad_extent_mm": [round(float(x) * 1e3, 1) for x in V.max(0) - V.min(0)],
            "f0_curl_deg": math.degrees(curl)}


def _track(tr: np.ndarray, snap: dict, P) -> dict:
    g = snap.get("done")
    if g is None or len(tr) == 0:
        return {"held": False, "steps_held": 0, "max_disp_mm": None, "lost_at": "close", "grasp": g}
    k0 = g["step"]
    steps = tr[:, 0]
    i0 = int(np.searchsorted(steps, k0))
    ref = tr[i0, 1:4]
    disp = np.linalg.norm(tr[i0:, 1:4] - ref, axis=1)
    out_i = np.flatnonzero(disp > P.SLIP_M)
    held = len(out_i) == 0
    k_lost = None if held else int(i0 + out_i[0])
    lost_at, vdir = None, None
    if not held:
        carry_i = np.flatnonzero(tr[:, 8] > 0)
        k_carry = int(carry_i[0]) if len(carry_i) else len(tr)
        touch_i = np.flatnonzero(tr[:, 9] > 0.5)
        k_touch = int(touch_i[0]) if len(touch_i) else len(tr)
        lost_at = ("settle/lift" if k_lost < k_carry else "carry" if k_lost < k_touch
                   else f"wipe +{k_lost - k_touch} ms")
        j0 = max(i0, k_lost - 20)
        v = (tr[k_lost, 1:4] - tr[j0, 1:4]) / max(1, (k_lost - j0)) * 1000.0     # m/s, flange frame
        vw = (tr[k_lost, 4:7] - tr[j0, 4:7]) / max(1, (k_lost - j0)) * 1000.0    # m/s, world
        vdir = {"flange": [round(float(x), 3) for x in v], "world": [round(float(x), 3) for x in vw]}
    return {"held": held, "steps_held": int(len(disp) if held else out_i[0]),
            "max_disp_mm": float(disp.max() * 1e3), "lost_at": lost_at, "lost_velocity_m_s": vdir, "grasp": g}


# ------------------------------------------------------------------ main

def print_table(rows: list[dict]) -> None:
    print(f"{'variant':24s} {'group':8s} {'pair':4s} {'pose':4s} {'g':>5s} {'held':4s} {'steps held':>10s} "
          f"{'max disp mm':>11s} {'lost at':14s} {'axial':>5s} {'pen mm':>6s} {'F_fp N':>6s} {'tip r mm':18s} "
          f"{'succ':4s} {'cov':>5s} {'v lost, flange m/s':24s} reason")
    for r in rows:
        gr = r.get("grasp") or {}
        ax = gr.get("axial_share")
        v = (r.get("lost_velocity_m_s") or {}).get("flange", "-")
        print(f"{r['variant']:24s} {r.get('group', '-'):8s} {r['pair']:4s} {r['pose']:4d} {r['g']:5.3f} "
              f"{'yes' if r['held'] else 'no':4s} {r['steps_held']:10d} "
              f"{(r['max_disp_mm'] or 0):11.1f} {r['lost_at'] or '-'!s:14s} "
              f"{(ax if ax is not None else float('nan')):5.2f} {gr.get('max_pen_mm', float('nan')):6.2f} "
              f"{gr.get('finger_pad_n', float('nan')):6.2f} {gr.get('tip_r_mm', '-')!s:18s} "
              f"{'yes' if r['success'] else 'no':4s} {(r['coverage'] or 0):5.2f} {v!s:24s} {r['reason'][:40]}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--design", default=str(FIX))
    ap.add_argument("--variants", default="all", help="comma list or all")
    ap.add_argument("--pairs", default="S1")
    ap.add_argument("--poses", type=int, default=1)
    ap.add_argument("--jobs", type=int, default=16)
    ap.add_argument("--out", default=None)
    ap.add_argument("--fold", default=None, help="pad size for every variant (tasks.PAD_FOLDS; default tasks.PAD_FOLD)")
    ap.add_argument("--show", default=None, help="print the table of a saved --out JSON and exit")
    a = ap.parse_args()
    if a.show:
        print_table(json.loads(pathlib.Path(a.show).read_text())["rows"])
        return
    if a.jobs > 16:
        raise SystemExit("stay at or below 16 processes (dispatch budget)")
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim import tasks as T
    from biogripper.sim.backend import MujocoBackend

    names = list(VARIANTS) if a.variants == "all" else a.variants.split(",")
    base_json = pathlib.Path(a.design).read_text()
    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend()
    calib: dict = {}
    jobs = []
    for nm in names:
        _, over = VARIANTS[nm]
        dj = variant_design(base_json, over)
        if dj not in calib:   # g* and the rest geometry per design, as the runner does
            d = Design.model_validate_json(dj)
            info = P.rest_info(d, reg, cal, be)
            calib[dj] = (P.force_target(d, reg, cal, be, info)["g_star"], info, d.design_id)
            print(f"design {d.design_id}: g* {calib[dj][0]:.4f}", flush=True)
        g_star, info, _ = calib[dj]
        for pair in a.pairs.split(","):
            for p in range(a.poses):
                jobs.append((dj, nm, {**over, "fold": a.fold} if a.fold else over, pair, p, g_star, info))
    t0 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=min(a.jobs, len(jobs)), mp_context=P._mp_context()) as ex:
        rows = list(ex.map(_job, jobs))
    for r in rows:
        r["group"] = VARIANTS[r["variant"]][0]
        r["design_id"] = calib[variant_design(base_json, VARIANTS[r["variant"]][1])][2]
    print_table(rows)
    print(f"{len(rows)} trials, {time.perf_counter() - t0:.0f} s wall")
    if a.out:
        p = pathlib.Path(a.out)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"design": a.design, "pairs": a.pairs, "poses": a.poses, "fold": a.fold or T.PAD_FOLD,
                                "pad_dims_m": list(T.fold_dims(a.fold)), "rows": rows},
                                indent=1, default=float))


if __name__ == "__main__":
    main()
