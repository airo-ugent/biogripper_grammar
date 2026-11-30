"""Design rounds end to end in dry run with the fake proposer (plan Task 21); no Qwen, no MuJoCo."""

import csv
import json
import pathlib

import pytest
from typer.testing import CliRunner

from biogripper.agents.rounds import (
    FORBIDDEN,
    DryRunEvaluator,
    IsolationError,
    check_isolation,
    funnel_ranking,
    new_round,
    read_selection,
    run_funnel,
    run_round,
    select_prompt,
)
from biogripper.agents.swarm import fake_runner, load_proposals, propose
from biogripper.grammar.bricks import load_registry
from tests.agents.test_swarm import DIRECTIVE


@pytest.fixture(scope="module")
def reg():
    return load_registry()


def _select(rd, k):
    cands = load_proposals(rd / "candidates.json")
    sel = [{"design_id": p.design_id, "target_cell": "(1, 2, *)", "reason": f"fills slice {p.predicted['cell_b2']}"}
           for p in cands[:k]]
    (rd / "selection.json").write_text(json.dumps({"selected": sel}))
    return sel


def _one_round(tmp_path, reg, n, k=3, seed=0):
    rd = new_round(n, tmp_path / "rounds", archive_root=tmp_path / "archive" / "team", k=k, workers=3, per_worker=3)
    (rd / "directive.md").write_text(DIRECTIVE)
    propose(rd, 3, 3, reg=reg, runner=fake_runner(reg, 3, seed=seed))
    run_funnel(rd, reg, quick_dfm=lambda d: "pass")
    select_prompt(rd)
    _select(rd, k)
    return rd, run_round(rd, reg, dry_run=True)


def test_full_round_dry_run(tmp_path, reg, usage_file):
    rd, s = _one_round(tmp_path, reg, 1)
    assert s["proposed"] == 9 and s["selected"] == 3 and s["simulated"] == 3 and s["charged"] == 3
    assert s["cells_filled"] >= 1 and s["qd_delta"] > 0 and s["coverage_after"] > 0
    assert s["budget"]["rule"] == "simulated" and s["budget"]["proposed"] == s["survivors"]
    assert s["budget"].get("rejected_not_selected") == s["survivors"] - 3
    for f in ("brief.md", "agent-results.csv", "archive.json", "archive.png", "directive-prompt.md", "proposals.json",
              "funnel.csv", "candidates.json", "funnel-stats.json", "select-prompt.md", "results.csv",
              "summary.json", "archive-after.png"):
        assert (rd / f).exists(), f
    rows = list(csv.DictReader((rd / "results.csv").open()))
    assert len(rows) == 3 and all(r["lead_reason"] and r["rationale"] and r["worker"] for r in rows)
    root = tmp_path / "rounds"
    assert len(list(csv.DictReader((root / "agent-results.csv").open()))) == 3
    assert [r["round"] for r in csv.DictReader((root / "qd.csv").open())] == ["1"]
    assert next(iter(csv.DictReader((root / "funnel.csv").open())))["selected"] == "3"
    assert (tmp_path / "archive" / "team" / "archive.parquet").exists()
    # round 2: the same fake proposals are now duplicates of evaluated designs, the archive carries over
    rd2 = new_round(2, root, archive_root=tmp_path / "archive" / "team", k=3)
    assert "round 1: 3 simulated" in (rd2 / "directive-prompt.md").read_text()
    (rd2 / "directive.md").write_text(DIRECTIVE)
    propose(rd2, 3, 3, reg=reg, runner=fake_runner(reg, 3, seed=0))
    _, stats = run_funnel(rd2, reg)
    assert stats["duplicate"] >= 3
    reasons = [r for r in csv.DictReader((rd2 / "funnel.csv").open()) if r["drop"] == "duplicate"]
    assert any("already evaluated by the arm" in r["reason"] for r in reasons)


class _FailOne(DryRunEvaluator):
    """Dry run that fails the full DfM on the given design ids (score None, no trials)."""

    def __init__(self, reg, fail):
        super().__init__(reg)
        self.fail = set(fail)

    def __call__(self, d):
        if d.design_id in self.fail:
            self.rows.append({"design_id": d.design_id, "dfm_status": "fail", "readiness": "fail",
                              "skip_reason": "dfm fail (stub)", "readiness_failing": ""})
            return None, 0.0
        return super().__call__(d)


def _prepared_round(tmp_path, reg, k=3, per=4):
    rd = new_round(1, tmp_path / "rounds", archive_root=tmp_path / "archive" / "team", k=k, workers=3, per_worker=per)
    (rd / "directive.md").write_text(DIRECTIVE)
    propose(rd, 3, per, reg=reg, runner=fake_runner(reg, per, seed=0))
    run_funnel(rd, reg, quick_dfm=lambda d: "pass")
    return rd


def test_dfm_fail_among_the_selection_is_replaced_from_the_funnel_ranking(tmp_path, reg, usage_file):
    rd = _prepared_round(tmp_path, reg)
    sel = _select(rd, 3)
    cands = load_proposals(rd / "candidates.json")
    assert len(cands) > 3
    failed = sel[1]["design_id"]
    s = run_round(rd, reg, _FailOne(reg, [failed]))
    ranked = [p.design_id for p in funnel_ranking(cands) if p.design_id not in {e["design_id"] for e in sel}]
    assert s["selected"] == 3 and s["simulated"] == 3 and s["charged"] == 3
    assert s["dfm_fail_at_eval"] == 1 and s["offered"] == 4
    assert s["replacements"] == [{"replaced": failed, "by": ranked[0], "why": "dfm_fail", "source": "funnel_rank"}]
    assert s["budget"]["rejected_not_selected"] == len(cands) - 4
    rows = {r["design_id"]: r for r in csv.DictReader((rd / "results.csv").open())}
    assert rows[failed]["archive_status"] == "skipped"
    assert rows[ranked[0]]["lead_reason"].startswith(f"replacement 1 for {failed} (dfm_fail)")


def test_replacement_takes_the_leads_reserves_first(tmp_path, reg, usage_file):
    rd = _prepared_round(tmp_path, reg)
    cands = load_proposals(rd / "candidates.json")
    sel = [{"design_id": p.design_id, "reason": "r"} for p in cands[:3]]
    reserve = cands[-1].design_id
    (rd / "selection.json").write_text(json.dumps({"selected": sel, "reserves": [
        {"design_id": sel[0]["design_id"], "reason": "already selected, skipped"},
        {"design_id": reserve, "reason": "next best for slice 2"}]}))
    s = run_round(rd, reg, _FailOne(reg, [sel[0]["design_id"], reserve]))
    assert s["replacements"][0] == {"replaced": sel[0]["design_id"], "by": reserve, "why": "dfm_fail",
                                    "source": "reserve"}
    assert s["replacements"][1]["replaced"] == reserve and s["replacements"][1]["source"] == "funnel_rank"
    assert s["simulated"] == 3 and s["dfm_fail_at_eval"] == 2


def test_replacement_stops_when_the_funnel_runs_dry(tmp_path, reg, usage_file):
    rd = _prepared_round(tmp_path, reg)
    cands = load_proposals(rd / "candidates.json")
    _select(rd, 3)
    s = run_round(rd, reg, _FailOne(reg, [p.design_id for p in cands]))
    assert s["simulated"] == 0 and s["dfm_fail_at_eval"] == len(cands)
    assert s["replacements"][-1] == {"replaced": s["replacements"][-1]["replaced"], "by": None,
                                     "why": "dfm_fail", "source": "none left"}


def test_selection_checks(tmp_path, reg, usage_file):
    rd = new_round(1, tmp_path / "rounds", archive_root=tmp_path / "archive" / "team", k=2)
    (rd / "directive.md").write_text(DIRECTIVE)
    propose(rd, 2, 2, reg=reg, runner=fake_runner(reg, 2))
    run_funnel(rd, reg)
    cands = load_proposals(rd / "candidates.json")
    bad = [{"design_id": "000000000000", "reason": "x"}, {"design_id": cands[0].design_id, "reason": ""},
           {"design_id": cands[0].design_id, "reason": "again"}]
    (rd / "selected.json").write_text(json.dumps(bad))   # the alternative file name is read too
    _, errors, _ = read_selection(rd)
    text = " ".join(errors)
    assert "not a funnel candidate" in text and "no reason" in text and "selected twice" in text and "K is 2" in text
    with pytest.raises(ValueError, match="selection rejected"):
        run_round(rd, reg, dry_run=True)


def test_isolation(tmp_path, reg, usage_file):
    rd, _ = _one_round(tmp_path, reg, 1)
    for name in ("directive-prompt.md", "select-prompt.md"):
        text = (rd / name).read_text()
        assert not FORBIDDEN.search(text), name
        assert "experiments/arms" not in text and "archive/blind" not in text
    for p in rd.rglob("*"):                     # the Task 24 audit over the whole round folder
        if p.is_file() and p.suffix in (".md", ".json", ".csv"):
            assert not FORBIDDEN.search(p.read_text()), p
    with pytest.raises(IsolationError):
        check_isolation("see experiments/arms/blind-results.csv", "test")
    (tmp_path / "arms").mkdir()                 # an arm folder before round 10 stops the round
    with pytest.raises(IsolationError):
        new_round(2, tmp_path / "rounds", archive_root=tmp_path / "archive" / "team")
    with pytest.raises(IsolationError):
        new_round(2, tmp_path / "rounds2", archive_root=tmp_path / "archive" / "blind")


def test_cli_round(tmp_path, monkeypatch, usage_file):
    from biogripper.cli import app

    r = CliRunner()
    root, arc = tmp_path / "rounds", tmp_path / "archive" / "team"
    out = r.invoke(app, ["round", "--n", "1", "--root", str(root), "--archive", str(arc), "--k", "2"])
    assert out.exit_code == 0, out.output
    rd = root / "round-01"
    assert "directive.md" in out.output
    (rd / "directive.md").write_text(DIRECTIVE)
    out = r.invoke(app, ["swarm", "propose", str(rd), "--workers", "2", "--per-worker", "2", "--fake"])
    assert out.exit_code == 0, out.output
    out = r.invoke(app, ["swarm", "funnel", str(rd), "--no-quick-dfm"])
    assert out.exit_code == 0, out.output
    out = r.invoke(app, ["round-select", str(rd)])
    assert out.exit_code == 0 and "selection.json" in out.output
    assert r.invoke(app, ["round-select", str(rd), "--check"]).exit_code == 1
    _select(rd, 2)
    assert r.invoke(app, ["round-select", str(rd), "--check"]).exit_code == 0
    out = r.invoke(app, ["round-eval", str(rd), "--dry-run"])
    assert out.exit_code == 0, out.output
    assert json.loads((rd / "summary.json").read_text())["simulated"] == 2
    assert pathlib.Path(arc / "heatmap.png").exists()
