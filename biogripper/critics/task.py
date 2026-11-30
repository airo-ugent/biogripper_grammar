"""Task critic (plan Task 20 step 5, spec section 6.3): per-pair metrics from the trials and the
composite score, the fitness of the composition archive (D5).

Composite = w_success x success rate + w_quality x quality + w_damage x (1 - damage proxy)
          + w_cost x (1 - cost term) + w_effort x (1 - effort / 10, clipped to [0, 1]).
- success rate, quality, damage proxy, effort: means over pairs of the means over poses;
  damage proxy per trial = min(1, peak force / the pair's force limit); effort per trial = the
  time mean of the summed |actuator force| / max force over the gripper's actuators
  (`sim/backend.py`), so 10 means ten actuators at full force all the time.
- cost term: mean of print time / 4 h, grams / 100 g, inserts / 12 and support fraction / 0.2,
  clipped to [0, 1]; 0.5 (the mean) when the slicer did not run.
Weights: the spec's proposal, in `experiments/prereg/score-weights.yaml` (frozen at prereg-v1;
`load_weights` reads the file and falls back to `WEIGHTS`).
"""

from __future__ import annotations

import pathlib
from dataclasses import dataclass

import numpy as np
import yaml

from biogripper.compiler.cad.base import CompileResult
from biogripper.compiler.slice.slice_sh import SliceResult

WEIGHTS = {"success": 0.50, "quality": 0.15, "damage": 0.15, "cost": 0.10, "effort": 0.10}
COST_REF = {"time_s": 4 * 3600, "grams": 100.0, "inserts": 12, "support_frac": 0.2}
EFFORT_REF = 10.0
WEIGHTS_YAML = pathlib.Path(__file__).resolve().parents[2] / "experiments/prereg/score-weights.yaml"


def load_weights(path: str | pathlib.Path | None = None) -> dict[str, float]:
    p = pathlib.Path(path) if path else WEIGHTS_YAML
    if not p.exists():
        return dict(WEIGHTS)
    w = {k: float(v) for k, v in (yaml.safe_load(p.read_text())["weights"]).items()}
    if set(w) != set(WEIGHTS) or abs(sum(w.values()) - 1.0) > 1e-9:
        raise ValueError(f"{p}: weights must be {sorted(WEIGHTS)} summing to 1, got {w}")
    return w


@dataclass
class TaskMetrics:
    success_rate: float
    quality: float
    damage_proxy: float
    effort: float
    per_task: dict


def metrics_from_trials(trials, tasks) -> TaskMetrics:
    per = {}
    for t in tasks:
        rows = [r for r in trials if r.task_id == t.id]
        if not rows:
            continue
        per[t.id] = {
            "success": float(np.mean([r.success for r in rows])),
            "quality": float(np.mean([r.quality for r in rows])),
            "damage": float(np.mean([min(1.0, r.peak_force_n / t.force_limit_n) for r in rows])),
            "effort": float(np.mean([r.effort for r in rows])),
            "peak_force_n": float(np.max([r.peak_force_n for r in rows])),
            "coverage": (float(np.mean([r.coverage for r in rows])) if rows[0].coverage is not None else None),
            "force_rms_error_n": (float(np.mean([r.force_rms_error_n for r in rows if r.force_rms_error_n is not None]))
                                  if any(r.force_rms_error_n is not None for r in rows) else None),
            "reached": int(sum(r.reached for r in rows)),
            "poses": len(rows),
        }
    if not per:
        return TaskMetrics(0.0, 0.0, 0.0, 0.0, {})

    def agg(k: str) -> float:
        return float(np.mean([p[k] for p in per.values()]))

    return TaskMetrics(agg("success"), agg("quality"), agg("damage"), agg("effort"), per)


def cost_term(slice_res: SliceResult, compile_res: CompileResult) -> float:
    if slice_res.status != "ok":
        return 0.5
    support = (slice_res.support_g / slice_res.grams) if slice_res.grams else 0.0
    return float(np.clip((slice_res.time_s / COST_REF["time_s"] + slice_res.grams / COST_REF["grams"]
                          + compile_res.inserts / COST_REF["inserts"] + support / COST_REF["support_frac"]) / 4, 0, 1))


def composite(m: TaskMetrics, slice_res: SliceResult, compile_res: CompileResult, weights=WEIGHTS) -> float:
    effort = float(np.clip(m.effort / EFFORT_REF, 0, 1))
    return float(weights["success"] * m.success_rate + weights["quality"] * float(np.clip(m.quality, 0, 1))
                 + weights["damage"] * (1 - m.damage_proxy)
                 + weights["cost"] * (1 - cost_term(slice_res, compile_res)) + weights["effort"] * (1 - effort))
