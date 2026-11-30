"""b3 probe diagnosis (docs/research/2026-10-20-probe-diagnosis.md): why the grasp frame loses the
30 mm probe cylinder, one change at a time, on the 42 designs of the 2026-10-19 survey (the
fixture, the control and the first 40 blind samples of seed 1001).

Per design: the rest geometry (fingertips against the cylinder), the grip at g = 1 on the fixed
cylinder (per-finger force, joint limits, actuator saturation: why 10 N is or is not reached),
g*, and the probe under each variant of `VARIANTS` (`protocol._probe` with `mode` and `opts`).
Also the contact test: the cylinder pressed on a plane with 5 N, penetration per contact model
and mass.

    uv run python scripts/b3_probe_diagnosis.py 40 experiments/archive/b3-probe-diagnosis-2026-10-20.json --procs 12 \
        --designs experiments/archive/b3-probe-designs-2026-10-19.json

`experiments/archive/b3-probe-designs-2026-10-19.json` holds the 40 blind designs of the survey
(`sample_blind(40, 1001)` on commit 9926040; the registry changed in 41e9cc3, so a draw today
gives other designs).
"""
import argparse
import json
import pathlib
import time
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path.cwd()
# name -> (mode, opts): one change at a time against "step" (today), then the proposed mode and
# single changes against it
VARIANTS = {
    "step": ("step", {}),
    "step+priority": ("step", {"cyl_contact": "priority"}),
    "step+solmix": ("step", {"cyl_contact": "solmix"}),
    "step+88g": ("step", {"cyl_mass_kg": 0.088}),
    "step+190g": ("step", {"cyl_mass_kg": 0.19}),
    "step+ramp": ("step", {"ramp_s": 0.5, "push_s": 0.3}),
    "step+fresh_axes": ("step", {"fresh_axes": True}),
    "step+contact": ("step", {"apply_at": "contact", "fresh_axes": True}),
    "step+g1": ("step", {}),
    "held_ramp": ("held_ramp", {}),
    "held_ramp-contact": ("held_ramp", {"apply_at": "com"}),
    "held_ramp-solmix": ("held_ramp", {"cyl_contact": "default"}),
    "held_ramp+priority": ("held_ramp", {"cyl_contact": "priority"}),
    "held_ramp-ramp": ("held_ramp", {"ramp_s": 0.0, "push_s": 0.5}),
    "held_ramp@20g": ("held_ramp", {"cyl_mass_kg": 0.02}),
    "held_ramp+gravcomp": ("held_ramp", {"close_hold": "gravcomp"}),
    "held_ramp@2N": ("held_ramp", {"force_n": 2.0}),
    "held_ramp@1N": ("held_ramp", {"force_n": 1.0}),
    "held_ramp@g1": ("held_ramp", {}),
    "held_ramp+deep": ("held_ramp", {"engage_m": 0.10}),
    "held_ramp+gap": ("held_ramp", {"center": "gap"}),
    "held_ramp+deep+gap": ("held_ramp", {"engage_m": 0.10, "center": "gap"}),
}
PLACE = ("engage_m", "center")   # placement settings: g* is searched again with the same placement
G1 = {"step+g1", "held_ramp@g1"}   # grip level 1 instead of g*


def contact_test() -> list[dict]:
    """The 30 mm cylinder standing on a box, its weight plus 5 N pressing down: penetration and
    the implied contact stiffness, for each `protocol.CYL_CONTACTS` model (the box has friction 1.0,
    as the TPU pads)."""
    import mujoco

    from biogripper.sim import protocol as P

    out = []
    for prio in P.CYL_CONTACTS:
        for mass in (0.02, 0.088, 0.19):
            con = P._cylinder_xml((0, 0, 0), True, mass, prio).split('friction="0.5 0.005 0.0001"')[1].split("/>")[0]
            xml = (f'<mujoco><option timestep="0.001" cone="elliptic" impratio="10" integrator="implicitfast"/>'
                   f'<worldbody><geom name="floor" type="box" size="0.1 0.1 0.01" pos="0 0 -0.01" friction="1.0"/>'
                   f'<body name="c" pos="0 0 0.05"><freejoint/><geom type="cylinder" size="0.015 0.05" mass="{mass}" '
                   f'friction="0.5 0.005 0.0001"{con}/></body></worldbody></mujoco>')
            m = mujoco.MjModel.from_xml_string(xml)
            d = mujoco.MjData(m)
            for f_extra in (0.0, 5.0):
                d.xfrc_applied[1, 2] = -f_extra
                for _ in range(1500):
                    mujoco.mj_step(m, d)
                pen = 0.05 - d.xpos[1, 2]
                fr = float(d.contact.friction[0][0]) if d.ncon else float("nan")
                out.append({"priority": prio, "mass_kg": mass, "extra_n": f_extra, "penetration_mm": pen * 1000,
                            "contact_friction": fr})
            p0 = next(r for r in out if r["priority"] == prio and r["mass_kg"] == mass and r["extra_n"] == 0.0)
            p5 = out[-1]
            p5["k_n_per_mm"] = 5.0 / max(p5["penetration_mm"] - p0["penetration_mm"], 1e-9)
    return out


def grip_detail(design, reg, cal, be, info, g: float = 1.0) -> dict:
    """`force_at` on the fixed cylinder, instrumented: per-finger normal force, active joint
    limits per finger, grip actuators at their limit, fingertip distance from the cylinder axis."""
    import mujoco
    import numpy as np

    from biogripper.sim import protocol as P

    run, tg = P._calib_scene(design, reg, cal, be, info, free=False)
    sc, m, d = run.sc, run.sc.model, run.d
    cyl = be.group(sc, geom_prefixes=("target",))
    fingers = be.finger_groups(sc)
    n_ramp = P._n(0.2)
    per_all = []

    def each(k):
        be.set_grip(sc, g * min(1.0, (k + 1) / n_ramp))
        if k >= P._n(0.35):
            per_all.append([be.force_between(sc, f, cyl)[0] for f in fingers])
        return False

    run.go(P._n(0.4), lambda k: tg, each)
    per = np.mean(per_all, axis=0).tolist() if per_all and fingers else []
    # active joint limits per finger (efc rows of type limit on joints f{i}_j*)
    lim = [0] * len(fingers)
    for r in range(d.nefc):
        if d.efc_type[r] == mujoco.mjtConstraint.mjCNSTR_LIMIT_JOINT:
            name = m.joint(int(d.efc_id[r])).name
            if name.startswith("f") and "_j" in name:
                i = int(name[1:name.index("_")])
                if i < len(lim):
                    lim[i] += 1
    sat = []
    for a in sc.grip_acts:
        if a.kind == "wrist":
            continue
        f = abs(float(d.actuator_force[a.id]))
        sat.append({"name": a.name, "kind": a.kind, "force": f, "fmax": a.fmax, "frac": f / a.fmax})
    tips = []
    pf, Rf = be.flange_pose(sc)
    for i in range(len(fingers)):
        s = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_tip")
        if s >= 0:
            p = (d.site_xpos[s] - pf) @ Rf
            tips.append([float(np.hypot(p[0], p[1]) * 1000), float((p[2] - sc.tcp_local[2]) * 1000)])
    n_joints = [sum(1 for j in range(m.njnt) if m.joint(j).name.startswith(f"f{i}_j")) for i in range(len(fingers))]
    return {"per_finger_n": per, "grip_n": (len(per) * min(per)) if per else 0.0, "limits_active": lim,
            "finger_joints": n_joints, "actuators": sat, "tips_mm": tips}


def rest_tips(design, reg, cal, be, info) -> list:
    """Fingertip sites at rest (grip 0, settled): distance from the tool axis and depth below the
    cylinder top (mm; the tips are below the top when positive), in the probe scene."""
    import mujoco
    import numpy as np

    from biogripper.sim import protocol as P

    run, _ = P._calib_scene(design, reg, cal, be, info, free=False)
    sc, m, d = run.sc, run.sc.model, run.d
    pf, Rf = be.flange_pose(sc)
    out = []
    i = 0
    while (s := mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_tip")) >= 0:
        p = (d.site_xpos[s] - pf) @ Rf
        out.append([float(np.hypot(p[0], p[1]) * 1000), float((p[2] - sc.tcp_local[2]) * 1000)])
        i += 1
    return out


def push_trace(design, reg, cal, be, info, g_star) -> list:
    """Step mode: the cylinder's x displacement (mm, flange frame) at 5, 10, 20, 50, 100, 500 ms
    of the 5 N push, and the gripper-cylinder contact force at those instants."""

    from biogripper.sim import protocol as P

    s = P._probe_settings("step", None)
    run, tg, b, p0, _ = P._probe_grasp(design, reg, cal, be, info, g_star, 0.75, s)
    sc, d = run.sc, run.d
    cyl = be.group(sc, geom_prefixes=("target",))
    direc = be.flange_pose(sc)[1][:, 0]
    d.xfrc_applied[b, :3] = P.PROBE_N * direc
    out, t = [], 0
    for ms in (5, 10, 20, 50, 100, 500):
        run.go(ms - t, lambda k: tg)
        t = ms
        out.append([ms, float((run.in_flange(d.xipos[b]) - p0)[0] * 1000),
                    float(be.force_between(sc, sc.gripper, cyl)[0])])
    return out


def ramp_trace(design, reg, cal, be, info, g_star, apply_at: str) -> list:
    """held_ramp, x axis: displacement along x (mm, flange frame), cylinder tilt (deg) and the
    gripper-cylinder contact force while the probe force ramps 0 to 5 N over 0.5 s; one row at
    every 0.5 N."""
    import numpy as np

    from biogripper.sim import protocol as P

    s = P._probe_settings("held_ramp", {"apply_at": apply_at})
    run, tg, b, p0, _ = P._probe_grasp(design, reg, cal, be, info, g_star, 0.75, s)
    sc, d = run.sc, run.d
    cyl = be.group(sc, geom_prefixes=("target",))
    direc = be.flange_pose(sc)[1][:, 0]
    z0 = d.xmat[b].reshape(3, 3)[:, 2].copy()
    r_body = np.zeros(3)
    if apply_at == "contact":
        _, pts, fn = be.force_between(sc, sc.gripper, cyl)
        if len(fn) and fn.sum() > 0:
            r_body = ((pts * fn[:, None]).sum(0) / fn.sum() - d.xipos[b]) @ d.xmat[b].reshape(3, 3)
    n = P._n(0.5)
    out = []
    for k in range(n):
        f = (k + 1) / n * P.PROBE_N * direc
        d.xfrc_applied[b, :3] = f
        d.xfrc_applied[b, 3:] = np.cross(d.xmat[b].reshape(3, 3) @ r_body, f)
        run.go(1, lambda kk: tg)
        if (k + 1) % (n // 10) == 0:
            z = d.xmat[b].reshape(3, 3)[:, 2]
            out.append([float((k + 1) / n * P.PROBE_N), float((run.in_flange(d.xipos[b]) - p0)[0] * 1000),
                        float(np.degrees(np.arccos(np.clip(z @ z0, -1, 1)))),
                        float(be.force_between(sc, sc.gripper, cyl)[0])])
    return out


def job(args):
    label, dj = args
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.search.descriptors import b1_class, b2_slenderness
    from biogripper.sim import protocol as P
    from biogripper.sim.backend import MujocoBackend

    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend()
    d = Design.model_validate_json(dj)
    t0 = time.perf_counter()
    restricted = any(getattr(reg[s.type], "restricted", False) for f in d.fingers for s in f.segments)
    info = P.rest_info(d, reg, cal, be)
    ft = P.force_target(d, reg, cal, be, info)
    row = {"label": label, "design_id": d.design_id, "b1": b1_class(d), "b2": b2_slenderness(d, reg),
           "restricted": bool(restricted), "mount": d.mount.type, "fingers": len(d.fingers),
           "locks": sum(len(f.locks) for f in d.fingers),
           "segment_types": sorted({s.type for f in d.fingers for s in f.segments}),
           "tip_types": sorted({f.tip.type for f in d.fingers if f.tip is not None}),
           "wrist": d.wrist.type if d.wrist else None, **ft,
           "rest_tips_mm": rest_tips(d, reg, cal, be, info), "grip_g1": grip_detail(d, reg, cal, be, info, 1.0),
           "probe": {}, "force_target_by_place": {}}
    if label in ("fixture", "control"):
        row["push_trace_step"] = push_trace(d, reg, cal, be, info, ft["g_star"])
    row["ramp_trace"] = {k: ramp_trace(d, reg, cal, be, info, ft["g_star"], k) for k in ("com", "contact")}
    for name, (mode, opts) in VARIANTS.items():
        # both caps by value: 50 mm (T20) for every variant, 100 mm (the default since 2026-10-23)
        # for the two modes and the adopted held_ramp+deep+gap (prereg item 4)
        for cap in (P.PROBE_CAP_T20_MM, 100.0):
            if cap != P.PROBE_CAP_T20_MM and name not in ("step", "held_ramp", "held_ramp+deep+gap"):
                continue
            place = {k: opts[k] for k in PLACE if k in opts}
            if place and name not in row["force_target_by_place"]:
                row["force_target_by_place"][name] = P.force_target(d, reg, cal, be, info, place=place)
            g = 1.0 if name in G1 else (row["force_target_by_place"][name]["g_star"] if place else ft["g_star"])
            r = P._probe(d, reg, cal, be, info, g, 0.75, cap, mode, opts)
            row["probe"][f"{name}@{int(cap)}"] = r
    row["wall_s"] = time.perf_counter() - t0
    return row


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("n", type=int)
    ap.add_argument("out", type=pathlib.Path)
    ap.add_argument("--procs", type=int, default=12)
    ap.add_argument("--only", default=None, help="comma-separated labels")
    ap.add_argument("--designs", type=pathlib.Path, default=None,
                    help="JSON list of the blind designs (default: draw them now with sample_blind)")
    a = ap.parse_args()
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.sampler import sample_blind

    reg = load_registry()
    jobs = [("fixture", (ROOT / "tests/fixtures/vertebral_3finger.json").read_text()),
            ("control", (ROOT / "tests/sim/data/rq85_pinch_control.json").read_text())]
    if a.designs is not None:
        blind = [json.dumps(x) for x in json.loads(a.designs.read_text())[:a.n]]
    else:
        blind = [d.model_dump_json() for d in sample_blind(a.n, 1001, reg)]
    jobs += [(f"blind1001_{i}", dj) for i, dj in enumerate(blind)]
    if a.only:
        keep = set(a.only.split(","))
        jobs = [j for j in jobs if j[0] in keep]
    t0 = time.perf_counter()
    with ProcessPoolExecutor(a.procs) as ex:
        rows = list(ex.map(job, jobs))
    a.out.write_text(json.dumps({"contact_test": contact_test(), "variants": {k: list(v) for k, v in VARIANTS.items()},
                                 "designs": rows, "wall_s": time.perf_counter() - t0}, indent=1, default=float))
    print(f"{len(rows)} designs, {time.perf_counter() - t0:.0f} s -> {a.out}")
