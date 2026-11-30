from types import SimpleNamespace

from biogripper.compiler.cad.base import CompileResult
from biogripper.compiler.slice.slice_sh import SliceResult
from biogripper.critics.task import (
    WEIGHTS,
    TaskMetrics,
    composite,
    load_weights,
    metrics_from_trials,
)


def test_weights_sum_to_one_and_perfect_design_scores_near_one():
    assert abs(sum(WEIGHTS.values()) - 1.0) < 1e-9
    m = TaskMetrics(success_rate=1.0, quality=1.0, damage_proxy=0.0, effort=0.0, per_task={})
    assert composite(m, SliceResult("ok", time_s=0, grams=0), CompileResult("x", parts=[], inserts=0)) > 0.95


def test_slicer_unavailable_gets_mean_cost():
    m = TaskMetrics(success_rate=0.5, quality=0.5, damage_proxy=0.5, effort=0.5, per_task={})
    a = composite(m, SliceResult("unavailable"), CompileResult("x", parts=[], inserts=0))
    b = composite(m, SliceResult("ok", time_s=4 * 3600, grams=100), CompileResult("x", parts=[], inserts=12))
    assert abs(a - b) < 0.2


def test_prereg_file_matches_the_proposal():
    assert load_weights() == WEIGHTS


def test_metrics_and_score_from_synthetic_trials():
    tasks = [SimpleNamespace(id="S1", force_limit_n=20.0), SimpleNamespace(id="I1", force_limit_n=30.0)]

    def tr(tid, ok, q, peak, eff, cov=None):
        return SimpleNamespace(task_id=tid, success=ok, quality=q, peak_force_n=peak, effort=eff, coverage=cov,
                               force_rms_error_n=0.3 if cov is not None else None, reached=True)

    trials = [tr("S1", True, 0.95, 6.0, 1.0, 0.95), tr("S1", False, 0.5, 40.0, 1.0, 0.5),
              tr("I1", True, 0.4, 15.0, 2.0), tr("I1", True, 0.6, 15.0, 2.0)]
    m = metrics_from_trials(trials, tasks)
    assert m.success_rate == (0.5 + 1.0) / 2
    assert abs(m.quality - (0.725 + 0.5) / 2) < 1e-12
    assert abs(m.damage_proxy - ((0.3 + 1.0) / 2 + 0.5) / 2) < 1e-12      # capped at 1 per trial
    assert m.effort == 1.5 and m.per_task["S1"]["coverage"] == 0.725
    s = composite(m, SliceResult("unavailable"), CompileResult("x"))
    expect = 0.5 * 0.75 + 0.15 * 0.6125 + 0.15 * (1 - 0.575) + 0.10 * 0.5 + 0.10 * (1 - 0.15)
    assert abs(s - expect) < 1e-12
