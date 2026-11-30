# 2026-11-04: registrar pass 3 on the pre-registration draft

Experiment-registrar (Opus), dispatched by the orchestrator on 2026-11-04 for items 22 and 29 of
`docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md` (decided by the silence rule) and
the item-30 leftovers of `docs/decisions/2026-11-04-b2-built-section.md`. Branch
`registrar-silence-2`, written 2026-11-04 from 09:58 CET. No Qwen, no GPU, no Slack post. The
values written are the decisions of the 2026-11-03 entry; the registrar decided nothing. A later
answer from Francis replaces an item before `prereg-v1`; after the tag, an amendment file.

## Item 22: force band

Written into `experiments/prereg/prereg-v1-draft.md` section 9 (analysis row), section 14 (real
block row) and section 16 item 22: per surface trial, the fraction of the raster phase (contact
reached to the end of the fifth line) with the normal force in 4 to 6 N (5 N +-20 %), against
coverage; 3 to 7 N (+-40 %) reported beside it; on the filtered reading the controller uses (in
simulation the wrist reading filtered at `F_TAU` = 5 ms around `WIPE_F` = 5.0 N,
`biogripper/sim/protocol.py` line 114; on the UR5e its wrist F/T, on the RM75 its internal wrist
F/T, `docs/decisions/2026-10-27-rm75-force-reading.md`); if the wiping coupon misses its 20 %
acceptance at 5 N (`hardware/calibration/coupon-plates/README.md`, test `wipe`), 3 to 7 N becomes
the main band.

Band constant: none exists. `biogripper/sim/analysis.py`, `biogripper/sim/protocol.py` and
`scripts/` hold no band; `conformance_vs_coverage` (plan Task 29) and
`scripts/trials/primitives.py` (Task 26) are not written. Nothing was set or tested; the band
enters the code when the conformance function is built (draft section 15 item 30).

## Item 29: trial order

`biogripper/sim/trials.py`, `biogripper trials order`:

- `PREREG_WITHIN_BLOCK = "grouped"`, the CLI default; `--within-block shuffled` prints a note that
  it is not the pre-registered order.
- `PREREG_BASELINES = ("rq85_stock", "dg2f_stock", "rm56s2b_hand")` and `check_prereg_list`: six
  unique names, positions 1 to 3 the shortlisted designs (order of
  `experiments/shortlist-approved.md`), positions 4 to 6 the baselines in that order. The CLI
  rejects any other `--gripper` list. `trial_order` itself stays label-agnostic.
- `pairing_stats`: the pairing keys (pair, `pose_idx`, `pose_rep`) of the exact test, not the
  session.
- `order_stats` adds `arm_changes` (consecutive trials with the RM56 hand on one side only), and
  the CLI prints it and the pairing line.

The decided rule is the 2026-10-23 construction (grouped was already the default and the
`DEFAULT_GRIPPERS` order the list of the 2026-10-23 entry), so the random draws and the order did
not change.

| Seed 3001, per session 1 to 6 | Before (main e63fc42) | After (this branch) |
|---|---|---|
| Trials | 120 each, 720 total | 120 each, 720 total |
| Fixture swaps | 11, 11, 11, 11, 11, 11 (random order 110) | 11, 11, 11, 11, 11, 11 |
| Gripper changes | 60, 60, 60, 60, 60, 60 | 60, 60, 60, 60, 60, 60 |
| Arm changes UR5e / RM75 (descriptive) | 17, 16, 17, 18, 19, 22 (not reported) | 17, 16, 17, 18, 19, 22 |
| Per gripper and pair | 10; per session 1 or 2 (144 and 288 cells) | same |
| Per session per gripper / pair / family | 20 / 10 / 40 | same |
| Pairing keys | 120, six grippers each, one trial per gripper; 1 key in one session | same |
| CSV sha256 | a8a2dbccae5dfac963e28ba91e257682346959fcc4a694e7ee77e197f8cac65d | same |

60 gripper changes is the minimum under the decided rule: every gripper runs in every block of a
session, so each of the 12 blocks has at least 5 changes, and the chaining gives none between
blocks. No gripper or arm change time is on record; the pilot times both.

Tests, `tests/sim/test_trials.py` (6 to 9): grouped as the prereg value with one run per gripper
per block, 60 and 11 per session and the arm changes pinned; the frozen list (accepted and four
rejected lists, CLI exit non-zero on swapped baselines); the pairing (120 keys, one trial per
gripper, 1 in one session). The sha pin of 2026-10-23 holds.

## Item 30 leftovers and the other decided items

- Draft: Q30 markers closed in section 5 (heading, descriptor-table width text, finding 5),
  section 13 row "b2 width", section 14 rows "b2" and "b2 width", section 15 items 5 and 15,
  section 16 item 30, with the pointer to `docs/decisions/2026-11-04-b2-built-section.md`.
- `experiments/brief.md` line 15: edges 4.82, 5.94, 7.42, 9.64 to 5.57, 6.66, 7.92, 9.97 with the
  pointer.
- Section 16 items 27, 28, 29, 30 and 22 marked decided with the pointer to the 2026-11-03 entry;
  Q27 carried into sections 5 and 14 (`docs/decisions/2026-11-04-pad-material-frozen.md`); Q23 as
  answered on 2026-10-27 carried into section 8 (owed since that entry).
- `hardware/fixtures/README.md` "Trial logistics": the frozen list, written there.

## Contradictions found in the record

- The 2026-11-03 entry freezes the gripper list order "as in `hardware/fixtures/README.md`"; that
  file held no list, only the pointer to question 29. The list of
  `docs/decisions/2026-10-23-trial-order-generator.md` ("The list order to pre-register") and
  `trials.DEFAULT_GRIPPERS` was written into the README, so the decision now points to a list.
  The orchestrator may want Francis to see this reading at the freeze.
- `biogripper/agents/prompts/designer_worker.md` line 18 still gives the b2 edges 4.82, 5.94,
  7.42, 9.64. Not edited (not the registrar's file); for the orchestrator or the design-lead before
  round 1. Listed in draft section 15 item 15.
- Section 8 still marked the RM75 force reading open a week after Raman's answer; corrected.

## Still open before `prereg-v1`

Q23's sensor model, range and resolution and the coupon check on both arms; Q24, Francis's
signature (spec 14 item 1 proposals and the registrar proposals of section 15 items 7 to 13);
four-finger palms. Implementation owed on decided items: Q28's coupler (cad-engineer, curator,
then a b2 re-pin), the force band in code, the change times from the pilot, `trials sheet`,
`coverage` and `rater-sample`.
