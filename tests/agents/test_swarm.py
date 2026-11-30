"""Designer swarm and funnel (plan Task 21) with the fake proposer; no Qwen."""

import json
import pathlib

import pytest

from biogripper.agents.swarm import (
    SCHEMA,
    Proposal,
    fake_runner,
    funnel,
    parse_directions,
    propose,
    tree_distance,
    worker_schema,
)
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.sampler import sample_blind
from biogripper.grammar.schema import Design

FIX = json.loads(pathlib.Path("tests/fixtures/vertebral_3finger.json").read_text())
DIRECTIVE = """## What worked and what failed
Nothing yet; first round.

### Direction 1: slender vertebral fingers
Target cells: (1, 3, *), (2, 4, *)
Biology: brittle-star arm.

### Direction 2: passive finger sets on the Robotiq
Target cells: (0, 2, *)
Biology: fin ray effect.

## Constraints
Validators as in the brief.
"""


@pytest.fixture(scope="module")
def reg():
    return load_registry()


def test_schema_file_is_generated():
    assert json.loads(SCHEMA.read_text()) == worker_schema()


def test_parse_directions_keeps_cells_and_drops_trailing_sections():
    ds = parse_directions(DIRECTIVE)
    assert [d["cells"] for d in ds] == ["(1, 3, *), (2, 4, *)", "(0, 2, *)"]
    assert "Constraints" not in ds[1]["text"]
    assert parse_directions("free text, no headings")[0]["cells"] == "any"


def test_tree_distance(reg):
    d = Design.model_validate(FIX)
    near = Design.model_validate(FIX)
    near.fingers[0].segments[0].params["pitch_mm"] = 13.0
    swap = Design.model_validate(FIX)
    for f in swap.fingers[:2]:
        for s in f.segments:
            s.type, s.params = "flexure", {"pitch_mm": s.params["pitch_mm"]}
    assert tree_distance(d, d, reg) == 0.0
    assert 0.0 < tree_distance(d, near, reg) < 0.01
    assert tree_distance(d, swap, reg) > 0.15
    assert tree_distance(d, swap, reg) == tree_distance(swap, d, reg)
    two = Design.model_validate(FIX)
    two.fingers = two.fingers[:2]          # one finger fewer: its nodes are inserts
    assert 0.15 < tree_distance(d, two, reg) <= 1.0


def test_funnel_reasons(reg):
    a, b, c = sample_blind(3, 11, reg)
    near = a.model_copy(deep=True)
    seg = near.fingers[0].segments[0]
    seg.params["pitch_mm"] = float(seg.params.get("pitch_mm", 10)) + 0.01
    ev = sample_blind(1, 99, reg)[0]
    props = [Proposal(a, "r", "w00", True), Proposal(a, "r", "w01", True),           # dup in round
             Proposal(near, "r", "w02", True),                                         # near copy of a
             Proposal(None, "r", "w03", False, ["schema: bad"]),                       # invalid
             Proposal(ev, "r", "w04", True),                                           # evaluated before
             Proposal(b, "r", "w05", True), Proposal(c, "r", "w06", True)]
    fail_id = b.design_id
    survivors, stats = funnel(props, [ev], reg, novelty_min=0.15,
                              quick_dfm=lambda d: ("fail", "wall 0.5 mm") if d.design_id == fail_id else "pass")
    assert stats == {"proposed": 7, "invalid": 1, "duplicate": 2, "near_copy": 1, "dfm_fail": 1, "survivors": 2}
    drops = {p.worker: (p.drop, p.drop_reason) for p in props}
    assert drops["w01"][0] == "duplicate" and "earlier in this round" in drops["w01"][1]
    assert drops["w04"][0] == "duplicate" and "already evaluated" in drops["w04"][1]
    assert drops["w02"][0] == "near_copy" and a.design_id in drops["w02"][1]
    assert drops["w03"] == ("invalid", "schema: bad")
    assert drops["w05"][0] == "dfm_fail" and "wall 0.5 mm" in drops["w05"][1]
    assert [p.worker for p in survivors] == ["w00", "w06"]
    s = survivors[0]
    assert s.predicted["b1"] in range(6) and s.predicted["b2"] > 0 and s.novelty >= 0.15


def _round(tmp_path, n=1):
    from biogripper.agents.rounds import new_round

    rd = new_round(n, tmp_path / "rounds", archive_root=tmp_path / "archive" / "team")
    (rd / "directive.md").write_text(DIRECTIVE)
    return rd


def test_propose_schema_escalation(tmp_path, reg, usage_file):
    rd = _round(tmp_path)
    props = propose(rd, 3, 2, reg=reg, runner=fake_runner(reg, 2, schema_fail={1}))
    esc = json.loads((rd / "escalations.json").read_text())
    assert [(e["worker"], e["kind"]) for e in esc] == [("w01", "schema")]
    assert "Opus" in esc[0]["action"]
    st = json.loads((rd / "state.json").read_text())
    assert len(props) == 4 and st["propose"]["valid"] == 4 and st["propose"]["requested"] == 6
    assert st["next_round_proposer"] == "qwen" and not (rd / "escalation.md").exists()
    assert {p.design.provenance.agent for p in props} == {"team"}
    assert {p.design.provenance.worker for p in props} == {"w00", "w02"}
    assert (rd / "workers" / "w00.json").exists() and (rd / "proposals.json").exists()


def test_propose_half_rule_moves_next_round_to_opus(tmp_path, reg, usage_file):
    from biogripper.agents.rounds import new_round

    rd = _round(tmp_path)
    propose(rd, 2, 3, reg=reg, runner=fake_runner(reg, 3, invalid_every=2))   # 3 of 6 invalid: half is enough
    assert json.loads((rd / "state.json").read_text())["next_round_proposer"] == "qwen"
    propose(rd, 2, 3, reg=reg, runner=fake_runner(reg, 3, invalid_every=1))   # all invalid
    st = json.loads((rd / "state.json").read_text())
    assert st["propose"]["valid"] == 0 and st["next_round_proposer"] == "opus"
    assert (rd / "escalation.md").exists()
    rd2 = new_round(2, tmp_path / "rounds", archive_root=tmp_path / "archive" / "team")
    assert json.loads((rd2 / "state.json").read_text())["proposer"] == "opus"
    assert "lead-candidates.json" in (rd2 / "directive-prompt.md").read_text()


def test_unavailable_workers_are_not_a_design_failure(tmp_path, reg, usage_file):
    rd = _round(tmp_path)
    propose(rd, 2, 2, reg=reg, runner=fake_runner(reg, 2, unavailable={0, 1}))
    st = json.loads((rd / "state.json").read_text())
    assert st["next_round_proposer"] == "qwen" and st.get("qwen_down") is True
    esc = json.loads((rd / "escalations.json").read_text())
    assert all("#request" in e["action"] for e in esc)


def test_lead_candidates_join_as_opus_lead(tmp_path, reg, usage_file):
    rd = _round(tmp_path)
    d = sample_blind(1, 5, reg)[0].model_dump(mode="json")
    d.pop("provenance")
    (rd / "lead-candidates.json").write_text(json.dumps({"candidates": [
        {"design": d, "rationale": "lead proposal under the escalation rule", "target_cell": {"b1": 1}}]}))
    props = propose(rd, 1, 1, reg=reg, runner=fake_runner(reg, 1))
    lead = [p for p in props if p.worker == "opus-lead"]
    assert len(lead) == 1 and lead[0].valid and lead[0].design.provenance.worker == "opus-lead"
