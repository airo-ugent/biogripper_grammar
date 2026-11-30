"""Shared pieces of the Task 5 back-end spike (MuJoCo against Genesis).

Spike code only: nothing here becomes package code (plan Task 5). Every scene is written by
hand, because Task 14's build_mjcf does not exist yet. The rigid parts of every scene are
emitted as MJCF text so that MuJoCo and Genesis load the same geometry; the deformables (flex
pad, flex cloth) are MuJoCo-only and become FEM and PBD entities on the Genesis side.

Units: metre, kilogram, second, newton. 1 kHz everywhere (dt = 1 ms).
"""
from __future__ import annotations

import json
import os
import pathlib
import platform
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
UR5E_XML = ROOT / "assets/arms/menagerie/universal_robots_ur5e/ur5e.xml"
OUT = ROOT / "scripts/spike/results"
BUILD = ROOT / "build/spike"
DT = 1e-3

# ---------------------------------------------------------------------------------------------
# Parameters. hardware/calibration/params.yaml does not exist yet (Task 14 writes it); the spike
# uses the plan's Task 14 default values, each marked with its source. Nothing is hand-tuned.
# ---------------------------------------------------------------------------------------------
PARAMS = {
    "joint_stiffness_nm_per_rad": {"value": 0.040, "source": "default (plan Task 14: vertebra tpu95a 40 N mm/rad)"},
    "joint_damping_nms_per_rad": {"value": 0.002, "source": "default (plan Task 14: vertebra tpu95a 2.0 N mm s/rad)"},
    "tendon_friction": {"value": 0.0, "source": "spike: off in both engines so that scene 1 compares the tendon model only"},
    "pad_friction": {"value": 0.6, "source": "default (plan Task 14: pad_plain 0.6)"},
    "finger_grip_friction": {"value": 1.0, "source": "spike: rigid finger on microfibre, not calibrated"},
    "pad_young_pa": {"value": 2.0e5, "source": "spike: folded microfibre, not measured (wiping coupon, Task 18); 5 N compresses the 5 mm pad by about 0.3 mm"},
    "pad_poisson": {"value": 0.2, "source": "spike"},
    "pad_mass_kg": {"value": 0.002, "source": "spike: 20 x 20 x 5 mm folded microfibre"},
    "cloth_mass_kg": {"value": 0.012, "source": "spike: 300 g/m2 microfibre, 20 x 20 cm"},
    "joint_armature_kgm2": {"value": 2.0e-6, "source": "spike: regularisation for 1 kHz with mg-scale tip segments"},
}


def p(name: str) -> float:
    return float(PARAMS[name]["value"])


# ---------------------------------------------------------------------------------------------
# Fixture finger (Nijs P5 as the plan Task 6 fixture writes it): 11 segments.
# Chain along +x, hinge axes along +y on a dorsal line (z = 0 in each body frame), positive
# joint angle curls the tip towards -z (palmar). The tendon runs on the palmar side through
# two sites per segment.
# ---------------------------------------------------------------------------------------------
PITCH_MM = [13.6, 12.3, 11.5, 10.0, 9.0, 7.0, 6.0, 5.5, 5.0, 4.5, 4.0]
N_SEG = len(PITCH_MM)
WIDTH_MM = list(np.linspace(20.0, 6.4, N_SEG))
HEIGHT_MM = list(np.linspace(15.0, 5.0, N_SEG))
JOINT_RANGE = (-0.05, 0.55)  # rad; 0.55 rad is about the notch closing angle of P5 (24 to 31 deg)
TPU_DENSITY = 1210.0
FILL = 0.5


def finger_geometry() -> list[dict]:
    segs = []
    for j in range(N_SEG):
        P, W, H = PITCH_MM[j] / 1e3, WIDTH_MM[j] / 1e3, HEIGHT_MM[j] / 1e3
        c = 0.3 * H                     # box centre below the dorsal hinge line
        zt = -c - H / 2 + 0.0015        # tendon 1.5 mm inside the palmar skin
        a = 0.25 * P                    # tendon site inset from either end
        mass = TPU_DENSITY * FILL * P * W * H
        segs.append(dict(P=P, W=W, H=H, c=c, zt=zt, a=a, mass=mass))
    return segs


def finger_mjcf(with_tendon: bool = True, name: str = "f") -> str:
    """Body chain text (no <mujoco> wrapper): base block plus 11 segments, sites, tip site."""
    segs = finger_geometry()
    k, d, arm = p("joint_stiffness_nm_per_rad"), p("joint_damping_nms_per_rad"), p("joint_armature_kgm2")
    lo, hi = JOINT_RANGE
    out = [f'<body name="{name}_base" pos="0 0 0">',
           f'  <geom name="{name}_base_g" type="box" size="0.01 0.011 0.009" pos="-0.01 0 {-0.3 * 0.015:.5f}" rgba=".3 .3 .3 1"/>',
           f'  <site name="{name}_s_root" pos="-0.004 0 {segs[0]["zt"]:.5f}" size="0.0008"/>']
    close = ["</body>"]
    for j, s in enumerate(segs):
        x0 = 0.0 if j == 0 else segs[j - 1]["P"]
        out.append(f'<body name="{name}_seg{j}" pos="{x0:.5f} 0 0">')
        out.append(f'  <joint name="{name}_j{j}" type="hinge" axis="0 1 0" range="{lo} {hi}" '
                   f'stiffness="{k}" damping="{d}" armature="{arm}" limited="true"/>')
        out.append(f'  <geom name="{name}_g{j}" type="box" size="{s["P"] / 2 - 0.0002:.5f} {s["W"] / 2:.5f} {s["H"] / 2:.5f}" '
                   f'pos="{s["P"] / 2:.5f} 0 {-s["c"]:.5f}" mass="{s["mass"]:.6f}" rgba=".85 .55 .2 1"/>')
        out.append(f'  <site name="{name}_s{j}_in" pos="{s["a"]:.5f} 0 {s["zt"]:.5f}" size="0.0006"/>')
        out.append(f'  <site name="{name}_s{j}_out" pos="{s["P"] - s["a"]:.5f} 0 {s["zt"]:.5f}" size="0.0006"/>')
        close.append("</body>")
    out.append(f'<site name="{name}_tip" pos="{segs[-1]["P"]:.5f} 0 {-segs[-1]["c"]:.5f}" size="0.001"/>')
    body = "\n".join(out + close[::-1])
    if not with_tendon:
        return body, ""
    sites = [f"{name}_s_root"] + [f"{name}_s{j}_{w}" for j in range(N_SEG) for w in ("in", "out")]
    tendon = (f'<tendon><spatial name="{name}_tendon" width="0.0004" frictionloss="{p("tendon_friction")}">'
              + "".join(f'<site site="{s}"/>' for s in sites) + "</spatial></tendon>")
    return body, tendon


def moment_arms(q: np.ndarray) -> np.ndarray:
    """Tendon moment arms r_j(q) = -dL/dq_j for the site-to-site path above (vectorised).

    q has shape (..., 11); returns the same shape, in metres. This is the emulation a
    tendon-less engine needs: tau_j = F * r_j(q_j), recomputed every step from the joint
    angles. Proximal site of joint j lies on the parent (on the base for j = 0); distal site on
    segment j. Both lie in the x-z plane of the joint frame.
    """
    segs = finger_geometry()
    ux = np.array([-0.004 - 0.0 if j == 0 else -segs[j - 1]["a"] for j in range(N_SEG)])
    ux[0] = -0.004  # root site at x = -4 mm on the base, hinge 0 at x = 0
    uz = np.array([segs[0]["zt"]] + [segs[j - 1]["zt"] for j in range(1, N_SEG)])
    vx0 = np.array([s["a"] for s in segs])
    vz0 = np.array([s["zt"] for s in segs])
    c, s_ = np.cos(q), np.sin(q)
    # rotation about +y: (x, z) -> (x c + z s, -x s + z c)
    vx = vx0 * c + vz0 * s_
    vz = -vx0 * s_ + vz0 * c
    dvx = -vx0 * s_ + vz0 * c
    dvz = -vx0 * c - vz0 * s_
    ex, ez = vx - ux, vz - uz
    L = np.sqrt(ex ** 2 + ez ** 2)
    dL = (ex * dvx + ez * dvz) / L
    return -dL


def finger_scene_xml(with_tendon: bool = True) -> str:
    body, tendon = finger_mjcf(with_tendon)
    act = ('<actuator><motor name="f_act" tendon="f_tendon" gear="-1" ctrllimited="true" ctrlrange="0 25"/></actuator>'
           if with_tendon else "")
    return f"""<mujoco model="spike_tendon_chain">
  <compiler angle="radian" autolimits="true"/>
  <option timestep="{DT}" integrator="implicitfast"/>
  <worldbody>
    <light pos="0 0 1"/>
    <body name="mount" pos="0 0 0.3">
{body}
    </body>
  </worldbody>
  <contact><exclude body1="f_base" body2="f_seg0"/></contact>
  {tendon}
  {act}
</mujoco>"""


# ---------------------------------------------------------------------------------------------
# Pad holder: two rigid fingers on slide joints (y) squeezing a compliant pad. The carriage is
# a 3-slide-joint stage in scene 2 and the UR5e in scene 4. The tool centre point site "tcp"
# sits at the centre of the pad's bottom face.
# ---------------------------------------------------------------------------------------------
FINGER_T = 0.004      # rigid finger plate thickness
PAD_VERT_RADIUS = 0.0005
# Contact impedance for every contact with the pad: the flex vertices weigh about 27 mg, and
# MuJoCo's default soft-contact compliance scales with 1/mass, which lets them sink millimetres.
PAD_SOLREF = "0.002 1"
PAD_SOLIMP = "0.99 0.999 0.0001 0.5 2"
CSOFT = f'solref="{PAD_SOLREF}" solimp="{PAD_SOLIMP}"'
GRIP_FORCE = 10.0     # N per finger, force limit of the finger actuators
GRIP_SQUEEZE = 0.0010  # m per side: fingers are position-controlled 1 mm into the pad


def holder_mjcf(pad_side: float, pad_th: float, name: str = "h") -> str:
    """Holder body text: iso50 mount disc, palm, two finger plates on y-slides, tcp site.

    Origin at the mount face; the tool points along -z of this frame. The pad top bears on the
    palm (the normal load goes through the palm, as when a folded cloth is pressed by the
    gripper body); the fingers pinch the upper 60 % of the pad's sides, the lower 40 %
    protrudes. Flex vertices carry a 0.5 mm contact radius, hence the offsets.
    """
    mu = p("finger_grip_friction")
    r = PAD_VERT_RADIUS
    palm_z = -0.012
    palm_bot = palm_z - 0.004
    pad_top = palm_bot - r
    pad_bot = pad_top - pad_th
    f_bot = pad_bot + 0.4 * pad_th
    fz = (palm_bot + f_bot) / 2
    fhalf = (palm_bot - f_bot) / 2
    yoff = pad_side / 2 + FINGER_T / 2 + r
    return f"""<body name="{name}_iso50" pos="0 0 0">
  <geom name="{name}_mount" type="cylinder" size="0.0315 0.005" pos="0 0 -0.005" mass="0.08" rgba=".5 .5 .5 1"/>
  <geom name="{name}_palm" {CSOFT} type="box" size="0.02 {pad_side / 2 + FINGER_T + 0.004:.5f} 0.004" pos="0 0 {palm_z:.5f}" mass="0.06" rgba=".4 .4 .45 1"/>
  <site name="tcp" pos="0 0 {pad_bot:.5f}" size="0.002"/>
  <body name="{name}_fl" pos="0 {-yoff:.5f} {fz:.5f}">
    <joint name="{name}_fl_slide" type="slide" axis="0 1 0" range="-0.01 0.006" damping="5" armature="0.01"/>
    <geom name="{name}_fl_g" {CSOFT} type="box" size="{max(pad_side / 2, 0.008):.5f} {FINGER_T / 2} {fhalf:.5f}" mass="0.02" friction="{mu} 0.005 0.0001" rgba=".2 .4 .8 1"/>
  </body>
  <body name="{name}_fr" pos="0 {yoff:.5f} {fz:.5f}">
    <joint name="{name}_fr_slide" type="slide" axis="0 -1 0" range="-0.01 0.006" damping="5" armature="0.01"/>
    <geom name="{name}_fr_g" {CSOFT} type="box" size="{max(pad_side / 2, 0.008):.5f} {FINGER_T / 2} {fhalf:.5f}" mass="0.02" friction="{mu} 0.005 0.0001" rgba=".2 .4 .8 1"/>
  </body>
</body>""", pad_top, pad_bot


def holder_actuators(name: str = "h") -> str:
    # Position target GRIP_SQUEEZE into the pad, force-limited to GRIP_FORCE.
    return "".join(
        f'<position name="{name}_{s}_act" joint="{name}_{s}_slide" kp="2000" kv="20" ctrlrange="-0.01 0.006" '
        f'forcelimited="true" forcerange="-{GRIP_FORCE} {GRIP_FORCE}"/>' for s in ("fl", "fr"))


PAD_DOF = "trilinear"   # "full" (one body per node) or "trilinear" (8 control nodes)


def pad_flexcomp(center: tuple[float, float, float], side: float, th: float, name: str = "pad",
                 count: tuple[int, int, int] = (5, 5, 3), dof: str | None = None) -> str:
    """Compliant pad as a 3D flex grid in the worldbody (free nodes, held by friction only)."""
    nx, ny, nz = count
    sx, sy, sz = side / (nx - 1), side / (ny - 1), th / (nz - 1)
    E, nu = p("pad_young_pa"), p("pad_poisson")
    mu = p("pad_friction")
    return f"""<flexcomp name="{name}" type="grid" dim="3" dof="{dof or PAD_DOF}" count="{nx} {ny} {nz}" spacing="{sx:.6f} {sy:.6f} {sz:.6f}"
      pos="{center[0]:.6f} {center[1]:.6f} {center[2]:.6f}" radius="{PAD_VERT_RADIUS}" mass="{p('pad_mass_kg')}" rgba=".9 .9 .3 1">
    <elasticity young="{E}" poisson="{nu}" damping="0.002"/>
    <contact condim="3" friction="{mu} 0.005 0.0001" selfcollide="none" {CSOFT}/>
    <edge equality="false"/>
  </flexcomp>"""


# ---------------------------------------------------------------------------------------------
# Raster: three lanes of 20 cm at 2 cm spacing (a 20 x 6 cm patch), 5 cm/s.
# ---------------------------------------------------------------------------------------------
LANE = 0.20
LANES = 3
LANE_DY = 0.02
SPEED = 0.05


def raster_waypoints(cx: float, cy: float, along: str = "x") -> np.ndarray:
    pts = []
    for i in range(LANES):
        off = (i - (LANES - 1) / 2) * LANE_DY
        a0, a1 = (-LANE / 2, LANE / 2) if i % 2 == 0 else (LANE / 2, -LANE / 2)
        pts += [(a0, off), (a1, off)]
    pts = np.array(pts)
    if along == "x":
        return np.c_[cx + pts[:, 0], cy + pts[:, 1]]
    return np.c_[cx + pts[:, 1], cy + pts[:, 0]]


def raster_path(wp: np.ndarray, speed: float = SPEED, dt: float = DT) -> np.ndarray:
    """Sample the polyline at constant speed; returns (n, 2)."""
    out = [wp[0]]
    for a, b in zip(wp[:-1], wp[1:]):
        n = max(1, int(round(np.linalg.norm(b - a) / (speed * dt))))
        t = np.arange(1, n + 1)[:, None] / n
        out.append(a + (b - a) * t)
    return np.vstack([np.atleast_2d(o) for o in out])


def coverage(patches: list[np.ndarray], lo: np.ndarray, hi: np.ndarray, cell: float) -> float:
    """Fraction of grid cells (size `cell`) inside [lo, hi] swept by the contact patch.

    Each element of `patches` holds the (x, y) contact points of one sample; the patch of that
    sample is the axis-aligned bounding box of its points (contacts sit on the pad's vertices,
    so the points alone would undercount a fine grid). A cell counts if its centre lies in at
    least one patch.
    """
    nx, ny = int(round((hi[0] - lo[0]) / cell)), int(round((hi[1] - lo[1]) / cell))
    cx = lo[0] + (np.arange(nx) + 0.5) * cell
    cy = lo[1] + (np.arange(ny) + 0.5) * cell
    hit = np.zeros((nx, ny), bool)
    for pts in patches:
        if len(pts) == 0:
            continue
        (x0, y0), (x1, y1) = pts.min(0), pts.max(0)
        ix = (cx >= x0 - 1e-9) & (cx <= x1 + 1e-9)
        iy = (cy >= y0 - 1e-9) & (cy <= y1 + 1e-9)
        hit[np.ix_(ix, iy)] = True
    return float(hit.mean())


# ---------------------------------------------------------------------------------------------
# Bookkeeping
# ---------------------------------------------------------------------------------------------
def machine() -> dict:
    return {"host": platform.node(), "cpu": platform.processor() or platform.machine(),
            "ncpu": os.cpu_count(), "python": platform.python_version()}


def save(name: str, result: dict) -> pathlib.Path:
    OUT.mkdir(parents=True, exist_ok=True)
    result = {"scene": name, "date": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "machine": machine(),
              "params": PARAMS, **result}
    path = OUT / f"{name}.json"
    path.write_text(json.dumps(result, indent=2, default=float))
    return path
