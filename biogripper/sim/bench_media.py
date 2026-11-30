"""Tips bench, media runs (bench.yaml `tips.pick` and `tips.wipe_hold`; decision
docs/decisions/2026-10-21-pad-miura-bench.md). The tip under test meets the protocol's media
(`sim/tasks.py`: cloth, sponge and the folded wiping cloth, their mass, stiffness, friction and
contact priority from params.yaml `media`) in two small scenes without the arm, as every brick
bench. Gravity on.

- Pick (`pick_run`): two copies of the tip face each other on a parallel jaw (the host jaw of the
  coupon: each tip on a slide closed by a constant force `grip_n`, distal ends down `tip_gap_mm`
  over the table), the jaw descends `approach_mm` onto the medium, closes, lifts `lift_mm` and
  holds. Media: `flat_cloth` (a local square of the M1 cloth: 2D flex, inextensible edges, the
  cloth's areal mass, vertex radius and friction, vertices every `cloth_spacing_mm` so the tip
  face spans several), `crumpled_cloth` (the same square laid in folds across the closing
  direction: arc-length preserving waves of `fold_wavelength_mm` and `fold_angle_deg`; the M2
  settled drop needs the 20 mm task grid, which is coarser than the tip; the share is averaged
  over `fold_phases`, the fold layout relative to the jaw), `sponge` (the M3 flex
  box, its 70 mm side between the jaws). Score per medium: the share of its weight the tips
  carry over the last `average_steps` of the hold, 1 - (table normal force) / (m g), in [0, 1];
  held at 0.5 (protocol PAD_HELD_MASS_FRAC).
- Wipe hold (`hold_run`): the tip, its face down on a carriage pressed with `press_n` (the
  protocol's wipe force WIPE_F) and dragged `drag_mm` at `speed_mm_s` (RASTER_SPEED), on the
  folded wiping cloth (`tasks.pad_xml`: PAD_FOLD, PAD_MODEL) lying on the 63 mm pipe (axis across
  the tip, the drag along the axis: the tip's length bridges the curvature) or in the 24 cm bowl
  (tangent tiles of the bowl's sphere, the drag along the tip). Score per surface: the cloth's
  travel along the drag over the tip's (mean of its vertices), in [0, 1]; 1 = the cloth moved
  with the tip.

The media keep their contact priority (tasks.MEDIA_CONTACT_PRIORITY, PAD_CONTACT_PRIORITY): the
medium's own friction governs its contacts with the tip and with the table or fixture, so
`pad_friction` does not enter these runs; the tips differ here through their geometry and
compliance only. Families with spine, core or leaf cells are not modelled here (`ValueError`).
The scores are metrics (`pick`, `hold`); bench.yaml `tips.options.media_fitness` (off) puts them
in the fitness.
"""

from __future__ import annotations

import math

import mujoco
import numpy as np

from biogripper.compiler.mjcf.build_mjcf import TIMESTEP
from biogripper.compiler.mjcf.calibration import CalibParams

MEDIA = ("flat_cloth", "crumpled_cloth", "sponge")
SURFACES = ("pipe", "bowl")


def _tip_bed(family: str, params: dict, reg, cal: CalibParams, cfg: dict) -> tuple[dict, dict]:
    from biogripper.sim import bench as B

    gc = cfg["groups"]["tips"]
    p = B.bench_parts(family, params, reg, cfg)[0]
    bed = B._pad_cells(family, p, gc, cal)
    if bed.get("leaf") is not None or "core" in bed or "spines" in bed:
        raise ValueError(f"{family}: leaf, core or spine cells have no media run")
    return p, bed


def _pad_body(prefix: str, family: str, p: dict, bed: dict, cal: CalibParams, gc: dict, solref: str) -> str:
    """Inner XML of one pad (pad frame: +x distal, face on z = 0 facing -z, body above): the
    box (no contact) and the cells, plain or on `pad_miura` panel rows."""
    from biogripper.sim import bench as B

    mu = cal.pad_friction(family, p)
    L, W, H = bed["L"] / 1000, bed["W"] / 1000, bed["H"] / 1000
    rho = cal.density(str(p.get("material", "tpu95a")))

    def cell(i, c, x0=0.0, z0=0.0):
        r = c["r"] / 1000
        return (f'<geom name="{prefix}cg{i}" type="sphere" size="{r:.6f}" pos="{c["x"] / 1000 - x0:.6f} '
                f'{c["y"] / 1000:.6f} {c["recess"] / 1000 + r - z0:.6f}" mass="1e-5" '
                f'friction="{mu} 0.005 0.0001" condim="3" solref="{solref}" rgba="0.2 0.6 0.9 1"/>')

    # the pad body collides here (its distal end and sides meet the media), recessed behind the cells so the
    # face contact stays theirs: from the cells' radius (or the panel thickness of hinged rows) up to H
    folds = bool((bed.get("miura") or {}).get("folds"))
    z_lo = bed["miura"]["panel_t_mm"] / 1000 if folds else max(c["r"] for c in bed["cells"]) / 1000
    out = [(f'<geom name="{prefix}body" type="box" size="{L / 2:.6f} {W / 2:.6f} {(H - z_lo) / 2:.6f}" '
            f'pos="0 0 {z_lo + (H - z_lo) / 2:.6f}" mass="{max(1e-3, rho * L * W * H * 0.5):.6g}" '
            f'friction="{mu} 0.005 0.0001" condim="3" solref="{solref}" rgba="0.95 0.55 0.2 0.4"/>')]
    if folds:
        out.append(B._miura_rows_xml(bed, p, cal, cell, W, prefix=prefix))
    else:
        out += [cell(i, c) for i, c in enumerate(bed["cells"])]
    return "".join(out)


def _tip_geoms(m, prefix: str) -> set[int]:
    return {g for g in range(m.ngeom) if (mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_GEOM, g) or "").startswith(prefix)}


def _stable(d) -> str:
    from biogripper.sim import bench as B

    return B._stable(d)


def _contact_soft() -> str:
    from biogripper.sim.tasks import SOFT

    return SOFT


# ------------------------------------------------------------------ media XML


def _cloth_xml(cal: CalibParams, side: float, spacing: float, z: float) -> tuple[str, float]:
    from biogripper.sim import tasks as T

    mu = T.media_param(cal, "cloth_friction")
    areal = T.media_param(cal, "cloth_mass_kg") / T.CLOTH_SIDE ** 2
    n = round(side / spacing) + 1
    mass = areal * side * side
    xml = (f'<flexcomp name="medium" type="grid" dim="2" count="{n} {n} 1" spacing="{spacing:.6f} {spacing:.6f} 0.01" '
           f'pos="0 0 {z:.6f}" radius="{T.CLOTH_R}" mass="{mass:.6g}" rgba=".3 .6 .9 1">'
           f'<edge equality="true" damping="0.001" {T.SOFT}/>'
           f'<contact priority="{T.MEDIA_CONTACT_PRIORITY}" condim="3" friction="{mu} 0.005 0.0001" '
           f'selfcollide="none" {T.SOFT}/></flexcomp>')
    return xml, mass


def _sponge_xml(cal: CalibParams) -> tuple[str, float, tuple[float, float, float]]:
    from biogripper.sim import tasks as T

    sx, sy, sz = T.get_task("M3").obj["size"]
    E, nu = T.media_param(cal, "sponge_young_pa"), T.media_param(cal, "sponge_poisson")
    mu, mass = T.media_param(cal, "sponge_friction"), T.media_param(cal, "sponge_mass_kg")
    nx, ny, nz = T.SPONGE_GRID
    # the 70 mm side along x (between the jaws), the 100 mm side along y
    dx, dy = sy, sx
    gx, gy = ny, nx
    xml = (f'<flexcomp name="medium" type="grid" dim="3" dof="trilinear" count="{gx} {gy} {nz}" '
           f'spacing="{dx / (gx - 1):.6f} {dy / (gy - 1):.6f} {sz / (nz - 1):.6f}" pos="0 0 {T.SPONGE_R + sz / 2:.6f}" '
           f'radius="{T.SPONGE_R}" mass="{mass}" rgba=".95 .85 .2 1">'
           f'<elasticity young="{E}" poisson="{nu}" damping="0.002"/>'
           f'<contact priority="{T.MEDIA_CONTACT_PRIORITY}" condim="3" friction="{mu} 0.005 0.0001" '
           f'selfcollide="none" {T.SOFT}/><edge equality="false"/></flexcomp>')
    return xml, float(mass), (dx, dy, sz)


def fold_profile(s: np.ndarray, wavelength: float, angle: float, r: float,
                 phase: float = 0.0) -> tuple[np.ndarray, np.ndarray]:
    """Fold profile that keeps the sheet's edge lengths: between successive grid positions in `s`
    (m, centred on s = 0) the chord is the grid spacing, turned by theta = angle x
    sin(2 pi (s_mid / wavelength + phase)) at its midpoint; returns (x, z) at `s`, the lowest point
    at z = r (the inextensible edges then start at their rest length)."""
    u = np.unique(np.round(np.asarray(s, float), 9))
    mid = (u[:-1] + u[1:]) / 2
    th = angle * np.sin(2 * math.pi * (mid / wavelength + phase))
    ds = np.diff(u)
    x = np.concatenate([[0.0], np.cumsum(np.cos(th) * ds)])
    z = np.concatenate([[0.0], np.cumsum(np.sin(th) * ds)])
    x -= np.interp(0.0, u, x)
    z = z - z.min() + r
    return np.interp(s, u, x), np.interp(s, u, z)


def _set_folds(m, d, wavelength: float, angle: float, r: float, phase: float = 0.0) -> None:
    f = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "medium")
    va, vn = m.flex_vertadr[f], m.flex_vertnum[f]
    bodies = m.flex_vertbodyid[va:va + vn]
    P0 = np.array([m.body_pos[b] for b in bodies])
    x, z = fold_profile(P0[:, 0], wavelength, angle, r, phase)
    for k, b in enumerate(bodies):
        qa = m.jnt_qposadr[m.body_jntadr[b]]
        d.qpos[qa:qa + 3] = np.array([x[k], P0[k, 1], z[k]]) - P0[k]
    mujoco.mj_forward(m, d)


# ------------------------------------------------------------------ pick


def pick_model(family: str, params: dict, reg, cal: CalibParams, cfg: dict, medium: str) -> tuple[mujoco.MjModel, dict]:
    """The pick scene for one medium (module docstring). Returns the model and its numbers."""
    from biogripper.sim import tasks as T

    gc = cfg["groups"]["tips"]
    pc = gc["pick"]
    p, bed = _tip_bed(family, params, reg, cal, cfg)
    L = bed["L"] / 1000
    solref = str(gc.get("contact_solref", "0.002 1"))
    mu_s = T.media_param(cal, "surface_friction")
    if medium in ("flat_cloth", "crumpled_cloth"):
        side, sp = float(pc["cloth_side_mm"]) / 1000, float(pc["cloth_spacing_mm"]) / 1000
        med, mass = _cloth_xml(cal, side, sp, T.CLOTH_R)
        open_m = float(pc["cloth_open_mm"]) / 1000
        gap = float(pc["tip_gap_mm"]["cloth"]) / 1000
        top = 2 * T.CLOTH_R
        integ = "implicitfast"
    elif medium == "sponge":
        med, mass, (dx, _, sz) = _sponge_xml(cal)
        open_m = dx + 2 * float(pc["sponge_clearance_mm"]) / 1000
        gap = float(pc["tip_gap_mm"]["sponge"]) / 1000
        top = sz + 2 * T.SPONGE_R
        integ = "discrete"   # an elastic flex (backend rule, Task 5)
    else:
        raise ValueError(f"pick medium {medium!r}: one of {MEDIA}")
    z_grasp = gap + L / 2
    z0 = z_grasp + float(pc["approach_mm"]) / 1000 + (top if medium == "crumpled_cloth" else 0.0)
    grip = float(pc["grip_n"])
    pads = []
    for side_name, sx, xy in (("A", -1.0, "0 0 -1 0 -1 0"), ("B", 1.0, "0 0 -1 0 1 0")):
        pads.append(
            f'<body name="tip{side_name}" pos="{sx * open_m / 2:.6f} 0 0" gravcomp="1">'
            f'<joint name="close{side_name}" type="slide" axis="{-sx:.0f} 0 0" range="0 {open_m / 2:.6f}" '
            f'damping="{float(pc["close_damping_ns_m"]):.6g}" solreflimit="0.002 1"/>'
            f'<geom type="box" size="0.004 0.004 0.004" pos="{sx * 0.01:.6f} 0 0.03" mass="{float(pc["finger_kg"]):.6g}" '
            f'contype="0" conaffinity="0"/>'
            f'<body name="pad{side_name}" xyaxes="{xy}" gravcomp="1">{_pad_body(f"t{side_name}", family, p, bed, cal, gc, solref)}</body>'
            f'</body>')
    xml = f"""<mujoco model="pick_bench_{family}_{medium}">
  <compiler angle="radian" autolimits="true"/>
  <option timestep="{TIMESTEP}" gravity="0 0 -9.81" integrator="{integ}" cone="elliptic" impratio="10"/>
  <worldbody>
    <geom name="table" type="plane" size="0.3 0.3 0.01" friction="{mu_s} 0.005 0.0001" {T.SOFT}/>
    {med}
    <body name="jaw" pos="0 0 {z0:.6f}" gravcomp="1">
      <joint name="lift" type="slide" axis="0 0 1" damping="{float(gc.get('press_damping_ns_m', 300))}"/>
      <geom type="box" size="0.01 0.01 0.005" pos="0 0 0.08" mass="{float(gc.get('press_mass_kg', 0.5))}" contype="0" conaffinity="0"/>
      {''.join(pads)}
    </body>
  </worldbody>
  <actuator>
    <position name="lift" joint="lift" kp="5000" kv="200"/>
    <motor name="closeA" joint="closeA" gear="1" ctrlrange="0 {2 * grip}"/>
    <motor name="closeB" joint="closeB" gear="1" ctrlrange="0 {2 * grip}"/>
  </actuator>
</mujoco>"""
    m = mujoco.MjModel.from_xml_string(xml)
    return m, {"mass_kg": mass, "z0": z0, "z_grasp": z_grasp, "open_m": open_m, "medium": medium}


def _table_normal(m, d, table: int, flex: int) -> float:
    n = 0.0
    for i in range(d.ncon):
        c = d.contact[i]
        hit = (c.geom[0] == table and c.flex[1] == flex) or (c.geom[1] == table and c.flex[0] == flex)
        if hit and c.efc_address >= 0:
            n += float(d.efc_force[c.efc_address])
    return n


def _tip_on_medium(m, d, tips: set[int], flex: int) -> int:
    k = 0
    for i in range(d.ncon):
        c = d.contact[i]
        if (c.geom[0] in tips and c.flex[1] == flex) or (c.geom[1] in tips and c.flex[0] == flex):
            k += 1
    return k


def pick_run(m, info: dict, pc: dict, cfg_tips: dict, phase: float = 0.0) -> dict | str:
    """Settle, descend to the grasp height, close with `grip_n` per tip, lift `lift_mm`, hold;
    the weight share carried over the last `average_steps` (module docstring). `phase`: the
    crumpled cloth's fold phase, a fraction of the wavelength."""
    d = mujoco.MjData(m)
    if info["medium"] == "crumpled_cloth":
        from biogripper.sim import tasks as T

        _set_folds(m, d, float(pc["fold_wavelength_mm"]) / 1000, math.radians(float(pc["fold_angle_deg"])), T.CLOTH_R,
                   phase)
    a_lift = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "lift")
    a_cl = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, n) for n in ("closeA", "closeB")]
    table = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "table")
    flex = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "medium")
    tips = _tip_geoms(m, "tA") | _tip_geoms(m, "tB")
    va, vn = m.flex_vertadr[flex], m.flex_vertnum[flex]
    n_set, n_down, n_close = int(pc["settle_steps"]), int(pc["descend_steps"]), int(pc["close_steps"])
    n_lift, n_hold, n_avg = int(pc["lift_steps"]), int(pc["hold_steps"]), int(pc["average_steps"])
    grip = float(pc["grip_n"])
    down = info["z_grasp"] - info["z0"]
    lift = float(pc["lift_mm"]) / 1000
    w = info["mass_kg"] * 9.81
    shares, z_c0 = [], None
    contacts = 0
    total = n_set + n_down + n_close + n_lift + n_hold
    for k in range(total):
        if k < n_set:
            tgt, g = 0.0, 0.0
        elif k < n_set + n_down:
            tgt, g = down * (k - n_set + 1) / n_down, 0.0
        elif k < n_set + n_down + n_close:
            tgt, g = down, grip * min(1.0, (k - n_set - n_down + 1) / (0.5 * n_close))
        elif k < n_set + n_down + n_close + n_lift:
            if z_c0 is None:
                z_c0 = float(d.flexvert_xpos[va:va + vn, 2].mean())
                contacts = _tip_on_medium(m, d, tips, flex)
            tgt, g = down + lift * (k - n_set - n_down - n_close + 1) / n_lift, grip
        else:
            tgt, g = down + lift, grip
        d.ctrl[a_lift] = tgt
        for a in a_cl:
            d.ctrl[a] = g
        mujoco.mj_step(m, d)
        if k >= total - n_avg:
            shares.append(1.0 - _table_normal(m, d, table, flex) / w)
    bad = _stable(d)
    if bad:
        return f"pick run ({info['medium']}) {bad}"
    share = float(np.clip(np.mean(shares), 0.0, 1.0))
    rise = float(d.flexvert_xpos[va:va + vn, 2].mean()) - (z_c0 or 0.0)
    return {"share": share, "held": bool(share >= float(pc.get("held_share", 0.5))),
            "rise_fraction": float(np.clip(rise / lift, 0.0, 1.0)), "contacts_at_close": contacts,
            "closed_mm": 1000 * float(sum(d.qpos[m.jnt_qposadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, n)]]
                                          for n in ("closeA", "closeB")))}


# ------------------------------------------------------------------ wipe hold


def _bowl_tiles(rw: float, half: float, pitch: float, mu: float) -> str:
    """Tangent box tiles of a concave sphere of radius `rw` with its lowest point at the origin,
    over the square |x|, |y| <= half, every `pitch` (as tasks._bowl_geoms, finer: the tip spans
    several tiles)."""
    from biogripper.sim import tasks as T

    out = []
    n = round(2 * half / pitch) + 1
    ht = 0.0025
    for i in range(n):
        for j in range(n):
            x, y = -half + i * pitch, -half + j * pitch
            c = np.array([0.0, 0.0, rw])
            pt = np.array([x, y, rw - math.sqrt(max(rw * rw - x * x - y * y, 0.0))])
            nrm = (c - pt) / np.linalg.norm(c - pt)       # inward normal (up at the bottom)
            q = T._quat_from_z(nrm, (1.0, 0.0, 0.0))
            pos = pt - ht * nrm
            a = 0.5 * pitch * 1.15
            out.append(f'<geom name="surface_bowl{i}_{j}" type="box" size="{a:.6f} {a:.6f} {ht}" '
                       f'pos="{pos[0]:.6f} {pos[1]:.6f} {pos[2]:.6f}" quat="{" ".join(f"{v:.7f}" for v in q)}" '
                       f'friction="{mu} 0.005 0.0001" {T.SOFT} rgba=".75 .75 .8 1"/>')
    return "".join(out)


def hold_model(family: str, params: dict, reg, cal: CalibParams, cfg: dict, surface: str) -> tuple[mujoco.MjModel, dict]:
    """The wipe-hold scene on one surface (module docstring)."""
    from biogripper.sim import tasks as T

    gc = cfg["groups"]["tips"]
    hc = gc["wipe_hold"]
    p, bed = _tip_bed(family, params, reg, cal, cfg)
    H = bed["H"] / 1000
    solref = str(gc.get("contact_solref", "0.002 1"))
    mu_s = T.media_param(cal, "surface_friction")
    dims = T.fold_dims()
    model = T.PAD_MODEL
    if surface == "pipe":
        R = float(T.geom(T.get_task("S3"))["radius"])
        surf = (f'<geom name="surface_pipe" type="cylinder" size="{R} 0.15" pos="0 0 {-R:.6f}" '
                f'quat="0.7071068 0.7071068 0 0" friction="{mu_s} 0.005 0.0001" {T.SOFT}/>')
        drag_axis, lane = (0.0, 1.0, 0.0), (0.0, 1.0, 0.0)
        info = {"radius_m": R}
    elif surface == "bowl":
        rw = float(T.geom(T.get_task("S2"))["wall_radius"])
        surf = _bowl_tiles(rw, float(hc["bowl_half_mm"]) / 1000, float(hc["bowl_tile_mm"]) / 1000, mu_s)
        drag_axis, lane = (1.0, 0.0, 0.0), (1.0, 0.0, 0.0)
        info = {"radius_m": rw}
    else:
        raise ValueError(f"wipe-hold surface {surface!r}: one of {SURFACES}")
    zc = T.PAD_VERT_R + dims[2] / 2 + 0.0002 if model == "block" else dims[2] / 2 + 0.0002
    if surface == "bowl":   # the flat cloth starts clear of the wall: its corners over the bowl at their height
        rw = info["radius_m"]
        zc += rw - math.sqrt(rw * rw - (dims[0] / 2) ** 2 - (dims[1] / 2) ** 2)
    pad = T.pad_xml((0.0, 0.0, zc), (0.0, 0.0, 1.0), cal, lane_dir=lane, dims=dims, model=model)
    top = zc + dims[2] / 2 + (T.PAD_VERT_R if model == "block" else 0.0)
    integ = "discrete" if "<elasticity" in pad else "implicitfast"
    press = float(hc["press_n"])
    z0 = top + float(hc["start_gap_mm"]) / 1000
    xml = f"""<mujoco model="hold_bench_{family}_{surface}">
  <compiler angle="radian" autolimits="true"/>
  <option timestep="{TIMESTEP}" gravity="0 0 -9.81" integrator="{integ}" cone="elliptic" impratio="10"/>
  <worldbody>
    {surf}
    {pad}
    <body name="carriage" pos="0 0 {z0:.6f}" gravcomp="1">
      <joint name="drag" type="slide" axis="{drag_axis[0]} {drag_axis[1]} {drag_axis[2]}" damping="50"/>
      <geom type="box" size="0.01 0.01 0.005" pos="0 0 0.05" mass="0.1" contype="0" conaffinity="0"/>
      <body name="press" gravcomp="1">
        <joint name="press" type="slide" axis="0 0 1" damping="{float(gc.get('press_damping_ns_m', 300))}" range="-0.03 0.03"/>
        <geom type="box" size="0.005 0.005 0.005" pos="0 0 0.04" mass="{float(gc.get('press_mass_kg', 0.5))}" contype="0" conaffinity="0"/>
        <body name="padT" gravcomp="1">{_pad_body("tT", family, p, bed, cal, gc, solref)}</body>
      </body>
    </body>
  </worldbody>
  <actuator>
    <position name="drag" joint="drag" kp="3000" kv="100" ctrlrange="-0.2 0.2"/>
    <motor name="press" joint="press" gear="1" ctrlrange="-{press * 2} {press * 2}"/>
  </actuator>
</mujoco>"""
    m = mujoco.MjModel.from_xml_string(xml)
    info.update({"drag_axis": np.array(drag_axis), "surface": surface, "pad_model": model, "pad_dims_m": dims,
                 "H": H})
    return m, info


def hold_run(m, info: dict, hc: dict) -> dict | str:
    """Settle the cloth, press `press_n`, drag `drag_mm` at `speed_mm_s`; the cloth's travel over
    the tip's (module docstring)."""
    d = mujoco.MjData(m)
    a_drag = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "drag")
    a_press = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "press")
    j_drag = m.jnt_qposadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, "drag")]
    flex = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "pad")
    va, vn = m.flex_vertadr[flex], m.flex_vertnum[flex]
    tips = _tip_geoms(m, "tT")
    ax = info["drag_axis"]
    press = float(hc["press_n"])
    drag = float(hc["drag_mm"]) / 1000
    n_set, n_press = int(hc["settle_steps"]), int(hc["press_steps"])
    n_drag = max(1, round(drag / (float(hc["speed_mm_s"]) / 1000) / TIMESTEP))
    c0 = q0 = None
    normal = []
    contacts = 0
    for k in range(n_set + n_press + n_drag):
        if k < n_set:
            f, x = 0.0, 0.0
        elif k < n_set + n_press:
            f, x = press * min(1.0, (k - n_set + 1) / (0.5 * n_press)), 0.0
        else:
            if c0 is None:
                c0 = float(d.flexvert_xpos[va:va + vn] @ ax @ np.ones(vn)) / vn
                q0 = float(d.qpos[j_drag])
                contacts = _tip_on_medium(m, d, tips, flex)
            f, x = press, drag * (k - n_set - n_press + 1) / n_drag
        d.ctrl[a_press] = -f
        d.ctrl[a_drag] = x
        mujoco.mj_step(m, d)
        if c0 is not None:
            normal.append(sum(float(d.efc_force[d.contact[i].efc_address]) for i in range(d.ncon)
                              if d.contact[i].efc_address >= 0 and (d.contact[i].geom[0] in tips or d.contact[i].geom[1] in tips)))
    bad = _stable(d)
    if bad:
        return f"hold run ({info['surface']}) {bad}"
    tip_travel = float(d.qpos[j_drag]) - q0
    cloth = float(d.flexvert_xpos[va:va + vn] @ ax @ np.ones(vn)) / vn - c0
    frac = float(np.clip(cloth / tip_travel, 0.0, 1.0)) if abs(tip_travel) > 1e-6 else 0.0
    return {"hold": frac, "tip_travel_mm": 1000 * tip_travel, "cloth_travel_mm": 1000 * cloth,
            "contacts_at_press": contacts, "normal_n": float(np.mean(normal)) if normal else 0.0}


# ------------------------------------------------------------------ entry


def media_metrics(family: str, params: dict, reg, cal: CalibParams, cfg: dict) -> dict | str:
    """The pick runs (`tips.pick.media`) and the hold runs (`tips.wipe_hold.surfaces`) for one
    tip; `pick` and `hold` are the means of the per-medium and per-surface scores."""
    gc = cfg["groups"]["tips"]
    out: dict = {}
    pc = gc.get("pick") or {}
    if family in pc.get("families", []):
        scores = []
        for med in pc["media"]:
            m, info = pick_model(family, params, reg, cal, cfg, med)
            # the crumpled cloth at each fold phase of `fold_phases` (a fraction of the wavelength), the
            # share averaged: one fold layout traps a fold or not, a 0 or 1 that flips with any small change
            phases = [float(x) for x in (pc.get("fold_phases") or [0.0])] if med == "crumpled_cloth" else [0.0]
            runs = []
            for ph in phases:
                r = pick_run(m, info, pc, gc, ph)
                if isinstance(r, str):
                    return f"{r} (fold phase {ph:g})"
                runs.append(r)
            r = dict(runs[0])
            r["share"] = float(np.mean([x["share"] for x in runs]))
            r["held"] = bool(r["share"] >= float(pc.get("held_share", 0.5)))
            if len(runs) > 1:
                r.update({f"share_phase_{ph:g}": x["share"] for ph, x in zip(phases, runs, strict=True)})
            scores.append(r["share"])
            out.update({f"pick_{med}_{k}": v for k, v in r.items()})
        out["pick"] = float(np.mean(scores))
    hc = gc.get("wipe_hold") or {}
    if family in hc.get("families", []):
        scores = []
        for s in hc["surfaces"]:
            m, info = hold_model(family, params, reg, cal, cfg, s)
            r = hold_run(m, info, hc)
            if isinstance(r, str):
                return r
            scores.append(r["hold"])
            out.update({f"hold_{s}_{k}": v for k, v in r.items()})
        out["hold"] = float(np.mean(scores))
    return out
