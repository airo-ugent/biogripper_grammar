"""Noise floor of the segment and tip benches on the calibration coupons.

docs/decisions/2026-11-06-segment-bench-noise-floor.md. Measures, does not change the bench:
every bench run goes through `biogripper.sim.bench.bench` unchanged; the perturbation is
applied where the bench compiles its MuJoCo models (`mujoco.MjModel.from_xml_string`, patched
in the worker processes only).

Coupons: the calibration elites e1 to e3 of every segment and tip family
(`experiments/bricks/<family>/elites.yaml`, restricted families excluded) and `vertebra_hrl`
(`coupons.half_round_lock_coupon`). The `_lock` coupons have no bench number (the bench has no
locks) and are not run.

Perturbation set per coupon (deterministic: generator seeded with `--seed`, default 20261106,
and the CRC32 of the coupon id):
- `none`: one unperturbed run (must give the stored fitness);
- `root_bottom` (segment bench only, 10 draws): the finger root box `f0_root_geom` grows by
  delta at its bottom face (half-size z + delta / 2, centre z - delta / 2), its top face and
  every other body unchanged, delta uniform in [-1e-7, 1e-7] m. The root is fixed, has no
  degree of freedom and touches nothing (2026-10-28 entry); only its inertia changes, by
  rounding. Applied to the final model only (the one with `bench_cyl`), so the cylinder,
  placed from the first compile's root height, does not move;
- `qpos0` (10 draws on the segment bench, 20 on the tip bench): every hinge and slide joint's
  reference position `qpos0` (the state `mj_resetData` starts from) + N(0, 1e-9) (rad or m).

Entities: the coupons, plus every elite and evaluation a coupon choice is compared against
(`comparisons`: the runner-up elite of the best, every elite against the 0.7 x best pool
threshold, each coupon's cell runner-up in `evals.csv`, the next tranche-1 half_round_lock elite
for vertebra_hrl), each run under the same perturbation set.

Outputs (`--out`, default experiments/calibration/):
- `bench-noise-floor-runs.csv`: one row per run (variant, entity, coupon, kind, draw, delta or
  seed, applied (root boxes grown or joints moved), fitness, d1, d2, enclosing force,
  conformity, force_norm, valid, reason, seconds);
- `bench-noise-floor.csv`: one row per coupon (stored fitness, the unperturbed rerun, mean, sd,
  min, max, range of the perturbed runs, per perturbation kind sd; the same for the enclosing
  force (segments), d1 and d2; the cells the perturbed runs fall in);
- `bench-noise-floor-entities.csv`: the same for every entity;
- `bench-noise-floor-families.csv`: per family the largest sd and max - min over its coupons and
  over all its entities;
- `bench-noise-floor-ranks.csv`: each comparison with stored and perturbed-mean gaps,
  `supported_measured` (the two entities' perturbed ranges do not overlap and the means keep
  the stored order) and `supported_family_floor` (the stored gap exceeds the family's largest
  max - min).

`--variant` runs a candidate bench change (`VARIANTS`: MuJoCo option and segment-group
overrides) for the decision; write it to a scratch `--out`. `trace_segment` replays one
segment bench run with a per-step trace (joint angles and speeds, contacts, solver iterations)
for the diagnosis.

Bench version 9 (2026-11-09): the script runs the bench as bench.yaml defines it, so on the
segment bench each run is already the mean of 8 jittered replicates and the perturbation sets
above measure the spread of that score. The version-9 measurement is in
`experiments/calibration/noise-floor-v9/` (segment coupons via `--only`), the 2026-11-06 one
(version 8) stays in `experiments/calibration/`.

Usage:
  uv run --env-file ~/.config/biogripper/env python scripts/bench_noise_floor.py --procs 16
  uv run --env-file ~/.config/biogripper/env python scripts/bench_noise_floor.py --summarise-only
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import csv
import json
import math
import multiprocessing as mp
import pathlib
import re
import statistics
import sys
import time
import zlib

import numpy as np
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

BRICKS = ROOT / "experiments" / "bricks"
OUT = ROOT / "experiments" / "calibration"
N_ROOT, N_QPOS_SEG, N_QPOS_TIP = 10, 10, 20
ROOT_DELTA_M = 1e-7
QPOS_SIGMA = 1e-9

_W: dict = {}

# Candidate bench variants for the orchestrator's decision (exploratory; `--variant`, written to
# `--out`, never to the archives): MuJoCo option overrides applied to every compiled bench model
# and bench.yaml segment-group overrides passed to `bench` as its `cfg`.
VARIANTS: dict[str, dict] = {
    "current": {},
    "window_1000": {"cfg": {"average_steps": 1000}},                 # average over the whole hold
    "dt_half": {"opt": {"timestep": 0.0005}, "cfg": {"ramp_steps": 1000, "hold_steps": 2000, "average_steps": 400}},
    "dt_half_window": {"opt": {"timestep": 0.0005}, "cfg": {"ramp_steps": 1000, "hold_steps": 2000, "average_steps": 2000}},
    "limit_soft": {"jnt_solref": 0.004},                             # joint-limit time constant 4 dt (LIMIT: 2 dt)
    "limit_soft_window_1000": {"jnt_solref": 0.004, "cfg": {"average_steps": 1000}},
    "elliptic": {"opt": {"cone": 1}},                                 # elliptic friction cones
    "elliptic_window_1000": {"opt": {"cone": 1}, "cfg": {"average_steps": 1000}},
}

ROOT_GEOM = re.compile(r'(<geom name="f0_root_geom" type="box" size=")([^ ]+) ([^ ]+) ([^"]+)(" pos="0 0 )([^"]+)(")')


def grow_root_bottom(xml: str, delta: float) -> str:
    """The root box grows by `delta` at its bottom face; top face fixed."""
    m = ROOT_GEOM.search(xml)
    if m is None:
        raise ValueError("f0_root_geom not found")
    hz, cz = float(m.group(4)), float(m.group(6))
    return (xml[:m.start()] + m.group(1) + f"{m.group(2)} {m.group(3)} {hz + delta / 2:.17g}" + m.group(5)
            + f"{cz - delta / 2:.17g}" + m.group(7) + xml[m.end():])


def _install_patch() -> None:
    import mujoco

    orig = mujoco.MjModel.from_xml_string

    def patched(xml, *a, **k):
        spec = _W.get("spec") or {}
        if spec.get("kind") == "root_bottom" and "bench_cyl" in xml:
            xml = grow_root_bottom(xml, spec["delta"])
            _W["applied"] += 1
        m = orig(xml, *a, **k)
        for key, v in (_W.get("variant") or {}).get("opt", {}).items():
            setattr(m.opt, key, v)
        if (_W.get("variant") or {}).get("jnt_solref") is not None:
            m.jnt_solref[:, 0] = _W["variant"]["jnt_solref"]
        if spec.get("kind") == "qpos0":
            rng = np.random.default_rng(spec["seed"])
            for j in range(m.njnt):
                if int(m.jnt_type[j]) in (int(mujoco.mjtJoint.mjJNT_HINGE), int(mujoco.mjtJoint.mjJNT_SLIDE)):
                    m.qpos0[m.jnt_qposadr[j]] += rng.normal(0.0, QPOS_SIGMA)
                    _W["applied"] += 1   # joints perturbed, summed over the run's models
        return m

    mujoco.MjModel.from_xml_string = staticmethod(patched)


def _init() -> None:
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.search.threads import bound_occt_pool
    from biogripper.sim import bench as B

    bound_occt_pool(1)
    _W.update(cal=CalibParams.load(), reg=load_registry(), cfg=B.load_bench_config(), applied=0)
    _install_patch()


def _set_variant(name: str) -> None:
    import copy

    v = VARIANTS[name]
    _W["variant"] = v
    if v.get("cfg"):
        _W["cfg"] = copy.deepcopy(_W["cfg"])
        _W["cfg"]["groups"]["segments"].update(v["cfg"])


def _run(task: dict) -> dict:
    from biogripper.sim import bench as B

    if task.get("variant", "current") != _W.get("variant_name", "current"):
        from biogripper.sim import bench as B

        _W["cfg"] = B.load_bench_config()
        _set_variant(task["variant"])
        _W["variant_name"] = task["variant"]
    _W["spec"] = task["spec"]
    _W["applied"] = 0
    t0 = time.perf_counter()
    r = B.bench(task["family"], task["params"], _W["cal"], reg=_W["reg"], cfg=_W["cfg"])
    met = r.metrics or {}
    return {"variant": task.get("variant", "current"), "entity": task["entity"], "coupon": task["coupon"], "family": task["family"], "group": task["group"],
            "kind": task["spec"].get("kind", "none"), "draw": task["draw"],
            "delta": task["spec"].get("delta", task["spec"].get("seed", "")),
            "applied": _W["applied"], "valid": int(bool(r.valid)), "reason": (r.reason or "")[:120],
            "fitness": r.fitness if r.valid else "", "d1": r.d1 if r.valid else "",
            "d2": r.d2 if r.valid else "",
            "enclosing_force_n": met.get("enclosing_force_n", ""), "conformity": met.get("conformity", ""),
            "force_norm": met.get("force_norm", ""), "s": round(time.perf_counter() - t0, 2)}


# ------------------------------------------------------------------ entities


def _ent(fam: str, group: str, ev: int, params: dict, fitness: float, cell, coupon: str = "", **kw) -> dict:
    return {"entity": f"{fam}:eval{int(ev)}", "coupon": coupon, "family": fam, "group": group,
            "params": params, "fitness": float(fitness), "cell": [int(cell[0]), int(cell[1])], "eval": int(ev), **kw}


def coupons() -> list[dict]:
    """The calibration elites e1 to e3 of every segment and tip family, and vertebra_hrl."""
    from biogripper.compiler.cad import coupons as C
    from biogripper.grammar.bricks import load_registry
    from biogripper.sim import bench as B

    reg = load_registry()
    cfg = B.load_bench_config()
    out = []
    for f in sorted(BRICKS.glob("*/elites.yaml")):
        d = yaml.safe_load(f.read_text())
        fam = d["family"]
        g = B.group_of(fam, cfg)
        if g not in ("segments", "tips") or (fam in reg and reg[fam].restricted):
            continue
        es = d.get("calibration_elites") or []
        held = C._medoid([e["cell"] for e in es]) if len(es) >= 3 else (1 if len(es) == 2 else -1)
        for k, e in enumerate(es):
            out.append(_ent(fam, g, e["eval"], e["params"], e["fitness"], e["cell"], f"{fam}_e{k + 1}",
                            held_out=k == held))
    hrl, _ = C.half_round_lock_coupon(C.elite_coupons(BRICKS, reg), BRICKS)
    if hrl is not None:
        ev = int(re.search(r"eval (\d+)", hrl.note).group(1))
        fit = float(re.search(r"fitness ([0-9.]+)", hrl.note).group(1))
        out.append(_ent("vertebra", "segments", ev, hrl.params, fit, hrl.prediction["cell"], hrl.id, held_out=False))
    return out


def comparisons(cs: list[dict]) -> list[dict]:
    """The fitness comparisons the coupon choice rests on, each (what, a, b); b is an entity or
    the pool threshold (`None`: 0.7 x the best elite):
    - the best elite (e1, `pick_calibration_elites`) against the runner-up elite;
    - every elite against the pool threshold 0.7 x best (all of them; filtered by gap later);
    - each coupon against the best other valid evaluation in its cell (`evals.csv`);
    - vertebra_hrl against the next tranche-1 half_round_lock elite (its selection rule)."""
    out = []
    by_fam: dict[str, list[dict]] = {}
    for c in cs:
        by_fam.setdefault(c["family"], []).append(c)
    for fam, fc in sorted(by_fam.items()):
        g = fc[0]["group"]
        d = yaml.safe_load((BRICKS / fam / "elites.yaml").read_text())
        el = sorted([e for e in d.get("elites", []) if not (e.get("metrics") or {}).get("stalled")],
                    key=lambda e: -float(e["fitness"]))
        coup = {c["eval"]: c for c in fc}
        E = [coup.get(int(e["eval"])) or _ent(fam, g, e["eval"], e["params"], e["fitness"], e["cell"]) for e in el]
        if len(E) >= 2:
            out.append({"what": "best elite vs runner-up elite", "a": E[0], "b": E[1]})
            for e in E[1:]:
                out.append({"what": "elite vs pool threshold 0.7 x best", "a": e, "b": None, "best": E[0]})
        ev = list(csv.DictReader((BRICKS / fam / "evals.csv").read_text().splitlines()))
        for c in [c for c in fc if c["coupon"] != "vertebra_hrl"]:
            same = sorted((r for r in ev if r["valid"] == "1" and int(r["cell_d1"]) == c["cell"][0]
                           and int(r["cell_d2"]) == c["cell"][1] and int(r["eval"]) != c["eval"]
                           and json.loads(r["params"]) != c["params"]),
                          key=lambda r: -float(r["fitness"]))
            if same:
                r = same[0]
                out.append({"what": "coupon vs its cell's runner-up evaluation", "a": c,
                            "b": _ent(fam, g, r["eval"], json.loads(r["params"]), r["fitness"],
                                      (r["cell_d1"], r["cell_d2"]))})
    hrl = next((c for c in cs if c["coupon"] == "vertebra_hrl"), None)
    if hrl is not None:
        import pandas as pd

        rs = []
        for r in pd.read_parquet(BRICKS / "vertebra" / "archive.parquet").to_dict("records"):
            p = json.loads(r["params"]) if isinstance(r["params"], str) else dict(r["params"])
            if p.get("joint") == "half_round_lock" and str(p.get("material", "tpu95a")) in ("pla", "tpu95a") \
                    and int(r["eval"]) != hrl["eval"]:
                rs.append(_ent("vertebra", "segments", r["eval"], p, r["fitness"], (r["cell_d1"], r["cell_d2"])))
        rs.sort(key=lambda e: -e["fitness"])
        if rs:
            out.append({"what": "vertebra_hrl vs next tranche-1 half_round_lock elite", "a": hrl, "b": rs[0]})
    return out


def entities(cs: list[dict], comps: list[dict]) -> list[dict]:
    seen: dict[str, dict] = {c["entity"]: c for c in cs}
    for k in comps:
        for e in (k["a"], k["b"]):
            if e is not None and e["entity"] not in seen:
                seen[e["entity"]] = e
    return list(seen.values())


def tasks(es: list[dict], seed: int) -> list[dict]:
    out = []
    for c in es:
        rng = np.random.default_rng([seed, zlib.crc32(c["entity"].encode())])   # per entity, order-free
        base = {"entity": c["entity"], "coupon": c["coupon"], "family": c["family"], "group": c["group"],
                "params": c["params"]}
        out.append({**base, "draw": 0, "spec": {}})
        n_qpos = N_QPOS_SEG if c["group"] == "segments" else N_QPOS_TIP
        if c["group"] == "segments":
            for i in range(N_ROOT):
                out.append({**base, "draw": i + 1,
                            "spec": {"kind": "root_bottom", "delta": float(rng.uniform(-ROOT_DELTA_M, ROOT_DELTA_M))}})
        for i in range(n_qpos):
            out.append({**base, "draw": i + 1, "spec": {"kind": "qpos0", "seed": int(rng.integers(2**31))}})
    return out


# ------------------------------------------------------------------ summaries


def _bin(v: float, lo: float, hi: float, log: bool, n: int = 8) -> int:
    if log:
        v, lo, hi = math.log10(max(v, 1e-300)), math.log10(lo), math.log10(hi)
    return int(min(n - 1, max(0, math.floor((v - lo) / (hi - lo) * n))))


def _stats(xs: list[float]) -> dict:
    if not xs:
        return {"mean": "", "sd": "", "min": "", "max": "", "range": ""}
    return {"mean": statistics.fmean(xs), "sd": statistics.pstdev(xs) if len(xs) > 1 else 0.0,
            "min": min(xs), "max": max(xs), "range": max(xs) - min(xs)}


def entity_stats(runs: list[dict], e: dict, cfg: dict) -> dict:
    rr = [r for r in runs if r["entity"] == e["entity"]]
    base = next((r for r in rr if r["kind"] == "none"), None)
    pert = [r for r in rr if r["kind"] != "none" and int(r["valid"])]
    gc = cfg["groups"][e["group"]]
    cells = sorted({(_bin(float(r["d1"]), *gc["d1"]["range"], gc["d1"].get("scale") == "log"),
                     _bin(float(r["d2"]), *gc["d2"]["range"], gc["d2"].get("scale") == "log")) for r in pert})
    row = {"coupon": e["coupon"] or "", "entity": e["entity"], "family": e["family"], "group": e["group"],
           "cell": f"{e['cell'][0]} {e['cell'][1]}", "held_out": int(bool(e.get("held_out"))),
           "stored_fitness": e["fitness"], "rerun_fitness": base["fitness"] if base else "",
           "rerun_minus_stored": (float(base["fitness"]) - e["fitness"]) if base and base["fitness"] != "" else "",
           "n_perturbed": len(pert), "n_invalid": sum(1 for r in rr if not int(r["valid"]))}
    for key, col in (("fitness", "fitness"), ("enclosing_force_n", "force"), ("d1", "d1"), ("d2", "d2")):
        xs = [float(r[key]) for r in pert if r[key] not in ("", None)]
        for k2, v in _stats(xs).items():
            row[f"{col}_{k2}"] = v
    for kind in ("root_bottom", "qpos0"):
        row[f"fitness_sd_{kind}"] = _stats([float(r["fitness"]) for r in pert if r["kind"] == kind])["sd"]
    row["stored_minus_mean"] = (e["fitness"] - row["fitness_mean"]) if row["fitness_mean"] != "" else ""
    row["cells_visited"] = " ".join(f"({a} {b})" for a, b in cells)
    return row


def summarise(runs: list[dict], cs: list[dict], comps: list[dict], out: pathlib.Path) -> None:
    from biogripper.sim import bench as B

    cfg = B.load_bench_config()
    stats = {e["entity"]: entity_stats(runs, e, cfg) for e in entities(cs, comps)}
    _write(out / "bench-noise-floor.csv", [stats[c["entity"]] for c in cs])

    # family noise floor from the coupons: the largest sd and the largest max - min
    fam_rows = []
    for fam in sorted({c["family"] for c in cs}):
        rows = [stats[c["entity"]] for c in cs if c["family"] == fam]
        sds = [float(r["fitness_sd"]) for r in rows if r["fitness_sd"] != ""]
        rgs = [float(r["fitness_range"]) for r in rows if r["fitness_range"] != ""]
        allx = [stats[e["entity"]] for e in entities(cs, comps) if e["family"] == fam]
        fam_rows.append({"family": fam, "group": rows[0]["group"], "coupons": len(rows),
                         "noise_sd_max": max(sds), "noise_range_max": max(rgs),
                         "coupons_with_spread": sum(1 for x in sds if x > 0),
                         "entities_measured": len(allx),
                         "entities_with_spread": sum(1 for r in allx if r["fitness_sd"] not in ("", 0.0) and float(r["fitness_sd"]) > 0),
                         "noise_sd_max_all_entities": max(float(r["fitness_sd"]) for r in allx if r["fitness_sd"] != ""),
                         "noise_range_max_all_entities": max(float(r["fitness_range"]) for r in allx if r["fitness_range"] != "")})
    _write(out / "bench-noise-floor-families.csv", fam_rows)
    band = {r["family"]: r["noise_range_max_all_entities"] for r in fam_rows}

    ranks = []
    for k in comps:
        a = stats[k["a"]["entity"]]
        fam = k["a"]["family"]
        if k["b"] is None:
            best = stats[k["best"]["entity"]]
            fb, mb, lo_b, hi_b = 0.7 * best["stored_fitness"], 0.7 * float(best["fitness_mean"]), \
                0.7 * float(best["fitness_min"]), 0.7 * float(best["fitness_max"])
            bname = f"0.7 x best ({k['best']['entity']})"
        else:
            b = stats[k["b"]["entity"]]
            fb, mb, lo_b, hi_b = b["stored_fitness"], float(b["fitness_mean"]), float(b["fitness_min"]), float(b["fitness_max"])
            bname = (k["b"]["coupon"] + " " if k["b"]["coupon"] else "") + k["b"]["entity"]
        gap = a["stored_fitness"] - fb
        if k["b"] is None and abs(gap) > band[fam] and float(a["fitness_sd"]) == 0 and float(best["fitness_sd"]) == 0:
            continue   # pool membership far from the threshold and both deterministic: not listed
        mgap = float(a["fitness_mean"]) - mb
        overlap = not (float(a["fitness_min"]) > hi_b or float(a["fitness_max"]) < lo_b)
        ranks.append({"family": fam, "comparison": k["what"],
                      "a": (k["a"]["coupon"] + " " if k["a"]["coupon"] else "") + k["a"]["entity"],
                      "b": bname, "stored_a": a["stored_fitness"], "stored_b": fb, "stored_gap": gap,
                      "mean_a": a["fitness_mean"], "mean_b": mb, "mean_gap": mgap,
                      "min_a": a["fitness_min"], "max_a": a["fitness_max"], "min_b": lo_b, "max_b": hi_b,
                      "ranges_overlap": int(overlap), "order_kept_on_means": int((gap >= 0) == (mgap >= 0)),
                      "family_noise_range": band[fam],
                      # the two entities' own spreads separate them and the means keep the stored order
                      "supported_measured": int(not overlap and (gap >= 0) == (mgap >= 0)),
                      # the stored gap exceeds the family's largest spread (any entity may be that noisy)
                      "supported_family_floor": int(abs(gap) > band[fam])})
    _write(out / "bench-noise-floor-ranks.csv", ranks)
    _write(out / "bench-noise-floor-entities.csv", list(stats.values()))


def trace_segment(family: str, params: dict, spec: dict) -> dict:
    """One segment bench run (the steps of `bench_segments`, free curl then grasp) with a
    per-step trace: joint positions, finger-cylinder contacts (count, normal force, segments over
    the threshold), solver iterations and the solver's final improvement."""
    import mujoco

    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.sim import bench as B

    if "cal" not in _W:
        _W.update(cal=CalibParams.load(), reg=load_registry(), cfg=B.load_bench_config(), applied=0)
        _install_patch()
    _W["spec"] = spec
    cfg, reg, cal = _W["cfg"], _W["reg"], _W["cal"]
    gc = cfg["groups"]["segments"]
    m = B.segment_model(family, params, reg, cal, cfg)
    _W["spec"] = {}
    d = mujoco.MjData(m)
    joints = B._finger_dofs(m)
    qadr = [m.jnt_qposadr[j] for j in joints]
    acts, tgt = B._ramp_targets(m, float(gc["ctrl_fraction"]))
    ramp, hold = int(gc["ramp_steps"]), int(gc["hold_steps"])
    cyl = B._id(m, mujoco.mjtObj.mjOBJ_GEOM, "bench_cyl")
    ct, ca = int(m.geom_contype[cyl]), int(m.geom_conaffinity[cyl])
    n_seg = int(gc["n_segments"])
    seg_geoms = {B._id(m, mujoco.mjtObj.mjOBJ_GEOM, f"f0_seg{j}{tag}_geom"): j
                 for j in range(n_seg) for tag in ("", "_dist")}
    seg_geoms.pop(-1, None)
    fg = set(seg_geoms) | {B._id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_geom")}
    thr = float(gc["contact_threshold_n"])
    tr = {"q": [], "qvel": [], "ncon": [], "fn": [], "hits": [], "niter": [], "nefc": [], "improvement": []}

    def rec():
        tot, hit, nc = 0.0, np.zeros(n_seg), 0
        for i in range(d.ncon):
            c = d.contact[i]
            g = c.geom2 if c.geom1 == cyl else (c.geom1 if c.geom2 == cyl else -1)
            if g in fg:
                nc += 1
                fn = B._contact_normal(m, d, i)
                tot += fn
                if g in seg_geoms and fn > thr:
                    hit[seg_geoms[g]] = 1.0
        tr["q"].append(d.qpos[qadr].copy())
        tr["qvel"].append(float(np.abs(d.qvel[[m.jnt_dofadr[j] for j in joints]]).max()))
        tr["ncon"].append(nc)
        tr["fn"].append(tot)
        tr["hits"].append(hit)
        tr["niter"].append(int(d.solver_niter[0]))
        tr["nefc"].append(int(d.nefc))
        it = int(d.solver_niter[0])
        tr["improvement"].append(float(d.solver[it - 1].improvement) if it > 0 else 0.0)

    for phase in ("curl", "grasp"):
        if phase == "curl":
            m.geom_contype[cyl] = m.geom_conaffinity[cyl] = 0
        else:
            m.geom_contype[cyl], m.geom_conaffinity[cyl] = ct, ca
        mujoco.mj_resetData(m, d)
        for k in range(ramp + hold):
            d.ctrl[acts] = tgt * min(1.0, (k + 1) / ramp)
            mujoco.mj_step(m, d)
            rec()
    return {k: np.array(v) for k, v in tr.items()} | {"steps_per_phase": ramp + hold,
                                                       "average_steps": int(gc["average_steps"]),
                                                       "opt": {"solver": int(m.opt.solver), "iterations": int(m.opt.iterations),
                                                               "tolerance": float(m.opt.tolerance), "cone": int(m.opt.cone),
                                                               "integrator": int(m.opt.integrator), "timestep": float(m.opt.timestep)}}


def _write(path: pathlib.Path, rows: list[dict]) -> None:
    keys: list[str] = []
    for r in rows:
        keys += [k for k in r if k not in keys]
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.10g}" if isinstance(v, float) else v) for k, v in r.items()})


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--procs", type=int, default=16)
    ap.add_argument("--seed", type=int, default=20261106)
    ap.add_argument("--out", type=pathlib.Path, default=OUT)
    ap.add_argument("--only", nargs="*", help="coupon ids")
    ap.add_argument("--summarise-only", action="store_true")
    ap.add_argument("--variant", default="current", choices=sorted(VARIANTS),
                    help="a candidate bench variant (exploratory; use a scratch --out)")
    ap.add_argument("--coupons-only", action="store_true", help="run the coupons only, not the rank competitors")
    a = ap.parse_args()
    cs = coupons()
    if a.only:
        cs = [c for c in cs if c["coupon"] in a.only]
    comps = [] if a.coupons_only else comparisons(cs)
    runs_path = a.out / "bench-noise-floor-runs.csv"
    if not a.summarise_only:
        from biogripper.search.threads import bounded_thread_env

        ts = [{**t, "variant": a.variant} for t in tasks(cs if a.coupons_only else entities(cs, comps), a.seed)]
        t0 = time.perf_counter()
        with bounded_thread_env(1), cf.ProcessPoolExecutor(max_workers=a.procs, mp_context=mp.get_context("spawn"),
                                                          initializer=_init) as pool:
            runs = list(pool.map(_run, ts, chunksize=1))
        print(f"{len(ts)} runs of {len(entities(cs, comps))} entities in {time.perf_counter() - t0:.0f} s",
              file=sys.stderr)
        _write(runs_path, [{k: v for k, v in r.items()} for r in runs])
    runs = list(csv.DictReader(runs_path.read_text().splitlines()))
    summarise(runs, cs, comps, a.out)


if __name__ == "__main__":
    main()
