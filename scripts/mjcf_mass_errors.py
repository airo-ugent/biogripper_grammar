"""Bench body masses against the compiled parts (docs/research/2026-10-20-mjcf-masses.md).

Per segment and tip family (restricted families skipped), 20 random parameter vectors that pass
`bench.brick_errors` and build in CAD (seed 6100, uniform in the search box). For each:

- compiled: the brick's pieces as the compiler weighs them (`assemble._mass`: volume x
  `compiler/cad/base.DENSITY` x the fill from the solid's volume and area);
- box: the brick's bodies in `build_mjcf` without part masses (segments bench: the six segment
  bodies, rolling_contact both blocks; tips: `f0_tip` plus `f0_tip_nail` on the tips bench
  design, the body the protocol and the scoop scene use; dxl_joint: minus the servo);
- tips pad: the tips bench's own pad mass (`tip_model`, rho L W H / 2);
- after: the same bodies with `bench.bench_masses` (bench.yaml `body_mass: compiled`).

Relative error = model / compiled - 1 of the brick's total mass. Writes a CSV.
Usage: uv run python scripts/mjcf_mass_errors.py [--n 20] [--procs 12] [--csv out.csv]
"""

from __future__ import annotations

import argparse
import csv
import pathlib
import time
from multiprocessing import Pool

import mujoco
import numpy as np

from biogripper.compiler.cad.base import DENSITY
from biogripper.compiler.mjcf.build_mjcf import build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.search.brick_qd import ParamSpace, frozen_params
from biogripper.sim import bench as B


def _compiled_g(family, params, reg, cfg) -> float:
    g = 0.0
    for p in B.bench_parts(family, params, reg, cfg):
        c = B.cad_part(family, p, reg, dfm=False)
        for mat, v, a in c["pieces_va"]:
            g += v * DENSITY.get(mat, DENSITY["pla"]) * B._fill(mat, params, v, a)
    return g


def _brick_bodies(m, group: str) -> list[int]:
    names = [mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_BODY, b) for b in range(m.nbody)]
    if group == "segments":
        keep = [b for b, n in enumerate(names) if n and n.startswith("f0_seg") and not n.endswith("_c")]
    else:
        keep = [b for b, n in enumerate(names) if n in ("f0_tip", "f0_tip_nail")]
    return keep


def _model_g(family, params, reg, cal, cfg, compiled: bool) -> float:
    cfg2 = {**cfg, "body_mass": "compiled" if compiled else "box"}
    g = B.group_of(family, cfg)
    d = B.bench_design(family, params, cfg)
    pm = B.bench_masses(family, params, reg, cal, cfg2) or None
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal, part_masses=pm))
    tot = 1000 * float(sum(m.body_mass[b] for b in _brick_bodies(m, g)))
    if family == "dxl_joint":   # the servo is not a printed part
        servo = str(B.bench_parts(family, params, reg, cfg)[0].get("servo", "xl330_m288"))
        tot -= 1000 * cal.servo(servo).mass_kg * int(cfg["groups"]["segments"]["n_segments"])
    return tot


def _pad_g(family, params, reg, cal, cfg) -> float:
    gc = cfg["groups"]["tips"]
    p = B.bench_parts(family, params, reg, cfg)[0]
    bed = B._pad_cells(family, p, gc, cal)
    rho = cal.density(str(p.get("material", "tpu95a")))
    return 1000 * max(1e-3, rho * bed["L"] * bed["W"] * bed["H"] * 1e-9 * 0.5)


def _job(args):
    family, params = args
    reg, cal, cfg = load_registry(), CalibParams.load(), B.load_bench_config()
    if B.brick_errors(family, params, reg, cfg):
        return None
    if any("error" in B.cad_part(family, p, reg, dfm=False) for p in B.bench_parts(family, params, reg, cfg)):
        return None
    comp = _compiled_g(family, params, reg, cfg)
    t0 = time.perf_counter()
    B.bench_masses(family, params, reg, cal, {**cfg, "body_mass": "compiled"})
    t_ms = 1000 * (time.perf_counter() - t0)
    row = {"family": family, "compiled_g": comp,
           "box_g": _model_g(family, params, reg, cal, cfg, False),
           "after_g": _model_g(family, params, reg, cal, cfg, True),
           "bench_masses_ms": t_ms, "params": params}
    if B.group_of(family, cfg) == "tips":
        row["tips_pad_g"] = _pad_g(family, params, reg, cal, cfg)
    return row


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=20)
    ap.add_argument("--procs", type=int, default=12)
    ap.add_argument("--seed", type=int, default=6100)
    ap.add_argument("--csv", default="experiments/sim/2026-10-20-mjcf-masses/bench-mass-errors.csv")
    a = ap.parse_args()
    reg, cfg = load_registry(), B.load_bench_config()
    fams = [f for g in ("segments", "tips") for f in cfg["groups"][g]["families"] if not reg[f].restricted]
    rng = np.random.default_rng(a.seed)
    rows: list[dict] = []
    with Pool(a.procs) as pool:
        for fam in fams:
            space = ParamSpace.from_spec(reg[fam], frozen_params(fam, cfg))
            got: list[dict] = []
            tries = 0
            while len(got) < a.n and tries < 10 * a.n:
                cand = [space.decode(rng.random(space.dim)) for _ in range(a.n)]
                tries += a.n
                got += [r for r in pool.map(_job, [(fam, c) for c in cand]) if r is not None]
            got = got[:a.n]
            rows += got
            e_box = np.array([r["box_g"] / r["compiled_g"] - 1 for r in got])
            e_aft = np.array([r["after_g"] / r["compiled_g"] - 1 for r in got])
            line = (f"{fam:16s} n {len(got):2d}  box: median {np.median(e_box):+.3f} |med| {np.median(abs(e_box)):.3f} "
                    f"max|e| {abs(e_box).max():.3f}   compiled: median {np.median(e_aft):+.4f} max|e| {abs(e_aft).max():.4f}")
            if got and "tips_pad_g" in got[0]:
                e_pad = np.array([r["tips_pad_g"] / r["compiled_g"] - 1 for r in got])
                line += f"   tips pad: median {np.median(e_pad):+.3f} max|e| {abs(e_pad).max():.3f}"
            line += f"   bench_masses {np.median([r['bench_masses_ms'] for r in got]):.2f} ms"
            print(line, flush=True)
    p = pathlib.Path(a.csv)
    p.parent.mkdir(parents=True, exist_ok=True)
    keys = ["family", "compiled_g", "box_g", "after_g", "tips_pad_g", "bench_masses_ms", "params"]
    with p.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(r[k], 4) if isinstance(r.get(k), float) else r.get(k)) for k in keys})
    print(p)


if __name__ == "__main__":
    main()
