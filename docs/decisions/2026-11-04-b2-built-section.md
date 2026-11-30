# 2026-11-04: b2 reads the built section, edges re-pinned

Implemented by the sim-engineer (Opus) on the orchestrator's dispatch of 2026-11-04, for item 30
of `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md` (decided by the silence rule).
Evidence: `docs/decisions/2026-10-26-finray-dxl-archive-rerun.md` section 2, "What-if on the
seed-1001 blind stream", third row. Branch `sim-v3-silence`, written 2026-11-04 09:06 CET. CPU
only, no Qwen. A later answer from Francis on item 30 replaces this entry before `prereg-v1`;
after it, an amendment file.

## What changed

- `biogripper/search/descriptors.py`: `b2_slenderness` takes each segment's width from the new
  `b2_width_mm(kind, p, reg)`, which is `effective.built_section_mm(kind, p, reg)[0]` on the
  effective parameters of `effective.segment_params` (taper, the log_spiral `index`), and falls
  back to `validate.segment_section_mm` where a template gives no width. Until today the width
  was `validate.segment_section_mm` on `with_defaults` (fin_ray `base_mm`, dxl_joint the servo
  body, log_spiral `start_mm` at every index). The length (`validate.chain_lengths_mm`) and the
  "distal half" rule are unchanged. The funnel's predicted b2 and the archive's b2 go through the
  same function, so both move together.
- `experiments/archive/descriptors.yaml` `b2.edges`: 4.82, 5.94, 7.42, 9.64 to **5.57, 6.66,
  7.92, 9.97** (`scripts/b2_rebin.py`, the 20/40/60/80 % quantiles of the 2,000-draw blind
  sample at seed 1001, rounded to 0.01); the comment records the previous edges; the range [2, 29]
  stays (sample span now 3.13 to 28.15).
- `experiments/bricks/bench.yaml`: not touched by this item.

## Numbers on the seed-1001 blind stream (2,000 draws)

| Quantity | Value |
|---|---|
| design_ids changed | 0 (sha256 over the 2,000 ids, first 16 hex, `bc2204556d9c4997` before and after) |
| b2 values changed | 1,079 (1,023 up, 56 down; ratio 0.905 to 1.908) |
| designs whose change comes from a fin_ray / log_spiral segment in the distal half | 609 / 609 (139 carry both); no taper-only or dxl_joint-only change on this stream |
| bin changed, new values under the old edges | 596 |
| bin changed, old value and edges to new value and edges | 666 |
| occupancy, old values under the old edges | 402, 399, 399, 399, 401 |
| occupancy, new values under the old edges | 171, 370, 520, 485, 454 |
| occupancy, new values under the new edges | 397, 403, 400, 401, 399 |
| new quantile edges | 5.57, 6.66, 7.92, 9.97 (the what-if of 2026-10-26, reproduced exactly) |
| old edges 2, 4, 6, 8 on the new values | 0, 39, 522, 660, 779 |

No composition archive exists yet (`experiments/archive/` holds the descriptor config and the b3
probes; no rounds or arms have run), so no stored b2 is stale. Fixtures with vertebra chains
keep their b2 (7.19 on `tests/fixtures/vertebral_3finger.json`).

## Pointers updated

`experiments/prereg/prereg-v1-draft.md`, the lines that name the edges in force: section 5
descriptor table row "b2 reach slenderness", section 5 "b2 computation and edges" (item 2) and
the last sentence of finding 5 ("The edges in force stay ..."), and the section 14 row "b2". Not
changed: the change-log line of the registrar pass 2 and the section 16 question 30 text (they
describe the state at the time), and the open markers for Q30 (section 5 heading, finding 5 tag,
section 13 row "b2 width", section 14 row "b2 width", section 16 items 5 and 15), which are the
registrar's to close. `experiments/brief.md` line 15 still gives 4.82, 5.94, 7.42, 9.64
(orchestrator's file, not edited here).

## Tests

`tests/search/test_descriptors.py`: `B2_EDGES_PREREG` and `B2_OCCUPANCY` re-pinned; the old-edges
occupancy 0, 39, 522, 660, 779; two new tests (fin_ray reads the built width, not `base_mm`;
log_spiral reads `start_mm * ratio ** index` per segment; b2 on a design uses the distal built
width).
