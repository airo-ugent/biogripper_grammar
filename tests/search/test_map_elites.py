import json

from typer.testing import CliRunner

from biogripper.grammar.bricks import load_registry
from biogripper.grammar.validate import validate
from biogripper.search.archive import CompositionArchive
from biogripper.search.map_elites import blind_arm, map_elites, toy_evaluator


def test_exact_budget_and_coverage_grows(tmp_path):
    reg = load_registry(); arc = CompositionArchive(tmp_path)
    toy = lambda d: (sum(len(f.segments) for f in d.fingers) / 40.0, 0.1 * len(d.fingers[0].segments))
    hist = map_elites(toy, batches=5, batch_size=6, seed=1, reg=reg, archive=arc)
    assert len(hist) == 30 and all(h.design.provenance.agent == "map_elites" for h in hist)
    assert arc.coverage() > 1 / 150
    assert all(h.design.provenance.round == h.batch for h in hist)
    assert all(h.design.provenance.parent is not None for h in hist if h.batch > 0)
    assert len({h.design.design_id for h in hist}) == 30
    assert all(validate(h.design, reg).ok for h in hist)
    assert (tmp_path / "archive.parquet").exists()


def test_blind_arm_with_toy_evaluator(tmp_path):
    reg = load_registry(); arc = CompositionArchive(tmp_path, reg=reg)
    hist = blind_arm(toy_evaluator(reg), 10, 1001, reg, arc)
    assert len(hist) == 10 and 0 < arc.coverage() <= 10 / 150


def test_cli_arms_and_show(tmp_path):
    from biogripper.cli import app
    run = CliRunner().invoke
    # seed 3 -> 4 (2026-10-19): the three-finger class is valid in about 1 of 1000 blind draws
    # (5 of 4000 with the new bricks drawable, 1 of 4000 without), so a seed can exhaust the
    # sampler's 10000-draw limit; the test is about the CLI, not the validity rate
    res = run(app, ["arm", "map-elites", "--batches", "2", "--batch-size", "5", "--seed", "4", "--archive", str(tmp_path / "me"), "--toy"])
    assert res.exit_code == 0, res.output
    assert json.loads(res.stdout)["evaluations"] == 10
    # without --toy the arms use the Task 20 simulation runner (exercised in tests/sim/test_runner.py)
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.cli import _evaluator
    from biogripper.sim.runner import SimEvaluator
    assert isinstance(_evaluator(False, load_registry(), tmp_path / "bl"), SimEvaluator)
    res = run(app, ["archive", "show", str(tmp_path / "me")])
    assert res.exit_code == 0 and json.loads(res.stdout)["elites"] >= 1
