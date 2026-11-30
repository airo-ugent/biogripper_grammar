# Pre-registration code alignment (2026-10-20)

Dispatch: orchestrator, 2026-10-20 13:20, after the registrar's draft
(`experiments/prereg/prereg-v1-draft.md`, section 13 and section 5 finding 2). Sim-side and
search-side code changes only; no archive, score weight, descriptor bin or protocol default
changed. Branch `worktree-agent-a91a12e848262468a`, not merged.

## 1. Agent arm: DfM failures are replaced

Before: `rounds.run_round` booked a full-DfM failure among the lead's K as free
(`charged=False`) and evaluated nothing in its place, so the agent arm could end below 100
simulated candidates while the blind, MAP-Elites and library runs always reach their budget
(`search/budget.py`).

Now: a selected design that fails the full DfM or the validator at evaluation is replaced by
the next candidate, first from the lead's optional `reserves` in `selection.json` (the lead's
order; `prompts/lead_select.md` says so), then from `rounds.funnel_ranking` (predicted slice
empty, then weak, then filled; quick-DfM pass before unchecked; higher novelty first; ties in
proposal order). Every replacement is listed in `summary.json` `replacements` (replaced id,
replacing id, why, source) and in the replacing row's `lead_reason`; `offered` counts the
designs sent to evaluation. The not-selected rejections are now booked after the loop, so a
replacement is not counted twice. When the survivors run out, the round ends short and the
last entry says `"source": "none left"`. The budget's retry cap still applies.

Tests: `tests/agents/test_rounds.py` (a stub evaluator fails DfM on one selection; reserves
first; the funnel running dry).

## 2. b2 uses the validator's chain length

`descriptors.b2_slenderness` now sums `validate.chain_lengths_mm` (jamming_string
`bead_count * pitch_mm`, fin_ray `length_mm`, dxl_joint the housing pitch, else `pitch_mm`),
the same function as `validate.finger_length_mm`. An eight-bead jamming_string finger now
measures 72 mm, not 9. The width term is unchanged. The funnel's predicted b2 and the
archive's b2 both go through this function.

Re-score (scratch script, nothing written to an archive; bins from `descriptors.yaml`, inner
edges 2, 4, 6, 8):

| Design | Segments | b2 before | b2 after | Bin before | Bin after |
|---|---|---|---|---|---|
| fixture a460bbd39fbb | vertebra | 7.19 | 7.19 | 3 | 3 |
| first finger cfd08e0de7ef | vertebra | 7.19 | 7.19 | 3 | 3 |
| control ee87183ac012 | vertebra | 0.65 | 0.65 | 0 | 0 |

The 40 blind designs of the b3 survey (`experiments/archive/b3-probe-designs-2026-10-19.json`):
25 of 40 change bin, all upwards: 2 to 4 (10), 3 to 4 (7), 1 to 3 (5), 1 to 4 (2), 2 to 3 (1).
Every mover carries a fin_ray or a jamming_string segment.

On 2,000 blind draws (`sample_blind`, seed 1001) 860 change bin; bins before 0: 92, 1: 549,
2: 698, 3: 410, 4: 251; after 0: 0, 1: 125, 2: 655, 3: 575, 4: 645. Bin 0 (b2 under 2) now
holds no blind draw (the control, 0.65, is not one), and bin 4 takes a third of the draws. The edges are a pre-registration item (D5 fixes five bins, not the
edges); this note does not change them. Tests: `tests/search/test_descriptors.py` (the
eight-bead fixture at 72 mm over its width; the vertebra fixture unchanged).

## 3. Protocol record and the arm commands

`protocol.protocol_settings()` now also records `FIXTURE_GEOMETRY`, `PROBE_MODE`,
`PROBE_CAP_MM`, `CLIP_LANES_TO_RIM`, `BUDGET_RULE` and its text (it already had
`MEDIA_GEOMETRY`, `CALIB_PLACE`, `PAD_HELD_RULE`, `PAD_MODEL`, `PAD_FOLD`). Keyword arguments
carry a run's overrides (probe mode, cap, placement, the pad task's model, fold and
dimensions, the budget rule) and are checked; without arguments it returns the defaults.
`runner.evaluate_design` writes it into every row and `sim.json` as `protocol`; the trial
recordings store it with the run's probe settings (`run_protocol` passes them from `calib`).
`search/budget.py` gains `DEFAULT_RULE = "simulated"`.

`biogripper arm blind|map-elites|library` and `biogripper round-eval` take `--probe-mode`,
`--calib-place`, `--pad-model`, `--pad-fold`, `--pad-elem` (and `--probe-cap-mm`) like
`biogripper sim`, through one helper (`tasks.apply_pad_options`, `grammar/cli.py`
`_evaluator`); the evaluator records the arm's budget rule.

`biogripper arm workers --rounds 10 --k 10 --seed 5001` exists now, since plan Task 24 step 5
names it: a thin wrapper (`biogripper/agents/workers_arm.py`) over the agent arm's swarm,
funnel and `run_round`, with the round-1 brief as the directive every round and the K picked
by highest novelty, ties by a permutation from `seed + round`; the rest of the survivors in
that order are the reserves. Rounds go to `experiments/arms/workers/round-<nn>/`, the archive
to `experiments/archive/workers/`, the results to `experiments/arms/workers-results.csv`. The
half-valid escalation has no lead to move to and is only recorded. Open: the workers'
qwen-task worktree names (`round-<nn>-w<ii>`) are the agent rounds' names; stale worktrees from
the agent rounds must be removed before this arm runs.

Tests: `tests/sim/test_protocol.py` (the settings record, overrides and their checks; sim
rows and recordings carry the run's probe settings), `tests/agents/test_workers_arm.py` (the
workers arm in dry run; the arm commands pass the options and the budget rule).

## 4. S2 lane clipping option

`tasks.CLIP_LANES_TO_RIM` (default False; also `lanes(task, clip_to_rim=...)`) shortens each
bowl lane so that every corner of the pad's footprint (`pad_dims`: 50 mm across the lanes,
100 mm along them) stays inside the 12 cm rim radius; a lane with no room is dropped.
`tasks.bowl_lane_report` gives the lane half lengths, the patch cells the pad can sweep and the
farthest pad corner. With the 50 x 100 mm fold, placeholder and twin bowl alike:

| | Lane half lengths at v = 0, +-4, +-8 cm (mm) | Farthest pad corner | Cells swept of 80 |
|---|---|---|---|
| off (default) | 100, 91.7, 60 | 155.9 mm | 80 |
| on | 67.4, 50.9, 8.1 | 120.0 mm | 76 |

The patch keeps its 80 cells (coverage denominator unchanged); with clipping on, 4 cells
can no longer be reached by the pad. Whether the switch is on at the freeze is question 3.
Tests: `tests/sim/test_tasks.py` (every pad corner on every clipped lane within the rim, both
geometries; S1 unchanged).

## 5. experiments/README.md

The folder names follow the code: `archive/team/` (not `agent/`), `archive/map_elites/` and
`arms/map_elites-results.csv` (not `map-elites`), and the folders that exist today (`bricks/`,
`sim/`, `prereg/`, `scout/`, `calibration/`, `dashboard/`, `mass-model/`).

## Orchestrator's note (2026-10-20 13:34)

Merged. The funnel ranking the agent defined for replacements (empty cell first, then weak, then
filled; quick-DfM pass before unchecked; higher novelty first; ties in proposal order) is the
registrar's to confirm in prereg-v1 section 6. The b2 bin edges go to Francis as question 26.
