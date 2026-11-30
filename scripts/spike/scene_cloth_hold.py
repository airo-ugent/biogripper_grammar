"""Spike scene 3: two rigid fingers grasp a 20 x 20 cm cloth sheet from a table and lift it 10 cm.

Grasp: the two vertical finger plates press their tips onto the cloth 4 cm apart, slide
together (the cloth buckles up between them), pinch the fold with a force-limited position
servo, lift 10 cm at 5 cm/s and hold 1 s. MuJoCo: the cloth is a 21 x 21 flex grid
(full nodes), with inextensible edges at the contact impedance (`edge_stiff`, default), at the
default equality impedance (`edge`), or 2D elasticity (`elastic`).
Genesis: PBD cloth (genesis_scenes.py).

Measures: whether the sheet stays held, penetration (cloth into table and fingers), wall time
per episode.

  uv run python scripts/spike/scene_cloth_hold.py [--cloth edge|elastic]
"""
from __future__ import annotations

import argparse
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C

CLOTH_SIDE = 0.20
CLOTH_N = 21
CLOTH_R = 0.001                  # vertex radius (cloth half-thickness)
FINGER = (0.004, 0.020, 0.040)   # x (thickness), y (width), z (height) of each plate
GAP0 = 0.040
PRESS = 0.0005                   # fingertip target this far into the cloth's top surface
CLOSE_SPEED, LIFT, LIFT_SPEED = 0.02, 0.10, 0.05
PINCH_FORCE = 5.0
T_PRESS, T_HOLD = 0.3, 1.0

CLOTH_MODELS = {
    "edge": '<edge equality="true" damping="0.001"/>',
    "edge_stiff": f'<edge equality="true" damping="0.001" {C.CSOFT}/>',
    "elastic": '<elasticity young="5e5" poisson="0.3" thickness="0.0005" damping="0.0005" elastic2d="both"/>',
}


def cloth_flex_xml(cloth: str = "edge") -> str:
    return f"""<flexcomp name="cloth" type="grid" dim="2" count="{CLOTH_N} {CLOTH_N} 1" spacing="{CLOTH_SIDE / (CLOTH_N - 1)} {CLOTH_SIDE / (CLOTH_N - 1)} 0.01"
              pos="0 0 {CLOTH_R:.5f}" radius="{CLOTH_R}" mass="{C.p('cloth_mass_kg')}" rgba=".3 .6 .9 1">
      {CLOTH_MODELS[cloth]}
      <contact condim="3" {C.CSOFT} selfcollide="none" friction="{C.p('pad_friction')} 0.005 0.0001"/>
    </flexcomp>"""


def cloth_scene_xml(cloth: str = "edge", impratio: float = 10.0, genesis: bool = False) -> tuple[str, float]:
    """genesis=True: stage and fingers only; the table and the PBD cloth are added in Genesis."""
    fx, fy, fz = (v / 2 for v in FINGER)
    mu = C.p("finger_grip_friction")
    tip_z0 = 2 * CLOTH_R + 0.010           # start 10 mm above the cloth
    table = "" if genesis else (f'<geom name="table" {C.CSOFT} type="plane" size="0.5 0.5 0.01" '
                                f'friction="{C.p("pad_friction")} 0.005 0.0001"/>')
    flex = "" if genesis else cloth_flex_xml(cloth)
    return f"""<mujoco model="spike_cloth_hold">
  <option timestep="{C.DT}" integrator="discrete" cone="elliptic" impratio="{impratio:g}"/>
  <worldbody>
    <light pos="0 0 1"/>
    {table}
    <body name="stage" gravcomp="1" pos="0 0 {tip_z0 + fz:.5f}">
      <inertial pos="0 0 0" mass="0.5" diaginertia="1e-3 1e-3 1e-3"/>
      <joint name="sz" type="slide" axis="0 0 1" damping="1"/>
      <geom name="palm" type="box" size="0.035 0.015 0.004" pos="0 0 {fz + 0.004:.5f}" contype="0" conaffinity="0"/>
      <body name="fl" gravcomp="1" pos="{-GAP0 / 2 - fx:.5f} 0 0">
        <joint name="fl_slide" type="slide" axis="1 0 0" range="-0.005 0.03" damping="2" armature="0.01"/>
        <geom name="fl_g" {C.CSOFT} type="box" size="{fx} {fy} {fz}" mass="0.02" friction="{mu} 0.005 0.0001"/>
      </body>
      <body name="fr" gravcomp="1" pos="{GAP0 / 2 + fx:.5f} 0 0">
        <joint name="fr_slide" type="slide" axis="-1 0 0" range="-0.005 0.03" damping="2" armature="0.01"/>
        <geom name="fr_g" {C.CSOFT} type="box" size="{fx} {fy} {fz}" mass="0.02" friction="{mu} 0.005 0.0001"/>
      </body>
    </body>
    {flex}
  </worldbody>
  <actuator>
    <position name="az" joint="sz" kp="5000" kv="150"/>
    <position name="afl" joint="fl_slide" kp="500" kv="10" forcelimited="true" forcerange="-{PINCH_FORCE} {PINCH_FORCE}"/>
    <position name="afr" joint="fr_slide" kp="500" kv="10" forcelimited="true" forcerange="-{PINCH_FORCE} {PINCH_FORCE}"/>
  </actuator>
</mujoco>""", tip_z0


def run(cloth: str = "edge_stiff", impratio: float = 1.0) -> dict:
    import mujoco
    xml, tip_z0 = cloth_scene_xml(cloth, impratio)
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    a_z, a_l, a_r = (mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, n) for n in ("az", "afl", "afr"))
    g_l, g_r = (mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, n) for n in ("fl_g", "fr_g"))
    table = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "table")
    flex = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "cloth")
    vadr, vnum = m.flex_vertadr[flex], m.flex_vertnum[flex]
    dz_press = -(tip_z0 - (2 * CLOTH_R - PRESS))
    z_close = GAP0 / 2 - 0.0005         # each finger travels to 0.5 mm short of the centre line
    n_press = int(T_PRESS / C.DT)
    n_close = int(z_close / CLOSE_SPEED / C.DT) + 200
    n_lift = int(LIFT / LIFT_SPEED / C.DT)
    n_hold = int(T_HOLD / C.DT)
    pen_table, pen_finger = [], []
    phases = []
    worst = {ph: (0.0, None) for ph in ("press", "close", "lift", "hold")}
    t0 = time.perf_counter()
    k = 0
    for phase, n in (("press", n_press), ("close", n_close), ("lift", n_lift), ("hold", n_hold)):
        for i in range(n):
            if phase == "press":
                d.ctrl[a_z] = dz_press * min(1.0, i / (0.5 * n))
            elif phase == "close":
                s = min(z_close, CLOSE_SPEED * i * C.DT)
                d.ctrl[a_l] = d.ctrl[a_r] = s
            elif phase == "lift":
                d.ctrl[a_z] = dz_press + LIFT_SPEED * i * C.DT
            mujoco.mj_step(m, d)
            k += 1
            if k % 5 == 0 and d.ncon:
                con = d.contact
                g = con.geom[: d.ncon]
                fl = con.flex[: d.ncon]
                dist = con.dist[: d.ncon]
                is_cloth = (fl[:, 0] == flex) | (fl[:, 1] == flex)
                on_table = is_cloth & ((g[:, 0] == table) | (g[:, 1] == table))
                on_finger = is_cloth & np.isin(g, [g_l, g_r]).any(1)
                if on_table.any():
                    j = np.argmin(np.where(on_table, dist, np.inf))
                    pen_table.append(float(max(0.0, -dist[j])))
                    if -dist[j] > worst[phase][0]:
                        worst[phase] = (float(-dist[j]), con.pos[j].tolist())
                if on_finger.any():
                    pen_finger.append(float(max(0.0, -dist[on_finger].min())))
        vx = d.flexvert_xpos[vadr:vadr + vnum]
        phases.append({"phase": phase, "end_s": k * C.DT, "table_pen_max_mm": worst[phase][0] * 1e3,
                       "table_pen_worst_pos_m": worst[phase][1], "cloth_zmax_m": float(vx[:, 2].max()),
                       "cloth_zmean_m": float(vx[:, 2].mean()), "finger_slide_m": d.qpos[1:3].tolist()})
    wall = time.perf_counter() - t0
    vx = d.flexvert_xpos[vadr:vadr + vnum]
    xl = d.geom_xpos[g_l][0] + FINGER[0] / 2
    xr = d.geom_xpos[g_r][0] - FINGER[0] / 2
    zc = d.geom_xpos[g_l][2]
    between = (vx[:, 0] > xl - 0.001) & (vx[:, 0] < xr + 0.001) & (np.abs(vx[:, 1]) < FINGER[1] / 2) & (np.abs(vx[:, 2] - zc) < FINGER[2] / 2)
    stage_rise = float(d.qpos[0] - dz_press)
    warn = {str(mujoco.mjtWarning(i)).split(".")[-1]: int(d.warning[i].number) for i in range(len(d.warning)) if d.warning[i].number}
    held = bool(between.sum() > 0 and vx[:, 2].max() > 0.9 * LIFT)
    return {"engine": "mujoco", "mujoco_version": mujoco.__version__, "cloth_model": cloth, "impratio": impratio, "nv": int(m.nv),
            "steps": k, "wall_s": wall, "us_per_step": wall / k * 1e6, "held": held,
            "nodes_between_fingers": int(between.sum()), "cloth_zmax_end_m": float(vx[:, 2].max()),
            "stage_rise_m": stage_rise, "penetration_table_max_mm": max(pen_table, default=0.0) * 1e3,
            "penetration_table_p99_mm": float(np.percentile(pen_table, 99) * 1e3) if pen_table else 0.0,
            "penetration_finger_max_mm": max(pen_finger, default=0.0) * 1e3,
            "penetration_finger_p99_mm": float(np.percentile(pen_finger, 99) * 1e3) if pen_finger else 0.0,
            "vertex_radius_mm": CLOTH_R * 1e3, "phases": phases, "warnings": warn,
            "nan": bool(not np.all(np.isfinite(d.qpos)))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cloth", choices=list(CLOTH_MODELS), default="edge_stiff")
    ap.add_argument("--impratio", type=float, default=1.0)
    a = ap.parse_args()
    r = run(a.cloth, a.impratio)
    name = f"scene3_cloth_hold_mujoco_{a.cloth}_imp{a.impratio:g}"
    path = C.save(name, r)
    print({k: v for k, v in r.items() if k != "params"})
    print("wrote", path)


if __name__ == "__main__":
    main()
