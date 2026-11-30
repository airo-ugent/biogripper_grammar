"""Spike scene 1: the 11-segment fixture finger driven by a tendon under a ramp to 20 N.

MuJoCo: spatial tendon through palmar sites, motor on the tendon (mode `tendon`), and the
torque emulation inside MuJoCo as a method control (mode `emulation`: no tendon, joint torques
tau_j = F r_j(q) recomputed each step). Genesis: the same finger MJCF without the tendon and
the same emulation applied through control_dofs_force, batched over n_envs.

Measures: tip trajectory, curl angle (sum of joint angles), time per 1,000 steps.

  uv run python scripts/spike/scene_tendon_chain.py --engine mujoco
  build/venv-genesis/bin/python scripts/spike/scene_tendon_chain.py --engine genesis --backend gpu --n-envs 1
"""
from __future__ import annotations

import argparse
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C

RAMP_S, HOLD_S, F_MAX = 2.0, 1.0, 20.0
REC_EVERY = 10


def force_at(step: int) -> float:
    t = step * C.DT
    return F_MAX * min(t / RAMP_S, 1.0)


def run_mujoco(mode: str) -> dict:
    import mujoco
    m = mujoco.MjModel.from_xml_string(C.finger_scene_xml(with_tendon=(mode == "tendon")))
    d = mujoco.MjData(m)
    tip = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, "f_tip")
    jadr = np.array([m.jnt_qposadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f_j{j}")] for j in range(C.N_SEG)])
    dadr = np.array([m.jnt_dofadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f_j{j}")] for j in range(C.N_SEG)])
    n = int((RAMP_S + HOLD_S) / C.DT)
    traj, curl, arm_err = [], [], []
    mujoco.mj_forward(m, d)
    tip0 = d.site_xpos[tip].copy()
    t0 = time.perf_counter()
    for k in range(n):
        F = force_at(k)
        if mode == "tendon":
            d.ctrl[0] = F
        else:
            d.qfrc_applied[dadr] = F * C.moment_arms(d.qpos[jadr])
        mujoco.mj_step(m, d)
        if k % REC_EVERY == 0:
            traj.append(d.site_xpos[tip].copy())
            curl.append(float(np.sum(d.qpos[jadr])))
            if mode == "tendon":  # check the analytic moment arms against MuJoCo's tendon Jacobian
                arm_err.append(float(np.max(np.abs(-np.asarray(d.ten_J).reshape(m.ntendon, m.nv)[0, dadr] - C.moment_arms(d.qpos[jadr])))))
    wall = time.perf_counter() - t0
    # pure stepping cost: 10,000 steps at the held force
    t1 = time.perf_counter()
    for _ in range(10_000):
        if mode == "emulation":
            d.qfrc_applied[dadr] = F_MAX * C.moment_arms(d.qpos[jadr])
        mujoco.mj_step(m, d)
    per_k = (time.perf_counter() - t1) / 10
    traj = np.array(traj)
    return {
        "engine": "mujoco", "mode": mode, "mujoco_version": mujoco.__version__,
        "steps": n, "episode_wall_s": wall, "s_per_1000_steps": per_k,
        "tip0_m": tip0.tolist(), "tip_traj_m": traj.tolist(), "curl_rad": curl,
        "final_curl_deg": float(np.degrees(curl[-1])), "final_q_rad": d.qpos[jadr].tolist(),
        "joints_at_upper_limit": int(np.sum(d.qpos[jadr] > C.JOINT_RANGE[1] - 0.01)),
        "max_moment_arm_mismatch_m": max(arm_err) if arm_err else None,
        "nan": bool(np.any(~np.isfinite(d.qpos))),
    }


def moment_arms_torch(q, consts):
    import torch
    ux, uz, vx0, vz0 = consts
    c, s = torch.cos(q), torch.sin(q)
    vx, vz = vx0 * c + vz0 * s, -vx0 * s + vz0 * c
    dvx, dvz = -vx0 * s + vz0 * c, -vx0 * c - vz0 * s
    ex, ez = vx - ux, vz - uz
    return -(ex * dvx + ez * dvz) / torch.sqrt(ex ** 2 + ez ** 2)


def run_genesis(backend: str, n_envs: int, steps: int | None = None) -> dict:
    import genesis as gs
    import torch
    gs.init(backend=gs.gpu if backend == "gpu" else gs.cpu, logging_level="warning", precision="32")
    C.BUILD.mkdir(parents=True, exist_ok=True)
    xml = C.BUILD / "finger_no_tendon.xml"
    xml.write_text(C.finger_scene_xml(with_tendon=False))
    scene = gs.Scene(sim_options=gs.options.SimOptions(dt=C.DT, substeps=1),
                     rigid_options=gs.options.RigidOptions(enable_self_collision=True),  # parity with MuJoCo (non-adjacent segments collide)
                     show_viewer=False)
    finger = scene.add_entity(gs.morphs.MJCF(file=str(xml)))
    t_build = time.perf_counter()
    scene.build(n_envs=n_envs)
    t_build = time.perf_counter() - t_build
    import resource
    rss_after_build = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
    dofs = [finger.get_joint(f"f_j{j}").dofs_idx_local[0] for j in range(C.N_SEG)]
    tip_link = finger.get_link(f"f_seg{C.N_SEG - 1}")
    segs = C.finger_geometry()
    dev = gs.device
    ux = torch.tensor([-0.004] + [-segs[j - 1]["a"] for j in range(1, C.N_SEG)], device=dev)
    uz = torch.tensor([segs[0]["zt"]] + [segs[j - 1]["zt"] for j in range(1, C.N_SEG)], device=dev)
    vx0 = torch.tensor([s["a"] for s in segs], device=dev)
    vz0 = torch.tensor([s["zt"] for s in segs], device=dev)
    consts = (ux, uz, vx0, vz0)
    # tip point in the tip link frame
    tip_local = torch.tensor([segs[-1]["P"], 0.0, -segs[-1]["c"]], device=dev)
    params = {
        "stiffness": finger.get_dofs_stiffness(dofs).tolist() if hasattr(finger, "get_dofs_stiffness") else None,
    }
    n = steps or int((RAMP_S + HOLD_S) / C.DT)
    traj, curl = [], []

    def tip_world():
        pos = tip_link.get_pos() if hasattr(tip_link, "get_pos") else finger.get_links_pos([tip_link.idx_local])[:, 0]
        quat = tip_link.get_quat() if hasattr(tip_link, "get_quat") else finger.get_links_quat([tip_link.idx_local])[:, 0]
        return pos.reshape(-1, 3) + gs.utils.geom.transform_by_quat(tip_local.expand(pos.reshape(-1, 3).shape[0], 3), quat.reshape(-1, 4))

    t0 = time.perf_counter()
    for k in range(n):
        q = finger.get_dofs_position(dofs)
        finger.control_dofs_force(force_at(k) * moment_arms_torch(q, consts), dofs)
        scene.step()
        if k % REC_EVERY == 0:
            traj.append(tip_world()[0].cpu().numpy().copy())
            curl.append(float(q[..., :].reshape(-1, C.N_SEG)[0].sum()))
    if gs.backend == gs.gpu:
        torch.cuda.synchronize()
    wall = time.perf_counter() - t0
    q = finger.get_dofs_position(dofs).reshape(-1, C.N_SEG)
    out = {"engine": "genesis", "mode": "emulation", "genesis_version": gs.__version__, "backend": backend,
           "n_envs": n_envs, "build_s": t_build, "steps": n, "episode_wall_s": wall,
           "s_per_1000_steps": wall / n * 1000, "s_per_1000_steps_per_env": wall / n * 1000 / n_envs,
           "tip_traj_m": np.array(traj).tolist(), "curl_rad": curl,
           "final_curl_deg": float(np.degrees(q[0].sum().item())), "final_q_rad": q[0].tolist(),
           "joints_at_upper_limit": int((q[0] > C.JOINT_RANGE[1] - 0.01).sum().item()),
           "nan": bool(torch.any(~torch.isfinite(q)).item()), "dof_params": params,
           "rss_after_build_gb": rss_after_build, "full_episode": n == int((RAMP_S + HOLD_S) / C.DT)}
    if backend == "gpu":
        out["gpu_max_mem_gb"] = torch.cuda.max_memory_allocated() / 1e9
    return out


def compare(ref: dict, other: dict) -> dict:
    a, b = np.array(ref["tip_traj_m"]), np.array(other["tip_traj_m"])
    n = min(len(a), len(b))
    err = np.linalg.norm(a[:n] - b[:n], axis=1)
    finger_len = sum(C.PITCH_MM) / 1e3
    return {"tip_rmse_mm": float(np.sqrt(np.mean(err ** 2)) * 1e3), "tip_max_err_mm": float(err.max() * 1e3),
            "tip_rmse_pct_of_length": float(np.sqrt(np.mean(err ** 2)) / finger_len * 100),
            "final_curl_diff_deg": float(other["final_curl_deg"] - ref["final_curl_deg"])}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", choices=["mujoco", "genesis"], default="mujoco")
    ap.add_argument("--backend", choices=["cpu", "gpu"], default="gpu")
    ap.add_argument("--n-envs", type=int, default=1)
    ap.add_argument("--tag", default="")
    ap.add_argument("--max-steps", type=int, default=None)
    a = ap.parse_args()
    if a.engine == "mujoco":
        ten, emu = run_mujoco("tendon"), run_mujoco("emulation")
        res = {"tendon": ten, "emulation_in_mujoco": emu, "emulation_vs_tendon": compare(ten, emu)}
        path = C.save("scene1_tendon_chain_mujoco", res)
        print(f"tendon: curl {ten['final_curl_deg']:.1f} deg, {ten['s_per_1000_steps'] * 1e3:.2f} ms/1000 steps, "
              f"limit joints {ten['joints_at_upper_limit']}, moment-arm mismatch {ten['max_moment_arm_mismatch_m']:.2e} m")
        print(f"emulation in MuJoCo: curl {emu['final_curl_deg']:.1f} deg; vs tendon {res['emulation_vs_tendon']}")
    else:
        g = run_genesis(a.backend, a.n_envs, a.max_steps)
        ref_path = C.OUT / "scene1_tendon_chain_mujoco.json"
        if ref_path.exists() and g["full_episode"]:
            import json
            g["emulation_vs_mujoco_tendon"] = compare(json.loads(ref_path.read_text())["tendon"], g)
        path = C.save(f"scene1_tendon_chain_genesis_{a.backend}_n{a.n_envs}{a.tag}", g)
        print(f"genesis {a.backend} n={a.n_envs}: curl {g['final_curl_deg']:.1f} deg, "
              f"{g['s_per_1000_steps'] * 1e3:.1f} ms/1000 steps (all envs), "
              f"vs MuJoCo tendon {g.get('emulation_vs_mujoco_tendon')}")
    print("wrote", path)


if __name__ == "__main__":
    main()
