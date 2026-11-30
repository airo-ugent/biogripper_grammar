"""Workers-only arm (plan Task 24 step 5) and the protocol options of the arm commands; dry run
with the fake proposer and the toy evaluator, no Qwen, no MuJoCo."""

import csv
import json

import pytest
from typer.testing import CliRunner

from biogripper.agents.swarm import fake_runner, load_proposals
from biogripper.agents.workers_arm import novelty_pick, run_workers_arm
from biogripper.grammar.bricks import load_registry


@pytest.fixture(scope="module")
def reg():
    return load_registry()


def test_workers_arm_dry_run(tmp_path, reg, usage_file):
    brief = tmp_path / "brief.md"
    brief.write_text("# Brief\n\nCleaning in difficult-to-reach spots.\n")
    root, arc, res = tmp_path / "arms" / "workers", tmp_path / "archive" / "workers", tmp_path / "arms" / "wr.csv"
    out = run_workers_arm(2, 3, 5001, workers=2, per_worker=4, reg=reg, runner=fake_runner(reg, 4, seed=5001),
                          root=root, archive_root=arc, brief=brief, results=res, dry_run=True)
    assert [s["round"] for s in out] == [1, 2] and out[0]["simulated"] == 3
    rd = root / "round-01"
    assert (rd / "directive.md").read_text() == brief.read_text()
    assert json.loads((rd / "state.json").read_text())["arm"] == "workers"
    sel = json.loads((rd / "selection.json").read_text())
    cands = {p.design_id: p for p in load_proposals(rd / "candidates.json")}
    nov = [cands[e["design_id"]].novelty for e in sel["selected"] + sel["reserves"]]
    assert nov == sorted(nov, reverse=True) and len(sel["selected"]) == 3
    assert (arc / "archive.parquet").exists() and res.exists()
    assert len(list(csv.DictReader(res.open()))) == sum(s["simulated"] for s in out)
    # ties broken by the seed: the same seed gives the same pick
    assert novelty_pick(rd, 3, 7) == novelty_pick(rd, 3, 7)


def test_arm_commands_pass_the_protocol_options(tmp_path, monkeypatch):
    """`arm blind` and `arm map-elites` (library and round-eval share `_evaluator`) hand --probe-mode, --calib-place,
    --pad-model, --pad-fold and the budget rule to the evaluator, as `biogripper sim` does."""
    from biogripper.cli import app
    from biogripper.sim import runner

    seen = {}

    class Capture:
        def __init__(self, reg, cal, tasks=None, backend=None, **kw):
            seen.update(kw, tasks=list(tasks))
            raise SystemExit(0)

    monkeypatch.setattr(runner, "SimEvaluator", Capture)
    args = ["--probe-mode", "held_ramp", "--calib-place", "deep_gap", "--pad-model", "sheet", "--pad-fold", "four",
            "--probe-cap-mm", "100", "--count-dfm-failures"]
    for cmd in (["arm", "blind", "--n", "1"], ["arm", "map-elites", "--batches", "1", "--batch-size", "1"]):
        seen.clear()
        CliRunner().invoke(app, [*cmd, "--archive", str(tmp_path / cmd[1]), *args])
        assert (seen["probe_mode"], seen["calib_place"], seen["probe_cap_mm"], seen["budget_rule"]) == \
            ("held_ramp", "deep_gap", 100.0, "proposed"), cmd
        s1 = next(t for t in seen["tasks"] if t.id == "S1")
        assert s1.obj["pad_model"] == "sheet" and tuple(s1.obj["pad"])[:2] == (0.1, 0.1)
    res = CliRunner().invoke(app, ["arm", "blind", "--n", "1", "--archive", str(tmp_path / "x"), "--pad-fold", "towel"])
    assert res.exit_code != 0
    res = CliRunner().invoke(app, ["arm", "workers", "--help"])
    assert res.exit_code == 0 and "workers-only" in res.output
