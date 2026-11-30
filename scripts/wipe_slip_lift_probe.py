"""Tray pick, 10 cm lift and 1 s hold of the wipe pad, outside the protocol (sim-engineer, 2026-10-16).

Companion of scripts/wipe_slip_diagnosis.py for docs/research/2026-10-16-wipe-slip-diagnosis.md:
the pad (the protocol's flex, or a rigid 2 g box of the same size and friction) lies on the table,
the hand comes down to the protocol's planned depth, closes through `protocol._grasp` (yielding
to the table), lifts 10 cm over 1 s and holds 1 s. Prints the grasp (finger forces, tip heights,
finger curl), the contact parameters of the fingertip, the first step at which a finger-on-pad
contact normal turns towards the tool axis (|n . z_tool| > 0.5) and the pad's shift in the
flange frame. MuJoCo on the CPU, one process per case.

    uv run python scripts/wipe_slip_lift_probe.py --pad flex --g 0.546875 --priority 0
"""

from __future__ import annotations

import argparse
import os
import pathlib

os.environ.setdefault("OMP_NUM_THREADS", "1")

import mujoco
import numpy as np

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim import protocol as P
from biogripper.sim import tasks as T
from biogripper.sim.backend import MujocoBackend


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--design", default="tests/fixtures/vertebral_3finger.json")
    ap.add_argument("--pad", choices=("flex", "box"), default="flex")
    ap.add_argument("--g", type=float, default=None, help="grip level (default: the design's g*)")
    ap.add_argument("--tip-gap", type=float, default=P.TIP_GAP["pad"], help="x pad thickness")
    ap.add_argument("--priority", type=int, default=T.PAD_CONTACT_PRIORITY)
    ap.add_argument("--fold", choices=tuple(T.PAD_FOLDS), default="spike",
                    help="pad size (tasks.PAD_FOLDS; the 2026-10-16 records used the spike pad)")
    a = ap.parse_args()
    T.PAD_FOLD = a.fold
    reg, cal = load_registry(), CalibParams.load()
    d = Design.model_validate_json(pathlib.Path(a.design).read_text())
    be = MujocoBackend()
    info = P.rest_info(d, reg, cal, be)
    g = a.g if a.g is not None else P.force_target(d, reg, cal, be, info)["g_star"]
    task = next(t for t in T.load_tasks("surface") if t.id == "S1")
    pose = task.poses[0]
    p_g = T.pad_tray_point(task)
    sx, sy, th = T.pad_dims(task)
    if a.pad == "flex":
        xml = T.pad_xml(p_g + np.array([0, 0, th / 2 + T.PAD_VERT_R + 0.0002]), (0, 0, 1.0), cal)
        xml = xml.replace('<contact priority="1"', f'<contact priority="{a.priority}"')
    else:
        c = p_g + np.array([0, 0, th / 2 + 0.0002])
        xml = (f'<body name="padbody" pos="{c[0]} {c[1]} {c[2]}"><freejoint/>'
               f'<geom name="padbox" type="box" size="{sx / 2} {sy / 2} {th / 2}" mass="0.002" '
               f'friction="{T.media_param(cal, "pad_friction")} 0.005 0.0001" condim="3" priority="{a.priority}" '
               f'solref="0.002 1" solimp="0.99 0.999 0.0001 0.5 2"/></body>')
    sc = be.build(d, reg, cal, task, pose, scene_xml=T.table_xml(task, cal) + xml)
    run = P._Run(be, sc)
    m, dd = sc.model, sc.data
    if a.pad == "flex":
        fid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "pad")
        va, vn = m.flex_vertadr[fid], m.flex_vertnum[fid]
        pad_c = lambda: dd.flexvert_xpos[va:va + vn].mean(0)
        padg = be.group(sc, flexes=("pad",))
        is_pad = lambda con: fid in con.flex
    else:
        b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "padbody")
        gbox = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "padbox")
        pad_c = lambda: dd.xpos[b].copy()
        padg = be.group(sc, bodies=("padbody",))
        is_pad = lambda con: gbox in con.geom
    gt = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_geom")
    print(f"design {d.design_id}, pad {a.pad}, priority {a.priority}, g {g:.4f}, tip gap {a.tip_gap} x {th * 1e3:.0f} mm; "
          f"f0_tip_geom solref {m.geom_solref[gt].round(3).tolist()} solimp {m.geom_solimp[gt][:3].round(4).tolist()}")
    R = P.tool_rotation([0, 0, -1.0], [1, 0, 0], info.phi_ref, pose.yaw_deg)
    z_plan = P.plan_depth(info, R, ("rect", sx / 2, sy / 2), p_g[:2], p_g[:2], th, a.tip_gap * th)
    top = p_g + np.array([0, 0, th])
    flange_at = lambda z: top + np.array([0, 0, z_plan + z])
    up = max(info.d_max + 0.01 - z_plan, 0.0)
    run.env = be.group(sc, geom_prefixes=("table", "padbox"), flexes=("pad",))
    run.start(flange_at(up), R)
    sc.tcp_local = np.array([0, 0, z_plan])
    P._grasp(run, flange_at, R, g, up, yield_to=be.group(sc, geom_prefixes=("table",)))
    o0 = run.in_flange(pad_c())
    fingers = be.finger_groups(sc)
    forces = [be.force_between(sc, f, padg)[0] for f in fingers]
    for i in range(len(fingers)):
        gi = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, f"f{i}_tip_geom")
        corners = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]) * m.geom_size[gi]
        W = dd.geom_xpos[gi] + corners @ dd.geom_xmat[gi].reshape(3, 3).T
        js = [j for j in range(m.njnt) if m.joint(j).name.startswith(f"f{i}_j") and m.jnt_type[j] == mujoco.mjtJoint.mjJNT_HINGE]
        curl = float(np.degrees(sum(dd.qpos[m.jnt_qposadr[j]] for j in js)))
        print(f"  f{i}: {forces[i]:.2f} N on the pad, lowest tip point {1e3 * (W[:, 2].min() - task.table_top):.1f} mm over "
              f"the table, innermost {1e3 * np.hypot(*(W[:, :2] - pad_c()[:2]).T).min():.1f} mm from the pad axis, "
              f"curl {curl:.0f} deg over {len(js)} joints")
    base = flange_at(run.hold_up)
    flip = {"k": None}
    Rf = lambda: be.flange_pose(sc)[1]

    def watch(k):
        if flip["k"] is None:
            z = Rf()[:, 2]
            for i in range(dd.ncon):
                con = dd.contact[i]
                other = [gg for gg in con.geom if gg >= 0 and sc.gripper.geoms[gg]]
                if is_pad(con) and other and abs(con.frame[:3] @ z) > 0.5:
                    mujoco.mj_contactForce(m, dd, i, f6)
                    if f6[0] > 0.05:
                        flip["k"] = k
                        break
        return False

    f6 = np.zeros(6)
    run.go(1000, lambda k: (base + np.array([0, 0, 0.10 * (k + 1) / 1000]), R), watch)
    run.go(1000, lambda k: (base + np.array([0, 0, 0.10]), R), lambda k: watch(k + 1000))
    shift = float(np.linalg.norm(run.in_flange(pad_c()) - o0))
    print(f"  pad shift after lift and hold {1e3 * shift:.1f} mm, held {shift < P.SLIP_M}; first axial finger-on-pad "
          f"normal at step {flip['k']} of the lift (0 to 999) and hold (1000 to 1999)")


if __name__ == "__main__":
    main()
