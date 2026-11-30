"""Spike scene 2: a 20 x 20 x 5 mm compliant pad held by two rigid fingers, pressed on a plane
under a 5 N normal-force admittance and moved along a raster (three 20 cm lanes, 2 cm apart,
5 cm/s), without the arm: the holder rides a three-slide-joint stage.

MuJoCo: the pad is a 3D flex grid (5 x 5 x 3 nodes, linear elasticity), free and held only by
the fingers' friction. Genesis: the pad is an FEM elastic box, the stage and fingers the same
MJCF (see genesis_scenes.py).

Measures: force tracking error, contact-patch coverage on 2 cm and 2 mm grids, stability at
1 kHz, wall time per raster.

  uv run python scripts/spike/scene_wipe.py [--side 0.02 --th 0.005]
"""
from __future__ import annotations

import argparse
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C

F_DES = 5.0
K_ADM = 0.004        # m/s per N of force error
V_APPROACH_MAX = 0.02
F_FILTER_TAU = 0.005
SETTLE_GRIP_S = 0.3
SETTLE_CONTACT_S = 0.5
START_GAP = 0.003
STAGE_RASTER_C = (C.LANE / 2, (C.LANES - 1) / 2 * C.LANE_DY)  # raster starts at the stage origin


def stage_scene_xml(side: float, th: float, genesis: bool = False) -> tuple[str, dict]:
    """genesis=True: no floor geom (FEM-floor contact uses the simulator floor) and no flex pad."""
    holder, pad_top, pad_bot = C.holder_mjcf(side, th)
    z0 = -pad_bot + START_GAP
    floor = "" if genesis else (f'<geom name="floor" {C.CSOFT} type="plane" size="0.5 0.5 0.01" '
                                f'friction="{C.p("pad_friction")} 0.005 0.0001" rgba=".8 .8 .8 1"/>')
    pad_c = (0.0, 0.0, z0 + pad_bot + th / 2)
    xml = f"""<mujoco model="spike_wipe_stage">
  <option timestep="{C.DT}" integrator="discrete" cone="elliptic" impratio="10"/>
  <worldbody>
    <light pos="0 0 1"/>
    {floor}
    <body name="stage" pos="0 0 {z0:.6f}">
      <inertial pos="0 0 0" mass="0.5" diaginertia="1e-3 1e-3 1e-3"/>
      <joint name="sx" type="slide" axis="1 0 0" damping="1"/>
      <joint name="sy" type="slide" axis="0 1 0" damping="1"/>
      <joint name="sz" type="slide" axis="0 0 1" damping="1"/>
      {holder}
    </body>
    {"" if genesis else C.pad_flexcomp(pad_c, side, th)}
  </worldbody>
  <actuator>
    <position name="ax" joint="sx" kp="5000" kv="150"/>
    <position name="ay" joint="sy" kp="5000" kv="150"/>
    <position name="az" joint="sz" kp="5000" kv="150"/>
    {C.holder_actuators()}
  </actuator>
</mujoco>"""
    return xml, {"z0": z0, "pad_center": pad_c, "pad_bot_local": pad_bot}


class WipeRun:
    """Admittance-controlled raster. Subclasses provide set_target(x, y, z) and the model."""

    def __init__(self, m, d, raster_xy: np.ndarray, along: str):
        import mujoco
        self.mj = mujoco
        self.m, self.d = m, d
        self.floor = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, self.surface_geom)
        self.tcp = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, self.tcp_name)
        self.flex = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "pad")
        self.vadr, self.vnum = m.flex_vertadr[self.flex], m.flex_vertnum[self.flex]
        self.grip = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, f"{self.hold_prefix}h_{s}_act") for s in ("fl", "fr")]
        self.raster = raster_xy
        self.along = along

    def pad_force_and_points(self):
        d = self.d
        n = d.ncon
        if n == 0:
            return 0.0, np.zeros((0, 3))
        con = d.contact
        g = con.geom[:n]
        fl = con.flex[:n]
        mask = ((g[:, 0] == self.floor) | (g[:, 1] == self.floor)) & ((fl[:, 0] == self.flex) | (fl[:, 1] == self.flex))
        if not mask.any():
            return 0.0, np.zeros((0, 3))
        fn = d.efc_force[con.efc_address[:n][mask]]
        pts = con.pos[:n][mask]
        return float(fn.sum()), pts[fn > 0.05]

    def run(self) -> dict:
        mj, m, d = self.mj, self.m, self.d
        d.ctrl[self.grip] = C.GRIP_SQUEEZE
        x0, y0 = self.raster[0]
        z_ref = self.z_start
        f_filt = 0.0
        alpha = C.DT / (F_FILTER_TAU + C.DT)
        n_grip = int(SETTLE_GRIP_S / C.DT)
        log_f, pts_all, slip, slip_xy = [], [], [], []
        t0 = time.perf_counter()
        # 1. grip in the air
        for _ in range(n_grip):
            self.set_target(x0, y0, z_ref)
            mj.mj_step(m, d)
        # 2. approach and settle under admittance, 3. raster
        n_settle = int(SETTLE_CONTACT_S / C.DT)
        k_contact = None
        k = 0
        i_r = 0
        n_r = len(self.raster)
        while i_r < n_r:
            f, pts = self.pad_force_and_points()
            f_filt += alpha * (f - f_filt)
            dz = -K_ADM * (F_DES - f_filt)
            dz = max(min(dz, V_APPROACH_MAX), -V_APPROACH_MAX)
            z_ref += dz * C.DT
            if k_contact is None and f_filt > 0.5 * F_DES:
                k_contact = k
            rastering = k_contact is not None and k - k_contact >= n_settle
            if rastering:
                x, y = self.raster[i_r]
                i_r += 1
                log_f.append(f_filt)
                if k % 5 == 0 and len(pts):
                    pts_all.append(pts[:, :2].copy())
                if k % 50 == 0:
                    vx = d.flexvert_xpos[self.vadr:self.vadr + self.vnum]
                    slip.append(float(np.linalg.norm(vx.mean(0)[:2] - d.site_xpos[self.tcp][:2])))
                    slip_xy.append((vx.mean(0)[:2] - d.site_xpos[self.tcp][:2]).tolist())
            else:
                x, y = x0, y0
            self.set_target(x, y, z_ref)
            mj.mj_step(m, d)
            k += 1
            if k > 60_000:
                break
        wall = time.perf_counter() - t0
        f = np.array(log_f)
        e = f - F_DES
        vel = np.abs(d.qvel).max()
        # raster area: the tcp path grown by half the nominal pad side (20 x 6 cm for a 2 cm pad)
        lo = self.raster.min(0) - self.pad_side / 2
        hi = self.raster.max(0) + self.pad_side / 2
        warn = {str(mj.mjtWarning(i)).split(".")[-1]: int(d.warning[i].number) for i in range(len(d.warning)) if d.warning[i].number}
        res = {
            "completed": i_r >= n_r, "sim_s": (n_grip + k) * C.DT, "steps": n_grip + k, "wall_s": wall,
            "us_per_step": wall / (n_grip + k) * 1e6,
            "force_rmse_n": float(np.sqrt(np.mean(e ** 2))) if len(e) else None,
            "force_mean_abs_err_n": float(np.mean(np.abs(e))) if len(e) else None,
            "force_max_abs_err_n": float(np.max(np.abs(e))) if len(e) else None,
            "force_rmse_pct": float(np.sqrt(np.mean(e ** 2)) / F_DES * 100) if len(e) else None,
            "time_in_contact_pct": float(np.mean(f > 0.5) * 100) if len(f) else 0.0,
            "coverage_2cm": C.coverage(pts_all, lo, hi, 0.02), "coverage_2mm": C.coverage(pts_all, lo, hi, 0.002),
            "pad_slip_max_mm": float(max(slip) * 1e3) if slip else None,
            "pad_slip_final_mm": float(slip[-1] * 1e3) if slip else None,
            "pad_offset_xy_trace_m": slip_xy[::4],
            "nan": bool(not np.all(np.isfinite(d.qpos))), "warnings": warn,
            "max_abs_qvel_end": float(vel),
            "contact_reached_s": None if k_contact is None else (n_grip + k_contact) * C.DT,
        }
        res["stable"] = bool(res["completed"] and not res["nan"] and not warn and (res["pad_slip_max_mm"] or 0) < self.pad_side * 1e3 / 2)  # pad still held
        res.update(self.extra())
        return res

    def extra(self) -> dict:
        return {}


class StageWipe(WipeRun):
    surface_geom = "floor"
    tcp_name = "tcp"
    hold_prefix = ""

    def __init__(self, side: float = 0.02, th: float = 0.005):
        import mujoco
        self.pad_side = side
        xml, info = stage_scene_xml(side, th)
        m = mujoco.MjModel.from_xml_string(xml)
        d = mujoco.MjData(m)
        self.info = info
        self.z_start = 0.0  # stage offset relative to its initial height
        self.act = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, a) for a in ("ax", "ay", "az")]
        wp = C.raster_waypoints(STAGE_RASTER_C[0], STAGE_RASTER_C[1], "x")
        super().__init__(m, d, C.raster_path(wp), "x")
        mujoco.mj_forward(m, d)

    def set_target(self, x, y, z):
        self.d.ctrl[self.act] = (x, y, z)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--side", type=float, default=0.02)
    ap.add_argument("--th", type=float, default=0.005)
    a = ap.parse_args()
    import mujoco
    r = StageWipe(a.side, a.th).run()
    r.update({"engine": "mujoco", "mujoco_version": mujoco.__version__, "pad_side_m": a.side, "pad_th_m": a.th})
    path = C.save("scene2_wipe_mujoco", r)
    print({k: v for k, v in r.items() if k not in ("params",)})
    print("wrote", path)


if __name__ == "__main__":
    main()
