"""Media and instrument models against the spec and the fixtures file (sim-engineer, 2026-10-20).

Runs the protocol's own trials (`biogripper.sim.protocol.run_trial`) of the media pairs M1 to M4
and the instrument pairs I1 to I4 for the fixture a460bbd39fbb (`tests/fixtures/vertebral_3finger.json`)
and the control ee87183ac012 (`tests/sim/data/rq85_pinch_control.json`) under the options of
`tasks.with_media_options` / `tasks.with_media_geometry`, and records per trial, next to the
protocol's result, a diagnosis read off the state after every step (the recorder only reads):

- per phase: the largest 5 ms-filtered normal force of the gripper on the object, of the gripper
  on the table and supports, and of the object on the table and supports; at the phase end the
  share of the object's weight the gripper carries, the drift of the protocol's tracked point in
  the hand (mm), the gripper-object contact count;
- at the end of the arrive (hand at its grasp depth, open) and of the close: per fingertip site
  the radial distance from the object axis (instruments and the sponge: also minus the object's
  half width along that direction, the clearance), its height over the table, and the per-finger
  normal force on the object; the lowest gripper point over the table;
- at rest (first step): the fingertip sites' distance from the fingertip-gap centre.

    uv run python scripts/media_models.py run --set cloth --jobs 12
    uv run python scripts/media_models.py table

Output: experiments/sim/2026-10-20-media-models/<set>.jsonl (one line per trial, appended as
trials finish) and calib.json (g* per design and placement). MuJoCo on the CPU only.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import pathlib
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

os.environ.setdefault("OMP_NUM_THREADS", "1")

import mujoco
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "experiments/sim/2026-10-20-media-models"
DESIGNS = {"fixture": ROOT / "tests/fixtures/vertebral_3finger.json",
           "control": ROOT / "tests/sim/data/rq85_pinch_control.json"}
BOTH = ("fixture", "control")


def _v(name, pairs, designs=BOTH, **kw):
    return {"name": name, "pairs": list(pairs), "designs": list(designs), **kw}


RULES = {"media_held": "mass", "contact_threshold": "pressure"}
ROT = {"size": (0.07, 0.10, 0.03), "footprint": ("rect", 0.035, 0.05)}
SETS: dict[str, list[dict]] = {
    # sponge collision grid: 20 x 17.5 x 15 mm (protocol), 10 mm, 5 mm; quadratic dof as a check
    "sponge": [_v("g6x5x3", ["M3"]), _v("g11x8x4", ["M3"], opts={"sponge_grid": (11, 8, 4)}),
               _v("g21x15x7", ["M3"], opts={"sponge_grid": (21, 15, 7)})],
    "sponge_dof": [_v("g6x5x3-quadratic", ["M3"], opts={"sponge_dof": "quadratic"}),
                   _v("g11x8x4-quadratic", ["M3"], opts={"sponge_grid": (11, 8, 4), "sponge_dof": "quadratic"})],
    "sponge_rules": [_v("g6x5x3-rules", ["M3"], opts=RULES),
                     _v("g11x8x4-rules", ["M3"], opts={"sponge_grid": (11, 8, 4), **RULES})],
    # cloth: averaged contact, priority (protocol), priority plus the mass rule and pressure threshold
    "cloth": [_v("prio0", ["M1", "M2"], opts={"media_priority": 0}),
              _v("prio1", ["M1", "M2"], opts={"media_priority": 1}),
              _v("prio1-rules", ["M1", "M2"], opts={"media_priority": 1, **RULES}),
              _v("prio0-rules", ["M1", "M2"], opts={"media_priority": 0, **RULES})],
    # each rule alone: the pressure threshold under the vertex rule, the mass rule with the contact threshold
    "cloth_split": [_v("prio1-pressure", ["M1", "M2"], opts={"media_priority": 1, "contact_threshold": "pressure"}),
                    _v("prio1-mass", ["M1", "M2"], opts={"media_priority": 1, "media_held": "mass"})],
    # cloth with the pad's press grasp (tips to the table, guard on the cloth at 10 N, yield to the table)
    "cloth_press": [_v("press-prio1", ["M1", "M2"], opts={"media_priority": 1, "media_grasp": {"rule": "press"}}),
                    _v("press-prio1-rules", ["M1", "M2"], opts={"media_priority": 1, "media_grasp": {"rule": "press"}, **RULES}),
                    _v("press-prio0-rules", ["M1", "M2"], opts={"media_priority": 0, "media_grasp": {"rule": "press"}, **RULES}),
                    _v("twin-press-prio1-rules", ["M1", "M2"], geometry="twin",
                       opts={"media_priority": 1, "media_grasp": {"rule": "press"}, **RULES})],
    # instruments: placement default and deep_gap (g* searched again under deep_gap)
    "instr": [_v("default", ["I1", "I2", "I3", "I4"]),
              _v("deep_gap", ["I1", "I2", "I3", "I4"], opts={"placement": "deep_gap"}, calib="deep_gap")],
    # the sponge turned by 90 degrees (70 mm side along x, across the jaws at yaw 0), three grids
    "sponge_rot": [_v(f"rot-g{nx}x{ny}x{nz}", ["M3"], obj=ROT, opts={"sponge_grid": (nx, ny, nz)})
                   for nx, ny, nz in ((5, 6, 3), (8, 11, 4), (15, 21, 7))],
    "sponge_rot_rules": [_v(f"rot-g{nx}x{ny}x{nz}-rules", ["M3"], obj=ROT, opts={"sponge_grid": (nx, ny, nz), **RULES})
                         for nx, ny, nz in ((5, 6, 3), (8, 11, 4))],
    # the spatula with the fingertips 10 and 20 mm below the blade top (diagnosis of the placement rule)
    "instr_blade": [_v("engage10", ["I4"], opts={"placement": {"engage_m": 0.010}}),
                    _v("engage20", ["I4"], opts={"placement": {"engage_m": 0.020}})],
    # twins of the fixtures file (only the cloth and the brush differ from the placeholder)
    "twin": [_v("twin", ["M1", "M2", "M4"], geometry="twin"),
             _v("twin-rules", ["M1", "M2"], geometry="twin", opts=RULES),
             _v("placeholder-M4", ["M4"])],
}


def make_task(v: dict, pair: str):
    from biogripper.sim import tasks as T

    t = T.get_task(pair)
    if v.get("geometry"):
        t = T.with_media_geometry(t, v["geometry"])
    if v.get("obj"):      # diagnosis only: the object turned or resized (not a protocol option)
        import dataclasses

        t = dataclasses.replace(t, obj={**t.obj, **v["obj"]})
    return T.with_media_options(t, **dict(v.get("opts", {})))


class Diag:
    """Reads the state after each protocol step (never writes it)."""

    def __init__(self):
        self.run = None
        self.phase = None
        self.out: dict = {"phases": {}}

    def _setup(self, run):
        from biogripper.sim import protocol as P

        self.P = P
        self.run = run
        be, sc, m = run.be, run.sc, run.m
        task = sc.task
        self.task = task
        self.kind = task.obj["kind"]
        self.grip = be.group(sc)
        self.grip.geoms = sc.gripper.geoms.copy()
        if self.kind == "rigid":
            self.obj = be.group(sc, bodies=("target",))
            self.body = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "target")
            self.mass = float(m.body_subtreemass[self.body])
            self.flex = None
        else:
            name = "cloth" if self.kind == "cloth" else "sponge"
            self.obj = be.group(sc, flexes=(name,))
            self.flex = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, name)
            self.mass = P.flex_mass(m, self.flex)
            self.va, self.vn = int(m.flex_vertadr[self.flex]), int(m.flex_vertnum[self.flex])
        self.env = be.group(sc, geom_prefixes=("table", "support"))
        self.fingers = be.finger_groups(sc)
        self.tips = []
        i = 0
        while (sid := mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_tip")) >= 0:
            self.tips.append(sid)
            i += 1
        self.f = {"grip_obj": 0.0, "grip_env": 0.0, "obj_env": 0.0}
        self.track = None
        self.tt = task.table_top
        pf, Rf = run.flange()
        T_ = np.array([(run.d.site_xpos[s] - pf) @ Rf for s in self.tips]) if self.tips else np.zeros((0, 3))
        if len(T_) >= 2:
            c = T_[:, :2].mean(0)
            self.out["rest_tip_r_mm"] = [round(float(np.hypot(*(p[:2] - c))) * 1e3, 1) for p in T_]

    def _obj_center(self):
        d = self.run.d
        if self.flex is None:
            return d.xpos[self.body].copy()
        return d.flexvert_xpos[self.va:self.va + self.vn].mean(0)

    def _tip_report(self):
        run, d = self.run, self.run.d
        c = self._obj_center()
        o = self.task.obj
        rows = []
        for i, s in enumerate(self.tips):
            p = d.site_xpos[s]
            dx, dy = p[0] - c[0], p[1] - c[1]
            r = float(math.hypot(dx, dy))
            row = {"r_mm": round(r * 1e3, 1), "z_mm": round(float(p[2] - self.tt) * 1e3, 1)}
            if o.get("shape") == "cylinder":
                row["clear_mm"] = round((r - o["r"]) * 1e3, 1)
            elif o.get("shape") == "blade":
                row["clear_x_mm"] = round((abs(dx) - o["size"][0] / 2) * 1e3, 1)
            elif self.kind == "sponge":
                row["clear_x_mm"] = round((abs(dx) - o["size"][0] / 2) * 1e3, 1)
                row["clear_y_mm"] = round((abs(dy) - o["size"][1] / 2) * 1e3, 1)
            if i < len(self.fingers):
                row["fn"] = round(run.be.force_between(run.sc, self.fingers[i], self.obj)[0], 2)
            rows.append(row)
        P = self.P
        g = np.flatnonzero(run.sc.gripper.geoms)
        low = float(min(d.geom_xpos[k][2] - run.m.geom_aabb[k][3:].max() for k in g)) if len(g) else math.nan
        return {"tips": rows, "obj_top_mm": round(float(P.T.object_top(self.task)) * 1e3, 1)
                if self.task.obj.get("top") is not None else None,
                "lowest_geom_bound_mm": round((low - self.tt) * 1e3, 1)}

    def _end_phase(self, name: str):
        run = self.run
        rec = self.out["phases"].setdefault(name, {})
        rec["t_end"] = round(run.sc.steps * run.sc.dt, 3)
        rec["support"] = round(float(run.be.force_vector_full(run.sc, self.grip, self.obj)[2]) / (self.mass * 9.81), 3)
        _, pts, _ = run.be.force_between(run.sc, self.grip, self.obj)
        rec["ncon"] = len(pts)
        for k in ("grip_obj", "grip_env", "obj_env"):
            rec[f"peak_{k}_n"] = round(self.peaks.get(k, 0.0), 2)
        if name in ("arrive", "close"):
            rec.update(self._tip_report())
        if name == "close":
            point, _, _ = self.P._target_tracker(run, self.task)
            self.track = point
            self.g0 = run.in_flange(point())
        if self.track is not None and name != "close":
            rec["drift_mm"] = round(float(np.linalg.norm(run.in_flange(self.track()) - self.g0)) * 1e3, 1)

    def __call__(self, run):
        if self.run is None:
            self._setup(run)
            self.peaks = {}
        ph = run.phase
        if ph != self.phase:
            if self.phase is not None:
                self._end_phase(self.phase)
            self.phase = ph
            self.peaks = {}
        be, sc, dt = run.be, run.sc, run.sc.dt
        for k, (a, b) in (("grip_obj", (self.grip, self.obj)), ("grip_env", (self.grip, self.env)),
                          ("obj_env", (self.obj, self.env))):
            self.f[k] = self.P._filt(self.f[k], be.force_between(sc, a, b)[0], dt)
            self.peaks[k] = max(self.peaks.get(k, 0.0), self.f[k])

    def finish(self):
        if self.phase is not None:
            self._end_phase(self.phase)
        d = self.run.d
        self.out["warnings"] = {mujoco.mjtWarning(i).name: int(d.warning[i].number)
                                for i in range(len(d.warning)) if d.warning[i].number}
        return self.out


def _job(args):
    v, design_key, pair, pose_idx, g_star, info = args
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim.backend import MujocoBackend

    reg, cal = load_registry(), CalibParams.load()
    design = Design.model_validate_json(DESIGNS[design_key].read_text())
    task = make_task(v, pair)
    diag = Diag()
    t0 = time.perf_counter()
    try:
        res = P.run_trial(design, reg, cal, task, task.poses[pose_idx], MujocoBackend(), g_star, info, recorder=diag)
        out = res.to_dict()
        try:
            out["diag"] = diag.finish() if diag.run is not None else {}
        except Exception as e:   # noqa: BLE001  keep the trial when the diagnosis fails
            out["diag"] = {**diag.out, "error": str(e)[:200]}
    except Exception as e:   # noqa: BLE001  a variant MuJoCo rejects does not stop the set
        out = {"task_id": pair, "pose_idx": pose_idx, "success": False, "reason": f"error: {e}"[:300]}
    out.update({"variant": v["name"], "set_v": v, "design": design_key, "pair": pair, "pose": pose_idx,
                "g_star": g_star, "wall_total_s": time.perf_counter() - t0})
    return out


def calibrations() -> dict:
    """g* and the rest geometry per design and placement (cached in calib.json, the geometry
    recomputed: it is cheap)."""
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim.backend import MujocoBackend

    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend()
    path = OUT / "calib.json"
    cached = json.loads(path.read_text()) if path.exists() else {}
    out = {}
    for key, f in DESIGNS.items():
        d = Design.model_validate_json(f.read_text())
        info = P.rest_info(d, reg, cal, be)
        for place in ("default", "deep_gap"):
            ck = f"{key}/{place}"
            if ck not in cached:
                ft = P.force_target(d, reg, cal, be, info, 0.75, P.CALIB_PLACES[place] or None)
                cached[ck] = {"design_id": d.design_id, "g_star": ft["g_star"],
                              **{k: v for k, v in ft.items() if k != "g_star" and isinstance(v, (int, float, bool, str))}}
                print(ck, cached[ck], flush=True)
            out[ck] = (cached[ck]["g_star"], info)
    OUT.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(cached, indent=1) + "\n")
    return out


def run_set(name: str, jobs: int, poses: int = 5) -> None:
    if jobs > 12:
        raise SystemExit("at most 12 processes (dispatch 2026-10-20)")
    cal = calibrations()
    path = OUT / f"{name}.jsonl"
    done = set()
    if path.exists():
        for line in path.read_text().splitlines():
            r = json.loads(line)
            done.add((r["variant"], r["design"], r["pair"], r["pose"]))
    todo = []
    for v in SETS[name]:
        for dk in v["designs"]:
            g, info = cal[f"{dk}/{v.get('calib', 'default')}"]
            todo += [(v, dk, pair, p, g, info) for pair in v["pairs"] for p in range(poses)
                     if (v["name"], dk, pair, p) not in done]
    print(f"{name}: {len(todo)} trials to run ({len(done)} done)", flush=True)
    import multiprocessing as mp

    ctx = mp.get_context("forkserver")
    with ProcessPoolExecutor(max_workers=jobs, mp_context=ctx) as ex, path.open("a") as fh:
        futs = [ex.submit(_job, a) for a in todo]
        for f in as_completed(futs):
            r = f.result()
            fh.write(json.dumps(r, default=float) + "\n")
            fh.flush()
            print(f"{r['variant']:18s} {r['design']:8s} {r['pair']} t{r['pose']} success {r.get('success')} "
                  f"held {r.get('retained')} peak {r.get('peak_force_n')} sup {r.get('medium_support')} "
                  f"{r['wall_total_s']:.0f} s {r.get('reason', '')}", flush=True)


def gap() -> None:
    """Opening of each design at rest (the hand pointing down, grip 0, as `protocol.rest_info`):
    per depth band above the deepest gripper point, the smallest radial distance of a gripper
    collision-geom sample from the fingertip-gap centre (the largest round object the grasp
    rule lets between the fingers is twice this) and, at yaw 0 (reference finger along world x),
    the smallest |x| (the widest object lying along y that fits). Writes gap.json."""
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim.backend import MujocoBackend

    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend()
    out = {}
    for k, f in DESIGNS.items():
        d = Design.model_validate_json(f.read_text())
        info = P.rest_info(d, reg, cal, be)
        pts = info.points
        rel = pts[:, :2] - info.gap_xy
        c, s = math.cos(-info.phi_ref), math.sin(-info.phi_ref)
        x_world = rel[:, 0] * c - rel[:, 1] * s
        r = np.hypot(rel[:, 0], rel[:, 1])
        bands = {}
        for band in (0.005, 0.01, 0.02, 0.04, 0.06, 0.10):
            sel = pts[:, 2] > info.d_max - band
            bands[f"{band * 1e3:.0f}"] = {"min_r_mm": round(float(r[sel].min()) * 1e3, 1),
                                          "min_abs_x_mm": round(float(np.abs(x_world[sel]).min()) * 1e3, 1)}
        out[k] = {"design_id": d.design_id, "d_max_mm": round(info.d_max * 1e3, 1), "bands_mm": bands}
        print(k, out[k], flush=True)
    (OUT / "gap.json").write_text(json.dumps(out, indent=1) + "\n")


def load(names=None) -> list[dict]:
    rows = []
    for p in sorted(OUT.glob("*.jsonl")):
        if names and p.stem not in names:
            continue
        rows += [json.loads(x) for x in p.read_text().splitlines() if x.strip()]
    return rows


def converge(a: str, b: str) -> None:
    """Per design and pose, two variants side by side: success, held by the protocol rule, weight
    share, peak force; "agree" = same success and peak within 10 %."""
    rows = load()
    by = {(r["variant"], r["design"], r["pair"], r["pose"]): r for r in rows}
    n = agree = 0
    for (vn, dk, pair, pose), ra in sorted(by.items()):
        if vn != a or (b, dk, pair, pose) not in by:
            continue
        rb = by[(b, dk, pair, pose)]
        pa, pb = ra.get("peak_force_n", 0.0), rb.get("peak_force_n", 0.0)
        same = bool(ra.get("success")) == bool(rb.get("success")) and abs(pa - pb) <= 0.1 * max(pa, pb, 1e-9)
        n += 1
        agree += same
        print(f"{dk:8s} {pair} t{pose}: {a} {ra.get('success')!s:5s} {ra.get('medium_support') or 0:5.2f} {pa:6.1f} N "
              f"{ra.get('wall_total_s', 0):5.1f} s | {b} {rb.get('success')!s:5s} {rb.get('medium_support') or 0:5.2f} "
              f"{pb:6.1f} N {rb.get('wall_total_s', 0):5.1f} s | {'agree' if same else 'DIFFER'}")
    print(f"agree {agree} of {n}")


def table() -> None:
    """Per (set, variant, design, pair): successes, held, peak force range, weight share range,
    hold margin, wall seconds per trial."""
    rows = load()
    groups: dict = {}
    for r in rows:
        groups.setdefault((r["variant"], r["design"], r["pair"]), []).append(r)
    print("| Variant | Design | Pair | Successes | Held | Peak N, min-max | Weight share, min-max | Margin N, min-max | s per trial, mean |")
    print("|---|---|---|---|---|---|---|---|---|")
    for (vn, dk, pair), rs in sorted(groups.items()):
        pk = [r.get("peak_force_n", math.nan) for r in rs]
        sp = [r.get("medium_support") for r in rs if r.get("medium_support") is not None]
        mg = [r.get("hold_margin_n") or 0.0 for r in rs]
        wt = [r.get("wall_total_s", math.nan) for r in rs]
        rng = lambda x, f="{:.1f}": f"{f.format(min(x))}-{f.format(max(x))}" if x else "-"
        print(f"| {vn} | {dk} | {pair} | {sum(bool(r.get('success')) for r in rs)}/{len(rs)} | "
              f"{sum(bool(r.get('retained')) for r in rs)}/{len(rs)} | {rng(pk)} | {rng(sp, '{:.2f}')} | {rng(mg, '{:.0f}')} | "
              f"{np.mean(wt):.1f} |")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--set", required=True, choices=sorted(SETS))
    r.add_argument("--jobs", type=int, default=12)
    r.add_argument("--poses", type=int, default=5)
    sub.add_parser("table")
    sub.add_parser("calib")
    sub.add_parser("gap")
    cv = sub.add_parser("converge")
    cv.add_argument("a")
    cv.add_argument("b")
    a = ap.parse_args()
    if a.cmd == "run":
        run_set(a.set, a.jobs, a.poses)
    elif a.cmd == "converge":
        converge(a.a, a.b)
    elif a.cmd == "gap":
        gap()
    elif a.cmd == "calib":
        calibrations()
    else:
        table()


if __name__ == "__main__":
    main()
