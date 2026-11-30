"""Genesis halves of spike scenes 2, 3 and 4 (scene 1 lives in scene_tendon_chain.py).

Runs in the throwaway Genesis venv (build/venv-genesis, see setup_genesis_venv.sh), never in
the project venv. One scene per process (gs.init once per process).

  build/venv-genesis/bin/python scripts/spike/genesis_scenes.py wipe  --backend gpu --n-envs 100
  build/venv-genesis/bin/python scripts/spike/genesis_scenes.py arm   --backend gpu --n-envs 100
  build/venv-genesis/bin/python scripts/spike/genesis_scenes.py cloth --backend gpu --n-envs 1

Scene 2/4: the rigid stage (or the UR5e) and holder come from the same MJCF text as MuJoCo; the
pad is an FEM elastic box (implicit FEM, SAP coupler, which needs 64-bit precision); the task
surface is the FEM floor. The normal force is estimated from the actuator forces, tared in the
air (Genesis exposes no FEM contact force). Scene 3: rigid stage and fingers, PBD cloth on a
rigid plane, legacy coupler.

`--max-steps` truncates an episode (CPU dry runs); `--tag` names the result file.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import resource
import sys
import time

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C

GENESIS_ARM_START_GAP = 0.008
GENESIS_ARM_TARE_S = 1.0


def rss_gb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6


def init(backend: str, precision: str):
    import genesis as gs
    gs.init(backend=gs.gpu if backend == "gpu" else gs.cpu, precision=precision, logging_level="warning")
    return gs


def sync(gs):
    if gs.backend != gs.cpu:
        import torch
        torch.cuda.synchronize()


def gpu_mem(gs) -> dict:
    if gs.backend == gs.cpu:
        return {}
    import subprocess

    import torch
    out = {"torch_max_alloc_gb": torch.cuda.max_memory_allocated() / 1e9}
    try:  # whole-process view (quadrants pool + torch + context), read-only query
        q = subprocess.run(["nvidia-smi", "--query-compute-apps=pid,used_memory", "--format=csv,noheader,nounits"],
                           capture_output=True, text=True, timeout=10).stdout
        import os
        for line in q.strip().splitlines():
            pid, mem = (s.strip() for s in line.split(","))
            if int(pid) == os.getpid():
                out["process_vram_gb"] = int(mem) / 1024
    except Exception as e:  # noqa: BLE001
        out["nvidia_smi_error"] = str(e)
    return out


def quat_to_mat(q):
    import torch
    w, x, y, z = q.unbind(-1)
    return torch.stack([
        1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y),
        2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x),
        2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)], -1).reshape(q.shape[:-1] + (3, 3))


# ---------------------------------------------------------------------------------------------
# Scenes 2 and 4: wipe with an FEM pad
# ---------------------------------------------------------------------------------------------
def run_wipe(backend: str, n_envs: int, side: float, th: float, arm: bool, max_steps: int | None,
             platform_top: float = 0.75, debug: bool = False) -> dict:
    import scene_wipe as W
    gs = init(backend, "64")
    import torch
    C.BUILD.mkdir(parents=True, exist_ok=True)
    surface = platform_top if arm else 0.0
    if arm:
        import scene_arm_wipe as A
        spec = A.build_spec(side, th, platform_top, surface)
        for g in ("table", "ground"):
            spec.geom(g).contype = 0
            spec.geom(g).conaffinity = 0
        kin = A.build_spec(side, th, platform_top, surface).compile()
        ik = A.ArmIK(kin)
        wp = C.raster_waypoints(A.RASTER_X, 0.0, "y")
        # the UR5e sags about 4 mm on its position servos: start higher and tare after 1 s so the
        # actuator-force estimate is tared in the air (MuJoCo reads contact forces and needs neither)
        p0 = np.r_[wp[0], surface + GENESIS_ARM_START_GAP]
        q0, err = ik.solve(A.Q_HOME, p0, A.R_TARGET)
        if err > 1e-4:
            raise RuntimeError(f"IK to the raster start failed: residual {err:.2e}")
        mesh_dir = C.UR5E_XML.parent / "assets"
        for mesh in spec.meshes:  # to_xml drops the absolute meshdir; give every mesh its full path
            if not pathlib.Path(mesh.file).is_absolute():
                mesh.file = str(mesh_dir / mesh.file)
        spec.meshdir = ""
        xml_text = spec.to_xml()
        R_des = torch.tensor(A.R_TARGET, dtype=gs.tc_float, device=gs.device)
        jnames = ["ur_" + n for n in A.ARM_JOINTS] + ["g_h_fl_slide", "g_h_fr_slide"]
        link_name = "g_h_iso50"
    else:
        xml_text, _ = W.stage_scene_xml(side, th, genesis=True)
        p0 = np.array([0.0, 0.0, surface + W.START_GAP])
        wp = C.raster_waypoints(W.STAGE_RASTER_C[0], W.STAGE_RASTER_C[1], "x")
        jnames = ["sx", "sy", "sz", "h_fl_slide", "h_fr_slide"]
        link_name = "h_iso50"
    xml = C.BUILD / ("genesis_arm.xml" if arm else "genesis_stage.xml")
    xml.write_text(xml_text)
    _, _, pad_bot_local = C.holder_mjcf(side, th)

    scene = gs.Scene(
        sim_options=gs.options.SimOptions(dt=C.DT, floor_height=surface),
        rigid_options=gs.options.RigidOptions(dt=C.DT, enable_self_collision=False),
        fem_options=gs.options.FEMOptions(dt=C.DT, use_implicit_solver=True, floor_height=surface),
        coupler_options=gs.options.SAPCouplerOptions(rigid_floor_contact_type="none", rigid_rigid_contact_type="none",
                                                     enable_rigid_fem_contact=True, fem_floor_contact_type="tet"),
        show_viewer=False)
    # SAP takes the rigid-FEM friction as sqrt(fem.friction_mu * geom.coup_friction) and the rigid
    # default coup_friction is 0.1; choose it so that the holder-pad pair gets MuJoCo's 1.0
    # (MuJoCo takes the larger of the two geoms' coefficients); pad-floor stays at pad_friction.
    coup = C.p("finger_grip_friction") ** 2 / C.p("pad_friction")
    rig = scene.add_entity(gs.morphs.MJCF(file=str(xml)), material=gs.materials.Rigid(coup_friction=coup))
    # SAP sizes its rigid-FEM contact buffer as max(FEM surface elements, rigid faces) per
    # environment, with no option; a pinched and pressed pad overflows it ("Overflowed In Contact
    # Query"). A static 5,120-face sphere 5 m away raises the rigid face count without touching
    # anything in the scene.
    import trimesh
    ballast = C.BUILD / "sap_ballast_sphere.obj"
    trimesh.creation.icosphere(subdivisions=4, radius=0.05).export(ballast)
    scene.add_entity(gs.morphs.Mesh(file=str(ballast), pos=(5.0, 5.0, surface + 1.0), fixed=True, decimate=False))
    pad_c = (p0[0], p0[1], p0[2] + th / 2)
    rho = C.p("pad_mass_kg") / (side * side * th)
    pad = scene.add_entity(gs.morphs.Box(pos=pad_c, size=(side, side, th), nobisect=False, maxvolume=side * side * th / 48),
                           material=gs.materials.FEM.Elastic(E=C.p("pad_young_pa"), nu=C.p("pad_poisson"), rho=rho,
                                                             friction_mu=C.p("pad_friction")))
    t_b = time.perf_counter()
    scene.build(n_envs=n_envs)
    t_build = time.perf_counter() - t_b
    rss_after_build = rss_gb()
    dofs = [rig.get_joint(n).dofs_idx_local[0] for n in jnames]
    link = rig.get_link(link_name)
    B = n_envs
    dev = gs.device
    f = lambda a: torch.as_tensor(np.asarray(a), dtype=gs.tc_float, device=dev)
    tcp_local = f([0.0, 0.0, pad_bot_local])
    if arm:
        mj_kp, mj_kv, mj_fr = [], [], []
        for n in A.ARM_JOINTS:
            size1 = n.startswith("wrist")
            mj_kp.append(500.0 if size1 else 2000.0)
            mj_kv.append(100.0 if size1 else 400.0)
            mj_fr.append(28.0 if size1 else 150.0)
        kp, kv, fr = mj_kp + [2000.0, 2000.0], mj_kv + [20.0, 20.0], mj_fr + [C.GRIP_FORCE] * 2
        rig.set_dofs_position(f(np.tile(q0, (B, 1))), dofs[:6])
        q_ref = f(np.tile(q0, (B, 1)))
        lo, hi = f(ik.lo), f(ik.hi)
    else:
        kp, kv, fr = [5000.0] * 3 + [2000.0] * 2, [150.0] * 3 + [20.0] * 2, [1000.0] * 3 + [C.GRIP_FORCE] * 2
    rig.set_dofs_kp(f(kp), dofs)
    rig.set_dofs_kv(f(kv), dofs)
    rig.set_dofs_force_range(f(-np.array(fr)), f(fr), dofs)

    raster = f(C.raster_path(wp))
    n_grip = int((GENESIS_ARM_TARE_S if arm else W.SETTLE_GRIP_S) / C.DT)
    n_settle = int(1.0 / C.DT)
    n_total = n_grip + n_settle + len(raster)
    if max_steps:
        n_total = min(n_total, max_steps)
    alpha = C.DT / (W.F_FILTER_TAU + C.DT)
    z_ref = torch.full((B,), float(p0[2] if arm else 0.0), device=dev, dtype=gs.tc_float)
    f_filt = torch.zeros(B, device=dev, dtype=gs.tc_float)
    grip = torch.full((B, 2), C.GRIP_SQUEEZE, device=dev, dtype=gs.tc_float)
    tare = None
    f_log, cov_pts, slip = [], [], []

    def tcp_pose():
        pos, quat = link.get_pos(), link.get_quat()
        R = quat_to_mat(quat)
        return pos + (R @ tcp_local), R

    def normal_force():
        F = rig.get_dofs_control_force(dofs)
        if arm:  # project the joint-torque change on the tcp's world-z force direction
            J = rig.get_jacobian(link, local_point=tcp_local)[:, :, dofs[:6]]
            jz = J[:, 2, :]
            return F[:, :6], jz
        return F[:, 2], None

    def ik_step(x, y, z):
        nonlocal q_ref
        q = rig.get_dofs_position(dofs[:6])
        p, R = tcp_pose()
        J = rig.get_jacobian(link, local_point=tcp_local)[:, :, dofs[:6]]
        dq_lin = (q_ref - q).unsqueeze(-1)
        p_ref = p + (J[:, :3] @ dq_lin).squeeze(-1)
        e_rot = 0.5 * torch.cross(R, R_des.expand_as(R), dim=1).sum(-1)  # small-angle error, columns
        e_rot = e_rot - (J[:, 3:] @ dq_lin).squeeze(-1)
        p_des = torch.stack([torch.full_like(z, x), torch.full_like(z, y), z], -1)
        e = torch.cat([p_des - p_ref, e_rot], -1).unsqueeze(-1)
        JJt = J @ J.transpose(1, 2) + 1e-3 * torch.eye(6, device=dev, dtype=J.dtype)
        q_ref = torch.clamp(q_ref + (J.transpose(1, 2) @ torch.linalg.solve(JJt, e)).squeeze(-1), lo, hi)
        return q_ref

    sync(gs)
    t0 = time.perf_counter()
    for k in range(n_total):
        rastering = k >= n_grip + n_settle
        if k >= n_grip and tare is not None:
            Fz, jz = normal_force()
            if arm:
                dtau = tare - Fz
                N = (dtau * jz).sum(-1) / (jz * jz).sum(-1)
            else:
                N = tare - Fz
            f_filt = f_filt + alpha * (N - f_filt)
            dz = torch.clamp(-W.K_ADM * (W.F_DES - f_filt), -W.V_APPROACH_MAX, W.V_APPROACH_MAX)
            z_ref = z_ref + dz * C.DT
        if rastering:
            i = k - n_grip - n_settle
            x, y = float(raster[i, 0]), float(raster[i, 1])
            f_log.append(f_filt.clone())
        else:
            x, y = (float(raster[0, 0]), float(raster[0, 1]))
        if arm:
            tgt = torch.cat([ik_step(x, y, z_ref), grip], -1)
        else:
            xy = torch.tensor([x, y], device=dev, dtype=gs.tc_float).expand(B, 2)
            tgt = torch.cat([xy, z_ref.unsqueeze(-1), grip], -1)
        rig.control_dofs_position(tgt, dofs)
        scene.step()
        if debug and k % 50 == 0:
            vp = pad.get_state().pos.reshape(B, -1, 3)[0]
            tcp_dbg, _ = tcp_pose()
            print(f"k={k} pad c={vp.mean(0).cpu().numpy().round(4)} zmin={float(vp[:, 2].min()):.5f} "
                  f"tcp={tcp_dbg[0].cpu().numpy().round(4)} grip={rig.get_dofs_position(dofs[-2:])[0].cpu().numpy().round(5)} "
                  f"N={float(f_filt[0]):.3f} zref={float(z_ref[0]):.5f} ctrlF={rig.get_dofs_control_force(dofs)[0].cpu().numpy().round(3)}",
                  flush=True)
        if k == n_grip - 1:  # tare in the air, after the grip has settled
            Fz, _ = normal_force()
            tare = Fz.clone()
        if rastering and k % 10 == 0:
            vpos = pad.get_state().pos
            vpos = vpos.reshape(B, -1, 3)
            near = vpos[0, :, 2] < surface + 0.0003
            cov_pts.append(vpos[0, near, :2].cpu().numpy())
            tcp, _ = tcp_pose()
            slip.append(torch.linalg.norm(vpos[:, :, :2].mean(1) - tcp[:, :2], dim=-1).cpu().numpy())
    sync(gs)
    wall = time.perf_counter() - t0
    out = {"engine": "genesis", "genesis_version": gs.__version__, "backend": backend, "n_envs": n_envs,
           "scene": "arm" if arm else "stage", "steps": n_total, "full_episode": n_total == n_grip + n_settle + len(raster),
           "build_s": t_build, "wall_s": wall, "wall_s_per_env": wall / n_envs, "us_per_step": wall / n_total * 1e6,
           "rss_after_build_gb": rss_after_build, "rss_peak_gb": rss_gb(), "pad_n_vertices": int(pad.n_vertices),
           "pad_n_elements": int(pad.n_elements), **gpu_mem(gs)}
    if f_log:
        fl = torch.stack(f_log).cpu().numpy()  # (T, B)
        e = fl - W.F_DES
        rmse = np.sqrt((e ** 2).mean(0))
        out.update({"force_rmse_n_per_env_mean": float(rmse.mean()), "force_rmse_n_env0": float(rmse[0]),
                    "force_rmse_pct_env0": float(rmse[0] / W.F_DES * 100),
                    "time_in_contact_pct_env0": float((fl[:, 0] > 0.5).mean() * 100)})
        lo_ = C.raster_path(wp).min(0) - side / 2
        hi_ = C.raster_path(wp).max(0) + side / 2
        out.update({"coverage_2cm_env0": C.coverage(cov_pts, lo_, hi_, 0.02),
                    "coverage_2mm_env0": C.coverage(cov_pts, lo_, hi_, 0.002)})
        s = np.array(slip)
        out.update({"pad_slip_max_mm_env0": float(s[:, 0].max() * 1e3), "pad_slip_max_mm_all": float(s.max() * 1e3)})
    q_all = rig.get_dofs_position()
    out["nan"] = bool(torch.any(~torch.isfinite(q_all)).item() or torch.any(~torch.isfinite(pad.get_state().pos)).item())
    if arm:
        q = rig.get_dofs_position(dofs[:6])
        out["joint_limit_hit_envs_end"] = int(((q < lo + 0.02) | (q > hi - 0.02)).any(-1).sum().item())
    return out


# ---------------------------------------------------------------------------------------------
# Scene 3: PBD cloth
# ---------------------------------------------------------------------------------------------
def cloth_obj(path: pathlib.Path, side: float, n: int):
    xs = np.linspace(-side / 2, side / 2, n)
    lines = [f"v {x:.6f} {y:.6f} 0.0" for y in xs for x in xs]
    for j in range(n - 1):
        for i in range(n - 1):
            a = j * n + i + 1
            b, c, d = a + 1, a + n, a + n + 1
            lines += [f"f {a} {b} {d}", f"f {a} {d} {c}"]
    path.write_text("\n".join(lines) + "\n")


def run_cloth(backend: str, n_envs: int, max_steps: int | None, debug: bool = False) -> dict:
    import scene_cloth_hold as S
    gs = init(backend, "32")
    import torch
    C.BUILD.mkdir(parents=True, exist_ok=True)
    xml_text, tip_z0 = S.cloth_scene_xml(genesis=True)
    xml = C.BUILD / "genesis_cloth_rig.xml"
    xml.write_text(xml_text)
    obj = C.BUILD / "cloth_21x21.obj"
    cloth_obj(obj, S.CLOTH_SIDE, S.CLOTH_N)
    psize = 2 * S.CLOTH_R
    scene = gs.Scene(
        sim_options=gs.options.SimOptions(dt=C.DT),
        rigid_options=gs.options.RigidOptions(dt=C.DT, enable_self_collision=False),
        pbd_options=gs.options.PBDOptions(dt=C.DT, particle_size=psize, lower_bound=(-0.3, -0.3, 0.0),
                                          upper_bound=(0.3, 0.3, 0.3)),
        coupler_options=gs.options.LegacyCouplerOptions(rigid_pbd=True),
        show_viewer=False)
    scene.add_entity(gs.morphs.Plane())
    rig = scene.add_entity(gs.morphs.MJCF(file=str(xml)))
    rho = C.p("cloth_mass_kg") / S.CLOTH_SIDE ** 2
    cloth = scene.add_entity(gs.morphs.Mesh(file=str(obj), pos=(0.0, 0.0, S.CLOTH_R)),
                             material=gs.materials.PBD.Cloth(rho=rho, static_friction=C.p("pad_friction"),
                                                             kinetic_friction=C.p("pad_friction")))
    t_b = time.perf_counter()
    scene.build(n_envs=n_envs)
    t_build = time.perf_counter() - t_b
    rss_after_build = rss_gb()
    dofs = [rig.get_joint(n).dofs_idx_local[0] for n in ("sz", "fl_slide", "fr_slide")]
    dev = gs.device
    f = lambda a: torch.as_tensor(np.asarray(a), dtype=gs.tc_float, device=dev)
    # no gravcomp in Genesis' MJCF import: a 10x stiffer z servo keeps the sag at 0.1 mm
    rig.set_dofs_kp(f([50000.0, 500.0, 500.0]), dofs)
    rig.set_dofs_kv(f([1500.0, 10.0, 10.0]), dofs)
    rig.set_dofs_force_range(f([-1000.0, -S.PINCH_FORCE, -S.PINCH_FORCE]), f([1000.0, S.PINCH_FORCE, S.PINCH_FORCE]), dofs)
    fl_link, fr_link = rig.get_link("fl"), rig.get_link("fr")
    B = n_envs
    dz_press = -(tip_z0 - (2 * S.CLOTH_R - S.PRESS))
    z_close = S.GAP0 / 2 - 0.0005
    n_press = int(S.T_PRESS / C.DT)
    n_close = int(z_close / S.CLOSE_SPEED / C.DT) + 200
    n_lift = int(S.LIFT / S.LIFT_SPEED / C.DT)
    n_hold = int(S.T_HOLD / C.DT)
    sched = [("press", n_press), ("close", n_close), ("lift", n_lift), ("hold", n_hold)]
    half = f([S.FINGER[0] / 2, S.FINGER[1] / 2, S.FINGER[2] / 2])
    pen_t, pen_f = [], []
    k = 0
    ctrl = torch.zeros(B, 3, device=dev, dtype=gs.tc_float)
    sync(gs)
    t0 = time.perf_counter()
    stop = False
    for phase, n in sched:
        for i in range(n):
            if max_steps and k >= max_steps:
                stop = True
                break
            if phase == "press":
                ctrl[:, 0] = dz_press * min(1.0, i / (0.5 * n))
            elif phase == "close":
                ctrl[:, 1] = ctrl[:, 2] = min(z_close, S.CLOSE_SPEED * i * C.DT)
            elif phase == "lift":
                ctrl[:, 0] = dz_press + S.LIFT_SPEED * i * C.DT
            rig.control_dofs_position(ctrl, dofs)
            scene.step()
            k += 1
            if k % 5 == 0:
                x = cloth.get_particles_pos().reshape(B, -1, 3)
                pen_t.append(float(torch.clamp(psize / 2 - x[..., 2], min=0).max()))
                worst = 0.0
                for lk in (fl_link, fr_link):
                    R = quat_to_mat(lk.get_quat())
                    loc = ((x - lk.get_pos().unsqueeze(1)).unsqueeze(-2) @ R.unsqueeze(1)).squeeze(-2)  # R^T (x - p)
                    inside = (half - loc.abs()).min(-1).values + psize / 2  # > 0: overlap depth
                    worst = max(worst, float(torch.clamp(inside, min=0).max()))
                pen_f.append(worst)
        if debug:
            x = cloth.get_particles_pos().reshape(B, -1, 3)[0]
            tip_z = float(fl_link.get_pos()[0, 2]) - S.FINGER[2] / 2
            print(f"end {phase}: q={rig.get_dofs_position(dofs)[0].cpu().numpy().round(5)} target={ctrl[0].cpu().numpy().round(5)} "
                  f"tip_z={tip_z:.5f} cloth zmax={float(x[:, 2].max()):.5f} zmin={float(x[:, 2].min()):.5f} "
                  f"n_particles={x.shape[0]} cloth x-span=({float(x[:, 0].min()):.4f},{float(x[:, 0].max()):.4f})", flush=True)
        if stop:
            break
    sync(gs)
    wall = time.perf_counter() - t0
    x = cloth.get_particles_pos().reshape(B, -1, 3)
    pl, pr = fl_link.get_pos(), fr_link.get_pos()
    xl = pl[:, 0] + S.FINGER[0] / 2
    xr = pr[:, 0] - S.FINGER[0] / 2
    zc = pl[:, 2]
    between = ((x[..., 0] > (xl - 0.001).unsqueeze(1)) & (x[..., 0] < (xr + 0.001).unsqueeze(1))
               & (x[..., 1].abs() < S.FINGER[1] / 2) & ((x[..., 2] - zc.unsqueeze(1)).abs() < S.FINGER[2] / 2))
    zmax = x[..., 2].max(1).values
    held = (between.sum(1) > 0) & (zmax > 0.9 * S.LIFT)
    n_full = sum(n for _, n in sched)
    return {"engine": "genesis", "genesis_version": gs.__version__, "backend": backend, "n_envs": n_envs,
            "cloth_model": "PBD", "steps": k, "full_episode": k == n_full, "build_s": t_build, "wall_s": wall,
            "wall_s_per_env": wall / n_envs, "us_per_step": wall / max(k, 1) * 1e6,
            "rss_after_build_gb": rss_after_build, "rss_peak_gb": rss_gb(),
            "held_env0": bool(held[0].item()), "held_frac": float(held.float().mean().item()),
            "nodes_between_fingers_env0": int(between[0].sum().item()), "cloth_zmax_end_m_env0": float(zmax[0].item()),
            "penetration_table_max_mm": max(pen_t, default=0.0) * 1e3,
            "penetration_finger_max_mm": max(pen_f, default=0.0) * 1e3,
            "particle_radius_mm": psize / 2 * 1e3, "nan": bool(torch.any(~torch.isfinite(x)).item()), **gpu_mem(gs)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene", choices=["wipe", "arm", "cloth"])
    ap.add_argument("--backend", choices=["cpu", "gpu"], default="gpu")
    ap.add_argument("--n-envs", type=int, default=1)
    ap.add_argument("--side", type=float, default=0.02)
    ap.add_argument("--th", type=float, default=0.005)
    ap.add_argument("--max-steps", type=int, default=None)
    ap.add_argument("--tag", default="")
    ap.add_argument("--debug", action="store_true")
    a = ap.parse_args()
    if a.scene == "cloth":
        r = run_cloth(a.backend, a.n_envs, a.max_steps, debug=a.debug)
    else:
        r = run_wipe(a.backend, a.n_envs, a.side, a.th, a.scene == "arm", a.max_steps, debug=a.debug)
    r.update({"pad_side_m": a.side, "pad_th_m": a.th})
    name = {"wipe": "scene2_wipe", "cloth": "scene3_cloth_hold", "arm": "scene4_arm_wipe"}[a.scene]
    path = C.save(f"{name}_genesis_{a.backend}_n{a.n_envs}{a.tag}", r)
    print(json.dumps({k: v for k, v in r.items() if k != "params"}, default=float))
    print("wrote", path)


if __name__ == "__main__":
    main()
