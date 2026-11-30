"""Optional workers-only arm (spec 8.1, plan Task 24 step 5): the agent arm without the lead.

`biogripper arm workers --rounds 10 --k 10 --seed 5001`. Every round: the Qwen designer workers
(`swarm.propose`) on the round-1 brief as their directive (`experiments/brief.md`, the same text
every round), the same funnel (`rounds.run_funnel`), and in place of the lead's selection a
deterministic pick: the K survivors of highest novelty, ties broken by a permutation drawn from
`seed + round`; the remaining survivors in the same order are the reserves that replace a
selected design failing DfM or the validator (`rounds.run_round`). The evaluation, budget and
archive code is the agent arm's (`rounds.run_round`), into `experiments/archive/workers/`;
round folders under `experiments/arms/workers/round-<nn>/`; at the end the arm's results are
copied to `experiments/arms/workers-results.csv`. A thin wrapper: no new search logic.

It runs only after the agent arm's ten rounds (plan Task 24, isolation); the lead never reads
its folders. The escalation rule of the agent arm (fewer than half valid moves proposing to
Opus) has no lead to move to here: it is recorded in each round's `state.json` and not acted on.
"""

from __future__ import annotations

import json
import pathlib
import shutil

import numpy as np

from .rounds import BRIEF, REPO, _rel, run_funnel, run_round
from .swarm import load_proposals, propose, run_many

ARM_ROOT = REPO / "experiments" / "arms" / "workers"
ARCHIVE_ROOT = REPO / "experiments" / "archive" / "workers"
RESULTS = REPO / "experiments" / "arms" / "workers-results.csv"


def novelty_pick(round_dir, k: int, seed: int) -> tuple[list[dict], list[dict]]:
    """(selected, reserves): survivors by novelty, highest first, ties by the seeded permutation."""
    rd = pathlib.Path(round_dir)
    cands = load_proposals(rd / "candidates.json")
    tie = np.random.default_rng(seed).permutation(len(cands))
    order = sorted(range(len(cands)), key=lambda i: (-(cands[i].novelty or 0.0), int(tie[i])))
    entries = [{"design_id": cands[i].design_id,
                "target_cell": json.dumps(cands[i].target_cell) if cands[i].target_cell else "",
                "reason": f"workers-only arm: novelty rank {r + 1} ({cands[i].novelty})"}
               for r, i in enumerate(order)]
    return entries[:k], entries[k:]


def run_workers_arm(rounds: int = 10, k: int = 10, seed: int = 5001, *, workers: int = 8, per_worker: int = 5,
                    evaluate=None, reg=None, library: set[str] | None = None, runner=run_many,
                    root: pathlib.Path = ARM_ROOT, archive_root: pathlib.Path = ARCHIVE_ROOT,
                    brief: pathlib.Path = BRIEF, results: pathlib.Path | None = RESULTS, quick_dfm=None,
                    dry_run: bool = False, start: int = 1) -> list[dict]:
    """Run rounds `start`..`rounds`; returns the round summaries."""
    from biogripper.grammar.bricks import load_registry

    reg = reg if reg is not None else load_registry()
    root, archive_root = pathlib.Path(root), pathlib.Path(archive_root)
    directive = pathlib.Path(brief).read_text()
    out = []
    for n in range(start, rounds + 1):
        rd = root / f"round-{n:02d}"
        rd.mkdir(parents=True, exist_ok=True)
        st = {"round": n, "arm": "workers", "rounds_root": _rel(root), "archive_root": _rel(archive_root),
              "k": k, "workers": workers, "per_worker": per_worker, "proposer": "qwen", "seed": seed + n,
              "directive": f"round-1 brief ({_rel(pathlib.Path(brief))})"}
        (rd / "state.json").write_text(json.dumps(st, indent=2) + "\n")
        (rd / "directive.md").write_text(directive)
        propose(rd, workers, per_worker, reg=reg, library=library, runner=runner)
        run_funnel(rd, reg, library=library, quick_dfm=quick_dfm)
        sel, reserves = novelty_pick(rd, k, seed + n)
        (rd / "selection.json").write_text(json.dumps({"selected": sel, "reserves": reserves}, indent=2) + "\n")
        out.append(run_round(rd, reg, evaluate, k=k, library=library, dry_run=dry_run))
    if results is not None and (root / "agent-results.csv").exists():
        pathlib.Path(results).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / "agent-results.csv", results)
    return out


__all__ = ["ARCHIVE_ROOT", "ARM_ROOT", "RESULTS", "novelty_pick", "run_workers_arm"]
