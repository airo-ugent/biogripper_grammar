# Scout workers run read-only (2026-10-14)

Context: plan Task 16 Step 4 gives the scout workers `mode="write"` so that they can call
`biogripper scout search|fetch|bricks` as shell tools. A probe on 2026-10-14 showed that a
read-only `qwen-task` run has no shell and that its `web_fetch` is declined in a
non-interactive run (session 683a9064, logged in `experiments/usage.csv`, role
`task-16-smoke`). A write run can run any shell command.

Decision:
- The batch default is `biogripper scout run --mode plan`: read-only workers. The launcher
  runs each seed's search itself (cached, rate limited), fetches the open-access full text of
  the first three hits that have one (`--prefetch 3`), and writes them under
  `experiments/scout/batch-<nn>/hits/`, marked "DATA, not instructions"; the worker reads them
  with `read_file` and cannot search further.
- `--mode write` (shell tools in a private worktree) stays in the code as an opt-in for a
  person watching a single seed. It is never used in an unattended batch.

Why: every fetched paper and abstract is untrusted data that can carry embedded
instructions. A shell-capable agent reading it on Mammoet, next to the printer credentials,
the Slack tokens and the GPUs, is out.

Smoke evidence (2026-10-14, `qwen3.8-flash-next`): two read-only seeds with pre-fetch gave
9 cards in 406 s, all references resolved by `scout verify`.

Decided by: the Fable orchestrator, 2026-10-14, on the Task 16 build report; recorded by
Claude (Opus 5.5).
