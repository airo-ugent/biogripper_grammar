"""Spike throughput bench (plan Task 5, step 2): scenes 2 (stage, no arm) and 4 (UR5e) for 100
candidates with random pad sizes.

MuJoCo: 16 CPU processes, one candidate per task. Genesis: one batched call of n_envs
environments per scene. Genesis batches identical geometry only, so its batch uses one pad
size (the nominal 20 x 20 x 5 mm); random pad sizes would need one batch per size.

  uv run python scripts/spike/bench.py --engine mujoco [--n 100 --procs 16 --seed 5]
  build/venv-genesis/bin/python scripts/spike/bench.py --engine genesis --backend gpu --n 100

Reports wall-clock per candidate (batch wall / n) with and without the arm.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
import time

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C

SIDE = (0.015, 0.030)
TH = (0.003, 0.008)


def candidates(n: int, seed: int) -> list[tuple[float, float]]:
    rng = np.random.default_rng(seed)
    return [(float(rng.uniform(*SIDE)), float(rng.uniform(*TH))) for _ in range(n)]


def _one(args):
    scene, side, th = args
    import os
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    t0 = time.perf_counter()
    try:
        if scene == "stage":
            import scene_wipe as W
            r = W.StageWipe(side, th).run()
        else:
            import scene_arm_wipe as A
            r = A.ArmWipe(side, th).run()
        keep = ("completed", "stable", "force_rmse_n", "coverage_2cm", "coverage_2mm", "pad_slip_max_mm", "wall_s",
                "joint_limit_hit_steps", "actuator_saturation_steps", "warnings")
        out = {k: r.get(k) for k in keep}
    except Exception as e:  # noqa: BLE001
        out = {"error": repr(e)}
    out.update({"scene": scene, "side": side, "th": th, "task_wall_s": time.perf_counter() - t0})
    return out


def bench_mujoco(n: int, procs: int, seed: int) -> dict:
    import multiprocessing as mp

    import mujoco
    cands = candidates(n, seed)
    res = {"engine": "mujoco", "mujoco_version": mujoco.__version__, "n": n, "procs": procs, "seed": seed,
           "pad_side_range_m": SIDE, "pad_th_range_m": TH}
    ctx = mp.get_context("spawn")
    for scene in ("stage", "arm"):
        t0 = time.perf_counter()
        with ctx.Pool(procs) as pool:
            rows = pool.map(_one, [(scene, s, t) for s, t in cands], chunksize=1)
        wall = time.perf_counter() - t0
        ok = [r for r in rows if "error" not in r]
        res[scene] = {
            "batch_wall_s": wall, "wall_s_per_candidate": wall / n,
            "single_candidate_wall_s_mean": float(np.mean([r["wall_s"] for r in ok])) if ok else None,
            "single_candidate_wall_s_p90": float(np.percentile([r["wall_s"] for r in ok], 90)) if ok else None,
            "n_ok": len(ok), "n_stable": sum(bool(r.get("stable")) for r in ok),
            "force_rmse_n_median": float(np.median([r["force_rmse_n"] for r in ok if r["force_rmse_n"] is not None])) if ok else None,
            "force_rmse_n_max": float(np.max([r["force_rmse_n"] for r in ok if r["force_rmse_n"] is not None])) if ok else None,
            "rows": rows,
        }
        print(f"{scene}: {wall:.1f} s for {n} candidates on {procs} processes = {wall / n:.2f} s/candidate; "
              f"single {res[scene]['single_candidate_wall_s_mean']:.1f} s mean; stable {res[scene]['n_stable']}/{n}", flush=True)
    res["arm_over_stage_per_candidate"] = res["arm"]["wall_s_per_candidate"] / res["stage"]["wall_s_per_candidate"]
    return res


def bench_genesis(n: int, backend: str) -> dict:
    """One process per scene (gs.init once per process), n environments in one batch."""
    here = pathlib.Path(__file__).resolve().parent
    res = {"engine": "genesis", "backend": backend, "n_envs": n,
           "note": "one pad size (0.020 x 0.020 x 0.005 m) for the whole batch: Genesis batches identical geometry"}
    for scene in ("wipe", "arm"):
        tag = f"_bench{n}"
        cmd = [sys.executable, str(here / "genesis_scenes.py"), scene, "--backend", backend, "--n-envs", str(n), "--tag", tag]
        t0 = time.perf_counter()
        p = subprocess.run(cmd, capture_output=True, text=True)
        wall_proc = time.perf_counter() - t0
        name = {"wipe": "scene2_wipe", "arm": "scene4_arm_wipe"}[scene]
        path = C.OUT / f"{name}_genesis_{backend}_n{n}{tag}.json"
        r = json.loads(path.read_text()) if path.exists() and p.returncode == 0 else {"error": p.stderr[-3000:]}
        key = "stage" if scene == "wipe" else "arm"
        res[key] = {"process_wall_s": wall_proc, "returncode": p.returncode,
                    "batch_wall_s": r.get("wall_s"), "build_s": r.get("build_s"),
                    "wall_s_per_candidate": (r["wall_s"] / n) if "wall_s" in r else None,
                    "wall_s_per_candidate_incl_build": ((r["wall_s"] + r["build_s"]) / n) if "wall_s" in r else None,
                    **{k: v for k, v in r.items() if k in ("force_rmse_n_per_env_mean", "torch_max_alloc_gb",
                                                          "process_vram_gb", "nan", "error")}}
        print(key, json.dumps(res[key], default=float)[:400], flush=True)
    if res["stage"].get("wall_s_per_candidate") and res["arm"].get("wall_s_per_candidate"):
        res["arm_over_stage_per_candidate"] = res["arm"]["wall_s_per_candidate"] / res["stage"]["wall_s_per_candidate"]
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", choices=["mujoco", "genesis"], default="mujoco")
    ap.add_argument("--backend", choices=["cpu", "gpu"], default="gpu")
    ap.add_argument("--n", type=int, default=100)
    ap.add_argument("--procs", type=int, default=16)
    ap.add_argument("--seed", type=int, default=5)
    a = ap.parse_args()
    if a.engine == "mujoco":
        r = bench_mujoco(a.n, a.procs, a.seed)
        path = C.save("bench_mujoco", r)
    else:
        r = bench_genesis(a.n, a.backend)
        path = C.save(f"bench_genesis_{a.backend}_n{a.n}", r)
    print("wrote", path)


if __name__ == "__main__":
    main()
