"""Budget accounting of the arms (spec 8.1, prereg question 3) with a stub evaluator."""

import json

import pytest
from typer.testing import CliRunner

from biogripper.grammar.bricks import load_registry
from biogripper.grammar.sampler import sample_blind
from biogripper.search.archive import CompositionArchive
from biogripper.search.map_elites import blind_arm, map_elites


@pytest.fixture(scope="module")
def reg():
    return load_registry()


class Stub:
    """Fails DfM (score None) on every `every`-th call; otherwise a size-based score."""

    def __init__(self, every: int = 2):
        self.every, self.calls = every, 0

    def __call__(self, d):
        self.calls += 1
        if self.every and self.calls % self.every == 0:
            return None, 0.1
        return sum(len(f.segments) for f in d.fingers) / 40.0, 0.2 + 0.1 * len(d.fingers[0].segments)


def _consistent(log, hist):
    assert log.evaluated == len(hist) == log.simulated + log.failed_dfm
    assert log.proposed == log.evaluated + log.failed_validation + log.duplicates
    assert log.charged == sum(h.charged for h in hist)
    assert log.failed_dfm == sum(h.status == "skipped" for h in hist)


def test_blind_default_counts_simulated_and_replaces_dfm_failures(tmp_path, reg):
    hist = blind_arm(Stub(2), 4, 1001, reg, CompositionArchive(tmp_path, reg=reg))
    log = hist.log
    _consistent(log, hist)
    assert log.rule == "simulated" and log.simulated == 4 and log.charged == 4
    assert log.failed_dfm == 3 and log.evaluated == 7 and not log.stopped_at_cap
    assert all(not h.charged for h in hist if h.status == "skipped")


def test_blind_count_rule_reproduces_the_old_budget(tmp_path, reg):
    hist = blind_arm(Stub(2), 4, 1001, reg, CompositionArchive(tmp_path, reg=reg), count_dfm_failures=True)
    log = hist.log
    _consistent(log, hist)
    assert log.rule == "proposed" and log.evaluated == 4 and log.simulated == 2 and log.failed_dfm == 2
    # the same four designs the blind arm evaluated before 2026-10-19 (sample_blind(n, seed))
    assert [h.design.design_id for h in hist] == [d.design_id for d in sample_blind(4, 1001, reg)]


def test_map_elites_both_rules_per_batch(tmp_path, reg):
    hist = map_elites(Stub(3), batches=3, batch_size=2, seed=1, reg=reg, archive=CompositionArchive(tmp_path / "a"))
    _consistent(hist.log, hist)
    assert hist.log.simulated == 6 and hist.log.failed_dfm >= 2
    for b in range(3):   # every batch holds batch_size simulated candidates
        assert sum(h.charged for h in hist if h.batch == b) == 2
    old = map_elites(Stub(3), batches=3, batch_size=2, seed=1, reg=reg, archive=CompositionArchive(tmp_path / "b"),
                     count_dfm_failures=True)
    _consistent(old.log, old)
    assert len(old) == 6 and old.log.evaluated == 6 and old.log.simulated == 4
    assert all(sum(1 for h in old if h.batch == b) == 2 for b in range(3))


def test_retry_cap_stops_a_run_that_only_fails_dfm(tmp_path, reg):
    hist = blind_arm(Stub(1), 2, 1001, reg, CompositionArchive(tmp_path, reg=reg), retry_factor=3)
    log = hist.log
    _consistent(log, hist)
    assert log.stopped_at_cap and log.evaluated == 6 and log.simulated == 0 and log.charged == 0


def test_library_run_seeds_from_elites_on_the_same_path(tmp_path, reg):
    src = CompositionArchive(tmp_path / "src", reg=reg)
    blind_arm(Stub(0), 3, 1001, reg, src)
    seeds = [(d, r["score"], r["b3"]) for d, r in zip(src.elites(), src.elite_rows(), strict=True)]
    hist = map_elites(Stub(2), batches=2, batch_size=2, seed=7001, reg=reg,
                      archive=CompositionArchive(tmp_path / "lib", reg=reg), init=seeds, agent="library")
    _consistent(hist.log, hist)
    assert hist.log.simulated == 4
    assert hist.log.to_dict()["seeded_elites"] == len(seeds)
    assert all(h.design.provenance.agent == "library" and h.design.provenance.parent for h in hist)
    assert not {h.design.design_id for h in hist} & {d.design_id for d, _, _ in seeds}


def test_cli_run_summary_records_the_rule_and_counts(tmp_path):
    from biogripper.cli import app

    out = tmp_path / "bl"
    res = CliRunner().invoke(app, ["arm", "blind", "--n", "3", "--archive", str(out), "--toy"])
    assert res.exit_code == 0, res.output
    s = json.loads((out / "run-summary.json").read_text())
    b = s["budget"]
    assert b["rule"] == "simulated" and "spec 8.1" in b["rule_text"]
    assert {"proposed", "failed_validation", "failed_dfm", "simulated"} <= b.keys() and b["simulated"] == 3
    res = CliRunner().invoke(app, ["arm", "blind", "--n", "3", "--archive", str(tmp_path / "c"), "--toy",
                                   "--count-dfm-failures"])
    assert res.exit_code == 0 and json.loads((tmp_path / "c" / "run-summary.json").read_text())["budget"]["rule"] == "proposed"


def test_funnel_rejections_are_free(reg, tmp_path):
    """The agent arm's funnel drops (plan Task 21) are booked as free rejections: they count as
    proposed, never as charged, and keep their kind."""
    from biogripper.search.budget import Budget

    arc = CompositionArchive(tmp_path / "a", reg=reg)
    b = Budget(Stub(every=0), arc, 2)
    for kind in ("validation", "duplicate", "near_copy", "near_copy", "quick_dfm", "not_selected"):
        b.reject(kind)
    for d in sample_blind(2, 11, reg):
        b.offer(d, 1)
    log = b.log.to_dict()
    assert log["proposed"] == 8 and log["charged"] == 2 and log["simulated"] == 2
    assert log["failed_validation"] == 1 and log["duplicates"] == 1
    assert log["rejected_near_copy"] == 2 and log["rejected_quick_dfm"] == 1 and log["rejected_not_selected"] == 1
