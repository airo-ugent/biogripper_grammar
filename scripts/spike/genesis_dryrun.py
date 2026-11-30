"""Genesis CPU dry run (plan Task 5, step 2b): validate the four Genesis scene scripts on the
CPU backend and estimate the VRAM of the 100-environment GPU runs.

Each scene is built with 1 and with 10 environments and stepped briefly; the process memory
after the build (max RSS) is read for each. The per-environment slope, scaled to 100
environments, plus the scene's 1-environment memory and a fixed CUDA allowance gives the VRAM
estimate. The CPU figure includes the LLVM-compiled kernels and the host-side Python, torch and
mesh data, which do not all move to the GPU; the estimate is therefore an upper bound.

  build/venv-genesis/bin/python scripts/spike/genesis_dryrun.py

CUDA is hidden from the child processes (CUDA_VISIBLE_DEVICES="", QD_ENABLE_CUDA=0).
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C

HERE = pathlib.Path(__file__).resolve().parent
PY = sys.executable
STEPS = 20
CUDA_CONTEXT_GB = 1.0      # CUDA context, quadrants runtime and torch allocator, per process
MARGIN = 1.5
SCENES = {
    "scene1_tendon_chain": [str(HERE / "scene_tendon_chain.py"), "--engine", "genesis"],
    "scene2_wipe": [str(HERE / "genesis_scenes.py"), "wipe"],
    "scene3_cloth_hold": [str(HERE / "genesis_scenes.py"), "cloth"],
    "scene4_arm_wipe": [str(HERE / "genesis_scenes.py"), "arm"],
}
BASELINE = "import resource, genesis as gs; gs.init(backend=gs.cpu, logging_level='warning'); import torch; " \
           "print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6)"


def env():
    e = dict(os.environ, CUDA_VISIBLE_DEVICES="", QD_ENABLE_CUDA="0", QD_NUM_THREADS=os.environ.get("QD_NUM_THREADS", "8"))
    return e


def result_path(scene: str, n: int) -> pathlib.Path:
    return C.OUT / f"{scene}_genesis_cpu_n{n}_dryrun.json"


def main():
    out = {"steps_per_run": STEPS, "cuda_context_allowance_gb": CUDA_CONTEXT_GB, "margin": MARGIN, "runs": {}}
    b = subprocess.run([PY, "-c", BASELINE], capture_output=True, text=True, env=env())
    base = float(b.stdout.strip().splitlines()[-1]) if b.returncode == 0 else None
    out["baseline_rss_gb"] = base
    print("baseline (genesis + torch imported, gs.init on cpu):", base, "GB", flush=True)
    for scene, cmd in SCENES.items():
        for n in (1, 10):
            t0 = time.perf_counter()
            p = subprocess.run([PY, *cmd, "--backend", "cpu", "--n-envs", str(n), "--max-steps", str(STEPS),
                                "--tag", "_dryrun"], capture_output=True, text=True, env=env())
            wall = time.perf_counter() - t0
            path = result_path(scene, n)
            if p.returncode == 0 and path.exists():
                r = json.loads(path.read_text())
                row = {"ok": True, "process_wall_s": wall, "build_s": r.get("build_s"),
                       "rss_after_build_gb": r.get("rss_after_build_gb"),
                       "s_per_step_all_envs": (r.get("us_per_step") or (r.get("s_per_1000_steps", 0) * 1e3)) / 1e6,
                       "nan": r.get("nan")}
            else:
                row = {"ok": False, "process_wall_s": wall, "returncode": p.returncode, "stderr_tail": p.stderr[-2000:]}
            out["runs"][f"{scene}_n{n}"] = row
            print(scene, n, json.dumps(row, default=float)[:300], flush=True)
    est = {}
    for scene in SCENES:
        r1, r10 = out["runs"].get(f"{scene}_n1", {}), out["runs"].get(f"{scene}_n10", {})
        if r1.get("ok") and r10.get("ok") and base is not None:
            per_env = max(0.0, (r10["rss_after_build_gb"] - r1["rss_after_build_gb"]) / 9)
            scene_1 = max(0.0, r1["rss_after_build_gb"] - base)
            n100 = scene_1 + 99 * per_env + CUDA_CONTEXT_GB
            est[scene] = {"per_env_gb": per_env, "scene_at_1_env_gb": scene_1, "estimate_100_envs_gb": n100,
                          "estimate_100_envs_with_margin_gb": n100 * MARGIN}
    out["vram_estimate"] = est
    path = C.save("genesis_cpu_dryrun", out)
    print(json.dumps(est, indent=1))
    print("wrote", path)


if __name__ == "__main__":
    main()
