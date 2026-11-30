# Scouting batches

Plan Task 16; run by the orchestrator through `/scout-bricks` with the brick-curator.

| Path | Holds |
|---|---|
| `brief-template.md` | the brief skeleton; `biogripper scout brief --batch <n>` copies it to `brief-<nn>.md` |
| `brief-<nn>.md` | the curator's brief: classes, criteria, yield target, the seeds as a ```yaml block |
| `batch-<nn>/bricks.json` | the slim library view given to the workers: bricks with biology, parameter ranges and source cards (id and name) |
| `batch-<nn>/bricks-full.json` | the same bricks plus every card row (id, name, organism, status), for the curator; workers do not read it |
| `batch-<nn>/hits/<seed>.json`, `hits/<seed>/<k>.txt` | plan mode: the seed's search hits and pre-fetched open-access texts |
| `batch-<nn>/raw/<seed>.json` | each worker's output, validated against `biogripper/agents/schemas/scout_worker.json` |
| `batch-<nn>/cards/<id>.json` | one card per mechanism, `blk_<slug>` ids, provenance (seed, query, batch) |
| `batch-<nn>/escalations.csv` | seeds whose output failed the schema twice (to Opus) or that could not run |
| `batch-<nn>/dropped.csv` | cards dropped by `scout verify`: the unresolved reference, or the card it duplicates |
| `batch-<nn>/ranked.csv` | `scout rank`: score and its parts per verified card |
| `batch-<nn>/run.json` | seeds run, cards, escalations, wall-clock |

Commands, in order:

```
uv run biogripper scout brief --batch <n>                       # template, then the seed check
uv run biogripper scout run --brief experiments/scout/brief-<nn>.md --batch <n> --workers 16
uv run biogripper scout verify --batch <n>
uv run biogripper scout rank --batch <n>
uv run biogripper scout promote --batch <n>                     # after the curator's decisions file
uv run biogripper scout publish --batch 0 --status promoted     # batch 0 only: no decisions
uv run biogripper scout verify --blocks                         # index entries without a card file
```

Worker modes. `--mode plan` (default) runs read-only `qwen-task` workers: a read-only run has
no shell and its `web_fetch` is declined, so the launcher searches the seed's source, fetches
open-access full text for the first three hits that have one (`--prefetch`), and the worker
reads both with `read_file`. `--mode write` gives the worker the shell tools
`biogripper scout search|fetch|bricks` in a private worktree; it can run any command, so it
is opt-in for a person watching one seed and never used in an unattended batch
(`docs/decisions/2026-10-14-scout-workers-read-only.md`). `run` skips seeds whose raw output already validates (`--rerun`
forces them), so an interrupted batch resumes.

Keys: `OPENALEX_API_KEY` and `S2_API_KEY` are used when set; without them OpenAlex runs at
one request per second (with `OPENALEX_MAILTO`, if set, for the polite pool) and Semantic
Scholar at one per second unauthenticated. arXiv runs at one request per three seconds. The
limits hold across processes. The cache is `state/scout-cache/` (git-ignored).

Every `qwen-task` run writes one row to `experiments/usage.csv` (role `scout-worker`, phase
`scout-batch-<nn>` unless `BIOGRIPPER_PHASE` is set); qwen-task reports no tokens.
