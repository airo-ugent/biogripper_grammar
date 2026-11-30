"""Design evaluation (plan Task 20 step 6): compile, slice, DfM, simulation protocol, metrics,
composite score, descriptors, readiness, archive insertion; one flat row per design.

`evaluate_design(design, reg, cal, tasks, backend, archive=None, ...)`:
1. compile (`compiler/cad`, into `root/<design_id>/`; restricted designs always into
   `assets/restricted/out/`), slice (`slice.sh`, metrics only, no plates), DfM (no Qwen);
2. the per-design calibration on the arm scene: the force target g* and the 5 N lateral probe
   (b3, `protocol.design_calibration`);
3. unless DfM is `fail`: the protocol on every (pair, pose) (trials in parallel, `jobs`
   processes; MuJoCo on the CPUs, no GPU request); a DfM `fail` stores score 0 with the reason
   and enters no archive (its b1, b2 and b3 are still computed);
4. metrics and the composite score (`critics/task.py`), b1 and b2 from geometry, b3 measured;
   tendon and servo peaks and the reach failures for the readiness critic (Task 22), which
   then runs on the compile, slice, DfM and this row;
5. `sim.json` (row and trials) in the compile folder, where `biogripper readiness` finds it;
   with `record_every` > 0 also one state recording per trial next to it
   (`rec_<pair>_t<pose>.npz`, `protocol.Recorder`, for `biogripper render protocol`);
6. with an archive: `archive.try_insert(design, score, b3)` and the insertion status.

`SimEvaluator` wraps this for the search arms (`search/map_elites.py`): called with a design it
returns (score, b3), or (None, b3) for a DfM `fail` (not inserted), and keeps the rows.
"""

from __future__ import annotations

import json
import pathlib
import time
from dataclasses import asdict

from biogripper.compiler.cad.base import CompileResult
from biogripper.compiler.slice.slice_sh import SliceResult
from biogripper.critics.task import (
    composite,
    cost_term,
    load_weights,
    metrics_from_trials,
)
from biogripper.search.descriptors import b1_class, b2_slenderness
from biogripper.sim import protocol as P
from biogripper.sim.tasks import load_tasks


def _compile(d, reg, root, cad: bool):
    if not cad:
        return CompileResult(d.design_id), None, "cad skipped"
    from biogripper.compiler.cad.assemble import compile_design
    from biogripper.compiler.cad.base import is_restricted, out_root_for

    r = None if (root is None or is_restricted(d, reg)) else pathlib.Path(root)
    try:
        res = compile_design(d, reg, root=r)
    except Exception as e:  # noqa: BLE001  a template error must not stop the arm
        return CompileResult(d.design_id), None, f"compile error: {e.__class__.__name__}: {str(e)[:200]}"
    return res, out_root_for(d, reg, r), ""


def _slice(res: CompileResult, slicer: bool) -> SliceResult:
    if not slicer:
        return SliceResult("unavailable", reason="slicing skipped (--no-slice)")
    if not res.parts:
        return SliceResult("unavailable", reason="no compiled parts")
    from biogripper.compiler.slice.slice_sh import slice_parts

    try:
        return slice_parts(res, plates=False)
    except Exception as e:  # noqa: BLE001
        return SliceResult("failed", reason=f"{e.__class__.__name__}: {str(e)[:200]}")


def _dfm(res: CompileResult, sl: SliceResult, reg) -> dict:
    if not res.parts:
        return {"status": "pending", "reasons": ["no compiled parts"]}
    from biogripper.critics.dfm import dfm_raw, dfm_report

    return dfm_report(dfm_raw(res, sl, reg))


def _peaks(trials) -> tuple[dict, dict]:
    tendon, dxl = {}, {}
    for t in trials:
        for name, v in t.peak_actuator.items():
            if name.endswith("_act") and name.startswith("f"):
                key = name[: -len("_act")]
                tendon[key] = max(tendon.get(key, 0.0), v)
            elif "_dxl" in name or name == "w_dxl":
                dxl[name] = max(dxl.get(name, 0.0), v)
    return tendon, dxl


def _readiness(res, sl, dfm, row, d, reg, folder):
    if not res.parts:
        return "pending", ["no compiled parts"]
    try:
        from biogripper.critics.readiness import readiness
    except ImportError:
        return "pending", ["readiness critic not available"]
    channels = None
    if folder is not None and (pathlib.Path(folder) / "channels.json").exists():
        channels = json.loads((pathlib.Path(folder) / "channels.json").read_text())
    try:
        rep = readiness(res, sl, dfm, row, reg=reg, design=d, channels=channels, run_ik=False)
    except Exception as e:  # noqa: BLE001  a critic error must not stop an arm run
        return "error", [f"{e.__class__.__name__}: {str(e)[:200]}"]
    return rep.status, rep.failing()


def evaluate_design(design, reg, cal, tasks, backend, archive=None, *, poses: int = 5, jobs: int = 1,
                    root: str | pathlib.Path | None = None, cad: bool = True, slicer: bool = True,
                    weights: dict | None = None, write: bool = True, record_every: int = 0,
                    probe_cap_mm: float | None = None, probe_mode: str | None = None,
                    calib_place: str | None = None, budget_rule: str | None = None) -> dict:
    t0 = time.perf_counter()
    d = design
    tasks = list(tasks) if tasks is not None else load_tasks()
    weights = weights or load_weights()
    pv = d.provenance
    row: dict = {"design_id": d.design_id, "agent": pv.agent, "worker": pv.worker, "round": pv.round,
                 "parent": pv.parent, "mount": d.mount.type, "fingers": len(d.fingers),
                 "wrist": d.wrist.type if d.wrist else None, "tasks": ",".join(t.id for t in tasks),
                 "poses": poses,
                 "pad_dims_m": next((P.task_pad_dims(t) for t in tasks if t.obj.get("kind") == "pad"), None),
                 "pad_model": next((P.task_pad_model(t) for t in tasks if t.obj.get("kind") == "pad"), None)}
    res, folder, cerr = _compile(d, reg, root, cad)
    sl = _slice(res, slicer)
    dfm = _dfm(res, sl, reg)
    t_cad = time.perf_counter() - t0
    row.update({"compile": cerr or ("ok" if res.parts else "no parts"), "parts": len(res.parts),
                "missing_templates": len(res.missing), "inserts": res.inserts, "mass_g": res.mass_g,
                "slice_status": sl.status, "print_time_s": sl.time_s, "grams": sl.grams,
                "support_g": sl.support_g, "dfm_status": dfm["status"],
                "dfm_reasons": "; ".join(dfm.get("reasons", []))[:500]})
    h = tasks[0].platform_height_m if tasks else 0.75
    # the protocol runs on the compiled design: its bodies carry the compiled parts' masses
    # (docs/research/2026-10-20-mjcf-masses.md); without parts (--no-cad) the box estimate
    if res.parts and hasattr(backend, "with_part_masses"):
        from biogripper.compiler.mjcf.build_mjcf import body_masses

        backend = backend.with_part_masses(d.design_id, body_masses(res.parts, res.bom))
    row["mjcf_mass"] = "compiled" if res.parts else "box"
    t_cal0 = time.perf_counter()
    calib = P.design_calibration(d, reg, cal, backend, h, probe_cap_mm=probe_cap_mm, probe_mode=probe_mode,
                                 calib_place=calib_place)
    t_cal = time.perf_counter() - t_cal0
    b3 = float(calib["lateral_stiffness_n_per_mm"])
    row.update({"b1": b1_class(d), "b2": b2_slenderness(d, reg), "b3": b3, "g_star": calib["g_star"],
                "force_at_g_star_n": calib["force_at_g_star_n"], "reaches_10n": calib["reaches_10n"],
                "probe_held": calib["probe_held"], "probe_disp_mm": calib["probe_disp_mm"],
                "probe_disp_raw_mm": calib["probe_disp_raw_mm"], "probe_lost_axes": calib["probe_lost_axes"],
                "probe_cap_mm": calib["probe_cap_mm"], "probe_mode": calib["probe_mode"],
                "probe_grasp": calib["probe_grasp"], "probe_rest_drift_mm": calib["probe_rest_drift_mm"],
                "calib_place": calib["calib_place"]})
    # the full protocol state of this run (prereg-v1 draft section 12 item 4)
    row["protocol"] = P.protocol_settings(
        probe_mode=calib["probe_mode"], probe_cap_mm=calib["probe_cap_mm"], calib_place=calib["calib_place"],
        pad_task=next((t for t in tasks if t.obj.get("kind") == "pad"), None), budget_rule=budget_rule)
    trials = []
    t_sim0 = time.perf_counter()
    if dfm["status"] == "fail":
        score = 0.0
        row["skip_reason"] = "dfm fail: " + row["dfm_reasons"]
    else:
        rec_dir = None
        if record_every:
            rec_dir = pathlib.Path(folder) if folder is not None else pathlib.Path(root or "build") / d.design_id
        trials = P.run_protocol(d, reg, cal, tasks, backend, poses=poses, jobs=jobs, calib=calib,
                                record_every=record_every, record_dir=rec_dir)
        m = metrics_from_trials(trials, tasks)
        score = composite(m, sl, res, weights)
        row.update({"success_rate": m.success_rate, "quality": m.quality, "damage_proxy": m.damage_proxy,
                    "effort": m.effort, "cost_term": cost_term(sl, res)})
        for tid, pm in m.per_task.items():
            for k, v in pm.items():
                row[f"{tid}_{k}"] = v
        row["skip_reason"] = ""
    t_sim = time.perf_counter() - t_sim0
    tendon, dxl = _peaks(trials)
    row.update({"score": float(score), "tendon_force_n": tendon, "dxl_peak_torque_nm": dxl,
                "reach_failures": [f"{t.task_id} pose {t.pose_idx}" for t in trials if not t.reached],
                "joint_limit_hits": int(sum(t.joint_limit_hit for t in trials)),
                "trials": len(trials), "trial_sim_s": float(sum(t.sim_s for t in trials)),
                "trial_cpu_s": float(sum(t.wall_s for t in trials))})
    status, failing = _readiness(res, sl, dfm, row, d, reg, folder)
    row["readiness"] = status
    row["readiness_failing"] = "; ".join(failing)[:500]
    if archive is not None and dfm["status"] != "fail":
        ins = archive.try_insert(d, float(score), b3)
        row["archive_status"], row["archive_cell"] = ins.status, list(ins.cell)
    else:
        row["archive_status"] = "skipped" if archive is not None else None
        row["archive_cell"] = None
    row.update({"wall_cad_s": t_cad, "wall_calib_s": t_cal, "wall_sim_s": t_sim, "wall_s": time.perf_counter() - t0})
    if write and folder is not None:
        pathlib.Path(folder).mkdir(parents=True, exist_ok=True)
        (pathlib.Path(folder) / "sim.json").write_text(json.dumps(
            {**row, "trial_results": [asdict(t) for t in trials]}, indent=2, default=float) + "\n")
    return row


class SimEvaluator:
    """Evaluator for the search arms: d -> (score, b3); (None, b3) for a DfM fail."""

    def __init__(self, reg, cal, tasks=None, backend=None, *, poses: int = 5, jobs: int = 1,
                 root: str | pathlib.Path | None = None, cad: bool = True, slicer: bool = True,
                 probe_cap_mm: float | None = None, probe_mode: str | None = None,
                 calib_place: str | None = None, budget_rule: str | None = None):
        from biogripper.sim.backend import MujocoBackend

        self.reg, self.cal = reg, cal
        self.tasks = list(tasks) if tasks is not None else load_tasks()
        self.backend = backend or MujocoBackend()
        self.kw = {"poses": poses, "jobs": jobs, "root": root, "cad": cad, "slicer": slicer,
                   "probe_cap_mm": probe_cap_mm, "probe_mode": probe_mode, "calib_place": calib_place,
                   "budget_rule": budget_rule}
        self.rows: list[dict] = []

    def __call__(self, d):
        row = evaluate_design(d, self.reg, self.cal, self.tasks, self.backend, None, **self.kw)
        self.rows.append(row)
        return (None if row["dfm_status"] == "fail" else row["score"]), row["b3"]
