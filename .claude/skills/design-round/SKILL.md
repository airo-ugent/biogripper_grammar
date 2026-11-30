---
name: design-round
description: "Run one agent design round of the LLM-driven MAP-Elites arm: the Opus lead reads the archive and writes a directive targeting cells, Qwen designer workers (qwen-task runs) propose, the funnel filters with the novelty filter, the lead selects K, the K are compiled, sliced, DfM-checked, readiness-checked and simulated on the UR5e scene, the archive is updated, ranked table out, then stop for the humans. Usage /design-round <round_nr> [--k 10] [--workers 8] [--per-worker 5]"
---
# Design round

Budget: ten rounds, K = 10 simulated per round in cycle 1 (`prereg-v1`). The lead and the
workers see only their own arm's earlier results and archive. No print job is created here.
The orchestrator runs this skill; Qwen must be up (no round while Qwen is stopped for a GPU
job). Code: `biogripper/agents/rounds.py`, `biogripper/agents/swarm.py`; the agent arm's
archive is `experiments/archive/team/`.

1. `uv run biogripper round --n <nn> [--k 10 --workers 8 --per-worker 5]` creates
   `experiments/rounds/round-<nn>/` with `brief.md` (from `experiments/brief.md`),
   `agent-results.csv` (the arm's results so far), the agent arm's archive only
   (`archive.json`: elites per cell, empty and weak (b1, b2) slices; `archive.png`, restricted
   elites marked R), `last-round.json`, `state.json`, and writes and prints
   `directive-prompt.md` (archive grid, gaps, last round, budget, and the escalation note when
   last round's `next_round_proposer` was `opus`). It refuses to run when `experiments/arms/`
   exists.
2. Dispatch `design-lead` (Opus) with `directive-prompt.md`. Save its answer as
   `round-<nn>/directive.md` (directions under `### Direction <n>: <title>` headings with a
   `Target cells:` line; the swarm parses them). Log its tokens (`log_usage`, role
   `design-lead`, model `opus`). If the escalation note was in the prompt, the lead also writes
   `round-<nn>/lead-candidates.json`.
3. `uv run --env-file ~/.config/biogripper/env biogripper swarm propose experiments/rounds/round-<nn> --workers <w> --per-worker <p> [--library grammar/library-v1.yaml] [--mode write|plan] [--time 20m]`:
   one `qwen-task` designer worker per slot through `biogripper/agents/qwen_task.py` (flash-next
   first, `qwen3.8-27b` when flash-next is not served; `--mode write` (default) runs each in a
   qwen-task worktree `round-<nn>-w<ii>` with `biogripper validate`, `compile` and
   `dfm --quick` as its tools), the directions dealt in turn. Outputs: `workers/w<ii>.json`,
   `proposals.json` (schema-checked, provenance forced to agent team, worker, round),
   `escalations.json`, `state.json`. Act on `escalations.json`: kind `schema` (failed its
   schema twice) means the design-lead proposes that worker's share into
   `lead-candidates.json` and you rerun `swarm propose` (or go straight to the funnel);
   kind `unavailable` means ask in `#request` whether Qwen is down. If `state.json` says
   `next_round_proposer: opus` (fewer than half of the requested worker candidates
   validated), `escalation.md` records it and the next `biogripper round` prompt carries it.
   `--fake` is a blind-sampler stand-in for tests only.
4. `uv run biogripper swarm funnel experiments/rounds/round-<nn> [--library ...] [--novelty-min 0.15] [--no-quick-dfm]`:
   invalid (validators, library) -> duplicate (design_id already evaluated by the arm or
   earlier in the round) -> near copy (tree distance under 0.15 to an evaluated design or an
   earlier proposal of the round) -> quick DfM fail (compile, mesh checks, no slicer; about
   10 s per design); predicted b1, b2 and the state of the archive slice on each survivor.
   Writes `funnel.csv` (one row per proposal with the drop reason), `candidates.json`,
   `candidates/<design_id>.json`, `funnel-stats.json`.
5. `uv run biogripper round-select experiments/rounds/round-<nn> [--k 10]` writes and prints
   `select-prompt.md`; dispatch `design-lead` with it; save its answer as
   `round-<nn>/selection.json` (`{"selected": [{design_id, target_cell, reason}]}`), then
   `uv run biogripper round-select experiments/rounds/round-<nn> --check` (exit 1 on unknown,
   repeated or already-evaluated ids, a missing reason, or the wrong count).
6. `uv run biogripper round-eval experiments/rounds/round-<nn> [--library ...] [--jobs 24]`:
   per selected design: validate against the library (a rejection goes to `rejected.csv`,
   free), then `sim.runner.evaluate_design`: compile, slice (slice.sh), DfM, the per-design
   calibration and b3 probe, the protocol on the twelve pairs with the UR5e on the platform,
   the composite score, readiness; archive insertion into `experiments/archive/team/` by the
   same rule as every arm. The budget goes through `search.budget.Budget` (rule `simulated`:
   funnel drops and DfM fails are free). Outputs: `results.csv`, `summary.json` (proposed,
   valid, novel, survivors, selected, simulated, cells filled, QD delta, budget log),
   `archive-after.png`; updates `experiments/rounds/agent-results.csv`, `funnel.csv`, `qd.csv`
   and `designs/`. `--dry-run` swaps the protocol for a toy score: tests only, never a round.
7. Qwen job `results-table` renders the ranked table with the cells, the top three
   rationales and the lead's reasons.
8. Post to `#show-and-tell`: the ranked table, the archive heat map, QD-score, coverage and
   best score after this round. Leave out every render or figure of a design that uses a
   restricted brick (`summary.json` lists `restricted_elites`).
9. Stop. Post in `#request` for Francis: the table, the funnel statistics, the archive change,
   the top three rationales, the rejection and readiness reasons, and the tokens by role. The
   next round starts only on his word in that thread.

Rules: the blind, MAP-Elites and workers-only arms and the library run happen only after
round 10 (plan Task 24), so `experiments/arms/` must not exist while rounds run; never mention
arm results in any prompt (the prompts are checked against the Task 24 audit pattern before
they are written); if a compile fails on a valid design, dispatch `cad-engineer` to fix the
template, never edit the candidate; the simulation runs on the CPUs (a GPU batch only at
night after a human stopped Qwen, and then no round runs); commit the round folder and the
archive after step 9.
