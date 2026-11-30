# 2026-10-27: registrar pass 2 on the pre-registration draft

Experiment-registrar (Opus), dispatched by the orchestrator on 2026-10-27 after the 2026-10-26
entries (`-tip-height-on-flexures.md`, `-finray-dxl-archive-rerun.md`, `-tip-corner-scraper.md`,
`-tip-corner-scraper-bench.md`) and the 2026-10-26 update of `2026-10-23-b2-rebin.md`. Branch
`registrar-pass-2`, written 2026-10-27 from 09:20 CET. One protocol file changed:
`experiments/prereg/prereg-v1-draft.md`. No decided value changed, no edge re-pinned, no Qwen, no
Slack post. The registrar records and proposes; the orchestrator and Francis decide.

## What moved where

| Item | Where it now stands in the draft |
|---|---|
| b2 edges, re-pin of 2026-10-26 | Section 5 descriptor table (it still carried 4.83, 5.94, 7.41, 9.67), finding 2 and section 14 row: 4.82, 5.94, 7.42, 9.64, occupancy 402, 399, 399, 399, 401, with the item-26 rule, the run (`scripts/b2_rebin.py`, orchestrator 2026-10-26), the cause (tip-section rule, stream changed from draw 73) and the pinned tests (`B2_EDGES_PREREG`, `B2_OCCUPANCY`) |
| Q30 b2 reads the built section (new) | Section 16 item 30 with the what-if numbers and the sim-engineer's recommendation in brackets; section 5 finding 5; section 13 and 14 rows; section 15 items 5 and 15 |
| Q22 force band | Section 16 rewritten as a question with a recommendation; sections 9 and 14 point to it |
| Q23 force on the RM75 | Section 16 rewritten as a question with a recommendation; sections 8 and 14 point to it |
| Item 3 | Section 16: the S2 clipping is the code default (`tasks.CLIP_LANES_TO_RIM` True) |
| Item 18 | Section 16 and section 14: not triggered on 2026-10-27 |
| Item 19 | Section 16 and section 14: the brick exists, `tip_corner_scraper`, status `template`, bench version 7; the registrar's old reading marked superseded, as item 18 was |
| Items 28, 29 | Already in section 16 (commit c6ea247); recommendations put in brackets; item 28's b2 shift corrected from 0.15 to 0.18 |
| Section 5 per-brick | Bench version 7 row (corner run, weights 0.35, 0.35, 0.3, archive coverage 0.188, best 0.740, QD 7.34); fin_ray and dxl_joint re-run row; flexure archive stale since 20a2ce5 |
| Section 13 | Library-run seed row resolved (11a5102); b2 width row added |
| Section 15 | Rebuilt for 2026-10-27: questions 22 to 24, 27 to 30; the seven unsigned proposals of 2026-10-23; root height pending; b2 reader; coupler; trial order; coupons after the 2026-10-26 re-runs; tip_corner_scraper's open points; force reading in code |

## Question 30: b2 reads the built section

b2's width term reads `validate.segment_section_mm`, the bounding section from parameters
(fin_ray base x base, dxl_joint the servo body, log_spiral `start_mm` for every index), while the
tip, the MJCF segment box and the fin_ray law read `effective.built_section_mm` since 2026-10-26.
What-if on the seed-1001 blind stream, 2,000 draws
(`docs/decisions/2026-10-26-finray-dxl-archive-rerun.md`, "What-if on the seed-1001 blind
stream"):

| Candidate | b2 values changed | Bin changed (pinned edges) | Occupancy under pinned edges | Quantile edges |
|---|---|---|---|---|
| in force | 0 | 0 | 402, 399, 399, 399, 401 | 4.82, 5.94, 7.42, 9.64 |
| validator section = built | 609 | 275 | 277, 400, 488, 416, 419 | 5.22, 6.24, 7.61, 9.77 |
| b2 width over `built_section_mm` (recommended by the sim-engineer) | 1,079 | 596 | 171, 370, 520, 485, 454 | 5.57, 6.66, 7.92, 9.97 |
| root height = built (cad-engineer, separate) | 0 on shared draws; 81 hub design_ids change | 0 | 402, 399, 399, 399, 401 | 4.82, 5.94, 7.42, 9.64 |

## Texts for `#request` (the orchestrator posts; silence date 2026-10-30)

**Q22 – force band for the descriptive conformance analysis**
- Analysis: per surface trial, fraction of raster time with the normal force in a band around 5 N, against coverage (spec section 3; prereg draft section 9)
- No file sets a band. Bounds: wiping coupon accepts 20 % force error at 3, 5, 8 N (`hardware/calibration/coupon-plates/README.md`, test `wipe`); UR5e wrist F/T "resolves a few newtons only" (`docs/decisions/2026-10-20-calibration-coupons.md` choice 5)
- [Recommend: 4 to 6 N (+-20 %), 3 to 7 N reported beside it; raster phase only, on the filtered reading the controller uses; if the coupon misses 20 % at 5 N, 3 to 7 N becomes the main band]
- Silence by Fri 2026-10-30 = recommendation. Draft: `experiments/prereg/prereg-v1-draft.md` section 16 item 22

**Q23 – how force is read on the RM75 (Realman hand)**
- Needed for the 20 N surface limit, the per-trial safety stop (item 12) and the 5 N wipe admittance
- Spec names a wrist F/T for the UR5e only. The RM75 "6F" variant has a 200 N / 7 Nm wrist F/T (`docs/research/2026-10-03-prior-art-scout.md` section C); the lab's variant is not on record
- Options: (a) RM75 wrist F/T if 6F; (b) external F/T or load plate under the surface fixture; (c) joint-current estimate (no resolution on record); (d) hand on the UR5e (reverses 2026-10-03)
- [Recommend: Remko or Raman confirms the variant; 6F: (a), checked with the wiping coupon test at 3, 5, 8 N, 20 % acceptance; not 6F: (b) for limit and stop; not (c)]
- Silence by Fri 2026-10-30 = recommendation. Draft: section 16 item 23

**Q30 – b2 reads the built section (asked in #general 2026-10-26, now with a date)**
- b2 width today: the validator's parameter section (fin_ray base x base, dxl_joint servo body, log_spiral start_mm); tip, MJCF box and fin_ray law read the built section since 2026-10-26
- What-if, seed-1001 blind, 2,000 draws: built-section reader 1,079 b2 values change, 596 change bin; edges 4.82 / 5.94 / 7.42 / 9.64 would move to 5.57 / 6.66 / 7.92 / 9.97 (`docs/decisions/2026-10-26-finray-dxl-archive-rerun.md`)
- Correction: the #general post quoted 5.22 / 6.24 / 7.61 / 9.77, the validator-only variant (609 values, 275 bins)
- No design_id changes; the re-pin goes in the same change
- [Recommend (sim-engineer): b2 reads `built_section_mm`, re-pin with `scripts/b2_rebin.py` in the same change]
- Silence by Fri 2026-10-30 = recommendation. Draft: section 16 item 30

## Contradictions found in the record

- The b2-rebin entry's update of 2026-10-26 says the draft's section 5 was re-pinned; finding 2 was,
  the section 5 descriptor table was not (it read 4.83, 5.94, 7.41, 9.67 and occupancy 404, 395,
  401, 400, 400). Corrected.
- The `#general` question of 2026-10-26 quoted the edges of the validator-only what-if (5.22, 6.24,
  7.61, 9.77) while recommending the built-section reader, whose edges are 5.57, 6.66, 7.92, 9.97.
  The `#request` text above states both.
- Items 28 and 29 were already in section 16 (commit c6ea247); the dispatch said section 16 carried
  27 only. Item 28 read "b2 edges move by at most 0.15"; the coupler entry's table gives 0.18 (option
  (b), bin 4's lower edge, as its own text says) and 0.11 under the recommended (a). Corrected.
- Section 13 and the old section 15 item 16 still said the registrar agent reads 6001; it reads 7001
  since 11a5102. Resolved in both.
- `hardware/calibration/coupon-plates/README.md` names `scripts/trials/primitives.py wipe --force`
  for the wiping coupon; the file does not exist (Task 26 deliverable). Listed in section 15 item 30.
- The Research Plan (open requests item 1) still says 22 and 23 are "not yet put to him"; true until
  the orchestrator posts the texts above. The Research Plan is the orchestrator's; not edited here.

## What remains before the freeze

Answers: Q22, Q23, Q30 (silence 2026-10-30 once posted), Q27 to Q29 (silence 2026-10-30), Q24 (the
signature), four-finger palms. Signatures: the seven registrar proposals of 2026-10-23 (section 15
items 7 to 13). Pending work: the root height (cad-engineer, 81 hub draws, no b2 change); the b2
reader and its re-pin if Q30 is yes; the coupler in derive after Q28 and the curator's promotion,
with a re-pin; the trial-order details after Q29; the coupon plates after Q27, with the fin_ray,
dxl_joint and flexure coupons; the `tip_corner_scraper` weights (they stand unless the orchestrator
changes bench.yaml before the tag), its `corner_wipe` coupon and range stops; `library-v1`, with a
re-pin if it changes the blind stream. The full list is the draft's section 15.
