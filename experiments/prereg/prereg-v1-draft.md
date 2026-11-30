# Pre-registration v1: draft

Version: revised 2026-11-16 by the registrar (pass 5, the retired bricks, dispatched by the
orchestrator on 2026-11-16); revised 2026-11-09 by the registrar (pass 4, dispatched by the
orchestrator on 2026-11-09); revised 2026-11-04 by the registrar (pass 3, dispatched by the orchestrator on
2026-11-04); revised 2026-10-27 by the registrar (pass 2, dispatched by the orchestrator on
2026-10-27); revised 2026-10-23 by the registrar (the pass after the silence decisions, dispatched
by the orchestrator on 2026-10-23); revised 2026-10-20 (dispatched 13:05); first written
2026-10-19 (commit f0f3d0c). Status: draft, not frozen.

Written 2026-10-19 by the experiment-registrar (plan Task 23 step 2, dispatched by the
orchestrator 2026-10-19 23:27). The freeze is at gate G1 (2026-11-30, `CLAUDE.md`, gates table):
the draft becomes `experiments/prereg/prereg-v1.md`, Francis signs it
(`docs/decisions/2026-10-14-ops-spec-and-brief-adoption.md`, "Confirmation of the proposals"),
and the commit is tagged `prereg-v1`. Until then the decisions taken before G1 amend this draft
in place; after the tag only amendment files change it (section 12).

## How to read this draft

Every rule and number carries one of three marks and the file it comes from:

- **[decided]**: settled by a human (Francis or Raman) in a logged decision, or by the spec where
  Francis reviewed it point by point (spec status line). It enters `prereg-v1` as written unless
  Francis reopens it.
- **[proposed]**: written in the spec, the plan, a sim-engineer, cad-engineer or orchestrator
  decision entry, or the code, and not yet confirmed by Francis. It enters `prereg-v1` only if
  Francis confirms it at the freeze.
- **[open]**: not settled; the freeze needs an answer. The questions are collected in section 16
  as one numbered list; "Q<n>" below points into it.

Questions 1 to 19 of section 16 were put to Francis in `#request` on 2026-10-20 at 09:00 with a
recommendation each, 20 and 21 the same morning and 26 later; silence by Friday 2026-10-23 meant
the recommendation. Francis did not answer, so items 1 to 21 and 26 were decided by the silence
rule at the orchestrator's 09:01 tick on 2026-10-23
(`docs/decisions/2026-10-23-prereg-decisions-by-silence.md`). Section 16 marks them
"[decided 2026-10-23, silence rule]"; the sections that own them carry
**[decided 2026-10-23]** with the question number. A later answer from Francis replaces an item
before the freeze.

Two further marks since 2026-10-23: **[registrar proposal, for Francis's signature]** is a rule
the registrar writes where a decided item leaves a detail open; it enters `prereg-v1` only with
Francis's signature at the freeze, and the alternative is stated beside it. **[recorded]** is an
implementation choice inside a decided item, made by the engineer who implemented it and
recorded here.

Since pass 4 (2026-11-09) a decision taken by an agent in a logged entry is marked
**[decided <date>, <role>, <file>]** with the role named (orchestrator, sim-engineer,
cad-engineer). By the definitions above such a decision is not a human's: it enters `prereg-v1`
with Francis's signature at the freeze (Q24), like the other **[proposed]** values.

Precedence where sources differ: a later decision entry in `docs/decisions/` wins over the spec,
the spec wins over the plan, and the code values are reported as they are (they are the
protocol that actually runs). Every difference found is listed in section 13. The registrar
decides nothing here.

Abbreviations for frequent sources:
- spec: `docs/specs/2026-10-03-biogripper-grammar-design.md`
- plan: `docs/plans/2026-10-03-biogripper-grammar-plan.md`
- D5, D6: `docs/decisions/2026-10-14-ops-spec-and-brief-adoption.md`
- T20: `docs/decisions/2026-10-14-task-20-protocol.md`
- PAD: `docs/decisions/2026-10-16-wiping-loose-pad.md` (with its addenda of 2026-10-17 and the
  result of 2026-10-20 03:24)
- SLIP: `docs/research/2026-10-16-wipe-slip-diagnosis.md`
- SIZE: `docs/research/2026-10-17-pad-size.md`
- SHEET: `docs/research/2026-10-17-cloth-sheet.md`
- CONV: `docs/research/2026-10-20-sheet-convergence.md` (data `experiments/sim/2026-10-20-sheet-convergence/`)
- PROBE: `docs/research/2026-10-20-probe-diagnosis.md`
- B3: `experiments/archive/b3-bin-analysis.md`
- MEDIA: `docs/research/2026-10-20-media-models.md`
- MASS: `docs/research/2026-10-20-mass-model.md`
- MJM: `docs/research/2026-10-20-mjcf-masses.md`
- INFILL: `docs/decisions/2026-10-20-default-infill.md` (with the orchestrator's decisions of 11:18)
- FIX: `hardware/fixtures/README.md` and `hardware/fixtures/fixtures.yaml` (version 1, 2026-10-20)
- TIPS: `docs/research/2026-10-20-tips-bench-fitness.md`
- QF: `scratchpad/francis/questions-20261020.md` (main checkout, git-ignored; section 16 is its
  copy in the repository)
- tasks.py, protocol.py, budget.py: `biogripper/sim/tasks.py`, `biogripper/sim/protocol.py`,
  `biogripper/search/budget.py`

## Changes on 2026-11-16 (registrar pass 5)

One line per change, with the file that caused it. Entry:
`docs/decisions/2026-11-16-prereg-draft-retired-bricks.md` (each edit with line, before and after,
and the flags for Francis). The registrar decided nothing; no score weight, descriptor, bin, task
or policy primitive changed.

- Section 5: `wrist_waterbomb` and `pad_miura` retired on 2026-11-14 (status `unavailable`): out of
  the wrist family list; the historical archive numbers kept and marked retired
  (`docs/decisions/2026-11-14-retire-waterbomb-miura.md`).
- Section 5, section 14, section 15 items 24 and 27, section 16 item 19: `tip_corner_scraper` is a
  catfish-tooth lip since 2026-11-14; its archive is the wedge's and stale, the neck hinge is not
  modelled or calibrated (`docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md`).
- Section 5 open items, section 15 items 27 and 29: no force-capping wrist remains; a
  hedgehog-spine column wrist is a candidate, not promoted
  (`docs/decisions/2026-11-14-promotions-batch-05.md`); flagged for Francis, not resolved.


One line per change, with the file that caused it. Entry:
`docs/decisions/2026-11-09-registrar-pass-4.md`. The values written are those of the decision
entries named; the registrar decided nothing. Agent decisions carry the role in their mark ("How
to read this draft").

- "How to read": the mark for decisions taken by an agent (orchestrator, sim-engineer,
  cad-engineer) in a logged entry (this file).
- Section 5 per-brick archives: segment bench version 9, elliptic cones, force and conformity
  averaged over the whole 1,000-step hold, each evaluation the mean of 8 runs from `qpos0` +
  N(0, 1e-9) with the seed from `replicate_seed` 20261106 and the CRC32 of family and parameters,
  `fitness_sd` as a metric; tips and wrists unchanged; the seven segment archives under version 9
  (`docs/decisions/2026-11-06-bench-v9-option-b.md`; `docs/decisions/2026-11-09-bench-v9-segments.md`;
  `experiments/bricks/bench.yaml` version 9).
- Section 5: the stale-archive paragraph replaced; every archive written before the infill rule,
  the mass model or the root box was re-run on 2026-11-04 and 2026-11-05, the segments again on
  2026-11-09 (`docs/decisions/2026-11-04-stale-archive-reruns.md` section 1;
  `docs/decisions/2026-11-05-stale-archive-reruns-2.md`).
- Section 5: calibration-coupon rules: the spread rule, `vertebra_hrl` as a conditional coupon
  (skipped since 2026-11-09), the `_lock` coupons as a held-out check, `vertebra.factor` without a
  held-out coupon, and the noise floor as the minimum gap a coupon choice or a ranking of bench
  evaluations may rest on (`docs/decisions/2026-11-05-vertebra-half-round-lock-coupon.md`;
  `docs/decisions/2026-11-06-segment-bench-noise-floor.md`; the two bench-v9 entries).
- Section 6: no brick `printed_ok` on 2026-11-09 (`grammar/bricks/*.yaml`).
- Section 10: calibration acceptance, the state of the held-out checks for the vertebra factors
  (bench-v9 entry, "Open" 2).
- Section 13: three rows (segment bench runs; the held-out coupon for vertebra; a held-out brick
  per fitted value).
- Section 14: rows "Brick QD" and "Bench version and families" updated; new rows "Segment bench,
  version 9", "Noise floor of the benches", "Calibration coupons".
- Sections 15 and 16: Q28's template and validator rule done on 2026-11-04, one tendon kind per
  coupler (`docs/decisions/2026-11-04-coupler-strip-tendons.md`, written after pass 3).
- Section 15: items 23 and 27 updated; items 31 to 35 new.
- Section 16: "Still open before `prereg-v1`" rebuilt as a table with owner, proposed date and
  who closes each item; the first finger's TPU plate on the P1S since 2026-11-09 recorded under the
  calibration prints (`docs/decisions/2026-11-09-first-finger-tpu-on-p1s.md`).

## Changes on 2026-11-04 (registrar pass 3)

One line per change, with the file that caused it. Entry:
`docs/decisions/2026-11-04-registrar-pass-3.md`. The values written are the decisions of
`docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`; the registrar decided nothing.

- Sections 9, 14, 15 and 16 item 22: the force band, 4 to 6 N main, 3 to 7 N beside it, raster
  phase, filtered reading, switch rule (Q22).
- Sections 8, 15 and 16 item 29: the trial-order details (Q29) in `biogripper/sim/trials.py`; the
  seed-3001 order unchanged (`tests/sim/test_trials.py`); the list order in
  `hardware/fixtures/README.md`.
- Sections 5, 13, 14, 15 and 16 item 30: the Q30 markers closed
  (`docs/decisions/2026-11-04-b2-built-section.md`); `experiments/brief.md` line 15.
- Sections 5, 14, 15 and 16 item 27: Q27 done (`docs/decisions/2026-11-04-pad-material-frozen.md`).
- Section 16 item 28, section 15 items 4 and 16: Q28 decided, implementation owed.
- Sections 8, 15 and 16: Q23 as answered on 2026-10-27 (`docs/decisions/2026-10-27-rm75-force-reading.md`),
  the sensor's model, range and resolution still open; section 12 item 6.

## Changes on 2026-10-27 (registrar pass 2)

One line per change, with the file that caused it. Entry:
`docs/decisions/2026-10-27-registrar-pass-2.md`. No decided value changed; no edge was re-pinned
by the registrar.

- Sections 5 and 14: the b2 edges of the 2026-10-26 re-pin, 4.82, 5.94, 7.42, 9.64 (occupancy 402,
  399, 399, 399, 401), with their provenance; the section 5 descriptor table still carried the
  2026-10-23 edges 4.83, 5.94, 7.41, 9.67 (`docs/decisions/2026-10-23-b2-rebin.md`, "Update
  2026-10-26"; `docs/decisions/2026-10-26-tip-height-on-flexures.md`; `tests/search/test_descriptors.py`
  `B2_EDGES_PREREG`, `B2_OCCUPANCY`).
- Section 5 finding 5, section 13 row, section 14 row, section 16 question 30 (new): b2's width
  reads the validator's bounding section from parameters, not the built section; the what-if
  numbers and the sim-engineer's recommendation (`docs/decisions/2026-10-26-finray-dxl-archive-rerun.md`,
  "What-if on the seed-1001 blind stream").
- Section 5 per-brick archives: bench.yaml version 7 (`tip_corner_scraper` and its corner run),
  the fin_ray and dxl_joint archives re-run on 2026-10-26, the flexure archive stale since
  20a2ce5 (`docs/decisions/2026-10-26-tip-corner-scraper-bench.md`;
  `docs/decisions/2026-10-26-finray-dxl-archive-rerun.md` section 1).
- Section 16 questions 22 and 23 rewritten as questions with a registrar recommendation each in
  brackets; sections 8, 9 and 14 point to them (`hardware/calibration/coupon-plates/README.md`
  test `wipe`; `docs/decisions/2026-10-20-calibration-coupons.md` choice 5;
  `docs/research/2026-10-03-prior-art-scout.md` section C; `biogripper/sim/protocol.py`).
- Section 16 item 3: S2 lanes clipped inside the rim are the code default
  (`docs/decisions/2026-10-23-s2-lane-clipping.md`). Item 18: not triggered (no 85A coupon in
  `hardware/prints/`). Item 19: the brick exists, `tip_corner_scraper`, status `template`
  (`docs/decisions/2026-10-26-tip-corner-scraper.md`). Item 28: the recommendation in brackets and
  the b2 shift corrected to 0.18 (`docs/decisions/2026-10-23-coupler-in-blind-draws.md`, edges
  table). Item 29: the recommendations in brackets.
- Section 13: the library-run seed row resolved (the registrar agent reads 7001 since 11a5102).
- Section 15 rebuilt for 2026-10-27: unsigned proposals of 2026-10-23 kept, the root-height change
  pending (cad-engineer, 81 hub draws, no b2 change), question 30, the corner-scraper weights.

## Changes on 2026-10-23 (registrar pass after the silence decisions)

One line per change, with the file that caused it. Entry:
`docs/decisions/2026-10-23-prereg-registrar-pass.md`.

- Section 16: items 1 to 21 and 26 marked "[decided 2026-10-23, silence rule]", text kept;
  question 27 added (coupon material of the three flat pads, silence on 2026-10-30)
  (`docs/decisions/2026-10-23-prereg-decisions-by-silence.md`; `docs/decisions/2026-10-23-bench-v6-tips.md`).
- "How to read": the silence outcome and two new marks, the registrar proposal and the recorded
  implementation choice (this file).
- Decided items carried into the sections that own them: Q1 (sections 2, 7, 13, 14), Q2 and Q3
  (sections 2, 8, 13, 14), Q5 (sections 1, 6, 13, 14), Q6 to Q8 (sections 1, 9), Q9 (sections 1,
  5, 9, 10, 14), Q10 (sections 6, 13, 14), Q11 to Q16 (sections 2, 8, 10, 13, 14), Q17 to Q20
  (sections 13, 14), Q21 (sections 5, 13, 14) (silence entry).
- Section 5 per-brick archives: bench.yaml version 6 (stall cap, hold-off, tip_bistable locked)
  with the version 6 tip archive numbers, and the `wrist` archive with its own drive
  (bench-v6-tips entry; `docs/decisions/2026-10-23-wrist-archive-drive.md`).
- Item 26 (b2 edges) checked in sections 5 and 14: already carried by the sim-engineer
  (`docs/decisions/2026-10-23-b2-rebin.md`).
- Item 4 (b3) in section 4: the registrar's note replaced by the recorded sentinel form (flag
  `b3_lost`, 0.05 N/mm in bin 0) and the 2026-10-23 diagnosis; a b3 sentinel row in section 14
  (`docs/decisions/2026-10-23-b3-probe.md`).
- Item 1: section 7 item 7 carries a registrar proposal (the block ranking selects and enters
  H3) with the alternative; RQ3 and section 11 point to it.
- Item 5: the agent arm's replacement was implemented on 2026-10-20 (e11a84a); sections 1, 6, 13
  and 14 corrected, the replacement order entered as proposed
  (`docs/decisions/2026-10-20-prereg-code-alignment.md` section 1).
- Proposal on the trial grip level: `CALIB_PLACE` sets g* and the probe; a split into two
  settings proposed in section 4, row in section 13 (b3-probe entry).
- Reachable count 125 of 150 beside the decided denominator (sections 1, 5, 9, 10, 14;
  b2-rebin entry, b1 class 3).
- Stale code findings of 2026-10-20 corrected: the arm commands pass the probe options,
  `protocol_settings()` records the fixture geometry and probe mode, `biogripper arm workers`
  exists, `experiments/README.md` follows the code (sections 6, 12, 13; alignment entry
  sections 3 and 5).
- Section 15 rebuilt: only what is open after 2026-10-23 (this file).

## Changes on 2026-10-20 (since the 2026-10-19 draft)

One line per change, with the file that caused it.

- Version note and the silence rule for questions 1 to 19 (QF; orchestrator's dispatch of 13:05).
- Section 16 rebuilt as one list: Francis's 19 questions in their order, then questions 20 and 21
  of the same morning, then the draft's questions not yet put to him (QF; TIPS).
- Every "(section 16, Q<n>)" reference renumbered to the new list (this file).
- H1, H2, H3 decision rules now carry the recommendation of QF items 6, 7, 8; the old Q5 (H3
  after the fallback) is merged into Q8 (QF).
- Budget accounting: the spec 8.1 rule ("simulated", DfM fails free and replaced) is now the
  code default for the blind arm, the MAP-Elites arm and the library run; "proposed" stays as
  an option (budget.py; `biogripper/grammar/cli.py` `--count-dfm-failures`).
- Budget accounting: the agent arm books a DfM fail among the selected K as free but does not
  replace it (`biogripper/agents/rounds.py` `run_round`); recorded as a finding (sections 1, 6, 13).
- Task table: real fixtures from FIX, placeholder and twin geometry side by side, patch cell
  counts 100, 80, 50, 100 (tasks.py `FIXTURE_GEOMETRY`, `MEDIA_GEOMETRY`; FIX).
- Twin outcome change on S2 (control 3/5 to 0/5) recorded (FIX, "Outcome change").
- Pad: the sheet does not converge with the mesh (0 to 4 of 10 poses agree between spacings);
  the held rule `PAD_HELD_RULE` "mass", the pressure coverage threshold, `PAD_SHEET_BEND_NM`,
  `PAD_GRASP` "press" recorded as options with their numbers; runtime table replaced by CONV
  section 6 (CONV; PAD result 2026-10-20 03:24).
- Media: `MEDIA_HELD_RULE`, `CONTACT_THRESHOLD`, `media_priority`, `MEDIA_GEOMETRY` "twin" and the
  `placement` "deep_gap" option recorded with MEDIA's numbers (MEDIA; tasks.py; protocol.py).
- b3 probe: `PROBE_MODE` "step"/"held_ramp", `PROBE_CAP_MM` 50/100, `CALIB_PLACE`
  "default"/"deep_gap", the held check, with PROBE's before-and-after table (PROBE; B3; protocol.py).
- Simulated body masses: compiled designs simulate at their compiled part masses; benches stay
  on the box estimate until the seed-6002 re-run with `body_mass: compiled` (INFILL orchestrator
  decisions 11:18; MJM; `experiments/bricks/bench.yaml`).
- Mass model: shell from surface area and wall loops, infill from the material profile (TPU 95A
  8 %, PLA and PETG 15 %); vertebra law on the web's printed solid fraction (MASS; INFILL;
  `biogripper/grammar/effective.py`).
- Per-brick benches: bench.yaml version 5, families now 7 segments, 9 tips, 5 wrists; frozen
  pad_plain keys; scoop press ladder at 10 mm/s (`docs/decisions/2026-10-20-scoop-bench-ladder.md`;
  `docs/decisions/2026-10-20-tread-core-benches.md`;
  `docs/decisions/2026-10-20-rolling-microspine-buckle-benches.md`).
- tip_nail_scoop hinge shift and the coupon-section mismatch recorded
  (`docs/decisions/2026-10-20-nail-scoop-hinge-shift.md`).
- Tips fitness options (stall cap, minimum contact fraction, pitch hold-off, pitch-lock exemption)
  recorded as off, question 21 (TIPS; `docs/research/2026-10-20-bistable-bench.md`).
- Palm fit, the spool bay and the `coupler` template recorded (section 15)
  (`docs/decisions/2026-10-20-palm-fit.md`; `docs/decisions/2026-10-20-parameter-ranges.md`).
- New bricks since 2026-10-19 (`pad_tread`, `pad_core`, `coupler`, all `template`) and the
  template status of `link_loop` recorded (`grammar/bricks/*.yaml`; batch-3 decisions).
- The funnel is implemented (`biogripper/agents/swarm.py`, `NOVELTY_MIN = 0.15`, the tree
  distance stated); section 6 and section 15 item 9 updated.
- b2: the validator's finger length now sums the chain lengths, while `b2_slenderness` still sums
  `pitch_mm`; finding 2 of section 5 updated (`docs/decisions/2026-10-20-parameter-ranges.md`;
  `biogripper/search/descriptors.py`).
- Library-run seed: 7001 stated as the proposal (QF item 10; `cli.py` `arm_library` default).
- Real block: trial-order recommendation (grouped by pair inside interleaved sessions), session
  time 4.3 h, the coverage threshold, the camera, the tile, the bowl (FIX; QF items 2, 3, 11, 13
  to 16).
- Calibration coupons and tranche 1 recorded as the source of the fits (section 15 item 4)
  (`docs/decisions/2026-10-20-calibration-coupons.md`).
- Section 13: rows for the fold comment (fixed in code), the Research Plan fold (fixed), budget
  accounting (code now follows the spec), b2 against the validator, the agent arm's
  replacement, `protocol_settings` without the fixture geometry and probe settings, the arm
  CLI without the probe options.

## 1. Research questions and hypotheses

### RQ1, grammar value (real world)

Do grammar-built grippers reach a higher task success rate than the three commercial baselines
on the twelve task-target pairs under the same scripted policy? (spec section 3)

- **H1 [decided]** (spec section 3): at least one printed agent design beats every baseline on
  the pooled success rate, and on at least 6 of 12 pairs individually.
- Decision rule **[decided 2026-10-23]** (Q6, silence rule): the pooled success rate, with an
  exact test per pair and per printed design and a correction across the three printed designs.
  The spec does not say what "beats" means on the pooled rate or on a pair; the options as put:
  (a) point estimate: pooled rate higher than each baseline's, and on a pair a higher success
  count out of 10; the exact tests of section 9 are reported beside it;
  (b) inference: the per-pair two-sided exact test of section 9 at alpha 0.05, and a pooled
  test across the 12 pairs. With 10 trials per pair, a single pair reaches p < 0.05 in an exact
  paired test only with at least 6 discordant trials all favouring one side (two-sided sign
  test: 2 x 0.5^6 = 0.031), so (b) makes the 6-of-12 clause very hard to meet;
  (c) a mix: (a) for the 6-of-12 clause, (b) for the pooled clause.
  The decided text does not name the correction: Holm over the three designs
  **[registrar proposal, for Francis's signature]**. Nor does it say which reading the 6-of-12
  clause takes (a pair counts when its exact test rejects, as in (b), or when its success count
  is higher, as in (c)); that reading is listed in section 15 for the signature.
- The Realman hand runs on the RM75 arm, the others on the UR5e: arm and gripper are confounded
  for that baseline **[decided]** (spec section 9, decided 2026-10-03). H1 against the Realman
  hand is read with that caveat.

### RQ2, agent value (simulation)

At equal simulation budget (100 simulated candidates per arm), does the agent team fill the
composition archive better than blind sampling and MAP-Elites over the same grammar and
descriptors? (spec section 3, restated 2026-10-14; D5)

- **H2 [decided]** (spec section 3; D5, confirmed by Raman 2026-10-14, request 4; Francis signs
  at the freeze): the agent arm's archive reaches a higher QD-score and a higher best score
  than the MAP-Elites archive and than the blind archive, at 100 simulated candidates each.
  Coverage (filled cells over 150, with the reachable count beside it, section 5 finding 4) is
  reported per arm and per round, without a hypothesis.
- Decision rule **[decided 2026-10-23]** (Q7, silence rule: option (b), the bootstrap over
  candidates): each arm runs once with one seed (section 6), so "higher" is a
  comparison of two numbers with no variance estimate. Options: (a) H2 holds if both
  inequalities hold for both comparisons (the plain reading); (b) add a bootstrap over the 100
  simulated candidates of each arm (resample candidates, rebuild the archive, report the
  interval of the QD-score difference); (c) repeat the blind and MAP-Elites arms with further
  seeds and compare the agent arm against their distribution; (c) changes the budgets of
  section 6 and needs a seed list. Decided: (b). Whether H2 is judged on the two point
  inequalities with the interval reported, or on the interval excluding 0, is not in the decided
  text (section 15).
- Budget accounting **[decided 2026-10-23]** (Q5, silence rule): DfM failures are free and
  replaced in every arm. One budget path (budget.py `Budget`) serves the blind arm, the
  MAP-Elites arm and the library run, with the rule `"simulated"` as the default (spec 8.1:
  "proposals that never reach simulation are free in every arm"; a full-DfM failure is logged and
  replaced by the next proposal, at most `retry_factor` 10 x budget candidates go to the
  evaluator, after which the arm stops short and logs `stopped_at_cap`). The rule `"proposed"`
  (DfM failures count, the code's behaviour before 2026-10-19) stays as `--count-dfm-failures`.
  The agent arm replaces as well, since 2026-10-20: a selected design that fails the full DfM or
  the validator at evaluation is replaced first from the lead's optional `reserves` in
  `selection.json`, then from the funnel's ranking, and every replacement is listed in
  `summary.json` `replacements` (`biogripper/agents/rounds.py` `run_round`;
  `docs/decisions/2026-10-20-prereg-code-alignment.md` section 1, commit e11a84a; tests in
  `tests/agents/test_rounds.py`). The 2026-10-20 draft's finding that the agent arm does not
  replace, and the note in `docs/decisions/2026-10-23-prereg-decisions-by-silence.md` item 5
  ("still to be implemented"), are out of date. One difference from the other arms remains: when
  a round's survivors run out, the round ends short (`"source": "none left"`), so the agent arm
  can still end below 100 simulated candidates (section 6; section 15).

### RQ3, simulation fidelity

Does the simulated per-pair success predict the real per-pair success of the printed designs?

- **H3 [decided]** (spec section 3): Spearman correlation above 0.5 across the 24 (design,
  pair) cells of the surface and instrument families (8 pairs x 3 printed designs); the absolute
  success-rate gap is reported per cell. The media family stays out of H3 and is reported
  separately.
- Decision rule **[decided 2026-10-23]** (Q8, silence rule): rho > 0.5 on the point estimate; the p-value and a bootstrap
  interval over the 24 cells are reported. Simulated success per cell is the rate over the five
  poses (values 0, 0.2, ..., 1), real success the rate over 10 trials; ties are handled by
  average ranks (Spearman's usual rule). Decided (Q8): the threshold is on the point estimate,
  not on an interval bound, and after the fallback rule of section 10 H3 runs on the cells that remain (16 if a printed design
  is dropped) with the same threshold.
- Fallback **[decided as a rule, triggered by data]** (spec section 12, "the cloth-as-pad
  simplification"): if the wiping coupon shows an error above 20 %, the surface family's
  simulated quality is reported with that caveat and H3 is evaluated on the instrument family
  alone (12 cells), by amendment.
- Which simulated number enters H3 for the surface pairs: the block's, under the registrar
  proposal of section 7 item 7 (for Francis's signature); the alternative stated there is the
  sheet's.

### Secondary, descriptive analyses (no hypothesis) [decided]

Spec section 3: force-band conformance against coverage on the surface family; archive
coverage per arm over rounds; which brick families appear among the elites of each arm; the
per-brick archives (filled cells, best fitness, shift after the calibration re-run); the
library run's composition archive; tokens and wall-clock per arm; the value of the Opus lead if
the optional workers-only arm runs.

## 2. Task set

Twelve task-target pairs in three families, four each, two physical copies of every target and
consumable (spec section 6.1) **[decided]** (spec 6.1 proposed 2026-10-05, D11 "unchanged"
2026-10-14). The table gives the values as `tasks.py` defines them (`_TASKS`) and the physical
fixtures as FIX designs them (version 1, "proposed 2026-10-20 (sim-engineer, plan Task 19); not
bought, not measured"). Force limits, masses and frictions are proposals (`source: default`,
tasks.py docstring; `hardware/calibration/params.yaml` `media:`).

Geometry switches **[proposed]** (tasks.py, 2026-10-20): `FIXTURE_GEOMETRY` "placeholder"
(default, the primitives of 2026-10-14, `FIXTURE_STATUS = "placeholder until Task 19"`) or "twin"
(the `twin:` blocks of `hardware/fixtures/fixtures.yaml`); `MEDIA_GEOMETRY` "placeholder"
(default) or "twin" (sizes and masses of the I and M entries of `fixtures.yaml`). Switching
either default is a pre-registration item **[open]**; neither was put to Francis as a question
on its own. Q2, Q3 and Q16 were decided on 2026-10-23; the decided shallow bowl (5 to 7 cm deep)
matches the twin's 6 cm bowl, not the placeholder's 4.6 cm cap, but the switch itself was not
decided.

| Pair | Primitive | Real target (spec 6.1) | Physical fixture (FIX, proposed) | Simulated, placeholder (default) | Twin (option) | Force limit, N (tasks.py) | In H3 |
|---|---|---|---|---|---|---|---|
| S1 | wipe | flat laminated tile 30 x 30 cm | glazed ceramic tile 300 x 300 x 8 mm, 1.4 kg, on 4 printed stops (Q16) | box tile 30 x 30 x 1 cm | tile 8 mm thick | 20 | yes |
| S2 | wipe | concave stainless bowl, 24 cm | stainless bowl, rim 240 mm, 60 mm deep, flat base 100 mm, printed cradle ring (Q3) | spherical cap, sphere radius 18 cm, rim radius 12 cm (4.6 cm deep), tangent 5 mm box tiles | flat base r 5 cm plus a wall arc tangent to it, 6 cm deep | 20 | yes |
| S3 | wipe | convex 63 mm PVC pipe on a block | PVC-U d63 x 3.0 mm, 300 mm, axis 61.5 mm over the plate, two printed saddles | 63 mm cylinder along y on one 3 cm block | the same pipe on two saddles at y = +-0.13 m | 20 | yes |
| S4 | wipe | inside corner, two tiles at 90 deg | two S1 tiles, crease at x = 0.55 m, wall on 2 printed L-holders | floor tile and wall tile at 90 deg, wall on the floor tile | wall standing on the plate with two holders | 20 | yes |
| I1 | brush_pass | 50 mL centrifuge tube 30 x 115 mm, 15 g | PP self-standing tube, tape outline | rigid cylinder r 15 mm, h 115 mm, 15 g | equal | 30 | yes |
| I2 | brush_pass | 90 mm petri dish 90 x 15 mm, 20 g | PS dish with lid taped, weigh in Task 26 | rigid cylinder r 45 mm, h 15 mm, 20 g | equal | 20 | yes |
| I3 | brush_pass | 250 mL reagent bottle 60 x 140 mm, 90 g, damage limit 60 N | HDPE or PP bottle ballasted with water to 90 g | rigid cylinder r 30 mm, h 140 mm, 90 g | equal | 60 | yes |
| I4 | brush_pass | stainless spatula, 200 mm | stainless spatula, width and mass to measure, on 2 printed supports at y = +-0.08 m | rigid blade 12 x 200 x 3 mm, 30 g, on two 3 cm support blocks | equal until measured | 100 | yes |
| M1 | pick_place | flat microfibre cloth 20 x 20 cm | 200 x 200 mm, 12 g, hemmed; 24 cloths in rotation | 2D flex sheet, 11 x 11 vertices (2 cm), vertex radius 1 mm (a 2 mm sheet), 12 g | vertex radius 0.35 mm (the 0.7 mm layer) | 50 | no |
| M2 | pick_place | the same cloth crumpled (dropped from 30 cm, settled) | hung 10 to 30 cm over the plate and released | the M1 sheet after a seeded drop (lower edge 10 cm, upper 30 cm, settle 1.5 s, seed 3000 + pose) | the same with the 0.7 mm sheet | 50 | no |
| M3 | pick_place | kitchen sponge 10 x 7 x 3 cm | PU sponge, dry, one per session | 3D trilinear flex box, 6 x 5 x 3 vertices, 50 kPa, 12 g | equal | 30 | no |
| M4 | pick_place | dish brush, 25 mm handle, 30 cm | nylon dish brush, 300 mm, 60 g | rigid capsule r 12.5 mm, handle 220 mm, box head 40 x 60 x 25 mm, 292.5 mm overall, 60 g | 300.0 mm overall (handle cylinder 227.5 mm) | 50 | no |

Sources of the table: tasks.py `_TASKS`, `PLACEHOLDER_GEOMETRY`, `_twin_geometry`, `_media_twin`;
FIX table "Layout" and `fixtures.yaml` entries `S1_tile` to `M4_brush`; MEDIA section 1.

Effect of the twin geometry on the control pinch `ee87183ac012`, 5 poses per pair (FIX "Outcome
change", `experiments/sim/2026-10-20-fixture-twin/surface-ee87183ac012.json`): placeholder S1 5/5
(coverage 0.98), S2 3/5, S3 0/5, S4 0/5 (0.28); twin S1 5/5 (0.99), S2 0/5 (0.71, peaks 58 to
65 N), S3 0/5, S4 0/5 (0.27). The bowl's depth and profile decide S2 (Q3). Twin pose changes: S1
and S4 TCP 2.0 mm lower, S2 TCP up to 19.1 mm and the approach axis up to 11.2 deg steeper; no
reach error for a 150 mm gripper under either geometry (FIX "Digital twins").

Patches of the surface family (tasks.py docstring; `fixtures.yaml` `pattern.patch`)
**[proposed]** (T20 item 1; the real stencils follow them, **[decided 2026-10-23]** Q2): S1 20 x 20 cm, 100 cells, five 20 cm lanes at 4 cm; S2 the 2 cm cells
of the projected 20 x 20 cm square within 10 cm of the bowl axis, 80 cells, lanes clipped to 10 cm;
S3 20 cm along the axis by the upper 10 cm of arc (+-91 deg), 50 cells, five lanes at 2 cm of arc
(+-73 deg); S4 20 cm along the crease by 10 cm of floor and 10 cm of wall, 100 cells, lanes at
v = -8, -4, 0, 4, 8 cm, the commanded normal blending over +-2 cm at the crease. Coverage cells
2 cm (`CELL_M = 0.02`). Patches, cells and lanes are the same under both geometries (FIX).

Real-world pattern and measurement **[decided]** (spec 6.1): a stencil puts a 10 x 10 grid of
dry-erase dots on a 20 x 20 cm patch (for the bowl, pipe and corner the patch follows the
surface); a fixed overhead camera photographs it before and after; `biogripper trials coverage`
counts the cells cleared. **[decided 2026-10-23]** (Q2, silence rule): a 20 x 20 cm patch does not fit S2 (its corners lie
14.1 cm from the axis of a 24 cm bowl) or S3 (half the pipe's circumference is 9.9 cm) (FIX,
question 1), so the real stencils follow the simulated patches (80 and 50 cells;
printed stencils P5 to P8 in `hardware/fixtures/procurement.md`); S1 and S4 keep 20 x 20 cm.
FIX proposes 5 mm dots (`dot_diameter` 0.005) and a 30 s dry time before the wipe (assumptions).

### The wiping pad (surface family)

| Item | Value | Mark and source |
|---|---|---|
| Rule | the gripper picks a loose pad up from the tray where it lies and wipes with it; the pad is not part of the morphology and no pad-holder brick is added | [decided] PAD (Raman, request 10, 2026-10-16; option (c)) |
| What the pad stands for | the spec's 20 x 20 cm microfibre cloth, folded | [decided] PAD addendum 2026-10-17 12:35 (Francis) |
| Fold | `PAD_FOLD = "eight"`: 50 x 100 mm (50 mm along world x, across the lanes), 8 layers, 5.6 mm thick, 12 g | [decided] PAD addendum 2026-10-17 14:38 (Francis, "do (a) for now"); tasks.py `PAD_FOLDS`, `PAD_FOLD` |
| Fold of the real cloth in the trials | eight, as in simulation (`fixtures.yaml` `M1_M2_cloth.wiping_fold`) | [decided 2026-10-23] Q13 |
| Other folds kept for comparison | `"four"` 100 x 100 x 2.8 mm, 12 g (no gripper in hand lifts it as a block, SIZE); `"spike"` 20 x 20 x 5 mm, 2 g (the Task 5 pad, comparisons only) | [decided as options] SIZE; tasks.py |
| Layer thickness | 0.7 mm per layer (`CLOTH_LAYER_TH_M`), a dispatch estimate, not measured | [open] SIZE open item 2; `fixtures.yaml` `M1_M2_cloth.layer_thickness`: measure in Task 18 |
| Mass | 12 g, `media.cloth_mass_kg` (300 g/m2 x 0.04 m2, `source: default`) | [proposed] `hardware/calibration/params.yaml`; weigh in Task 18 |
| Model in the search | `PAD_MODEL = "block"`: 3D trilinear flex (8 nodes), collision vertices every 10 mm (`PAD_ELEM_M`), 2 layers (`PAD_GRID_Z`), vertex radius 0.5 mm, Young's modulus 200 kPa, Poisson 0.2, friction 0.6 (all `source: default`, Task 5 spike values) | [decided 2026-10-23] Q1 (the block in the rounds, arms and library run); values [proposed] tasks.py, `params.yaml` `media:` |
| Model to converge on | `PAD_MODEL = "sheet"`: the folded cloth as one draping 2D flex of the folded size, vertex radius half the folded thickness, vertices every 10 mm (`PAD_SHEET_ELEM_M`), inextensible edges, no bending stiffness (`PAD_SHEET_BEND_NM = None`), no self-collision | [decided as the target] PAD addendum 2026-10-17 14:38: "the draping sheet is the model to converge on; the block stands in only where runtime forces it, and prereg-v1 says so" |
| Sheet mesh convergence | does not converge: 375 trials, control `ee87183ac012`, S1 and S2, 5 poses; no pair of successive spacings agrees per pose on pass or fail and coverage within 0.1 (0 to 4 of 10 poses; 12.5 to 6.25 mm folded in eight, 10 to 5 mm folded in four); halving the timestep agrees in 1 to 5 of 10; a repeat run is bit-identical (10 of 10). Folded in eight the pick is stable (gripper carries 0.71 to 1.00 of the cloth's weight in all 50 trials); the flips happen in the raster (jaw tips on the tile in 5, 4, 8, 10, 10 of 10 trials from 12.5 to 6.25 mm; mean coverage 0.77, 0.74, 0.71, 0.69, 0.45) | [decided as a finding] CONV section 1 and 2; PAD result 2026-10-20 03:24 |
| Sheet spacing and solver | 10 mm, Newton at 1 ms; CG diverges, the halved timestep costs 1.5 x and converges nothing | 10 mm [decided 2026-10-23] Q1; solver [proposed] CONV section 5 items 1, 2 |
| Held rule | `PAD_HELD_RULE = "vertices"` (default): the mean of the vertices within 8 mm (`HELD_NEAR_M`) of a gripper contact at the end of the close stays within 2 cm. Option `"mass"`: held when the gripper carries at least `PAD_HELD_MASS_FRAC` = 0.5 of the cloth's weight, averaged over the last 0.2 s of the final 3 cm raise. The vertex rule covers 20 to 53 % of the vertices depending on the grid and, folded in four, calls 15 of 27 carried cloths lost; the mass rule removes the false losses, not the per-pose disagreement | default [proposed] SLIP; option [proposed] CONV section 2 and 5 item 3; "mass" with the sheet at the shortlist [decided 2026-10-23] Q1 |
| Coverage contact threshold | `CONTACT_THRESHOLD = "contact"` (default): a pad contact counts above 0.05 N (`CONTACT_MIN_N`). Option `"pressure"`: 0.05 N per 1 cm2 of vertex area (0.05 N on the 10 mm pad grid, 0.2 N on the 20 mm cloth grid). The pressure threshold returns the 8.3 and 7.1 mm means from 0.71 and 0.69 to 0.78 and 0.79 | default [proposed] T20; option [proposed] CONV section 5 item 3 |
| Sheet bending stiffness | none; no sourced value; option `PAD_SHEET_BEND_NM` swept 1e-4 to 1e-2 N m (bending length 1.6 to 7.5 cm folded in eight): 1e-4 raises agreement to 3 to 4 of 10 at mean coverage 0.46 to 0.57; 1e-3 and 1e-2 stop 1 to 5 of 5 bowl trials over 60 N | [proposed] none until the wiping coupon measures the bending length (ASTM D1388), CONV section 3 and 5 item 4 |
| Grasp rule | `PAD_GRASP = {"rule": "close"}` (default); option `{"rule": "press", "depth_m": d}` with `PRESS_MAX_N` = 10 N: no gain on 5 poses (fold eight: 1 and 0 successes against 1 for the close) | [proposed] close stays, CONV section 4 and 5 item 5 |
| Contact rule | `PAD_CONTACT_PRIORITY = 1`: the pad's own friction, solref 0.002 1 and solimp 0.99 0.999 0.0001 0.5 2 govern its contacts | [proposed] SLIP "Fix"; tasks.py; PAD "Result" |
| Start | `PAD_START = "tray"`: lying loose on the table at `PAD_TRAY_XY` = (0.45, -0.27) m (a tape outline on the real plate, FIX) | [decided as the rule, PAD]; parameter [proposed] SLIP |
| Close on the tray | `K_YIELD = 0.01` m/(s N): during the close the hand rises while the gripper presses on the table with more than 1 N, at most 10 cm/s | [proposed] SLIP; protocol.py |
| Grip after the lift | `PAD_REGRIP_G = None` (off; tested, not adopted) | [proposed] SLIP; protocol.py |
| Depth rule | `PAD_DEPTH_RULE = "straddle"`: no finger point over the pad's footprint above its top; the lowest finger point 0.4 x the pad thickness above the support (`TIP_GAP["pad"]`), so the fingers pinch its upper 60 %; "press" changed no outcome and is not adopted | [proposed] SIZE; protocol.py |
| Where each model runs | block in the rounds, arms and library run; sheet at 10 mm with the mass held rule for the shortlist, the videos and the paper; prereg-v1 states both | [decided 2026-10-23] Q1; which ranking selects and which enters H3: section 7 item 7 |

Cost per candidate on 12 processes (CONV section 6; CPU per candidate = 20 surface trials + 133 s
of instrument and media trials): block 413 s CPU, 3.4 min for a shortlist of 6, 1.0 h for 10
rounds of 10, 2.9 h for the three 100-candidate arms, 19 h for the 2,000-evaluation library run;
sheet at 10 mm 1,093 s, 9.1 min, 2.5 h, 7.6 h, 51 h; sheet averaged over 12.5, 10 and 8.3 mm
3,053 s, 25 min, 7.1 h, 21.2 h, 141 h. On 16 processes the times scale by 0.75.

What the sheet resolves (CONV section 5 item 6): for one design the mean surface coverage over S1
and S2 (10 trials) moves 0.69 to 0.77 between 12.5 and 7.1 mm and up to 0.08 with the timestep;
the standard error of a 10-trial mean is 0.07 to 0.12. Differences between designs below about
0.1 in mean surface coverage are not resolved by the sheet. CONV adds: if the sheet is used at
the shortlist, run each surface trial on 12.5, 10 and 8.3 mm and average; QF item 1 recommends
the 10 mm sheet alone (section 13).

### Media models (media family, outside H3)

Defaults **[proposed]** and options (MEDIA section 5; tasks.py; protocol.py; defaults unchanged
by MEDIA):

| Parameter | Default | Option and effect | Source |
|---|---|---|---|
| `MEDIA_CONTACT_PRIORITY` | 1 (the pad's contact rule for cloth and sponge) | 0 per task (`obj["media_priority"]`). With priority 1 the 2F-85 tips stop on the cloth's 1 mm vertex spheres, press the cloth into the table (16 to 21 N) and ride up; peaks 22 to 61 N in the lift, 5 of 5. With averaged contact the tips sink through the cloth to the table | SIZE; MEDIA section 3 |
| `MEDIA_HELD_RULE` | "vertices" | "mass" (weight share at least 0.5): control M2 0 to 5 of 5, M1 0 to 2 of 5, fixture M2 1 to 4 of 5 | MEDIA section 5 |
| `CONTACT_THRESHOLD` (media) | "contact" | "pressure": 1 of 40 outcomes changes under the vertex rule | MEDIA section 5 |
| `MEDIA_GEOMETRY` | "placeholder" | "twin": 0.7 mm cloth, 300 mm brush | MEDIA section 1 |
| `placement` (brush pass, pick and place) | `CALIB_PLACES["default"]` (rule 5: fingertips at most 40 mm below the object top, tool axis) | "deep_gap" (up to 100 mm, under the fingertip-gap centre): control I1 and I3 0 to 5 of 5 each; no change for the fixture | MEDIA section 4 and 5 |
| Sponge grid | 6 x 5 x 3 trilinear (`SPONGE_GRID`) | 11 x 8 x 4 and 21 x 15 x 7 agree on success, held state, weight share and margin in all 10 trials per grid pair; the peak of the one held pose does not converge (596, 617, 71 N) | MEDIA section 2 |
| Cloth grid | 11 x 11 at 2 cm, `impratio` 1 on M1 and M2 | a finer cloth grid not run | T20 item 3; MEDIA "What stays open" |

Material values (`params.yaml` `media:`, all `source: default`) **[proposed]** until the Task 18
media models: sponge 50 kPa, Poisson 0.1, 12 g, friction 0.8; cloth 12 g, friction 0.6;
instruments and brush friction 0.5; table and fixtures 0.6. MEDIA finds that no setting measures
the spec's cloth grasp on M1 without an artefact; the closest is priority 1 with the mass held
rule, read with the peak force flagged (MEDIA short answer 3). M4 fails for both designs (the
brush head sinks to the table, weight share 0.44 to 0.48).

## 3. Scene and policy primitives

### Scene

- Back end: MuJoCo 3.15.x only, no Genesis **[decided]**
  (`docs/decisions/2026-10-14-sim-backend.md`, confirmed by Raman, request 9).
- Arm: UR5e from MuJoCo Menagerie, vendored unchanged into
  `assets/arms/menagerie/universal_robots_ur5e/` (commit `d7b481b`), the gripper at its
  `attachment_site` **[decided]** (D6). The UR5e is the only arm in the simulation protocol and
  the UR5e-mounted trials; the Kinova Gen3 comes later for separate tests **[decided]** (D6
  addendum 2026-10-17, Francis).
- Base: a static platform box, top at 0.75 m **[decided]** (D6, Raman 2026-10-16, request 1:
  average table-top height); the per-family height is fixed at G1 **[open]** (not among the
  questions put to Francis): tasks.py uses 0.75 m for every pair (`Task.platform_height_m`), the
  table top equals the platform top (`Task.table_top`), the work centre is 0.45 m in front of the
  base axis (`X0`). FIX builds one 18 mm plywood plate (600 x 800 mm, the simulated table) level
  with the platform top, every fixture on two 8 mm locating pins at the work centre, +-2 mm.
- Integrator `discrete` for scenes with an elastic flex, elliptic cones, `impratio` 10 (1 for
  M1, M2), 1 ms step **[proposed]** (T20, inherited from the Task 5 decision).
- `gravcomp` on the UR5e bodies; IK seeded towards the target, solutions with the elbow less
  than 10 cm above the base rejected; damped least squares (damping 1e-3, joint limits minus
  0.05 rad, one iteration per 1 ms step) **[proposed]** (T20 item 11; sim-backend decision).
- Gripper body masses **[proposed]** (INFILL, orchestrator's decisions 2026-10-20 11:18; MJM):
  compiled designs simulate at their compiled part masses (`build_mjcf(..., part_masses=)`, the
  runner's row key `mjcf_mass` "compiled"; "box" with `--no-cad`); finger parts without a body
  (return strip, link loops, lock parts) are spread over the segments by pitch; wrist parts stay
  on the box estimate; brass inserts and spool servos sit on no body. On the fixture
  `a460bbd39fbb` the gripper goes from 69.2 g (box) to 117.7 g; no S1 or I1 outcome of the
  fixture or the control changes (MJM "Protocol, before and after").
- Part masses come from the mass model **[proposed]** (MASS section 1; INFILL;
  `biogripper/grammar/effective.py` `MASS_RULE = "shell_area"`): shell from the part's surface
  area and the profile's wall loops, infill the design's explicit `infill_pct`, else the
  material profile's (TPU 95A 8 %, PLA and PETG 15 %, `hardware/print-profiles/materials.yaml`);
  median absolute error against 617 sliced parts 5.2 % (the old 0.35 shell rule: 38.5 %).

### Primitives (identical for every gripper) [decided as primitives, parameters proposed]

The three primitives and their headline parameters are the spec's (spec 6.2, proposed
2026-10-05, confirmed in substance by D11); the detailed rules are the sim-engineer's (T20,
SLIP, SIZE, CONV, MEDIA) and proposals. Constants from protocol.py.

| Primitive | Real (spec 6.2) | Simulation (protocol.py) |
|---|---|---|
| wipe | approach, press the medium onto the patch to 5 N, raster five 20 cm lines at 4 cm spacing at 5 cm/s with the normal force regulated by the wrist F/T sensor (UR force mode or an admittance loop in airo-mono), lift | pick the pad from the tray (section 2), carry at 20 cm/s (`TRANSIT_SPEED`) via 20 cm over the table (`SAFE_Z_M`) to 1 cm above the raster start (`HOVER_M`), descend under the admittance until F > 2.5 N, settle 0.5 s, raster at 5 cm/s (`RASTER_SPEED`), lift 3 cm. Admittance dz/dt = -0.004 m/(s N) x (5 N - F) (`K_ADM`, `WIPE_F`), at most 2 cm/s (`V_ADM_MAX`), F filtered at 5 ms (`F_TAU`); F is the wrist reading, the normal-force vector of pad and gripper on fixture and table along the commanded normal (T20 item 8). Protective stop at 3 x the pair's limit (`PROTECTIVE_STOP_X`) |
| brush_pass | grasp the instrument at its pre-sampled pose, lift, move it through the fixed brush station three times (10 cm path, 3 N lateral contact set by the station's height), return, release at the target | grasp, lift 10 cm over 1 s (`LIFT_M`, `LIFT_S`), 3 N lateral force along world x at 2 Hz for 5 s at the object's far point (`BRUSH_N`, `BRUSH_HZ`, `BRUSH_S`), then gravity along +-x, +-y, +-z for 1 s each (`SHAKE_S`) |
| pick_place | approach, close, lift 10 cm, hold 5 s, place at the target, release | grasp, lift 10 cm over 1 s, hold 5 s (`HOLD_S`); no place step in simulation |

The real brush station sits at (0.45, +0.27) m for the whole session (FIX "Layout"; `fixtures.yaml`
`brush_station`: the M4 dish brush product, 3 N, 10 cm, 3 passes) **[proposed]**.

Grasp placement for every pair (protocol.py docstring; T20 item 5) **[proposed]**: descent at
10 cm/s (`DESCENT_SPEED`) to the planned depth, fingertips at most 40 mm below the object top
(`ENGAGE_M`), raised until no finger point lies over the object's footprint (0.5 mm clearance,
`CLEAR_M`) and the lowest finger point stays above the support by `TIP_GAP` (pad 0.4 x
thickness, rigid objects and sponge 3 mm, cloth 1 mm); contact guard 1 N (`GUARD_N`); 0.2 s for
the arm to arrive (`ARRIVE_S`), close over 0.3 s (`CLOSE_S`), hold 0.3 s (`CLOSE_HOLD_S`).
Instruments: the jitter moves the object and the policy centres the fingertip gap on its actual
axis; the fingers start open (T20 "Two protocol changes" item 2, orchestrator, proposed).
Option `placement` "deep_gap" for brush pass and pick and place: section 2, media table.

Force target **[proposed]** (spec 6.3; T20 item 7; protocol.py `F_TARGET_N = 10.0`): the grip
level g* in [0, 1] at which the grip on a fixed rigid 30 mm cylinder reaches 10 N, grip =
number of fingers x the smallest per-finger normal force; bisection with six halvings once
per design; a design that cannot reach 10 N uses g* = 1. The test cylinder's placement follows
`CALIB_PLACE` ("deep_gap" since 2026-10-23, item 4; option "default", rule 5; section 4). PROBE
("Grip target", the 2026-10-19 design set):
36 of 40 blind designs never reach 10 N, 32 of them because fewer than all fingers touch the
cylinder (placement, not the actuators); with "deep_gap" 13 of 40 reach 10 N (default 4); on the set redrawn on 2026-10-21, 6 of 40 with
"deep_gap" against 1 of 40 with the T20 placement (`docs/decisions/2026-10-23-b3-probe.md`). PROBE
proposes a `grasp_status` flag ("cannot grasp" under 1 N at g = 1, "weak" 1 to 10 N, "ok"),
not implemented; a threshold in the protocol is a pre-registration item **[open]** (not among
the questions put to Francis).

Poses **[proposed]** (spec 6.2; T20 item 2; tasks.py `YAWS_DEG`, `JITTER`): five per pair,
yaw 0, +15, -15, +30, -30 deg about the approach axis relative to the design's reference
finger, xy jitter within +-1 cm drawn once with seed 20261014 and stored as data in `JITTER`.
Surfaces: the jitter shifts the fixture against the robot's belief; instruments: it moves the
object; media: it offsets the hand. The same five poses run in simulation and on the robot
(spec 6.2) **[decided]**.

## 4. Simulation metrics, success per pair, composite score

### Per trial (protocol.py) [proposed unless marked]

| Family | Success (simulation) | Quality |
|---|---|---|
| Surfaces | coverage >= 0.9 (`COVERAGE_OK`) and peak force < the pair's limit and the pad held after the final 3 cm raise (`PAD_HELD_RULE`: "vertices" within 2 cm, `SLIP_M`, by default; "mass" as an option) | coverage |
| Instruments | object within 2 cm of its grasp frame (flange frame) after the brush phase and the six-direction shake, and no simulation instability | hold margin / 30 N |
| Media | object (flex: `MEDIA_HELD_RULE`, by default the mean of the vertices within 8 mm of a gripper contact at the end of the close) within 2 cm after the 5 s hold | hold margin / 30 N |

- Coverage (code): the fraction of patch cells overlapped by more than 1 mm (`CELL_TOL_M`) by the
  bounding box of the pad's contact points carrying more than `CONTACT_MIN_N` = 0.05 N
  (`CONTACT_THRESHOLD` "contact"; option "pressure", section 2), sampled every 5 steps in samples
  where the pad carries at least 1 N. The spec's wording is "the fraction of 2 cm cells touched
  by the pad with normal force at least 1 N" (spec 6.3); the code's rule is the operational
  reading (section 13).
- Hold margin: downward force rising 1 N per 0.5 s from 1 N, the last force held within 2 cm,
  capped at 30 N (`MARGIN_STEP_N`, `MARGIN_DT_S`, `MARGIN_CAP_N`) [decided in spec 6.3].
- Peak force (damage proxy input): the largest 5 ms-filtered total normal force of gripper and
  pad on the target, medium or, for the wipe, fixture and table, from the descent to the margin
  test. MEDIA "What stays open" item 4: the 2F-85 control pushes the table with 17 to 33 N when
  its tips close at table level on M1, I4 and M4, which no media or instrument peak counts.
- Effort: the time mean of the summed |actuator force| over the maximum, over the gripper's
  actuators (T20 item 10).
- `pad_support` (the weight share carried at the end of the final raise) is recorded on every
  wipe trial (the block reads 1.00, CONV section 2).

### b3 probe (descriptor b3, section 5) [decided 2026-10-23, item 4; sentinel form recorded]

Defaults since 2026-10-23 (item 4 by silence; `docs/decisions/2026-10-23-b3-probe.md`):
`PROBE_MODE` "held_ramp", `PROBE_CAP_MM` 100 mm, `CALIB_PLACE` "deep_gap". The table keeps the
T20 values in the "Default" column as the record of what the options were.

| Parameter | T20 value (default until 2026-10-23) | prereg-v1 value since 2026-10-23 | Source |
|---|---|---|---|
| `PROBE_MODE` | "step": 20 g cylinder, averaged contact, 5 N at the centre of mass switched on for 0.5 s per axis, both axes on one grasp, no held check | "held_ramp": 88 g (solid PLA 30 x 100 mm), stiff contact through "solmix", 5 N at the centroid of the finger contacts, ramped over 0.5 s and held 0.3 s, each axis on its own grasp, held check before the probe (rest drift under `PROBE_HELD_M` = 5 mm over `PROBE_REST_S` = 0.3 s with the gripper in contact; otherwise `probe_grasp: "none"`, no probe, b3 = 5 N / cap) | protocol.py `PROBE_MODES`; PROBE "Fix" |
| `PROBE_CAP_MM` | 50 mm (`PROBE_CAP_T20_MM`): floor and lost value 0.1 N/mm, the first inner edge, so bin 0 never fills | 100 mm: lost value 0.05 N/mm (`B3_LOST_N_PER_MM`), bin 0 means "lost on at least one axis, or no grasp"; edges unchanged | protocol.py; B3 option A |
| `CALIB_PLACE` | "default": test-cylinder top at most 40 mm above the deepest gripper point, tool axis | "deep_gap": up to 100 mm, under the fingertip-gap centre; sets g* for the trials too (control 0.141 to 0.172 on 2026-10-23) | protocol.py `CALIB_PLACES`; PROBE |

Numbers of 2026-10-20 (PROBE "Before and after", on the 2026-10-19 design set, 30 of whose 40
designs fail today's rules; 42 designs: fixture, control, 40 blind of seed 1001 on commit
9926040): the T20 probe keeps no grasp on both axes (41 lose the cylinder on both, all 42 in bin
1 at the 50 mm cap, bin 0 at 100 mm); "held_ramp" keeps 1; "held_ramp" with "deep_gap" keeps 5
(6.50 to 299 N/mm, all in bin 4, all finger sets on the 2F-85 host) and 37 are lost or not
grasped. With any option b3 carries about one bit (held or not) on today's designs: grasps that
hold measure 2.26 to 500 N/mm, above the top inner edge (3 N/mm) for all but one. 39 of the 40
blind designs do not hold the cylinder at rest before any probe (PROBE "Cause").

Decided (item 4, silence rule): probe cap 100 mm (bin 0 reachable, edges unchanged), the
held-check probe ("held_ramp") with the cylinder placed in the fingertip gap ("deep_gap"), "no
grasp" recorded as a sentinel. The `biogripper arm` commands pass `--probe-mode`,
`--calib-place` and `--probe-cap-mm` and otherwise take the module defaults
(`biogripper/grammar/cli.py`; `docs/decisions/2026-10-20-prereg-code-alignment.md` section 3).

Sentinel form **[recorded 2026-10-23: the sim-engineer's choice within item 4]**
(`docs/decisions/2026-10-23-b3-probe.md`, "Sentinel form"): a flag, with the lost value in bin 0.
"No grasp" (the held check fails) records `probe_grasp: "none"`, `probe_lost_axes: 2`, no
probe, `b3_lost: true` and b3 = 5 N / 100 mm = 0.05 N/mm exactly (`protocol.B3_LOST_N_PER_MM`),
which the composition archive places in b3 bin 0 like any candidate. A cylinder lost on one axis
after a held rest reads the cap on that axis, falls under 0.1 N/mm and is flagged `b3_lost` as
well. The flag is in every probe record and sim row (`protocol.b3_lost(rec)`); in the archive the
sentinel is readable from the stored raw b3 (0.05 means both axes lost or no grasp). The reason
given: the archive carries the flag form without a schema change or a code branch, while a value
outside the grid (B3 option C) needs a skip in `try_insert` and leaves the candidate out of
every cell, and a NaN would be clipped by `searchsorted` into bin 4. So b3 bin 0 means "not
held on at least one axis, or no grasp"; a held grasp with a mean displacement between 50 and
100 mm also lands there with `b3_lost` False (none among the 42 designs of the diagnosis). The
registrar records the form as consistent with the decided text and with section 5 finding 1.

Diagnosis on the redrawn 40 blind designs (`experiments/archive/b3-probe-designs-2026-10-21.json`;
tables `experiments/archive/b3-probe-diagnosis-2026-10-23.txt`): before (step, 50 mm, T20
placement) bins 0 / 40 / 0 / 0 / 0; after (the new defaults) 38 / 0 / 0 / 0 / 2; all 38 in bin
0 as "no grasp"; 2 kept (3.81 and 17.6 N/mm, bin 4, finger sets on the 2F-85). With the fixture
and the control (42 designs): 39 / 0 / 0 / 0 / 3.

Trial grip level and probe placement **[registrar proposal, for Francis's signature]**. Since
2026-10-23 `CALIB_PLACE` "deep_gap" places the one test cylinder of both the force target and
the probe (`protocol.design_calibration`), so it sets g*, the grip level of every trial, as well
as b3. The draft's table showed the g* move when item 4 was put ("moves g*, control 0.141 to
0.188", quoted in `docs/decisions/2026-10-23-b3-probe.md`), so the decided item covers it. On the
redrawn 40 blind designs 6 reach 10 N with "deep_gap" against 1 with the T20 placement; the
control's g* is 0.172 under "deep_gap" and 0.140625 under the T20 placement (same entry;
`tests/sim/test_protocol.py`). The brush-pass and pick-and-place trials grasp under `placement`
"default" (rule 5, fingertips at most 40 mm below the object top; section 2, media table), so g*
is now set at a placement those trials do not grasp at. Proposal: two settings, `CALIB_PLACE`
for the force target (g*) and a separate probe placement for b3, both recorded in
`protocol_settings()`, with "deep_gap" as the default of both, the value item 4 decided; no
decided value changes, and a later amendment can move one without the other. Alternative: g* on
the T20 placement, where the trials grasp, which leaves 39 of the 40 redrawn blind designs short
of 10 N and so at g* = 1, full grip.

### Composite score (the fitness of the composition archive) [weights decided as proposal]

Weights (`experiments/prereg/score-weights.yaml`, status "proposal, not frozen"; spec 6.3
"initial proposal", frozen at G1): success 0.50, quality 0.15, damage 0.15, cost 0.10,
effort 0.10. The composite is the fitness of the composition archive in every arm **[decided]**
(D5).

Terms as `biogripper/critics/task.py` computes them **[proposed]**:
- success, quality, damage proxy, effort: means over pairs of the means over poses;
- damage enters as 1 - mean min(1, peak force / pair limit);
- cost enters as 1 - mean(print time / 4 h, grams / 100 g, inserts / 12, support fraction / 0.2),
  clipped to [0, 1], 0.5 when the slicer did not run (`COST_REF`);
- effort enters as 1 - min(1, effort / 10) (`EFFORT_REF`).

The spec lists part count and assembly steps among the cost terms (spec 6.3); `task.py` does
not use them (section 13). Grams come from the slicer when it runs; per-part infill reaches the
slicer only for explicit `infill_pct` (`docs/decisions/2026-10-20-slicer-infill-and-strip-check.md`).
The paper reports the components and the Pareto fronts (success against cost, success against
damage proxy) beside the composite **[decided]** (spec 6.3).

## 5. Quality-diversity setup

### Per-brick archives (descriptive, outside the hypotheses)

[decided as structure: D5, confirmed by Raman, request 4; bench details proposed by the
sim-engineer; the tips options of version 6 decided 2026-10-23, Q21; the segment bench of
version 9 decided 2026-11-06, orchestrator, `docs/decisions/2026-11-06-bench-v9-option-b.md`]
Numbers from `experiments/bricks/bench.yaml` (version 9 since 2026-11-09: the segment group
changed in version 9, the tips in versions 6 to 8, the wrist group last in version 5 with the
`wrist` drive) and `experiments/bricks/README.md`. pyribs `GridArchive` 8 x 8 per family, 2,000 evaluations per
family (`search.evals`), first 200 uniform random, then a uniformly chosen elite plus Gaussian
noise of 0.1 of each range, batches of 32, seed 6001 (first run) and 6002 (re-run with the
fitted parameters). Invalid candidates count against the budget. Calibration coupons: 3 elites
per family with fitness at least 0.7 of the best (`min_fitness_ratio`); the coupon rules and the
noise floor follow the settings table.

| Group | Families (bench.yaml) | d1 (8 bins) | d2 (8 bins) | Fitness |
|---|---|---|---|---|
| Tips | pad_plain, pad_scales, pad_pocket, pad_bristle, tip_bistable, tip_nail_scoop, pad_microspine, pad_tread, pad_core | contact patch area on a plane at 5 N, 0 to 256 mm2 | lateral-to-normal force ratio on a textured plane, 0.4 to 2.0 | 0.7 fraction of patch cells above 0.5 x the mean cell force + 0.3 (1 - cost); tip_nail_scoop 0.35 cells + 0.35 cloth lift + 0.3 (1 - cost) |
| Wrists | wrist, dxl_wrist, wrist_cross_flexure, wrist_buckle_ring (`wrist_waterbomb` retired 2026-11-14, status `unavailable`, `docs/decisions/2026-11-14-retire-waterbomb-miura.md`: still in the bench.yaml list, skipped by `bricks qd --all`, not searched) | lateral compliance at the TCP, 0.1 to 1000 mm/N, log | bend reached (active) or bend under the load (passive), 0 to 180 deg | 0.7 load margin + 0.3 (1 - cost); 300 g payload and 5 N at a TCP 100 mm past the hub seat |

Bench settings since 2026-10-19 (all [proposed] except question 21, decided 2026-10-23; they
freeze with bench.yaml):

| Setting | Value | Source |
|---|---|---|
| Families added (version 4) | rolling_contact (two coupled cam hinges), pad_microspine (one compliant cell per spine, drags both ways), wrist_buckle_ring (two-branch tilt hinge); coverage 0.062, 0.328, 0.141 | `docs/decisions/2026-10-20-rolling-microspine-buckle-benches.md` |
| Families added (version 5) | pad_tread (1 mm land and groove cells, pattern friction multiplier, ridge pair as metrics), pad_core (profile stiffness as a Winkler bed); coverage 0.281 and 0.172 | `docs/decisions/2026-10-20-tread-core-benches.md` |
| Frozen keys | `search.frozen: {pad_plain: [infill_pct, skin]}` held at the YAML defaults (15, none) | same |
| Scoop run | lift fraction averaged over `press_ladder_n` [0.5, 1.0, 1.5, 2.0] N at 10 mm/s (`push_steps` 1400; was one 1 N press at 20 mm/s): 0 of 18 nearby geometries flip with pad infill, against 9 of 18; the tip_nail_scoop archive re-run on it | `docs/decisions/2026-10-20-scoop-bench-ladder.md` (orchestrator, 10:38); MASS section 3; commit 29b6aca |
| tip_nail_scoop hinge | when only the relief clause fails, hinge, nail tail and pocket move distally by the shortfall while 3 mm of tang stays in the sleeve; 180 of 195 relief-only failures become valid, bench validity of uniform draws 39.0 % to 77.9 %, every valid part byte-identical | `docs/decisions/2026-10-20-nail-scoop-hinge-shift.md` (orchestrator, 11:28) |
| Body masses on the benches | `body_mass: box` (the archives on disk); `compiled` (the brick's CAD pieces through the mass model) for the seed-6002 re-run of every archive after the G1 coupons; stored elites are not re-scored before that | bench.yaml; INFILL orchestrator's decisions 11:18; MJM "Effect on the stored archives" (compiled moves 13 of 30 fin_ray and 6 of 21 vertebra cells, 11 of 20 nail-scoop cells) |
| Bench print mass | genome's explicit `infill_pct`, else the material profile's (TPU 95A 8 %, PLA and PETG 15 %); the archives on disk ran with 15 % for every material | bench.yaml `cost`; INFILL |
| Vertebra stiffness law | phi = the printed solid fraction of the web (`effective.web_fill_fraction`); a TPU 95A web up to 1.94 mm prints solid; default vertebra 3.016 to 6.739 N mm/rad; k0 = 1.0 until the Task 18 fit | MASS section 2 |
| Tips fitness options (question 21) **[decided 2026-10-23]** | version 6: stall cap on (carriage under 25 of 50 mm or lateral-to-normal ratio above 2.0: d2 2.0, flag `stalled`, a flagged elite is never a coupon), pitch hold-off on (2 deg margin), `min_contact_fraction` null, `pitch_lock_exempt` on (only tip_bistable declares it), `bistable_leaf_travel` "inversion" (1.47 mm), `search.frozen.tip_bistable: [material]` (tpu95a); all options off reproduces version 5 | bench.yaml `groups.tips.options`, `search.frozen`; `docs/decisions/2026-10-23-bench-v6-tips.md` section 1; TIPS; `docs/research/2026-10-20-bistable-bench.md` |
| Tip archives under version 6 (seed 6001, 2,000 evaluations each) | best / QD / coverage: pad_plain 0.926 / 5.95 / 0.109; pad_scales 0.885 / 8.40 / 0.203; pad_pocket 0.842 / 4.78 / 0.094; pad_bristle 0.841 / 14.78 / 0.328; tip_bistable 0.762 / 1.52 / 0.031; tip_nail_scoop 0.905 / 13.31 / 0.281; pad_microspine 0.920 / 18.09 / 0.313; pad_tread 0.879 / 14.55 / 0.266; pad_core 0.800 / 29.08 / 0.750. No version 6 best on the pitch stop; all 26 tip coupons change parameters against `hardware/calibration/coupon-plates/manifest.yaml`; the plates are not regenerated; pad_miura has no archive (retired 2026-11-14, status `unavailable`, `docs/decisions/2026-11-14-retire-waterbomb-miura.md`) | `docs/decisions/2026-10-23-bench-v6-tips.md` sections 2 and 3 |
| `wrist` archive with its own drive (2026-10-23) | `servo` searched (XL330, XC330, XM430: it changes the margin and d2); 5 elites, coverage 0.078, QD 4.297, best 0.902; 4 of 5 hold the D5 load; every elite in d1 bin 7 | `docs/decisions/2026-10-23-wrist-archive-drive.md` |
| Version 7 (2026-10-26): `tip_corner_scraper` | the tips group's plane and textured runs plus a corner run (task S4's inside corner, 5 N down the bisector, 50 mm drag, tilts 0, 5, 10 deg, cloth as a 1.4 mm Winkler layer at 200 kPa); fitness 0.35 cells + 0.35 corner + 0.3 (1 - cost), standing until prereg-v1; archive seed 6001: coverage 0.188, 12 elites, best 0.740, QD 7.34, 114 invalid; 9 of 12 elites on a parameter stop; the nine version-6 tip archives stand. These are the solid wedge's numbers (designs without `form`). Since 2026-11-14 the brick is a catfish-tooth lip (`form: tooth`, new parameter `neck_mm`, `docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md`): this archive is stale (wedge genomes), its re-run with the lip is owed by the sim-engineer, and the bench and MJCF still simulate the lip as the rigid wedge, with no neck hinge and no calibrated neck stiffness (`neck_bend` on the `csl_*` coupons, `hardware/calibration/coupons.yaml`, not printed) | `docs/decisions/2026-10-26-tip-corner-scraper-bench.md` sections 2, 4, 6 [proposed] |
| fin_ray and dxl_joint re-run (2026-10-26; superseded by the re-runs of 2026-11-05 and 2026-11-09) | after the tip-section rule, the built-section MJCF box and the 18 mm fin_ray law: fin_ray 28 elites, coverage 0.438, QD 19.75, best 0.791; dxl_joint 19 elites, 0.297, 12.74, 0.799; all six coupon designs of the two families change | `docs/decisions/2026-10-26-finray-dxl-archive-rerun.md` section 1 |
| Version 9 (2026-11-09): segment bench **[decided 2026-11-06, orchestrator, `docs/decisions/2026-11-06-bench-v9-option-b.md`]** | elliptic friction cones (`cone: elliptic`; build_mjcf's pyramidal before; the tips bench already used elliptic); enclosing force and conformity averaged over the whole hold (`average_steps` 1000 = `hold_steps`; 200 before); every evaluation the mean of `replicates` 8 runs of the free curl and the grasp, each from `qpos0` of every hinge and slide joint + N(0, `qpos0_jitter` 1.0e-9 rad or m); d1 (tip stiffness at rest) computed once on the unjittered model. Seed rule: `replicate_rng(family, params, gc)` seeded by `replicate_seed` 20261106, the CRC32 of the family and the CRC32 of the canonical parameter JSON (sorted keys), so a candidate gets the same score in any run, process or order. Fitness, d2, enclosing force and conformity are the means; the population sd is stored as `fitness_sd` (with `curl_sd_deg`, `enclosing_force_sd_n`, `conformity_sd`, `replicates`) in `evals.csv` and the elites' metrics; an unstable replicate makes the evaluation invalid; without the version-9 keys the bench is version 8. Tips and wrists unchanged (the first 50 evaluations of pad_core and wrist_cross_flexure at seed 6001 identical in every field but `ms`) | bench.yaml `groups.segments`; `biogripper/sim/bench.py`; `docs/decisions/2026-11-09-bench-v9-segments.md` "What"; `tests/sim/test_bench_v9_segments.py` |
| Why version 9 | on version 8 a 1e-9 to 1e-7 perturbation moved a segment design's fitness by up to sd 0.246 (jamming_string), 0.141 (log_spiral), 0.068 (fin_ray), 0.054 (vertebra); 31 of 252 coupon comparisons were not supported; option A (no cone change) rejected for its residual 0.060 and 0.040 in jamming_string and log_spiral | `docs/decisions/2026-11-06-segment-bench-noise-floor.md`; `docs/decisions/2026-11-06-bench-v9-option-b.md` |
| Wrist archives re-run (2026-11-05, after the infill rule, the mass model and the root box) | elites / coverage / QD / best: wrist_cross_flexure 15 / 0.234 / 8.84 / 0.950; wrist_waterbomb 6 / 0.094 / 3.44 / 0.869 (retired 2026-11-14, status `unavailable`; archive kept in `experiments/bricks/wrist_waterbomb/` as a record, not searched; `docs/decisions/2026-11-14-retire-waterbomb-miura.md`); wrist_buckle_ring 9 / 0.141 / 5.71 / 0.898; dxl_wrist 7 / 0.109 / 6.19 / 0.935; `wrist` 5 / 0.078 / 4.30 / 0.902 (same elites) | `docs/decisions/2026-11-05-stale-archive-reruns-2.md` |

Stale archives **[recorded]**: every archive written before the print-profile infill rule
(6d55d8d), the mass model (20a2ce5) or the MJCF root box (a4636b7) was re-run at seed 6001:
flexure, jamming_string, log_spiral and rolling_contact on 2026-11-04
(`docs/decisions/2026-11-04-stale-archive-reruns.md` section 1); the four other wrist families
(one of them `wrist_waterbomb`, retired 2026-11-14), `wrist`, fin_ray, vertebra and dxl_joint on 2026-11-05
(`docs/decisions/2026-11-05-stale-archive-reruns-2.md`); the seven segment archives again under
version 9 on 2026-11-09. The ten tip archives were identical under the 2026-11-04 test; pad_plain,
pad_scales and pad_pocket had been re-run on 2026-11-04 with `material` frozen at tpu95a
(bench.yaml version 8, Q27 decided 2026-11-03; best 0.907, 0.867, 0.821, coverage unchanged;
`docs/decisions/2026-11-04-pad-material-frozen.md`). pad_miura has no archive and is retired
(2026-11-14, `docs/decisions/2026-11-14-retire-waterbomb-miura.md`). The tip_corner_scraper archive among the ten is the wedge's and stale since the
lip of 2026-11-14 (version 7 row above). Every later change to
masses or MJCF bodies on the benches makes the archives stale again (2026-11-05 entry, "Open" 4;
section 15 item 35).

Calibration coupons from the archives (spec 6.5 and 7; plan Task 18 step 1;
`biogripper/compiler/cad/coupons.py`; `hardware/calibration/coupon-plates/README.md`):

- Spread rule **[decided as rule, spec 6.5, D5]**: three elites per family with fitness at least
  0.7 x the best (`search.coupons`, `search.min_fitness_ratio`), the best as e1, spread over the
  grid; the medoid of the three is held out (plan Task 18 step 1, "the middle one of the three",
  **[proposed]**); a stalled tip elite is never a coupon (Q21). jamming_string has three coupons
  since 2026-11-09 (all eight elites within 0.7 x best), e3 held out
  (`docs/decisions/2026-11-09-bench-v9-segments.md`, "Calibration coupons").
- `vertebra_hrl` **[decided 2026-11-05, cad-engineer, `docs/decisions/2026-11-05-vertebra-half-round-lock-coupon.md`]**:
  a conditional coupon for `joint_stiffness_law.vertebra.half_round_lock`, added only while no
  vertebra calibration elite has `joint: half_round_lock`: the first of the archive's
  half_round_lock rows ordered by material (PLA or TPU 95A first), fitness, eval index and cell;
  otherwise skipped with the reason stated; no `_lock` variant. Skipped since the version-9 re-run:
  vertebra_e1 ((1,5), 0.890, TPU 95A) and vertebra_e3 ((3,2), 0.749, held out) are half_round_lock
  elites, so the key is fitted on vertebra_e1 (tendon curl, 0.011 N at 20 mm) and checked on
  vertebra_e3 (thread and mass, 0.19 N at 20 mm) (bench-v9 entry, "Calibration coupons"). The
  2026-11-05 pick, (3,3) at 0.7245, was a single draw above its perturbed range of 0.509 to 0.658
  on version 8 (`docs/decisions/2026-11-06-segment-bench-noise-floor.md`).
- `vertebra_e*_lock` **[decided 2026-11-06, sim-engineer, `docs/decisions/2026-11-06-segment-bench-noise-floor.md` Part B]**:
  a held-out check of `joint_stiffness_law.vertebra.half_round_lock`, not a fit (`fits` names no
  params.yaml key, `scripts/fit_coupons.py` skips them); predicted by `coupons.lock_prediction`
  with the MJCF's joint-key rule (`build_mjcf.joint_stiffness_key`: default, then five
  half_round_lock joints). On the version-8 elites only vertebra_e2_lock resolved the factor (a
  factor of 2.0 against 1.0 moved its predicted tip stiffness by 51.1 %, e1_lock and e3_lock by 2.0
  and 2.1 %); not re-measured on the version-9 elites (lock tip stiffness 0.000529, 0.241 and
  0.009344 N/mm). vertebra_e1_lock now checks the factor on the elite it is fitted on (bench-v9
  entry, "Open" 1).
- `joint_stiffness_law.vertebra.factor` **[open]**: one coupon since 2026-11-09, vertebra_e2 ((6,0),
  0.730, PLA, full_width, thread and mass, 3.9 N at 20 mm), and no held-out check, because the
  held-out medoid e3 fits the half_round_lock key (bench-v9 entry, "Open" 2; section 10; section 15
  item 33).
- Noise floor as the minimum gap **[decided 2026-11-06, orchestrator, `docs/decisions/2026-11-06-bench-v9-option-b.md`, "Why"]**:
  a coupon choice or a ranking of bench evaluations rests only on a fitness gap larger than the
  bench's noise. The tests **[recorded, sim-engineer]** (`scripts/bench_noise_floor.py`; per entity
  one unperturbed run, 10 root_bottom draws in [-1e-7, 1e-7] m and 10 `qpos0` draws of N(0, 1e-9)):
  a comparison is supported when the two perturbed ranges do not overlap and the means keep the
  stored order (measured), and is also reported against the family floor (the stored gap exceeds
  the family's largest range). Version 9: 112 of 119 comparisons supported by the measured test, 96
  of 119 by the family floor; every unperturbed run reproduces the stored fitness. The seven not
  supported (fin_ray_e1 as best and two fin_ray cell wins, rolling_contact_e1 as best and two
  rolling_contact cell wins, the vertebra_e2 cell win) all have stored gaps of 0.0050 or less: ties
  within the noise, resolved deterministically by the bench; the e1/e2 order and the 0.7 x best
  pool memberships are supported in every family (bench-v9 entry, "Noise floor on version 9";
  `experiments/calibration/noise-floor-v9/bench-noise-floor-ranks.csv`; section 15 item 32). Tips
  (bench unchanged since the 2026-11-06 measurement): pad_pocket_e1 as best and the pad_tread_e2
  cell win are not supported, the pad_core_e2 cell win keeps its order, and the held-out medoid of
  pad_bristle and pad_core is not fixed by the bench
  (`experiments/calibration/bench-noise-floor-ranks.csv`). The wrist benches have no measured noise
  floor. Family values in section 14.

The spec's tip fitness is "0.7 fraction of 2 mm patch cells above 0.5 N" (spec 6.5); bench.yaml
uses "above 0.5 x the mean cell force" and keeps the 0.5 N count as a metric (section 13).
Open items **[open]**: the collapsed descriptor axes (jamming_string curl; tip_bistable, 2
elites; the `wrist` d1, every elite in bin 7); whether the waterbomb plateau force becomes a
descriptor (that changes D5): no brick carries it since `wrist_waterbomb` was retired on 2026-11-14,
and no wrist left in the library caps the axial force (the waterbomb's MJCF slide `w_axial` was the
only one; `docs/decisions/2026-11-14-retire-waterbomb-miura.md`, "G1 wrist decision"); a hedgehog-spine column wrist is a candidate, not promoted
(card `blk_hedgehog_spine_axial_buckling_limiter` parked, `docs/decisions/2026-11-14-promotions-batch-05.md`);
whether the search needs an axial force cap is open for Francis (`docs/decisions/2026-11-16-prereg-draft-retired-bricks.md`, flag 1); the coupon section of tip_nail_scoop (coupons on the 16 x 10 mm
standalone section, the archive validated on the bench vertebra's 18 x 20 mm, so a coupon of a
shifted elite prints without the shift; assigned to the sim-engineer with bench.yaml version 6,
hinge-shift entry, orchestrator's note 11:47; `docs/decisions/2026-10-23-bench-v6-tips.md` does
not report it, so it stays open). Closed on 2026-11-04: the coupon material of pad_plain,
pad_scales and pad_pocket (Q27, tpu95a; `docs/decisions/2026-11-04-pad-material-frozen.md`). Closed on 2026-10-23: the tips short-pad artefact (Q21: no version 6 best is on the pitch
stop, the bests are 16 to 24 mm pads; bench-v6-tips section 2); the tendon wrist with one elite
(now 5; wrist-archive-drive); passive wrists are benched under the one D5 load, as D5 intends
(wrist-archive-drive, "Per-family wrist stiffness").

### Composition archive (H2) [decided as structure, D5; b2 edges decided 2026-10-23 (item 26), re-pinned 2026-10-26 by the item-26 rule; b2 width reader decided 2026-11-03 (Q30), built section since 2026-11-04 (`docs/decisions/2026-11-04-b2-built-section.md`); b3 probe decided 2026-10-23 (item 4), b3 edges unchanged]

Descriptors (spec 6.5; D5; `experiments/archive/descriptors.yaml`; `biogripper/search/descriptors.py`):

| Descriptor | Definition | Bins and edges (descriptors.yaml) |
|---|---|---|
| b1 morphology class | finger set on a host gripper, complete two-finger, complete three-finger, times wrist none or present; exact, from the tree (`b1_class`) | 6 cells: finger_set, two_finger, three_finger, finger_set+wrist, two_finger+wrist, three_finger+wrist |
| b2 reach slenderness | finger length (the validator's chain length, `chain_lengths_mm`) over the largest lateral cross-section width of the distal half, mean over fingers, from parameters (`b2_slenderness`; since 2026-11-04 the width is `b2_width_mm`, the built section `effective.built_section_mm` on the effective parameters, with `validate.segment_section_mm` as the fallback where a template gives no width: finding 5, Q30 decided, `docs/decisions/2026-11-04-b2-built-section.md`) | 5 bins, inner edges 5.57, 6.66, 7.92, 9.97 since 2026-11-04 (re-pinned when b2 took the built section, item 30, `docs/decisions/2026-11-04-b2-built-section.md`; occupancy 397, 403, 400, 401, 399); 4.82, 5.94, 7.42, 9.64 from 2026-10-26 (the 20/40/60/80 % quantiles of the 2,000-draw blind sample at seed 1001; occupancy 402, 399, 399, 399, 401), range [2, 29] for plots only. **prereg-v1 value** (item 26, `docs/decisions/2026-10-23-b2-rebin.md`), re-pinned on 2026-10-26 after the tip-section rule changed the blind stream from draw 73 (same file, "Update 2026-10-26"; `docs/decisions/2026-10-26-tip-height-on-flexures.md`); 2026-10-23 to 2026-10-26 edges 4.83, 5.94, 7.41, 9.67; until 2026-10-23 edges 2, 4, 6, 8 on [0, 12] |
| b3 compliance | lateral stiffness of the grasp frame under a 5 N probe, N/mm, measured in simulation (`protocol.probe_compliance`, section 4) | 5 log bins, range [0.03, 10], inner edges 0.1, 0.3, 1, 3 |

150 cells. Values beyond the range clip to the end bins (`cell_index`).

Findings the freeze must address:
1. b3 bin 0 **[decided 2026-10-23, item 4]**: the cap is 100 mm, so bin 0 is reachable and means
   "lost on at least one axis, or no grasp" (the sentinel, section 4). Under the T20 cap of 50 mm
   30 of 150 cells could never fill. On the redrawn designs b3 still separates held from lost and
   nothing else (38 of 40 blind in bin 0, 2 in bin 4; section 4).
2. b2 computation and edges **[decided]**: b2 sums the validator's chain lengths since
   2026-10-20 (`docs/decisions/2026-10-20-prereg-code-alignment.md`); its edges were re-binned on
   2026-10-23 (item 26, `docs/decisions/2026-10-23-b2-rebin.md`) to the quantiles of the
   2,000-draw blind sample at seed 1001; re-pinned on 2026-10-26 to 4.82, 5.94, 7.42, 9.64 after the
   tip-section rule (`docs/decisions/2026-10-26-tip-height-on-flexures.md`) changed the blind
   stream from draw 73. The old edges 2, 4, 6, 8 leave bin 0 empty on that sample (0, 141, 681,
   509, 669), the 2026-10-23 edges 406, 395, 398, 404, 397; the 2026-10-26 ones give 402, 399, 399, 399, 401.
   Re-pinned on 2026-11-04 to 5.57, 6.66, 7.92, 9.97 (occupancy 397, 403, 400, 401, 399) when b2's
   width became the built section (item 30, `docs/decisions/2026-11-04-b2-built-section.md`).
   The re-pin applies the decided item-26 rule to the new stream, as the b2-rebin entry's "Caveat
   for the freeze" foresaw: `scripts/b2_rebin.py` run by the orchestrator on 2026-10-26 (b2-rebin
   entry, "Update 2026-10-26"), pinned in `experiments/archive/descriptors.yaml` and
   `tests/search/test_descriptors.py` (`B2_EDGES_PREREG`, `B2_OCCUPANCY`). If the brick set of `library-v1` or the derive rules change before the tag, the edges
   are recomputed with `scripts/b2_rebin.py` (the pinned test `tests/search/test_descriptors.py`
   fails until they are). Separate finding: b1 class 3 (finger set + wrist) is rejected by the
   validator ("finger mount cannot carry a wrist") and never drawn by `derive`, so 25 of the
   150 cells are unreachable by every arm; the reachable count, 125, is reported beside the 150 (finding 4).
3. The spec's risk row asks for "a dry run on blind samples" before the bins are fixed (spec 12,
   "100 candidates per arm fill too few of the 150 cells"). The b3 survey of 40 blind samples
   (B3; PROBE) is a dry run of b3 only; a full dry run with the composite and all three
   descriptors has not been done. Blind validity is now 100 % (2,000 of 2,000 at seed 1001, measured 2026-10-21 11:22 after the strip-yoke and palm deep-root couplings; 98.65 % at 10:10 and 98.8 % on 2026-10-20; the wrist servo draw of 2026-10-21 shifted the stream, so earlier design_ids at this seed are not comparable) per derivation (seed 1001, 2,000
   draws, `docs/decisions/2026-10-20-palm-fit.md`), against 2.6 % on the morning of 2026-10-20
   (`docs/decisions/2026-10-20-parameter-ranges.md`).
4. Coverage denominator **[decided 2026-10-23]** (Q9, silence rule): 150 cells always, with the
   reachable count reported beside it. Reachable count on 2026-10-23: 125 of 150. b1 class 3
   (finger set + wrist) is rejected by the validator (`biogripper/grammar/validate.py`, "finger
   mount cannot carry a wrist") and never drawn by `rules.derive`, so its 25 cells (5 b2 bins x
   5 b3 bins) cannot be filled by any arm (`docs/decisions/2026-10-23-b2-rebin.md`, the per-class
   table: 0 of 2,000 blind draws in class 3). "Reachable" counts the cells a valid tree can
   reach; whether a reachable cell fills also depends on b3, which lands in bins 0 and 4 only on
   today's designs (section 4). The denominator stays 150 as decided; the count is recomputed at
   the freeze, and if the wrist leaves the search (section 10) b1 keeps classes 0 to 2 and the
   count is 75.
5. b2 width reader **[decided 2026-11-03]** (Q30, silence rule, `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`; implemented 2026-11-04, `docs/decisions/2026-11-04-b2-built-section.md`). Until 2026-11-04 b2's "widest distal section" reads
   `validate.segment_section_mm`, the bounding section from parameters: fin_ray base x base (built
   18 mm x base), dxl_joint the servo body (built: the fork, 37 x 38.9 mm for an XL330 axial), log_spiral
   `start_mm` for every index. The tip, the MJCF segment box and the fin_ray law read the built
   section since 2026-10-26 (`effective.built_section_mm`). What-if on the seed-1001 blind stream,
   2,000 draws, measured and not applied (`docs/decisions/2026-10-26-finray-dxl-archive-rerun.md`,
   "What-if on the seed-1001 blind stream"): validator section = built, 609 b2 values change, 275
   change bin under the pinned edges, quantile edges 5.22, 6.24, 7.61, 9.77; b2 width over
   `built_section_mm` with the log_spiral index, 1,079 values, 596 bins, occupancy under the pinned
   edges 171, 370, 520, 485, 454, quantile edges 5.57, 6.66, 7.92, 9.97; no design_id changes in
   either. The sim-engineer recommended the second (with a re-pin in the same change); it was decided
   and is in force. Applied 2026-11-04 (item 30 by silence): edges
   5.57, 6.66, 7.92, 9.97 (`docs/decisions/2026-11-04-b2-built-section.md`).

Fitness and insertion **[decided]** (D5; spec 6.5): the composite score of section 4; a
simulated candidate enters a cell when its score beats the cell's elite (pyribs `GridArchive.add`,
`biogripper/search/archive.py`); each arm keeps its own archive under `experiments/archive/<arm>/`.

Metrics per arm at 100 simulated candidates **[decided]** (D5; spec 6.5): QD-score = sum over
elites of (composite + `score_offset`), with `score_offset: 1.0` (descriptors.yaml) so that elite
scores are non-negative (the composite lies in [0, 1], `task.py`); coverage = filled cells / 150,
with the reachable count (125 on 2026-10-23, finding 4) beside it;
best score = the highest composite in the archive. The offset value is **[proposed]**.

## 6. Search arms, budgets, seeds

### Arms and sizes

| Arm | What | Size | Seed | Mark and source |
|---|---|---|---|---|
| Agent (team) | LLM-driven MAP-Elites: the Opus lead reads its own archive's heat map and results and writes a directive for empty or weak cells; 8 Qwen workers x 5 proposals (about 40); the funnel filters; the lead selects K = 10 | 10 rounds x 10 = 100 simulated | none (LLM) | [decided] spec 8.1 (decided 2026-10-03, team shape 2026-10-05), D5; archive `experiments/archive/team/` (`biogripper/agents/rounds.py`) |
| MAP-Elites | batch 0 blind; then uniform elite selection, crossover with probability 0.5, mutation with probability 0.8 (always when no crossover), valid and unseen children only | 10 batches x 10 = 100 | 2001 | [decided] D5; operator probabilities [proposed] `biogripper/search/map_elites.py`; archive `experiments/archive/map_elites/` |
| Blind | uniform samples from the grammar, b1 class drawn uniformly and redrawn inside the class until valid; coupled parameters drawn uniformly over the buildable part of their YAML range (`rules.derive`) | 100 | 1001 | [decided] D5; sampler rule [proposed] T20 follow-up item 2, `docs/decisions/2026-10-20-parameter-ranges.md`, `docs/decisions/2026-10-20-palm-fit.md`; archive `experiments/archive/blind/` |
| Workers-only (optional) | the same swarm and funnel, no lead, the round-1 brief as directive every round, K picked by the highest novelty, ties by the seed | 10 x 10 | 5001 | [decided as optional] spec 8.1; run only if the agent, blind and MAP-Elites arms finish by 2026-12-12 (plan Task 24 step 5); `biogripper arm workers` exists since 2026-10-20 (`biogripper/grammar/cli.py` `arm_workers`, `biogripper/agents/workers_arm.py`; `docs/decisions/2026-10-20-prereg-code-alignment.md` section 3) |
| Library run (not in RQ2) | MAP-Elites seeded with the union of the elites of the team, blind and MAP-Elites archives (and workers if run), batches of 20 | 2,000 evaluations | 7001 | [decided] D5, spec 6.5; seed [decided 2026-10-23] Q10; batch size [proposed] `cli.py` `arm_library` default; archive `experiments/archive/library/` |

Budget rule **[decided 2026-10-23]** (Q5, silence rule; budget.py; `cli.py` `COUNT_DFM`): the
budget counts simulated candidates ("simulated", spec 8.1); validator failures and duplicates are
redrawn before evaluation; a full-DfM failure is evaluated, logged, enters no archive and is
replaced; at most 10 x budget candidates are evaluated (`retry_factor`, **[proposed]**). The
alternative "proposed" counts every evaluated candidate (`--count-dfm-failures`) and is not used
by any arm. The agent arm books its funnel drops (invalid, duplicate, near copy, quick DfM, not
selected) as free rejections; a selected design that fails the full DfM or the validator at
evaluation is free and replaced, first from the lead's `reserves` in `selection.json` in the
lead's order, then by the funnel's ranking **[proposed]** (`rounds.funnel_ranking`: predicted
cell empty, then weak, then filled; quick-DfM pass before unchecked; higher novelty first; ties
in proposal order). The orchestrator's note of 2026-10-20 13:34 in
`docs/decisions/2026-10-20-prereg-code-alignment.md` leaves that order to the registrar to
confirm; the registrar enters it as written, for Francis's signature. When the survivors run
out, the round ends short and logs `"source": "none left"` (section 1, RQ2; section 15).

Library-run seed **[decided 2026-10-23]** (Q10, silence rule): 7001 (plan Tasks 23 and 24, `CLAUDE.md` command list,
`cli.py` `arm_library` default). The registrar's agent definition lists 6001, which is already the
per-brick QD seed (`experiments/bricks/bench.yaml` `search.seed`); the agent definition
(`.claude/agents/experiment-registrar.md`, line 24) still reads 6001 and is to be aligned by
whoever owns it (section 13).

All seeds in one place:

| Use | Seed | Source |
|---|---|---|
| Blind arm | 1001 | spec 8.1 via plan Task 24; `biogripper/grammar/cli.py` `arm_blind` default |
| MAP-Elites arm | 2001 | plan Task 24; `cli.py` `arm_map_elites` default |
| Trial order | 3001 | plan Task 27 `trial_order(..., seed=3001)` |
| Second-rater sample | 4001 | plan Task 27 `second_rater_sample(..., seed=4001)` |
| Workers-only arm | 5001 | spec 8.1 |
| Per-brick QD, first run and re-run | 6001, 6002 | `experiments/bricks/bench.yaml`; plan Task 23 |
| Library run | 7001 (decided 2026-10-23, Q10) | plan Tasks 23, 24; `CLAUDE.md`; `cli.py` |
| Pose jitter | 20261014 | T20 item 2; tasks.py `JITTER` (stored as data) |
| M2 crumpled cloth | 3000 + pose index | tasks.py `crumpled_cloth` |

### Funnel and agent-arm rules

- Funnel **[decided as structure, threshold proposed]** (D5; plan Task 21; implemented in
  `biogripper/agents/swarm.py`, commit 7961da2): in this order, one reason per drop: invalid
  (schema or grammar validators, the library file when given), duplicate (design_id already
  evaluated by the arm or proposed earlier in the round), near copy (novelty under
  `NOVELTY_MIN = 0.15`), quick DfM (compile without the slicer and the mesh checks of the DfM
  critic). Survivors carry the predicted b1, b2 (exact, from the tree) and the placeholder b3
  (`descriptors.b3_predicted`). Novelty is the minimum tree distance (`tree_distance`: typed
  slots per tree, fingers matched by the cheapest permutation, a slot costs 1 when the brick
  types differ or it exists in one tree only, else the mean normalised parameter distance; total
  over the slots of either tree, in [0, 1]) to the arm's evaluated designs and this round's
  valid proposals. The threshold 0.15 has not been run on real proposals.
- Escalation **[decided]** (spec 8.1): a Qwen job that fails its schema twice escalates to Opus;
  a round with fewer than half valid worker proposals moves the next round's proposing to Opus
  (the lead proposes 40), logged in the round folder (`swarm.py`: `escalations.json`,
  `next_round_proposer: "opus"`; workers that could not reach Qwen are left out of the
  denominator).
- Isolation **[decided]** (spec 8.1, decided 2026-10-03; plan Task 24 step 2): the lead and the
  workers see only their own arm's results; the blind, MAP-Elites, workers-only arms and the
  library run start only after round 10, into `experiments/arms/` and their archive folders;
  the audit (`grep` over `experiments/rounds/` prints nothing and `experiments/arms` does not
  exist) is recorded in `experiments/rounds/isolation-audit.txt` before any other arm runs.
- Search library **[decided]** (`CLAUDE.md`, library statuses): from `library-v1` the search uses
  only `printed_ok` bricks, each with its per-brick archive. On 2026-10-20 no brick in
  `grammar/bricks/` has status `printed_ok` (none on 2026-11-09 either); the frozen set depends on Task 18 (tranche 1 of the
  coupons waits for its `#request` approval, `docs/decisions/2026-10-20-calibration-coupons.md`).

## 7. Shortlist decision rules [decided as rules, spec 6.4, 6.5, 9; plan Task 25]

1. Candidates: the elites of the agent arm's archive with `readiness: pass`
   (`biogripper readiness`, the seven hard rules of spec 6.4).
2. Ranking: by composite score.
3. Diversity: three designs from three different b1 cells, under the rule "at least one
   complete gripper with a servo on `iso50` and at least one passive finger set on
   `rq85_finger`" (plan Task 25 step 1: one complete `iso50` gripper with a servo, one passive
   `rq85_finger` finger set, one free).
4. Finger proofs: one finger of each of the top five designs by the same ranking is printed
   (print class `finger_proof`, under 6 h of printer time in total) and assembled by hand; its
   curl under tendon or servo and its mass are logged in `experiments/finger-proofs.md`; a design
   whose finger proof fails leaves the shortlist and the next moves up (spec 6.4).
5. Review and approval: the panel trio (Asfour, Kuppuswamy, De Baets) reviews the shortlist, the
   finger proofs and the pre-registration; Francis approves in `#request` and writes
   `experiments/shortlist-approved.md`; nothing is printed for the trials without that file, a
   `readiness: pass` and a finger proof per design (`CLAUDE.md`, printing).
6. A panel must-fix that changes a design yields a new candidate through the validators, the
   funnel and readiness, not a hand edit (plan Task 25 step 3).
7. Pad model at the shortlist **[decided 2026-10-23]** (Q1, silence rule): the block in the
   rounds, the arms and the library run; at the shortlist the shortlisted designs are also run
   with the draping sheet at 10 mm and the weight-share ("mass") held rule, and the videos use the
   sheet; prereg-v1 states both. Which ranking selects and which enters H3
   **[registrar proposal, for Francis's signature]**: the block ranking selects, since the block
   is the scored model of the arms and the composite of rule 2 is the block's; the sheet run is a
   check reported beside it for every shortlisted design (success and coverage per surface pair)
   and the source of the videos, and it does not reorder the shortlist; H3 uses the block's
   simulated success for the surface pairs, so the simulated side of H3 is the model the search
   optimised. Alternative: the sheet ranking selects among the `readiness: pass` elites and the
   sheet's success enters H3, which puts the model the PAD addendum names as the target into H3,
   at the cost of a model that does not converge with the mesh and resolves designs only beyond
   about 0.1 of mean surface coverage (CONV section 5 item 6). Cost of the sheet run: a 6-design
   shortlist takes 9.1 min on 12 processes at 10 mm (25 min averaged over three grids; CONV
   section 6).

## 8. Real-world block

Grippers (6) **[decided]** (spec 2, 9): the three shortlisted designs; Robotiq 2F-85 with stock
fingers on the UR5e; TESOLLO DG-2F with stock fingertips (own 24 V supply, up to 10 A) on the
UR5e; Realman RM56S2B-2R hand on the RM75.

Sample size **[decided]** (spec 2, "Trial block"): 6 grippers x 12 pairs x 10 trials = 720 trials.
Poses per pair **[proposed]**: the five pre-sampled poses of section 3, each used twice
(10 trials / 5 poses; spec 6.2 "the same five in simulation and on the robot"; plan Task 27
`trial_order` carries `pose_idx`). Whether the two repetitions of a pose are paired across
grippers in the exact test is part of Q6; the pairing is by pose and repetition, not by session (Q29, decided 2026-11-03, "Order details" below).

Order **[decided 2026-10-23]** (Q11, silence rule): grippers interleaved within sessions,
grouped by pair, which cuts the fixture swaps from 110 to 11 per session. Plan Task 27 had
`biogripper trials order --seed 3001` block by gripper per half-day session (six sessions of 120
trials) with pair and pose randomised within the session; blocking confounds gripper with session
(day, cloth wear, operator fatigue). FIX ("Trial logistics", estimates, `source: assumption`): surface trial
3.3 min, instrument 1.0 min, media 0.8 to 1.0 min; 208 min of trials per 120-trial session; in a
random order 110 of 119 transitions change the pair (35 to 40 min of swaps), grouped by pair 11
(about 5 min); about 4.3 h per session with the 15 min pose check. `biogripper trials sheet`
writes the runner's sheet; trials are never reordered by hand. The order generator implements
this rule since 2026-10-23 (`biogripper trials order --seed 3001`, `biogripper/sim/trials.py`):
11 fixture swaps, 20 trials per gripper and 40 per family in every session, 60 gripper changes
per session (`docs/decisions/2026-10-23-trial-order-generator.md`).

Order details **[decided 2026-11-03]** (Q29, silence rule,
`docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`):
- Within a pair block each gripper's trials run together (`within_block` "grouped",
  `trials.PREREG_WITHIN_BLOCK`); the grippers of a block in a seeded random order, turned so the
  block starts with the gripper the previous block ended with. With every gripper in every block,
  60 gripper changes per session (12 blocks x 5, none between blocks) is the minimum.
- Gripper list order, frozen (`hardware/fixtures/README.md`, "Trial logistics";
  `trials.check_prereg_list`, which the CLI applies to `--gripper`): positions 1 to 3 the three
  shortlisted designs in the order of `experiments/shortlist-approved.md`, then `rq85_stock`,
  `dg2f_stock`, `rm56s2b_hand`. The order depends on the positions; names are labels.
- Pairing for the per-pair exact test (section 9, Q6): by (pair, `pose_idx`, `pose_rep`), not by
  session. Each of the 120 keys (12 pairs x 5 poses x 2 repetitions) holds one trial of each of the
  six grippers (`trials.pairing_stats`); at seed 3001 1 of the 120 keys falls inside one session.
- Seed 3001, before and after Q29 (`docs/decisions/2026-11-04-registrar-pass-3.md`): the decided
  details are the 2026-10-23 construction, so the order is unchanged (CSV sha256 a8a2dbcc...,
  `tests/sim/test_trials.py`): 720 trials, 120 per session, 11 fixture swaps and 60 gripper changes
  in each of the six sessions, every gripper and pair 10 trials, 1 or 2 per session. Changes between
  the UR5e and the RM75 (to or from the hand) per session, descriptive: 17, 16, 17, 18, 19, 22. No
  gripper or arm change time is on record; the pilot times both.

Platform **[decided]** (spec 9; D6 addendum 2026-10-16): the UR5e at the simulated height per
family on the platform if available, otherwise on a table at that height, declared in the paper.

Procedure **[decided]** (spec 9): one human runner follows the generated sheet; the primitives of
section 3 run through airo-mono on the UR5e and the Realman SDK on the RM75 from the same poses
and placements, parameterised only by `experiments/trials/fixtures.yaml` (measured once per
session, tape and photo) and the gripper's TCP offset; video of every trial; before and after
photos for the surface family; the dot pattern re-drawn through the stencil between surface trials.
Consumables **[proposed]** (FIX): one cloth per 5 wipes (10 per session), machine-washed at 40 C
without softener and dried 24 h, 24 cloths in rotation; a pilot on S1 compares the coverage of
wipe 1 and wipe 5 with one cloth before the cloth rule is pre-registered; one sponge per session.

Success per family **[decided]** (spec 9):
- Surfaces: coverage at least 0.9 from the photos (`biogripper trials coverage`), force under the
  pair's limit, cloth retained.
- Instruments: held through the three brush passes and released within 2 cm of the target.
- Media: lifted 10 cm, held 5 s, placed within 2 cm.
- Damage: visible damage or a force reading above the target's threshold.

The real criteria differ from the simulated ones (section 4): the simulation has no release or
place step and adds the shake test to the instruments. H3 correlates the two success rates as
defined, and the paper states the difference **[proposed]**.

Items of the real block decided on 2026-10-23 (silence rule):
- Real force limits and the safety stop **[decided 2026-10-23]** (Q12): 20 N on surfaces as in
  simulation (not the plan's 15 N), and a per-trial safety stop scored as a fail. How force is
  read on the RM75 **[decided 2026-10-27]** (Q23, answered by Raman,
  `docs/decisions/2026-10-27-rm75-force-reading.md`): on the RM75's internal wrist F/T through its
  SDK, for the limit, the stop and the 5 N admittance, checked on the wiping coupon test at 3, 5 and
  8 N with the 20 % acceptance, once on each arm. **[open]**: the sensor's model, range and
  resolution are not on record (same entry, "Still open").
- Cleared-cell threshold of the coverage script **[decided 2026-10-23]** (Q14): 10 % of the dot's
  ink area of the before photo remaining (FIX question 5), checked at the coverage-script check
  of plan Task 26.
- Camera **[decided 2026-10-23]** (Q15): a second fixed camera for S3's outer rows and the S4
  wall; the overhead camera (0.60 m over the work centre) sees the S3 rows at +-73 deg of arc at
  17 deg and the S4 wall edge-on (FIX question 3).
- Tile **[decided 2026-10-23]** (Q16): glazed ceramic.
- Bowl **[decided 2026-10-23]** (Q3): a shallow serving bowl 5 to 7 cm deep, with the S2 lanes
  clipped so the pad stays inside the rim. `tasks.CLIP_LANES_TO_RIM` is True by default since
  2026-10-23 (`docs/decisions/2026-10-23-s2-lane-clipping.md`). With clipping on, 4 of the 80
  patch cells cannot be swept by the 50 x 100 mm pad and the coverage denominator stays 80
  (`docs/decisions/2026-10-20-prereg-code-alignment.md` section 4).

Scoring **[decided]** (spec 9): the runner scores live; the coverage script scores the surface
photos; a second rater, blind to the gripper, scores a pre-sampled 20 % (144 trials,
`biogripper trials rater-sample --seed 4001`) from video and photos with hashed file names (plan
Task 27 step 4); disagreements resolve by the pre-registered rule: the video or photo rating wins.
Coverage script check before the first session: ten hand-counted test wipes, agreement within
2 cells of 100 (plan Task 26 step 4) **[proposed]**.

## 9. Analysis plan

| Analysis | Method | Mark and source |
|---|---|---|
| Per-gripper success | pooled rate over 120 trials with a Wilson 95 % interval (`wilson(successes, n, z=1.96)`) | [decided] spec 9; plan Task 29 |
| Per-pair comparison (H1) | paired, two-sided exact test per pair, agent design against each baseline (plan Task 29: `per_task_paired`); proposed: exact McNemar (binomial on discordant pairs) with trials paired by pose and repetition | test family [decided] plan Task 23; pairing and test [proposed]; decision rule [decided 2026-10-23] Q6 |
| Sim against real (H3) | Spearman rho over the 24 (design, pair) cells of S and I, with p and n (`sim_real_spearman`); per-cell absolute success-rate gap | [decided] spec 3, 9; threshold on the point estimate [decided 2026-10-23] Q8 |
| Media fidelity | the same comparison on the 12 media cells, reported separately | [decided] spec 3 |
| Rater agreement | Cohen's kappa on success between the live and the second rating over the 144 trials | [decided] plan Task 23 |
| Force-band conformance against coverage | per surface trial, the fraction of the raster phase (contact reached to the end of the fifth line) with the normal force in 4 to 6 N (5 N +-20 %), against coverage; the same fraction for 3 to 7 N (5 N +-40 %) reported beside it; the force is the filtered reading the controller uses (in simulation the wrist reading filtered at `F_TAU` = 5 ms, `protocol.py`; on the UR5e the wrist F/T as the admittance reads it; on the RM75 its internal wrist F/T, Q23); switch rule: if the wiping coupon misses its 20 % acceptance at 5 N commanded (`hardware/calibration/coupon-plates/README.md`, test `wipe`), 3 to 7 N becomes the main band and 4 to 6 N is reported beside it, and the paper says why; descriptive | [decided] spec 3; band, phase, reading and switch rule [decided 2026-11-03] Q22, silence rule (`docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`) |
| QD reporting (H2) | per arm: QD-score, coverage (filled cells over 150, with the reachable count, 125 on 2026-10-23, beside it; Q9), best score after 100; curves against simulated evaluations (`arm_curves`); cells only one arm filled (`qd_table`); heat maps per arm on one colour scale; per-round coverage of the agent arm; the bootstrap interval of the QD-score difference over the 100 candidates of each arm | [decided] D5; plan Task 29; bootstrap [decided 2026-10-23] Q7 |
| Pareto | success against cost and success against damage proxy, per arm and for the shortlist | [decided] spec 6.3 |
| Composite components | success, quality, damage, cost, effort reported beside every composite | [decided] spec 6.3, 9 |
| Per-brick archives | per family coverage, best fitness, elite shift after the calibration re-run (`brick_archive_table`) | [decided] spec 3 |
| Funnel and usage | funnel statistics per round (`funnel-stats.json`), tokens and wall-clock per arm and role (`usage_summary` over `experiments/usage.csv`); the budget log per arm (`BudgetLog`: proposed, failed validation, duplicates, evaluated, failed DfM, simulated, charged, stopped at cap) | [decided] spec 3, 8.1; budget log [proposed] budget.py |

`experiments/analysis/summary.md` states each hypothesis as supported or not supported with its
numbers and intervals (plan Task 29 step 2).

## 10. Stopping rules, exits and fallbacks

- Search budgets are exact: each arm stops at its budget (section 6) or at the retry cap
  (`stopped_at_cap`, logged); the agent arm stops after round 10 **[decided]** (spec 8.1); the
  cap [proposed] budget.py.
- Rounds pause while Qwen is stopped for a GPU job and resume from their folders **[decided]**
  (spec 8.3, 12).
- Workers-only arm: runs only if the three arms finish by 2026-12-12 **[decided as optional]**
  (spec 8.1; plan Task 24).
- Wrist exit at G1 **[decided as a rule]** (spec 1; plan Task 23 step 4): the wrist leaves the
  search if the calibration shows a two-segment wrist cannot carry the gripper and a 5 N wiping
  force within its joint range; written either way in `docs/decisions/2026-11-xx-wrist.md`; if
  dropped, the validators reject `wrist`. b1 then has 3 reachable classes (75 reachable cells); the
  denominator stays 150 (Q9, decided 2026-10-23) with the reachable count beside it.
- Calibration acceptance (spec 7) **[decided]**: force prediction within 20 % on a held-out brick
  and wiping force within 20 % of the command; if it fails, the search still runs, the paper
  reports the fidelity, and the real ranking stands on its own.
  State on 2026-11-09: no coupon has printed (section 16). `joint_stiffness_law.vertebra.half_round_lock`
  is fitted on vertebra_e1 with vertebra_e3 held out and the `vertebra_e*_lock` coupons as a further
  check; `joint_stiffness_law.vertebra.factor` has one coupon (vertebra_e2) and no held-out coupon,
  so the held-out test cannot run for it as the coupons stand
  (`docs/decisions/2026-11-09-bench-v9-segments.md`, "Open" 2; section 5; section 15 item 33).
- In-simulation protective stop at 3 x the pair's force limit (section 3) **[proposed]**. A
  real-world safety stop per trial scored as a fail **[decided 2026-10-23]** (Q12).
- One fallback rule for the trial block **[decided]** (spec 10): if fewer than six grippers are
  assembled by 2027-01-20, drop the Realman hand first, then the lowest-ranked printed design;
  the Robotiq and DG-2F baselines stay so H1 keeps two commercial baselines; the block never goes
  below four grippers. Logged as an amendment (spec 12).
- Scope cuts if Phase 1 or 2 slips, in this order **[decided]** (spec 10, 2026-10-14): the optional
  fourth arm, scouting batch 2, the library run's size, the wrist. Plan Task 23 lists "optional
  arm, scouting batch 2, wrist" without the library run's size; the spec is the later and binding
  text (section 13). Scouting batch 2 ran and merged on 2026-10-15
  (`experiments/scout/batch-02/summary.md`), and batch 3 on 2026-10-20
  (`experiments/scout/batch-03/summary.md`), so the second cut is spent.

## 11. Data lock

**[decided]** (spec 9; plan Task 27 step 5): after the last session `git add experiments/trials`,
commit "Trials complete" and `git tag data-lock`; videos, photos and raw logs are copied to the
AIRO OneDrive and referenced by path. Analysis runs only on the locked data (`/analyse-trials`).
The simulated results that enter H3 (the shortlist's `sim.json` under the protocol version of
`prereg-v1`, with the pad model of section 7 item 7: the block under the registrar proposal, the
sheet run committed beside it) are committed before the first trial session
**[proposed]**, so that the simulated side of H3 cannot change after real data exist.

## 12. Amendment procedure

**[decided]** (`CLAUDE.md`, hard rules and Search; spec 3; agent definition of the
experiment-registrar):
1. Freeze by `git tag prereg-v1` (G1, plan Task 23 step 5), with `score-weights.yaml`,
   `experiments/archive/descriptors.yaml` and `experiments/bricks/bench.yaml` in the tagged
   commit; the protocol defaults are the constants of `biogripper/sim/protocol.py` and
   `biogripper/sim/tasks.py` at that commit, and `hardware/fixtures/fixtures.yaml` if the twin
   geometry is adopted.
2. After the tag no frozen file is edited in place. Every change is
   `experiments/prereg/amendment-<n>.md` with the date, what changed, why and who decided.
3. A change to the score weights, the descriptors, the task set or the protocol needs Francis's
   word, asked by the orchestrator in `#request`; the amendment names his answer and the thread.
4. Code that implements an amended parameter cites the amendment file; `sim.json` carries the
   protocol settings (`protocol.protocol_settings()`) and the probe settings of the calibration
   (`probe_cap_mm`, `probe_mode`, `calib_place`, runner), so every result shows which version ran.
   Since 2026-10-20 `protocol_settings()` also carries `FIXTURE_GEOMETRY`, `PROBE_MODE`,
   `PROBE_CAP_MM`, `CLIP_LANES_TO_RIM` and the budget rule (`biogripper/sim/protocol.py`;
   `docs/decisions/2026-10-20-prereg-code-alignment.md` section 3).
5. Trial sheets come only from `biogripper trials order` and `biogripper trials sheet`.
6. Before the tag, an answer by silence is recorded in this draft with the date and the
   decision file, as an answer by Francis would be: questions 1 to 21 and 26 on 2026-10-23
   (`docs/decisions/2026-10-23-prereg-decisions-by-silence.md`); questions 22 and 27 to 30 on
   2026-11-03 for the silence date 2026-10-30 (`docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`).

## 13. Where the spec, the plan and later decisions differ

The later decision wins; listed so that the freeze can confirm each.

| Item | Spec or plan | Later decision or code | Wins |
|---|---|---|---|
| Wiping medium in simulation | spec 6.3: 20 x 20 x 5 mm compliant pad; plan Task 19: pad 20 x 20 x 5 mm | PAD addenda 2026-10-17: the folded cloth, folded in eight (50 x 100 x 5.6 mm, 12 g); the sheet is the model to converge on | PAD |
| Sheet as the target model | PAD addendum 14:38: converge on the sheet | CONV: the sheet does not converge with the mesh or the timestep | decided 2026-10-23 (Q1): block for the search, sheet at 10 mm at the shortlist and in videos; selection and H3 in section 7 item 7 |
| Shortlist sheet setting | CONV section 5 item 6: if the sheet is used at the shortlist, average 12.5, 10 and 8.3 mm | QF item 1: sheet at 10 mm with the mass held rule; QF does not mention the pressure threshold CONV also proposes | QF item 1, decided 2026-10-23 (Q1); the pressure threshold stays an option |
| Pad start | T20 orchestrator change 1 (2026-10-14): pad spawned in the grasp | PAD and SLIP: picked loose from the tray (`PAD_START = "tray"`) | PAD |
| Research Plan on the fold | `docs/research-plan.md` stage 7 row read "`PAD_FOLD` four ... decided by Francis" (2026-10-19) | fixed: the row now records "eight" (G0 pre-review item 5, applied 2026-10-19 night) | resolved |
| tasks.py fold comment | the `PAD_FOLDS` comment called "four" the default | fixed: `PAD_FOLD = "eight"` with Francis's words in the comment | resolved |
| Force limits | plan Task 19: surfaces 15 N, I2 30 N | T20 item 1 and tasks.py: surfaces 20 N, I2 20 N; QF item 12: 20 N on surfaces for the trials | T20 (proposal) in simulation; real surfaces 20 N decided 2026-10-23 (Q12) |
| Object sizes and masses | plan Task 19: I4 200 x 25 x 2 mm, 40 g; M1 20 g; M3 15 g; M4 80 g, handle 300 mm | tasks.py: I4 12 x 200 x 3 mm, 30 g; cloth 12 g; sponge 12 g; brush 60 g, 292.5 mm; `fixtures.yaml`: brush 300 mm, I4 to measure | tasks.py and FIX (placeholders until measured) |
| Media cloth thickness | `fixtures.yaml`: 0.7 mm layer | tasks.py placeholder: vertex radius 1 mm (a 2 mm sheet); twin 0.35 mm | open (`MEDIA_GEOMETRY`) |
| Patch shape | spec 6.1: 20 x 20 cm patch following the surface | tasks.py and FIX: S2 80 cells, S3 50 cells (S4 100 cells over floor and wall) | T20; the real stencils follow, decided 2026-10-23 (Q2) |
| Coverage rule | spec 6.3: cells touched with normal force >= 1 N | protocol.py: bounding box of contact points > 0.05 N in samples where the pad carries >= 1 N, overlap > 1 mm; option "pressure" | code (proposal) |
| Cost terms | spec 6.3 lists part count and assembly steps | `task.py` uses print time, grams, inserts, support fraction | code (proposal) |
| Tip bench fitness | spec 6.5: cells above 0.5 N | bench.yaml: cells above 0.5 x the mean cell force; version 6 options since 2026-10-23 | bench.yaml (proposal) for the cell rule; options decided 2026-10-23 (Q21) |
| Arm | spec 6.2 and 9: UR5e and RM75; D6: Kinova Gen3 as an option | D6 addendum 2026-10-17: UR5e only in simulation and the UR5e-mounted trials | D6 addendum |
| Scope-cut order | plan Task 23: optional arm, batch 2, wrist | spec 10: optional arm, batch 2, library run's size, wrist | spec |
| Grip level placement | spec 6.3: g* on a fixed rigid 30 mm cylinder, placement not stated; the brush-pass and pick-and-place trials grasp under `placement` "default" | `CALIB_PLACE` "deep_gap" sets g* and the b3 probe together since 2026-10-23 | decided (item 4); split proposed, section 4 |
| Library-run seed | registrar agent definition: 6001 | plan Tasks 23, 24, `CLAUDE.md` and `cli.py`: 7001; 6001 is the brick-QD seed | decided 2026-10-23 (Q10): 7001; resolved, the agent definition reads 7001 since 11a5102 |
| b2 width | D5 and spec 6.5: "the widest distal section" | `b2_slenderness` read `validate.segment_section_mm` (bounding section from parameters) until 2026-11-04; tip, MJCF box and fin_ray law read `effective.built_section_mm` since 2026-10-26, b2 since 2026-11-04 (`b2_width_mm`) | resolved: Q30 decided 2026-11-03 (silence rule), implemented with the re-pin to 5.57, 6.66, 7.92, 9.97 (`docs/decisions/2026-11-04-b2-built-section.md`) |
| Budget accounting | spec 8.1: proposals that never reach simulation are free | budget.py default "simulated" since 2026-10-19 (code now follows the spec in the blind, MAP-Elites and library arms) | spec; decided 2026-10-23 (Q5) |
| Agent-arm replacement | spec 8.1 and QF item 5: DfM failures free and replaced in every arm | `rounds.run_round` replaces since 2026-10-20: the lead's `reserves`, then `funnel_ranking` (e11a84a; alignment entry section 1) | decided 2026-10-23 (Q5), implemented; the silence entry's "still to be implemented" is out of date; a round that runs out of survivors ends short |
| b2 finger length | `b2_slenderness`: sum of `pitch_mm` | validator since 2026-10-20: sum of the chain lengths | aligned 2026-10-20; edges re-binned 2026-10-23 (section 5 finding 2) |
| b3 "no grasp" | QF item 4: "no grasp" recorded as a sentinel | protocol.py: `probe_grasp: "none"`, `b3_lost`, b3 the lost value 0.05 N/mm in bin 0 (flag form, `docs/decisions/2026-10-23-b3-probe.md`); B3 option C (outside the grid) not taken | decided 2026-10-23 (item 4); flag form recorded by the registrar (section 4) |
| Probe options in the arms | PROBE: adoption is a prereg item | `cli.py` arm commands pass `--probe-mode`, `--calib-place` and `--probe-cap-mm` since 2026-10-20 (`docs/decisions/2026-10-20-prereg-code-alignment.md` section 3) | resolved |
| Protocol record | section 12 item 4: every result shows the protocol version | `protocol_settings()` carries both since 2026-10-20 (alignment entry section 3) | resolved |
| Archive folder names | `experiments/README.md`: `archive/agent/`, `archive/map-elites/` | code: `experiments/archive/team/` (`rounds.py`), `archive/map_elites/`, `archive/blind/`, `archive/library/` (`cli.py`) | code; `experiments/README.md` aligned 2026-10-20 (alignment entry section 5) |
| Return strip in MJCF | `build_mjcf.py` default `strip_model="bending"` | `experiments/calibration/first-finger-sim-curl.md` proposes `"tension"`, conditional on the bench curl | rule decided 2026-10-23 (Q17): the bench curl decides; the curl is outstanding |
| Body masses | benches and archives on disk: box estimate | designs in the protocol: compiled part masses (INFILL 11:18); benches switch to compiled at the 6002 re-run | INFILL (proposal) |
| Coupon section of tip_nail_scoop | archive validated on the bench vertebra (18 x 20 mm) | coupons built on the 16 x 10 mm standalone section; a shifted elite's coupon prints without the shift | open (assigned with bench.yaml version 6; not reported in `docs/decisions/2026-10-23-bench-v6-tips.md`) |
| `default-infill` text on the stiffness laws | INFILL "Not changed": the laws still read 15 % | MASS section 2 (merged): the vertebra law reads the web's printed solid fraction | MASS |
| Segment bench runs | spec 6.5 states the bench, the descriptors and the fitness, not the number of runs or the contact model; bench.yaml up to version 8: one unjittered run, pyramidal cones, force and conformity over the last 200 steps | bench.yaml version 9 since 2026-11-09: elliptic cones, the whole 1,000-step hold, the mean of 8 jittered runs, `fitness_sd` stored (`docs/decisions/2026-11-06-bench-v9-option-b.md`; `docs/decisions/2026-11-09-bench-v9-segments.md`) | decided 2026-11-06 (orchestrator); spec 6.5's descriptors and fitness weights unchanged; for Francis's signature (Q24) |
| Held-out coupon for vertebra | plan Task 18 step 2: the held-out coupon is "the lock variant for vertebra"; step 1: the middle one of the three in descriptor space | `coupons.py`: the medoid is held out (vertebra_e3 since 2026-11-09, `half_round_lock`); the `vertebra_e*_lock` coupons are a held-out check of the half_round_lock factor with no params.yaml key of their own (`docs/decisions/2026-11-06-segment-bench-noise-floor.md` Part B) | the later entries (recorded); both kinds of check exist; vertebra_e1_lock checks the factor on the elite it is fitted on (bench-v9 entry, "Open" 1) |
| Held-out brick per fitted value | spec 7: force prediction within 20 % on a held-out brick | `joint_stiffness_law.vertebra.factor` is fitted on one coupon (vertebra_e2) with no held-out coupon since 2026-11-09 (bench-v9 entry, "Open" 2) | open (section 15 item 33) |

## 14. Parameters frozen at prereg-v1 with their provenance

Every protocol parameter, its current code value, the decision or file that set it, and its
state. "Set by" names the file; "State" is decided, proposed or open.

### Task set and scene

| Parameter | Value | Set by | State |
|---|---|---|---|
| Pairs | 12 (S1 to S4, I1 to I4, M1 to M4), H3 on S and I | spec 6.1; D11; tasks.py `_TASKS`, `FAMILIES` | decided |
| Force limits | S 20 N; I1 30; I2 20; I3 60; I4 100; M1, M2, M4 50; M3 30 N | T20 item 1; tasks.py | proposed in simulation; real surfaces 20 N decided 2026-10-23 (Q12) |
| `FIXTURE_GEOMETRY` | "placeholder" (option "twin") | tasks.py; FIX | proposed; switch open (not decided by Q2, Q3 or Q16) |
| `MEDIA_GEOMETRY` | "placeholder" (option "twin") | tasks.py; MEDIA | proposed; switch open |
| Real fixtures | as in the section 2 table, `fixtures.yaml` version 1, not bought, not measured | FIX | proposed; tile (glazed ceramic) and bowl (shallow, 5 to 7 cm) decided 2026-10-23 (Q16, Q3) |
| Platform top | 0.75 m, all pairs | D6; D6 addendum 2026-10-16; tasks.py; `fixtures.yaml` `plate.top_height` | decided (0.75 m); per-family values open |
| Work centre | 0.45 m from the base axis (`X0`) | tasks.py; `fixtures.yaml` | proposed |
| Poses | 5 per pair: yaw 0, +-15, +-30 deg; jitter +-1 cm, seed 20261014 | spec 6.2; T20 item 2; tasks.py | proposed |
| Coverage cell | 2 cm (`CELL_M`) | spec 6.3; tasks.py | decided |
| Patches | S1 100, S2 80, S3 50, S4 100 cells | tasks.py; FIX | proposed in simulation; the real stencils follow them, decided 2026-10-23 (Q2) |
| Lanes | 5 x 20 cm at 4 cm (S1; others per patch rules) at 5 cm/s | spec 6.2; tasks.py; protocol.py | decided (S1), proposed (S2 to S4); S2 lanes clipped to the rim decided 2026-10-23 (Q3), `CLIP_LANES_TO_RIM` True since 2026-10-23 (`docs/decisions/2026-10-23-s2-lane-clipping.md`) |
| Back end | MuJoCo 3.15.x | sim-backend decision | decided |
| Gripper body masses | compiled part masses (`mjcf_mass` "compiled"; "box" without CAD) | INFILL 11:18; MJM | proposed |
| Mass model | `MASS_RULE = "shell_area"`, infill explicit else the material profile's | MASS; INFILL; `effective.py` | proposed |

### Wipe pad and media

| Parameter | Value | Set by | State |
|---|---|---|---|
| `PAD_START` | "tray" | PAD; SLIP | decided as rule |
| `PAD_TRAY_XY` | (0.45, -0.27) m | T20 item 4; tasks.py | proposed |
| `PAD_FOLD` | "eight" (50 x 100 x 5.6 mm) | PAD addendum 14:38 (Francis) | decided |
| Real cloth fold | eight | `fixtures.yaml`; QF item 13 | decided 2026-10-23 (Q13) |
| `CLOTH_LAYER_TH_M` | 0.0007 m | SIZE (estimate) | open: measure (Task 18) |
| `PAD_MODEL` | "block" in code; "sheet" as the target | tasks.py; PAD addendum 14:38; CONV | decided 2026-10-23 (Q1): block for the search, sheet at the shortlist |
| `PAD_SHEET_ELEM_M` | 0.010 m | SHEET; CONV (no spacing converges) | decided 2026-10-23 (Q1): 10 mm at the shortlist |
| `PAD_SHEET_BEND_NM` | None | CONV section 3 | proposed until the wiping coupon measures the bending length |
| `PAD_HELD_RULE` | "vertices" (option "mass", `PAD_HELD_MASS_FRAC` 0.5) | SLIP; CONV | default proposed; "mass" with the sheet decided 2026-10-23 (Q1) |
| `PAD_GRASP` | {"rule": "close"} (option "press", `PRESS_MAX_N` 10 N) | CONV section 4 | proposed |
| `CONTACT_THRESHOLD`, `CONTACT_MIN_N` | "contact", 0.05 N (option "pressure") | T20; CONV; MEDIA | proposed |
| `HELD_NEAR_M` | 0.008 m | protocol.py; SHEET | proposed |
| `PAD_CONTACT_PRIORITY` | 1 | SLIP | proposed |
| `MEDIA_CONTACT_PRIORITY` | 1 (per-task option 0) | SIZE; MEDIA | proposed; media fidelity open |
| `MEDIA_HELD_RULE` | "vertices" (option "mass") | MEDIA | proposed |
| `K_YIELD` | 0.01 m/(s N) | SLIP; protocol.py | proposed |
| `PAD_REGRIP_G` | None | SLIP; protocol.py | proposed |
| `PAD_DEPTH_RULE` | "straddle" | SIZE; protocol.py | proposed |
| `PAD_ELEM_M`, `PAD_GRID_Z`, `PAD_DOF`, `PAD_VERT_R` | 0.010 m, 2, trilinear, 0.0005 m | SIZE; tasks.py | proposed |
| Pad E, Poisson, friction | 200 kPa, 0.2, 0.6 (`source: default`) | Task 5 spike; `params.yaml` `media:` | open: wiping coupon fit |
| Cloth mass and friction | 12 g, 0.6 | `params.yaml` `media:` | proposed until Task 18 |
| Cloth grid | 11 x 11, 2 cm, radius 1 mm (twin 0.35 mm) | T20 item 3; tasks.py `CLOTH_N`; MEDIA | proposed |
| Sponge | 50 kPa, 0.1, 12 g, 0.8; grid 6 x 5 x 3 trilinear | `params.yaml` `media:`; tasks.py `SPONGE_GRID`; MEDIA section 2 | proposed until Task 18 |

### Policy and protocol

| Parameter | Value | Set by | State |
|---|---|---|---|
| Wipe force target | 5 N (`WIPE_F`) | spec 6.2 | decided as spec proposal; Francis confirms (Q24) |
| Admittance gain, cap, filter | 0.004 m/(s N), 0.02 m/s, 5 ms | sim-backend decision; T20 | proposed |
| Contact threshold to start the raster | 2.5 N (0.5 x `WIPE_F`) | protocol.py | proposed |
| Transit, hover, safe height | 20 cm/s, 1 cm, 20 cm | T20 item 4; protocol.py | proposed |
| Protective stop | 3 x pair limit | T20 item 8 | proposed |
| Grasp: descent, guard, engage, tip gaps | 10 cm/s, 1 N, 40 mm, pad 0.4 x th / rigid 3 mm / sponge 3 mm / cloth 1 mm | T20 item 5; protocol.py | proposed |
| `placement` (brush pass, pick and place) | "default" (option "deep_gap") | MEDIA section 4 | proposed |
| Close, hold, arrive, settle | 0.3 s, 0.3 s, 0.2 s, 0.3 s; pad settle 0.5 s | T20; protocol.py | proposed |
| Force target g* | 10 N on a fixed 30 mm cylinder, fingers x min per-finger force | spec 6.3; T20 item 7 | proposed |
| `CALIB_PLACE` | "deep_gap" since 2026-10-23 (T20 "default" as option); sets g* and the probe together | PROBE; `docs/decisions/2026-10-23-b3-probe.md` | decided (item 4); a split into a g* setting and a probe setting proposed (section 4) |
| Brush pass (sim) | lift 10 cm in 1 s; 3 N at 2 Hz for 5 s at the far point; shake 6 x 1 s | spec 6.3; protocol.py | decided in spec 6.3 |
| Pick and place (sim) | lift 10 cm in 1 s, hold 5 s | spec 6.3; protocol.py | decided in spec 6.3 |
| Slip threshold | 2 cm (`SLIP_M`) | spec 6.3 | decided |
| Coverage for success | 0.9 (`COVERAGE_OK`) | spec 6.3 | decided |
| Hold margin | 1 N per 0.5 s, cap 30 N | spec 6.3 | decided |
| `PROBE_MODE` | "held_ramp" since 2026-10-23 (T20 "step" as option) | T20 item 9; PROBE; `docs/decisions/2026-10-23-b3-probe.md` | decided (item 4) |
| `PROBE_CAP_MM` | 100 mm since 2026-10-23 (T20 50 mm as option) | T20; B3; protocol.py; `docs/decisions/2026-10-23-b3-probe.md` | decided (item 4) |
| b3 sentinel | flag `b3_lost`; lost value `B3_LOST_N_PER_MM` = 0.05 N/mm (5 N / 100 mm), b3 bin 0; `probe_grasp: "none"` for no grasp | protocol.py; `docs/decisions/2026-10-23-b3-probe.md` | decided 2026-10-23 (item 4), form recorded |
| `PROBE_N`, `PROBE_HELD_M`, `PROBE_REST_S` | 5 N, 5 mm, 0.3 s | protocol.py; PROBE | proposed |
| Effort normalisation | /10 | T20 item 10; task.py | proposed |

### Score, descriptors, search

| Parameter | Value | Set by | State |
|---|---|---|---|
| Weights | 0.50, 0.15, 0.15, 0.10, 0.10 | `score-weights.yaml`; spec 6.3 | proposed (spec's initial proposal); Q24 |
| Cost references | 4 h, 100 g, 12 inserts, support 0.2 | task.py `COST_REF` | proposed |
| b1 | 6 cells | D5; descriptors.yaml | decided |
| b2 | 5 bins, edges 5.57, 6.66, 7.92, 9.97 (blind-sample quantiles, seed 1001, 2,000 draws; occupancy 397, 403, 400, 401, 399; re-pinned 2026-11-04 when b2 took the built section, item 30, `docs/decisions/2026-11-04-b2-built-section.md`; 4.82, 5.94, 7.42, 9.64 re-pinned 2026-10-26 after the tip-section rule changed the stream from draw 73; 4.83, 5.94, 7.41, 9.67 from 2026-10-23); computed from the chain lengths | descriptors.yaml; descriptors.py; `scripts/b2_rebin.py`; `docs/decisions/2026-10-23-b2-rebin.md` ("Update 2026-10-26"); `docs/decisions/2026-10-26-tip-height-on-flexures.md`; `tests/search/test_descriptors.py` `B2_EDGES_PREREG`, `B2_OCCUPANCY` | decided (item 26 rule, prereg-v1 value); re-pinned again if Q28 or `library-v1` changes the stream (Q30 done 2026-11-04) |
| b2 width | `b2_width_mm`: `effective.built_section_mm` on the effective parameters (fin_ray built width, log_spiral `start_mm * ratio ** index`), fallback `validate.segment_section_mm` | descriptors.py; `docs/decisions/2026-11-04-b2-built-section.md`; `docs/decisions/2026-10-26-finray-dxl-archive-rerun.md` section 2 | decided 2026-11-03 (Q30, silence rule), in force since 2026-11-04 |
| b3 | 5 log bins, edges 0.1, 0.3, 1, 3 N/mm, range 0.03 to 10 | descriptors.yaml; `docs/decisions/2026-10-23-b3-probe.md` | decided 2026-10-23 (item 4: edges unchanged) |
| Coverage denominator | 150, with the reachable count beside it (125 on 2026-10-23: b1 class 3 unreachable) | descriptors.yaml; D5; `docs/decisions/2026-10-23-b2-rebin.md` | decided 2026-10-23 (Q9) |
| Score offset | 1.0 | descriptors.yaml | proposed |
| Budgets | 100 per arm; 10 x 10 agent; 10 x 10 MAP-Elites; 100 blind; library 2,000 | spec 8.1; D5 | decided |
| Budget rule | "simulated" (DfM fails free and replaced), retry cap 10 x budget; option "proposed" | budget.py; spec 8.1 | decided 2026-10-23 (Q5); retry cap proposed; agent-arm replacement implemented 2026-10-20, its order proposed |
| Agent swarm | 8 workers x 5, K = 10 | spec 8.1 | decided |
| Novelty threshold | 0.15, tree distance as in section 6 | plan Task 21; swarm.py `NOVELTY_MIN` | proposed |
| MAP-Elites operators | crossover 0.5, mutation 0.8 | map_elites.py | proposed |
| Library run batch | 20 | `cli.py` `arm_library` | proposed |
| Brick QD | 8 x 8, 2,000 evals, 200 random, sigma 0.1, batch 32, seeds 6001 and 6002; segment group: each evaluation the mean of 8 jittered runs since version 9 (row below) | bench.yaml; D5 | decided (2,000, 2 descriptors, 8 bins); details proposed; version 9 decided 2026-11-06 (orchestrator) |
| tip_corner_scraper fitness | 0.35 cells + 0.35 corner + 0.3 (1 - cost) | bench.yaml `fitness_by_family`; corner-scraper-bench entry section 6 point 4 | proposed; stands until prereg-v1 (a corner-weighted alternative, e.g. cells 0.1, corner 0.6, is the orchestrator's bench.yaml change); the brick is a catfish-tooth lip since 2026-11-14 (`docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md`), the weights unchanged |
| Bench body masses | `body_mass: box`; compiled for the 6002 re-run | bench.yaml; INFILL 11:18; MJM | proposed |
| Segment bench, version 9 | `cone: elliptic`; `average_steps: 1000` (= `hold_steps`); `replicates: 8`; `qpos0_jitter: 1.0e-9` rad or m; `replicate_seed: 20261106` with the CRC32 of the family and of the canonical parameter JSON; d1 once, unjittered; fitness, d2, force and conformity the means over the runs; `fitness_sd`, `curl_sd_deg`, `enclosing_force_sd_n`, `conformity_sd` as metrics; an unstable run makes the evaluation invalid | bench.yaml `groups.segments`; `biogripper/sim/bench.py` (`replicate_rng`, `bench_segments`); `docs/decisions/2026-11-06-bench-v9-option-b.md`; `docs/decisions/2026-11-09-bench-v9-segments.md`; `tests/sim/test_bench_v9_segments.py` | decided 2026-11-06 (orchestrator); for Francis's signature (Q24) |
| Noise floor of the benches | largest per-entity fitness sd, version 9 segments: fin_ray 0.0099 (range 0.037), vertebra 0.0070, rolling_contact 0.0035, jamming_string 0.00054, flexure 0.00033, log_spiral 8.5e-5, dxl_joint 6.3e-6; tips (2026-11-06, bench unchanged): pad_tread 0.0090, pad_core 0.0054, pad_pocket 0.0044, pad_plain 0.0043, pad_bristle 0.0024, tip_nail_scoop 0.0013, tip_corner_scraper 0.00002 (the wedge, before 2026-11-14), pad_microspine, pad_scales and tip_bistable 0; wrists not measured | `experiments/calibration/noise-floor-v9/bench-noise-floor-families.csv`; `experiments/calibration/bench-noise-floor-families.csv`; `docs/decisions/2026-11-09-bench-v9-segments.md`; `docs/decisions/2026-11-06-segment-bench-noise-floor.md` | measured; the minimum-gap rule decided 2026-11-06 (orchestrator, section 5) |
| Calibration coupons | 3 per family (`search.coupons`), elites at least 0.7 x best (`search.min_fitness_ratio`), best as e1, spread over the grid, the medoid held out; stalled tip elites excluded; `vertebra_hrl` only while no vertebra calibration elite has `joint: half_round_lock` (skipped since 2026-11-09); `vertebra_e*_lock` a held-out check of the half_round_lock factor, not a fit | bench.yaml `search`; `biogripper/compiler/cad/coupons.py`; spec 6.5, 7; plan Task 18 step 1; `docs/decisions/2026-11-05-vertebra-half-round-lock-coupon.md`; `docs/decisions/2026-11-06-segment-bench-noise-floor.md` Part B; `docs/decisions/2026-11-09-bench-v9-segments.md` | spread rule decided (spec 6.5, D5); medoid proposed (plan); `vertebra_hrl` rule decided 2026-11-05 (cad-engineer); `_lock` check decided 2026-11-06 (sim-engineer); a held-out check for `vertebra.factor` open (section 15 item 33) |
| Scoop run | press ladder 0.5, 1.0, 1.5, 2.0 N, push 1400 steps (10 mm/s) | scoop-bench-ladder entry (orchestrator) | proposed |
| tip_nail_scoop hinge shift | hinge moves distally by the missing relief room | hinge-shift entry (orchestrator, cad-engineer) | proposed (template) |
| Tips options | stall cap on (25 of 50 mm, ratio 2.0), pitch hold-off on (2 deg), `min_contact_fraction` null, pitch-lock exemption on (tip_bistable), bistable leaf travel "inversion" | bench.yaml version 6; bench-v6-tips; TIPS | decided 2026-10-23 (Q21) |
| Frozen bench keys | pad_plain `infill_pct`, `skin`; tip_bistable `material` (tpu95a) | bench.yaml; tread-core entry; bench-v6-tips | pad_plain `infill_pct`, `skin` proposed; tip_bistable decided 2026-10-23 (Q21); `material` (tpu95a) of pad_plain, pad_scales, pad_pocket decided 2026-11-03 (Q27, silence rule), bench.yaml version 8 (`docs/decisions/2026-11-04-pad-material-frozen.md`) |
| Seeds | section 6 table | as listed | decided (the library run's 7001 by Q10, 2026-10-23) |

### Search space (bricks and couplings)

| Parameter | Value | Set by | State |
|---|---|---|---|
| Couplings in `rules.derive` | vertebra, log_spiral, flexure, rolling_contact, spool, palm diameter and spacing (root footprints, yaw redraw), wrist pitch, segment count and pitches, part budget | parameter-ranges entry; palm-fit entry | proposed |
| Palm overlap test | root footprints at `ROOT_GAP_MM` 1.0 mm, radial for two fingers, bisector for three, yaw included; blind validity 100 % (2,000 of 2,000 at seed 1001, measured 2026-10-21 11:22 after the strip-yoke and palm deep-root couplings; 98.65 % at 10:10 and 98.8 % on 2026-10-20; the wrist servo draw of 2026-10-21 shifted the stream, so earlier design_ids at this seed are not comparable) (seed 1001, 2,000 draws) | `docs/decisions/2026-10-20-palm-fit.md` | proposed (template check) |
| Spool bay | one XL330 bay (30 x 24 x 20 mm, too small for the 20 x 34 x 26 mm servo); several spools on it a warning (`SPOOL_BAY_IS_ERROR = False`); `coupler` brick (one servo, floating yoke) recommended over 2 or 3 bays (77 to 96 mm drums) | palm-fit section 3; parameter-ranges orchestrator's decisions 08:13 | decided 2026-10-23 (Q20, the same item as Q25): the coupler with the XL330 for G1, XM430 if the coupons show the force is short; Remko's view on the servo orientation in the bay still wanted; `rules.derive` draws no coupler today (section 15) |
| New templates since 2026-10-19 | `pad_tread`, `pad_core`, `coupler`: status `template`; `jamming_string.collar`, `ratchet.release` | batch-3 entries; palm-fit | proposed; library membership by the curator |
| `link_loop` | status `template` (no promotion entry, no coupon); not printed until the link-loop coupon measures the joint moment (Francis 2026-10-17); the MJCF does not model loops | `grammar/bricks/link_loop.yaml`; `docs/decisions/2026-10-16-chain-joint-links.md` | open (section 15 item 21) |
| Return strip model | `strip_model="bending"`; "tension" if the bench curl shows root-only bending | `build_mjcf.py`; `experiments/calibration/first-finger-sim-curl.md` | rule decided 2026-10-23 (Q17); the outcome waits for the bench curl |
| 85A TPU in the print profiles | enters `hardware/print-profiles/materials.yaml` only once a printed coupon with a durometer reading of the H2D's TPU 95A beside it is on record; nothing bought or printed without `#request` approval | `docs/decisions/2026-10-23-prereg-decisions-by-silence.md` item 18 | decided 2026-10-23 (Q18); not triggered on 2026-10-27 (no 85A coupon in `hardware/prints/`) |
| Inside-corner scraper tip | `tip_corner_scraper` (brick 39, status `template`); built 2026-10-26 as an engineered one-part symmetric wedge (`biology: none`); since 2026-11-14 a catfish-tooth lip (`form: tooth`: a crown on a dorsal neck, `neck_mm` 0.8 to 2.0, that bends one way and closes a slit onto a stop toward the flexion side; `biology:` suckermouth catfish scraping teeth, Loricariidae; the corner seating stays engineered) in TPU 95A or PETG for S4 and the S2 rim; designs without `form` build the wedge and keep their ids, the search draws only the lip; the bench version 7 archive is the wedge's and stale, re-run owed (sim-engineer); the bench and MJCF have no neck hinge yet and its stiffness is uncalibrated; the `csl_*` coupons not printed | same file, item 19; `docs/decisions/2026-10-26-tip-corner-scraper.md`; `docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md`; `docs/decisions/2026-11-14-bio-audit-actions.md`; `grammar/bricks/tip_corner_scraper.yaml`; `hardware/calibration/coupons.yaml` | decided 2026-10-23 (Q19); built 2026-10-26 as a template; redrawn 2026-11-14 (cad-engineer, on Raman's decision of that day); library entry by the curator after its coupon; Q19 beside the 2026-11-14 direction is flag 3 of `docs/decisions/2026-11-16-prereg-draft-retired-bricks.md` |

### Real block

| Parameter | Value | Set by | State |
|---|---|---|---|
| Grippers | 3 printed + Robotiq stock + DG-2F stock + Realman hand | spec 2, 9 | decided |
| Trials | 720 = 6 x 12 x 10 | spec 2 | decided |
| Poses per pair | 5, two trials each | spec 6.2; this draft's reading | proposed |
| Order | grippers interleaved within sessions, grouped by pair | plan Task 27; FIX; QF item 11 | decided 2026-10-23 (Q11); the generator is not written |
| Cleared-cell threshold | 10 % residual ink area | FIX question 5 | decided 2026-10-23 (Q14) |
| Cameras | one overhead at 0.60 m and a second fixed camera for S3's outer rows and the S4 wall | FIX question 3 | decided 2026-10-23 (Q15) |
| Real force limit and safety stop | 20 N on surfaces; a per-trial safety stop scores as a fail; how the RM75 reads force open (Q23) | QF item 12 | decided 2026-10-23 (Q12); the reading open (Q23) |
| Force band (descriptive) | 4 to 6 N (5 N +-20 %) main, 3 to 7 N beside it; raster phase only; the filtered reading the controller uses; 3 to 7 N becomes the main band if the wiping coupon misses 20 % at 5 N | Q22; `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`; `hardware/calibration/coupon-plates/README.md` test `wipe`; `protocol.py` `WIPE_F`, `F_TAU` | decided 2026-11-03 (Q22, silence rule); no band constant in code yet (section 15) |
| Real stencils | follow the simulated patches (S2 80, S3 50 cells); S1 and S4 20 x 20 cm | QF item 2; FIX | decided 2026-10-23 (Q2) |
| Tile and bowl | glazed ceramic tile; shallow serving bowl 5 to 7 cm deep, S2 lanes clipped inside the rim | QF items 3, 16; FIX | decided 2026-10-23 (Q3, Q16) |
| Second rating | 20 % = 144 trials, seed 4001, video or photo wins | spec 9; plan Task 27 | decided |
| Fallback | before 2027-01-20, drop Realman, then lowest printed; never below 4 | spec 10 | decided |

## 15. What remains to be decided before the freeze

State after the registrar pass of 2026-11-09 (pass 4; pass 3 of 2026-11-04, pass 2 of 2026-10-27
and the pass of 2026-10-23 before it); items not touched by passes 3 and 4 read as of 2026-10-27. Items 1
to 21 and 26 of section 16 are decided and no longer listed here unless a detail or an
implementation is still owed. Each item below that changes scores or the protocol needs a
decision entry (and, where it touches weights, descriptors, the task set or the protocol,
Francis's word) before `prereg-v1`.

Questions without an answer (section 16):
1. **Q22** [decided 2026-11-03, silence rule, `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`]: 4 to 6 N main band, 3 to 7 N beside it, raster
   phase, filtered reading, switch rule (section 9). Owed: the band in code (item 30).
2. **Q23** [decided 2026-10-27, `docs/decisions/2026-10-27-rm75-force-reading.md`]: the RM75's
   internal wrist F/T. Owed: its model, range and resolution on record, and the coupon check at 3,
   5 and 8 N on each arm.
3. **Q24**, the spec 14 item 1 proposals (5 N wiping target, composite weights, readiness rules,
   optional fourth arm, D5 descriptors, bins and budgets); covered by Francis's signature at the
   freeze.
4. **Q27, Q28, Q29** [decided 2026-11-03, silence rule, `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`]: Q27 done 2026-11-04 (`docs/decisions/2026-11-04-pad-material-frozen.md`);
   Q28: template and validator rule done 2026-11-04 (`docs/decisions/2026-11-04-coupler-strip-tendons.md`,
   one tendon kind per coupler); the brick-curator's promotion, the `derive` change and the b2
   re-pin still owed (item 16); Q29 done 2026-11-04 (section 8, item 18). Q25 is the same item as
   Q20 and is decided there.
5. **Q30** [decided 2026-11-03, silence rule; done 2026-11-04]: b2 reads `built_section_mm`, edges
   re-pinned to 5.57, 6.66, 7.92, 9.97 (`docs/decisions/2026-11-04-b2-built-section.md`). Kept for the record.
6. Four-finger palms: a spec revision of the finger count (2 or 3) is Francis's; the validator
   rejects four until then (`docs/decisions/2026-10-23-prereg-decisions-by-silence.md`, "Still
   open").

Registrar proposals and readings of 2026-10-23, still unsigned, for Francis's signature:
7. Section 7 item 7 (Q1): the block ranking selects the shortlist and enters H3; the sheet run is
   reported beside it and used for the videos.
8. Section 4 (item 4): `CALIB_PLACE` split into a g* setting and a probe setting, both "deep_gap".
9. Section 5 finding 4 (Q9): denominator 150 as decided, reachable count 125 beside it (75 if the
   wrist leaves).
10. Section 1 (Q6): Holm over the three printed designs as the correction; and which reading the
    6-of-12 clause takes under the decided rule (a pair counts on its exact test, or on its
    success count).
11. Section 1 (Q7): whether H2 is judged on the point inequalities with the bootstrap interval
    reported, or on the interval excluding 0.
12. Section 6 (Q5): the order in which the agent arm replaces a failed selection (the lead's
    `reserves`, then `funnel_ranking`), and whether a round that runs out of survivors and ends
    short is topped up; today it is not, so the agent arm can end below 100 simulated candidates.
13. Section 9: the per-pair test pairs trials by pose and repetition (exact McNemar); proposed
    since 2026-10-19, part of the reading of Q6.

Implementation owed or pending before the arms or the trials:
14. **Root height** (pending, cad-engineer, dispatched after this pass): `finger_context["seg_h"]`
    (root height and palm pocket) reads the proximal height from parameters, 20 mm for a first
    `flexure` (built 16 mm at the default) and a first `dxl_joint` (built 38.9 mm). What-if on the
    seed-1001 blind stream: 81 hub draws change design_id (the first at draw 7), b2 unchanged on
    the shared draws, occupancy 402, 399, 399, 399, 401 under the pinned edges, so no b2 re-pin
    (`docs/decisions/2026-10-26-finray-dxl-archive-rerun.md` section 2 and open point 2;
    `docs/decisions/2026-10-26-tip-height-on-flexures.md` "What remains" item 5).
15. **b2 width reader** (Q30) [done 2026-11-04, `docs/decisions/2026-11-04-b2-built-section.md`]: `b2_slenderness` reads `built_section_mm`,
    edges re-pinned with `scripts/b2_rebin.py` (descriptors.yaml, the pinned tests, sections 5 and 14,
    `experiments/brief.md`). Still owed: `biogripper/agents/prompts/designer_worker.md` line 18 gives
    the 2026-10-26 edges 4.82, 5.94, 7.42, 9.64 (not edited by the registrar; for the orchestrator or
    the design-lead before round 1); the validator's mass and build-volume estimate still read
    `validate.segment_section_mm`.
16. **Coupler in the search** (Q20, Q28): `rules.derive` draws one spool per finger and no coupler
    (`biogripper/grammar/rules.py`). Stopped on 2026-10-23 at two grammar rules
    (`docs/decisions/2026-10-23-coupler-in-blind-draws.md`): the validator rejects the coupler
    while its status is `template` (a brick-curator promotion is owed), and it joins
    `nylon_0_7` tendons only, so 374 of the 1,374 blind palms at seed 1001 could carry one servo;
    Q28 decided option (a) on 2026-11-03 (silence rule). In the what-if the b2 edges move by at most 0.18 (option (a)
    0.11); they are re-pinned with `scripts/b2_rebin.py` once derive draws the coupler. Remko's
    view on the servo orientation in the bay is still wanted. Since 2026-11-04
    (`docs/decisions/2026-11-04-coupler-strip-tendons.md`, cad-engineer): the coupler takes
    `tpu_strip` inputs (a tab and a 2 mm dowel through a yoke slot), and the validator rejects a
    coupler that mixes strip and cord tendons (a mixed coupler exceeds the yoke's travel in all 823
    mixed blind palms at the default pitch radius); the coupler stays `template` until the
    curator's promotion and the Task 26 bay call. A coupler on every palm needs the tendon kind drawn
    once per palm, a sampler change (same entry, "Blind stream": rejection sampling validates 2,000
    of 4,533 derivations and would bias the stream); asked of Francis on 2026-11-04 (section 16).
    Under the entry's "strip_too" variant the b2 quantile edges would be 5.60, 6.68, 8.02, 10.19;
    the re-pin goes with the `derive` change.
17. **Agent-arm replacement** (Q5): implemented on 2026-10-20 (`biogripper/agents/rounds.py`
    `run_round`, commit e11a84a); nothing owed in code; owed is the signature of item 12.
18. **Trial order** (Q11, Q29) [done 2026-11-04, `docs/decisions/2026-11-04-registrar-pass-3.md`]:
    grouped within the pair block, the frozen list order (`trials.check_prereg_list`,
    `hardware/fixtures/README.md`), pairing by pose and repetition (`trials.pairing_stats`); the
    seed-3001 order unchanged. Owed: the gripper and arm change times from the pilot (60 gripper
    changes and 16 to 22 arm changes per session); `biogripper trials sheet`, `coverage` and
    `rater-sample` are not written yet (plan Task 27).
19. Done since 2026-10-23, kept for the record: S2 lanes clipped inside the rim are the code
    default (`tasks.CLIP_LANES_TO_RIM` True, 76 of 80 cells sweepable;
    `docs/decisions/2026-10-23-s2-lane-clipping.md`); the registrar agent reads the library seed
    7001 (11a5102).

Data, coupons and the library:
20. **Return-strip model** (Q17): the rule is decided (the bench curl decides "bending" or
    "tension"); the bench curl of the first finger is outstanding, with the strip-modulus fit from
    the tensile coupon, the CAD hinge positions, a 0 deg extension stop for `vertebra` and the
    full-wedge lock angle (`experiments/calibration/first-finger-sim-curl.md`). All change scores.
21. **Loop part** (`link_loop`): status `template` since 2026-10-19; not printed until the
    link-loop coupon (tranche 1) has measured the joint moment and Seppe Nijs has said how the P5
    vertebrae were linked (`docs/decisions/2026-10-16-chain-joint-links.md`, addendum). The MJCF
    spreads the loops' mass but does not model their stiffness.
22. **Cloth sheet** (Q1 decided its use): bending stiffness from the wiping coupon (bending length
    by ASTM D1388, CONV section 3); the 0.7 mm layer thickness to measure (SIZE); the pad's
    `source: default` material values to fit. The corner-scraper bench takes its 1.4 mm cloth
    layer from the same thickness.
23. **Calibration coupons** (Task 18; `docs/decisions/2026-10-20-calibration-coupons.md`): no
    coupon has printed. The H2D has not answered since 2026-10-20 (`docs/research-plan.md`, open
    requests item 5); on 2026-11-09 the first finger's TPU plate (design ac1f4f7a1a4c, not a coupon)
    was started by hand on the P1S at Raman's request (`docs/decisions/2026-11-09-first-finger-tpu-on-p1s.md`).
    The plates of all four tranches (t1, t2, t3, hold) are regenerated in one plate pass before any
    coupon print (cad-engineer, `biogripper coupons build`): every segment coupon changed parameters
    on 2026-11-09 (bench version 9), the wrist coupons on 2026-11-05, the flexure, jamming_string,
    log_spiral and rolling_contact coupons on 2026-11-04, the tip coupons under bench.yaml version 6
    and the three pad families under version 8 (`docs/decisions/2026-11-09-bench-v9-segments.md`,
    "Calibration coupons"; `docs/decisions/2026-11-05-stale-archive-reruns-2.md`;
    `docs/decisions/2026-11-04-stale-archive-reruns.md`). The plate pass also owes: `coupons.py`
    `LOCK_CHECK` and the `lock_prediction` docstring still say "fitted on vertebra_hrl";
    `TRANCHE1_DEFER` names fin_ray_e2 (now PETG) and vertebra_e2 (now PLA) for reasons that no longer
    hold (bench-v9 entry, "Open" 1 and 3); the held-out medoid recomputed per family. The fits
    replace every `source: default` value; the per-brick archives are re-run with seed 6002 and
    `body_mass: compiled`. Acceptance as in section 10.
24. **tip_corner_scraper** (Q19, built 2026-10-26): the bench weights 0.35 cells, 0.35 corner, 0.3
    cost stand until `prereg-v1`; a corner-weighted alternative is a bench.yaml change for the
    orchestrator; the 1.4 mm cloth layer is an assumption, the S2 rim band has no bench run, two
    range stops bind (`lip_width_mm` 8, `lip_mm` 3.0), and the `corner_wipe` coupon is its
    criterion-1 evidence (`docs/decisions/2026-10-26-tip-corner-scraper-bench.md` section 6).
    Since 2026-11-14 the brick is a catfish-tooth lip (`form: tooth`, `neck_mm`; `docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md`).
    The range stops, invalid count and archive above are the wedge's; the archive is stale until the
    sim-engineer re-runs it with the lip; the bench and MJCF simulate the lip as the rigid wedge, and
    the neck hinge (stiffness and one-way stop) is neither modelled nor calibrated (the `neck_bend`
    measurement of the `csl_*` coupons, `hardware/calibration/coupons.yaml`, not printed).
25. **Library v1**: the `printed_ok` set and its archives (`grammar/library-v1.yaml`, tag
    `library-v1`); no brick is `printed_ok` on 2026-10-27. If `library-v1` changes the blind
    stream, the b2 edges are re-pinned before the tag.
26. **Digital twins and fixtures** (Task 19): the bowl, patches, tile, camera, cleared-cell
    threshold, real surface force limit and cloth fold are decided (Q2, Q3, Q12 to Q16); still
    open are the `FIXTURE_GEOMETRY` and `MEDIA_GEOMETRY` switches (not put to Francis), the
    per-family platform heights, and `assets/tasks/tasks.yaml` named by plan Task 19, which does
    not exist (the twins live in `hardware/fixtures/fixtures.yaml`).
27. **Descriptors and benches**: the full blind dry run with the composite and all three
    descriptors (spec 12 risk row); b3 separates held from not held only (section 4); the
    collapsed per-brick axes (jamming_string curl, tip_bistable, the `wrist` d1); the waterbomb
    plateau (no brick carries it since the retirement of 2026-11-14; whether the search needs an axial
    force cap is flag 1 of `docs/decisions/2026-11-16-prereg-draft-retired-bricks.md`); the tip_nail_scoop coupon section; the `grasp_status` threshold PROBE proposes
    (section 3, not put to Francis). Since pass 4: the wrist benches have no measured noise
    floor; on the tips bench (unchanged since the 2026-11-06 measurement) pad_pocket_e1 as best and
    the pad_tread_e2 cell win are not supported by the noise, and the held-out medoid of pad_bristle
    and pad_core is not fixed by the bench (`docs/decisions/2026-11-06-segment-bench-noise-floor.md`).
28. **The funnel**: the novelty threshold 0.15 has not been run on real worker proposals.
29. **Sensing and wrist decisions** (plan Task 23 steps 3 and 4). Since 2026-11-14 four wrist
    bricks remain (`grammar/bricks/*.yaml`): `wrist` (`available`), `wrist_buckle_ring` (`available`),
    `wrist_cross_flexure` (`template`, now citing the knee's crossed cruciate ligaments) and `dxl_wrist`
    (`pending_drawing`). None caps the axial (pressing) force: `wrist_waterbomb`, retired (`docs/decisions/2026-11-14-retire-waterbomb-miura.md`), was
    the only one. A hedgehog-spine column wrist is a candidate, not promoted (card parked without a
    force-displacement curve, `docs/decisions/2026-11-14-promotions-batch-05.md`). The wrist decision
    is a G1 item for Francis (`docs/decisions/2026-11-16-prereg-draft-retired-bricks.md`, flag 1).
30. **Force reading in code**: no conformance function exists yet (`conformance_vs_coverage` is
    named in plan Task 29), and `scripts/trials/primitives.py`, which the wiping coupon's README
    names, does not exist (Task 26, Remko). The band of Q22 (decided 2026-11-03: 4 to 6 N main, 3 to 7 N
    beside it, raster phase, filtered reading; section 9) and the reading of Q23 are written into both
    when they are built; no analysis or script file carries a band constant on 2026-11-04.

Since pass 4 (2026-11-09):
31. **Segment bench version 9** [decided 2026-11-06, orchestrator, `docs/decisions/2026-11-06-bench-v9-option-b.md`;
    done 2026-11-09, `docs/decisions/2026-11-09-bench-v9-segments.md`]: nothing owed in code.
32. **Ties within the noise** (orchestrator): seven version-9 coupon comparisons in fin_ray,
    rolling_contact and the vertebra_e2 cell have stored gaps of 0.0050 or less, inside the noise
    (section 5). The bench resolves them deterministically; no entry says whether the coupon choice
    stays or is re-picked. Under the rule of section 5 they are no basis for a ranking; another
    elite would give a coupon of about the same fitness (bench-v9 entry, "Open" 6).
33. **`joint_stiffness_law.vertebra.factor` without a held-out check** (orchestrator with the
    cad-engineer; bench-v9 entry, "Open" 2): one coupon, vertebra_e2 (PLA, full_width), because the
    held-out medoid e3 fits the half_round_lock key; the spread rule does not look at the joint.
    Spec 7's acceptance asks for a held-out brick. A coupon-selection question, not a frozen value;
    the registrar's recommendation is in `docs/decisions/2026-11-09-registrar-pass-4.md`.
34. **Noise floor outside the segments** (sim-engineer): the wrist benches have no measured noise
    floor; the tips' unsupported choices and unfixed medoids of 2026-11-06 stand (item 27).
35. **Archives and body changes** (sim-engineer, after each such merge): every change to masses or
    MJCF bodies on the benches makes the archives stale; the 2026-11-05 entry re-runs all 22 with the
    same row-by-row test after each such merge (`docs/decisions/2026-11-05-stale-archive-reruns-2.md`,
    "Open" 4). The last full test is that of 2026-11-04 and 2026-11-05, followed by the 2026-11-09
    segment re-run and its 50-evaluation identity check of pad_core and wrist_cross_flexure.

## 16. Questions for Francis before the freeze

One list. Questions 1 to 19 were put to Francis in `#request` on 2026-10-20 at 09:00 (QF, the
orchestrator's text, copied here in its order); questions 20 and 21 were put to him the same
morning; questions 22 to 25 have not been put to him. For 1 to 21: **decided by silence on
2026-10-23 unless Francis answers** (the recommendation then stands). Questions 22 to 25 have no
silence default: the orchestrator asks them first.

**Decided on 2026-10-23 (silence rule).** Francis did not answer by the 09:01 loop tick of Friday 2026-10-23, so items 1 to 21 and 26 stand as recommended; the record is `docs/decisions/2026-10-23-prereg-decisions-by-silence.md`. Items 18 and 19 are recorded as the `#request` brackets said ("yes, after a coupon"; "yes"), not as the registrar's reading below. Items 22 to 25 stay open. A later answer from Francis replaces an item before the freeze and is an amendment after it.
Questions 27, 28 and 29 were put to Francis in `#request` on 2026-10-23 with the silence rule set
for 2026-10-30. Question 30 was put to him in `#general` on 2026-10-26 with no silence date.
Questions 22 and 23 carry a registrar recommendation since 2026-10-27; the `#request` texts for
22, 23 and 30, with 2026-10-30 as the proposed silence date, are in
`docs/decisions/2026-10-27-registrar-pass-2.md` for the orchestrator to post.

**Decided on 2026-11-03 (silence rule).** Francis did not answer questions 22, 27, 28, 29 and 30 by
the silence date of Friday 2026-10-30; the orchestrator session was down from 2026-10-28 to
2026-11-03 15:20 CET, so they were recorded on 2026-11-03 at 15:25 CET, and the recommendation of
each stands (`docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`). Question 23 was answered by Raman on 2026-10-27
(`docs/decisions/2026-10-27-rm75-force-reading.md`). A later answer from Francis replaces an item
before `prereg-v1`; after the tag it is an amendment file.

**Still open before `prereg-v1`** (state 2026-11-09, registrar pass 4). Owner, proposed date
(the registrar's; the freeze is G1, 2026-11-30) and who closes the item: "Francis" means his word
is needed before the tag; "orchestrator" means the orchestrator can close it with a record.

| Item | State | Owner | Proposed date | Closed by |
|---|---|---|---|---|
| Q23, the RM75 force sensor | principle decided 2026-10-27 (its internal wrist F/T, `docs/decisions/2026-10-27-rm75-force-reading.md`); model, range and resolution not on record; the wiping coupon check at 3, 5 and 8 N (20 % acceptance) not run on either arm | Raman (the sensor record); orchestrator (writes it into sections 8 and 14); the check with the wiping coupon | record by 2026-11-16; the check when the wiping coupon prints | orchestrator: the record of an answered question; the check's outcome is a calibration result under decided rules (Q22's switch rule, section 10) |
| Q24, Francis's signature | the spec 14 item 1 proposals; the registrar proposals of section 15 items 7 to 13; every **[proposed]** value and every agent decision marked with its role, since pass 4 among them segment bench version 9, the `vertebra_hrl` rule, the `_lock` check and the noise-floor rule (sections 5 and 14) | Francis; the orchestrator sends him the list | list by 2026-11-23; signature at the freeze, 2026-11-30 | Francis |
| Four-finger palms | a spec revision of the finger count (2 or 3); the validator rejects four (`docs/decisions/2026-10-23-prereg-decisions-by-silence.md`, "Still open"); b1 has no four-finger class (`experiments/archive/descriptors.yaml`) | Francis; the orchestrator asks | ask by 2026-11-13 with a silence date of 2026-11-20 | Francis (or silence on a posted date) |
| One tendon kind per palm | asked of Francis in `#request` on 2026-11-04 (thread 1793793796.416819; the post set no deadline before G1): the sampler change of `docs/decisions/2026-11-04-coupler-strip-tendons.md`, "Blind stream", drawing the tendon kind once per palm so that every palm can carry the coupler; it changes the blind stream and the b2 edges (re-pin with `scripts/b2_rebin.py`) | Francis; then the orchestrator dispatches the `derive` change and the re-pin | asked again on 2026-11-09 with a silence date of 2026-11-20, so the change and the b2 re-pin land before the freeze | Francis (search space and b2 edges) |
| G0 review | not held; due 2026-10-31, missed in the 2026-10-28 to 11-03 outage; asked 2026-11-03, evidence draft sent 2026-11-04 (`docs/decisions/2026-11-04-gate-G0-evidence.md`); Francis has not given a date. The printed, curling finger is not met: v3's TPU plate prints on the P1S since 2026-11-09, its PLA plate waits for Raman's calliper checks | Francis; the orchestrator asks again | ask again by 2026-11-11 with a date in the week of 2026-11-16 | Francis (gate go/no-go) |
| Calibration prints | no coupon printed; the H2D unreachable since 2026-10-20 (`docs/research-plan.md`, open requests item 5); the plate pass (section 15 item 23) waits for it. The first finger's TPU plate on the P1S since 2026-11-09 is a hand start on Raman's request, taken as his approval of that plate only (`docs/decisions/2026-11-09-first-finger-tpu-on-p1s.md`). Waiting on the coupons: the fits (`source: default`), the wiping coupon (Q22 switch rule, Q23 check, cloth thickness, sheet bending), the `printed_ok` set and `library-v1` | Raman (printer); orchestrator (plate pass, `#request` approvals); cad-engineer (plate pass) | 2026-11-11, the orchestrator's stated check (`docs/research-plan.md`, risks); if the H2D is not back, a G1 schedule to Francis | orchestrator for the prints (approval per print by Raman, Francis or Elias); Francis if the G1 date moves |
| `joint_stiffness_law.vertebra.factor` | one coupon (vertebra_e2) and no held-out check since 2026-11-09 (bench-v9 entry, "Open" 2); spec 7's acceptance is on a held-out brick | orchestrator with the cad-engineer | a rule by 2026-11-13, so that the plate pass carries it | orchestrator (coupon selection; the acceptance rule is decided) |

The implementation owed for decided items (Q28's coupler promotion and `derive` change, the band
in code, the change times, the plate-pass fixes, the ties within the noise) is in section 15.

1. [decided 2026-10-23, silence rule] Pad model for scoring: block in the rounds and arms, draping sheet at the shortlist and in
   videos (the sheet does not converge with the mesh, 0 to 4 of 10 poses agree between spacings,
   and costs 2.5 to 5 x; CONV). Recommendation: block for search, sheet at 10 mm with the
   weight-share held rule for the shortlist; prereg-v1 states both. Decided by silence on
   2026-10-23 unless Francis answers. (Registrar's note: which ranking selects when block and
   sheet disagree, and which enters H3, is not in the recommendation; section 7.)
2. [decided 2026-10-23, silence rule] Surface patches on bowl, pipe and corner: a 20 x 20 cm patch cannot fit the 24 cm bowl or the
   63 mm pipe. Recommendation: the real stencils follow the simulated patches (80 and 50 cells);
   S1 and S4 keep 20 x 20 cm. Decided by silence on 2026-10-23 unless Francis answers.
3. [decided 2026-10-23, silence rule] Which bowl: shallow serving bowl 5 to 7 cm deep (recommended) or mixing bowl 10 to 12 cm; clip
   the S2 lanes so the pad stays inside the rim (recommended yes). Decided by silence on
   2026-10-23 unless Francis answers. Implemented: the clipping is the code default since
   2026-10-23 (`tasks.CLIP_LANES_TO_RIM` True, 76 of 80 cells sweepable;
   `docs/decisions/2026-10-23-s2-lane-clipping.md`).
4. [decided 2026-10-23, silence rule] Compliance descriptor b3: today 30 of 150 cells are unreachable (probe cap meets the first bin
   edge) and 41 of 42 designs lose the probe cylinder. Recommendation: probe cap 100 mm (bin 0
   reachable, edges unchanged), the held-check probe with the cylinder placed in the fingertip
   gap, "no grasp" recorded as a sentinel (PROBE; B3). Decided by silence on 2026-10-23 unless
   Francis answers. (Registrar's note: "sentinel" as a flag with the lost value in bin 0, or as a
   value outside the grid that enters no cell; section 4.)
5. [decided 2026-10-23, silence rule] Arm budgets: DfM failures free and replaced in every arm (spec 8.1, now the code default) or
   counted against the 100 (the old behaviour, kept as an option). Recommendation: free and
   replaced. Decided by silence on 2026-10-23 unless Francis answers. (Registrar's note: the agent
   arm does not replace today; section 1.)
6. [decided 2026-10-23, silence rule] H1 "beats": pooled success rate with an exact test per pair and per printed design, with a
   correction across designs. Recommendation: that; the draft lists the alternatives (section 1).
   Decided by silence on 2026-10-23 unless Francis answers.
7. [decided 2026-10-23, silence rule] H2 with one seed per arm: add a bootstrap over candidates (recommended) or extra seeds for
   blind and MAP-Elites. Decided by silence on 2026-10-23 unless Francis answers.
8. [decided 2026-10-23, silence rule] H3 (sim-to-real rank correlation) judged on the point estimate rho > 0.5 (recommended) or on an
   interval bound; after the fallback rule it runs on the cells that remain. Decided by silence
   on 2026-10-23 unless Francis answers.
9. [decided 2026-10-23, silence rule] Coverage denominator: 150 cells always (recommended, with the reachable count reported beside
   it). Decided by silence on 2026-10-23 unless Francis answers.
10. [decided 2026-10-23, silence rule] Library-run seed: 7001 (plan and `CLAUDE.md`; recommended) or 6001. Decided by silence on
    2026-10-23 unless Francis answers.
11. [decided 2026-10-23, silence rule] Trial order: blocked by gripper per session (fewer fixture swaps, gripper confounded with
    session) or interleaved. Recommendation: interleave within sessions, grouped by pair to cut
    swaps from 110 to 11 (FIX). Decided by silence on 2026-10-23 unless Francis answers.
12. [decided 2026-10-23, silence rule] Real force limits: 20 N on surfaces as in simulation (recommended) or 15 N as the plan had; a
    per-trial safety stop scored as a fail. Decided by silence on 2026-10-23 unless Francis
    answers.
13. [decided 2026-10-23, silence rule] Cloth folding in the trials: eight (already decided for the simulation) for the real cloth
    too (recommended). Decided by silence on 2026-10-23 unless Francis answers.
14. [decided 2026-10-23, silence rule] Coverage threshold for a cleared cell: 10 % of the dot's ink remaining (proposed by the
    fixtures work, FIX question 5). Decided by silence on 2026-10-23 unless Francis answers.
15. [decided 2026-10-23, silence rule] Camera: S3's outer rows and the S4 wall are out of the overhead camera's view; add a second
    fixed camera (recommended) or score only the visible cells. Decided by silence on 2026-10-23
    unless Francis answers.
16. [decided 2026-10-23, silence rule] "Laminated tile": glazed ceramic (recommended) or HPL board. Decided by silence on 2026-10-23
    unless Francis answers.
17. [decided 2026-10-23, silence rule] Return strip in the MJCF: switch the default to the tension model if the bench curl shows
    root-only bending (`experiments/calibration/first-finger-sim-curl.md`); decided by the bench,
    no answer needed now. Decided by silence on 2026-10-23 unless Francis answers (the silence
    default is the bench rule itself).
18. [decided 2026-10-23, silence rule] Softer TPU: should 85A TPU enter the print profiles (three scouting batches point to softer
    TPU for pads; curator's brief-04 gap 8)? QF gives no recommendation. Decided by silence on
    2026-10-23 unless Francis answers; with no recommendation, silence leaves the profiles as
    they are (TPU 95A, PETG, PLA in `hardware/print-profiles/materials.yaml`), the registrar's
    reading. Superseded: the `#request` brackets said "yes, after a coupon", and that is what was
    decided on 2026-10-23 (`docs/decisions/2026-10-23-prereg-decisions-by-silence.md`). State on
    2026-10-27: not triggered; no 85A coupon or durometer reading in `hardware/prints/`, and
    `hardware/print-profiles/materials.yaml` is unchanged.
19. [decided 2026-10-23, silence rule] The engineered inside-corner scraper tip: after three batches with no biological source, may
    the cad-engineer add one as an engineered brick (like the mounts)? QF gives no
    recommendation. Decided by silence on 2026-10-23 unless Francis answers; with no
    recommendation, silence adds no brick, the registrar's reading. Superseded: the `#request`
    brackets said "yes", and that is what was decided on 2026-10-23
    (`docs/decisions/2026-10-23-prereg-decisions-by-silence.md`). The brick exists since 2026-10-26:
    `tip_corner_scraper`, brick 39, status `template`, `biology: none`, a one-part symmetric wedge in
    TPU 95A or PETG for the S4 corner and the S2 rim (`docs/decisions/2026-10-26-tip-corner-scraper.md`),
    on the tips bench as version 7 with a corner run and a seed-6001 archive; its weights (cells
    0.35, corner 0.35, cost 0.3) stand until `prereg-v1`
    (`docs/decisions/2026-10-26-tip-corner-scraper-bench.md`). A word from Francis reverses item 19
    and the brick with it. Since 2026-11-14, on Raman's direction that every mechanism brick needs a
    biological source card (`docs/decisions/2026-11-14-bio-inspired-bricks-only.md`,
    `docs/decisions/2026-11-14-bio-audit-actions.md`), the brick is a catfish-tooth lip with the corner
    seating still engineered (`docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md`); its archive is stale and its neck hinge uncalibrated (section 15
    item 24). Whether item 19's "engineered brick" stands beside that direction is for Francis (`docs/decisions/2026-11-16-prereg-draft-retired-bricks.md`,
    flag 3).
20. [decided 2026-10-23, silence rule] One servo per gripper or one per finger (put to Francis and Remko, Task 26, on 2026-10-20 10:12 in
    `#request`): the palm's single XL330 bay cannot hold two or three spools; a bay per servo grows the
    palm to 77 to 96 mm and 70 to 93 g; the P5 coupler (one servo, one spool, a floating yoke for two or
    three tendons, hub under 50 mm) costs force per finger (14 N each with three fingers at a 12.75 mm
    spool against 41 N with separate servos; an XM430 on the coupler gives 91 N). Recommendation: the
    coupler with the XL330 for G1, XM430 if the coupons show the force is short
    (`docs/decisions/2026-10-20-palm-fit.md`). Question 25 below is the same item. Decided by silence on
    2026-10-23 unless Francis answers.
21. [decided 2026-10-23, silence rule] Tips bench fitness (TIPS, "Recommendation for question 21"): enable the stall cap (travel
    under 0.5 of 50 mm or ratio above 2.0; d2 = 2.0; flag; flagged elites not used as coupons);
    enable the pitch hold-off (2 deg margin), which moves the best elite of seven families from
    8 to 15 mm pads on the stop to 16.1 to 22.6 mm pads off it; do not adopt
    `min_contact_fraction`; tip_bistable dragged pitch-locked (its YAML exempt) with the printed
    leaf travel and `material` frozen at tpu95a (`docs/research/2026-10-20-bistable-bench.md`;
    tip-template-fixes orchestrator's note 11:46). If adopted: bench.yaml version 6, the nine tip
    archives re-run at seed 6001 (about 22 min on 11 processes). Decided by silence on 2026-10-23
    unless Francis answers.
22. [decided 2026-11-03, silence rule: 4 to 6 N (5 N +-20 %) as the main band, 3 to 7 N reported beside it; raster phase only, on the filtered reading the controller uses; if the wiping coupon misses 20 % at 5 N, 3 to 7 N becomes the main band; `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`; written into section 9 and section 14] Force-band conformance (descriptive analysis, section 9; spec section 3): which band around
    the 5 N wiping target counts as "in band" when the fraction of raster time in band is plotted
    against coverage per surface trial? No file sets a band. What bounds it: the wiping coupon's
    acceptance on force error is 20 % at 3, 5 and 8 N commanded, read on the F/T at 10 Hz
    (`hardware/calibration/coupon-plates/README.md`, test `wipe`); the UR5e wrist F/T "resolves
    forces of a few newtons only" (`docs/decisions/2026-10-20-calibration-coupons.md` choice 5); in
    simulation the regulated force is the wrist reading filtered at 5 ms (`protocol.py` `F_TAU`), and
    the protocol stores the force log and its RMS error to 5 N (`force_rms_error_n`) but no band
    fraction. [Registrar recommendation: 4 to 6 N (5 N +-20 %, the coupon's own acceptance), with
    3 to 7 N (+-40 %) reported beside it as a sensitivity row; the fraction over the raster phase
    only (contact reached to the end of the fifth line), on the same filtered reading the
    controller uses; on the RM75 the reading Q23 settles. If the wiping coupon misses its 20 % at
    5 N, the analysis reports 3 to 7 N as the main band and says why. A band narrower than +-1 N
    would measure the sensor more than the gripper.] Drafted 2026-10-27; silence date proposed
    2026-10-30.
23. [decided 2026-10-27, answered by Raman: the lab's RM75 has an internal wrist F/T sensor; option (a) applies, `docs/decisions/2026-10-27-rm75-force-reading.md`] How is force read on the RM75 (Realman RM56S2B-2R hand, spec section 9) for the 20 N surface
    limit and the per-trial safety stop of Q12, and for the 5 N admittance of the wipe that spec 6.2
    runs "through its SDK"? The spec names a wrist F/T for the UR5e only. The RealMan "6F" variant
    of the RM75 has a 200 N / 7 Nm wrist F/T sensor (`docs/research/2026-10-03-prior-art-scout.md`
    section C); which variant the lab owns is not on record (`hardware/`,
    `docs/research/2026-10-21-hardware-integration-brief.md`, the track-record brief, which lists no
    RM75 result). Options: (a) the RM75's own wrist F/T if it is the 6F; (b) an external F/T or
    load plate under the surface fixture, read for every gripper on both arms; (c) a joint-current
    estimate from the RealMan SDK (no resolution on record, a 20 N limit on a 7-axis estimate is
    not checkable before the pilot); (d) the hand on the UR5e (reverses the 2026-10-03 decision
    that it runs on the RM75). [Registrar recommendation: Remko or Raman confirms the arm variant
    first; if 6F, (a) for the admittance, the limit and the stop, checked on the wiping coupon's
    test at 3, 5 and 8 N with the same 20 % acceptance; if not 6F, (b) for the limit and the stop,
    and the paper reports the hand's surface trials with that reading; not (c).] Drafted
    2026-10-27; silence date proposed 2026-10-30.
24. [open on 2026-11-04] Confirm the spec 14 item 1 proposals still open: the 5 N wiping target, the composite
    weights, the readiness rules, the optional fourth arm, the descriptors, bins and budgets of
    D5. Not yet put to Francis as a question; his signature at the freeze covers them if he signs
    the document as it stands.
25. Spool bay (`docs/decisions/2026-10-20-palm-fit.md` section 3): the `coupler` brick (one servo,
    floating yoke; recommended by the cad-engineer), one bay per spool, or a servo hub; addressed
    to Francis and Remko at Task 26. Whether this is question 20 above is for the orchestrator to
    confirm; if it is, it moves there.
26. [decided 2026-10-23, silence rule] b2 reach-slenderness bin edges: with the descriptor now summing each brick's real chain length
    (the validator's rule), 860 of 2,000 blind draws change bin, bin 0 gets no blind draw and bin 4 takes
    about a third (`docs/decisions/2026-10-20-prereg-code-alignment.md`). Keep the edges as frozen in D5, or
    re-bin on the blind sample's quantiles before the freeze? Recommendation: re-bin on the 2,000-draw
    quantiles at prereg-v1, since the edges were set on the old length rule. Decided by silence on
    2026-10-23 unless Francis answers.
27. [decided 2026-11-03, silence rule: `material` frozen at tpu95a for the three families, archives re-run; `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`; done 2026-11-04, bench.yaml version 8, `docs/decisions/2026-11-04-pad-material-frozen.md`] Coupon material for pad_plain, pad_scales and pad_pocket. Under bench.yaml version 6 the
    calibration elites of the three families are all PLA (version 5: TPU 95A, one PETG), because
    the bench gives one face friction per family (`hardware/calibration/params.yaml`
    `pad_friction`) and the material then acts only through mass and print cost: at the
    pad_plain best (16.1 mm, cells term 1.0) TPU 95A prints 1.82 g against PLA 1.45 g, fitness
    0.907 against 0.926 (`docs/decisions/2026-10-23-bench-v6-tips.md` sections 2 and 3). The
    coupons are meant to fit the TPU face value the bench and the coupons treat as the pad's
    friction, so PLA elites fit the wrong material. Recommendation: freeze `material` at tpu95a
    in the per-brick search for the three families (`search.frozen`, as for tip_bistable) and
    re-run their archives at seed 6001. Put to Francis in `#request` on 2026-10-23
    (`docs/research-plan.md`, open requests item 1); silence by 2026-10-30 means the
    recommendation. The plates for the 26 changed tip coupons wait for it.
28. [decided 2026-11-03, silence rule: option (a), the coupler takes strip tendons through the yoke coupling, then the brick-curator's promotion; `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`; template and validator rule done 2026-11-04, `docs/decisions/2026-11-04-coupler-strip-tendons.md`; the promotion, the `derive` change and the b2 re-pin owed] Coupler in the blind draws (item 20 follow-up, put to Francis in `#request` on 2026-10-23 11:37,
    silence on 2026-10-30 means the recommendation): the validator joins only nylon tendons on a coupler and
    1,000 of the 1,374 blind palm designs carry a TPU strip tendon. Options: (a) the coupler takes strip
    tendons through the yoke coupling (template change plus validator rule), (b) palms drawn nylon-only,
    (c) extra spools on mixed designs. Recommendation: (a), then the brick-curator promotes the coupler to
    `available`. Measured validity (a) 2,000 of 2,001, (b) 2,000 of 2,000; b2 edges move by at most 0.18,
    0.11 under (a) (`docs/decisions/2026-10-23-coupler-in-blind-draws.md`, edges table; corrected
    2026-10-27, it read 0.15). [Recommendation: (a), then the curator's promotion.]
29. [decided 2026-11-03, silence rule: grouped inside the pair block; the gripper list order of `hardware/fixtures/README.md`; pairing by pose and repetition, not by session; `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`; done 2026-11-04, section 8, `docs/decisions/2026-11-04-registrar-pass-3.md`] Trial order details (item 11 follow-up, same post and silence date): grouped trials inside a pair block
    (recommended) or alternated; the frozen gripper list order (recommended: `hardware/fixtures/README.md`);
    whether the same pose and repetition must share a session for the paired test of item 6 (recommended:
    no). 60 gripper changes per session with no change time on record
    (`docs/decisions/2026-10-23-trial-order-generator.md`). [Recommendation: grouped; the
    `hardware/fixtures/README.md` order; no.] Silence on 2026-10-30 means the recommendation.
30. [decided 2026-11-03, silence rule: b2 reads `built_section_mm`, re-pinned in the same change; `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`; done 2026-11-04, edges 5.57, 6.66, 7.92, 9.97, `docs/decisions/2026-11-04-b2-built-section.md`] b2 reads the built section (put to Francis on 2026-10-26 in `#general`; no silence date set,
    the registrar proposes 2026-10-30 with questions 27 to 29). b2's width, "the widest distal
    section" (D5, spec 6.5), reads `validate.segment_section_mm`, the bounding section from
    parameters: fin_ray base x base (built 18 mm x base), dxl_joint the servo body (built: the fork,
    37 x 38.9 mm for an XL330 axial), log_spiral `start_mm` for every index. Tip, MJCF segment box
    and fin_ray law read the built section since 2026-10-26. What-if on the seed-1001 blind stream,
    2,000 draws, measured and not applied (`docs/decisions/2026-10-26-finray-dxl-archive-rerun.md`,
    "What-if on the seed-1001 blind stream"; edges in force 4.82, 5.94, 7.42, 9.64):
    - validator section = built: 609 b2 values change, 275 change bin, occupancy 277, 400, 488,
      416, 419, re-pinned edges 5.22, 6.24, 7.61, 9.77;
    - b2 width over `built_section_mm` with the log_spiral index: 1,079 values, 596 bins, occupancy
      171, 370, 520, 485, 454, re-pinned edges 5.57, 6.66, 7.92, 9.97;
    - root height = built (the cad-engineer's separate change): 81 hub draws change, b2 unchanged.
    No design_id changes under the first two. [Sim-engineer's recommendation: b2 reads
    `built_section_mm` (the second bullet), with the re-pin by `scripts/b2_rebin.py` in the same
    change; the validator's mass and build-volume estimate may take the same helper.] The
    `#general` question quoted 5.22, 6.24, 7.61, 9.77, the edges of the first bullet; the
    recommended reader gives 5.57, 6.66, 7.92, 9.97.
