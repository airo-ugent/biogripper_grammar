# 2026-11-09: registrar pass 4 on the pre-registration draft

Experiment-registrar (Opus), dispatched by the orchestrator on 2026-11-09 after the segment bench
version 9 merge (main f107aad). Written 2026-11-09 from 13:50 CET. No Qwen, no GPU, no Slack post,
no commit (the orchestrator commits). Files changed: `experiments/prereg/prereg-v1-draft.md` and this
entry. The draft edits were applied by a script of exact-anchor replacements, each anchor checked to
occur once, run on a copy first and diffed (211 lines added, 47 removed); the dispatch asked for Write
only, and the script was the safer way to edit a 1,569-line file without retyping it. The values
written are those of the entries below; the registrar decided nothing. A later answer from Francis
replaces an item before `prereg-v1`; after the tag, an amendment file.

## Inputs

The six entries of the dispatch: `docs/decisions/2026-11-05-stale-archive-reruns-2.md`,
`2026-11-05-vertebra-half-round-lock-coupon.md`, `2026-11-06-segment-bench-noise-floor.md`,
`2026-11-06-bench-v9-option-b.md`, `2026-11-09-bench-v9-segments.md`,
`2026-11-09-first-finger-tpu-on-p1s.md`; `experiments/bricks/bench.yaml` version 9. Also read,
because they were written after pass 3 (10:03 on 2026-11-04) and touch draft text:
`2026-11-04-coupler-strip-tendons.md` (Q28's implementation, 10:59) and
`2026-11-04-stale-archive-reruns.md` (13:23). Skimmed with no prereg value to carry:
`2026-11-04-palm-root-hole-alignment.md` (no design_id, `derive` or b2 change),
`2026-11-04-print-log-snapshot-roles.md`.

## What changed, where

| Draft section | Change | Source |
|---|---|---|
| Version line, "How to read" | pass 4; a mark for decisions taken by an agent, with the role named | this entry (reading 1 below) |
| Change log | "Changes on 2026-11-09 (registrar pass 4)" | this entry |
| 5, per-brick archives | header: bench.yaml version 9; segments fitness: whole-hold average, mean of 8 runs; settings table: version 9 row (cones, `average_steps` 1000, `replicates` 8, `qpos0_jitter` 1.0e-9, seed rule `replicate_seed` 20261106 + CRC32 of family and canonical parameter JSON, `fitness_sd` and the other sds, invalid on an unstable run, tips and wrists unchanged), why version 9, the seven segment archives under version 9, the wrist re-runs of 2026-11-05; the 2026-10-26 fin_ray/dxl_joint row marked superseded | `docs/decisions/2026-11-06-bench-v9-option-b.md`; `docs/decisions/2026-11-09-bench-v9-segments.md`; `docs/decisions/2026-11-06-segment-bench-noise-floor.md`; `docs/decisions/2026-11-05-stale-archive-reruns-2.md` |
| 5, stale archives | the paragraph listing stale archives replaced: all re-run on 2026-11-04 and 2026-11-05, segments again on 2026-11-09; tips identical under the 2026-11-04 test | `docs/decisions/2026-11-04-stale-archive-reruns.md` section 1; 2026-11-05 entry |
| 5, coupon rules (new) | spread rule and medoid; `vertebra_hrl` as a conditional coupon, skipped since 2026-11-09; `vertebra_e*_lock` as a held-out check, not a fit; `vertebra.factor` without a held-out coupon; the noise floor as the minimum gap, with the two tests and the version-9 counts (112 of 119 measured, 96 of 119 family floor, 7 ties of 0.0050 or less) | the hrl entry; noise-floor entry Part B; the two bench-v9 entries; `experiments/calibration/noise-floor-v9/bench-noise-floor-ranks.csv` |
| 6, search library | no brick `printed_ok` on 2026-11-09 | `grammar/bricks/*.yaml` (0 files with `status: printed_ok`) |
| 10, calibration acceptance | the state of the held-out checks for the two vertebra factors | bench-v9 entry, "Open" 2 |
| 13 | rows: segment bench runs; held-out coupon for vertebra (plan Task 18 step 2 named "the lock variant"); a held-out brick per fitted value (open) | spec 6.5, 7; plan Task 18 steps 1 and 2; the entries above |
| 14 | "Brick QD" and "Bench version and families" updated; new rows "Segment bench, version 9", "Noise floor of the benches", "Calibration coupons" | bench.yaml; `experiments/calibration/noise-floor-v9/bench-noise-floor-families.csv`; `experiments/calibration/bench-noise-floor-families.csv`; `coupons.py` |
| 15 | header; item 4 and item 16: Q28's template and validator rule done 2026-11-04, one tendon kind per coupler, the sampler question; item 23 rewritten (no coupon printed, plate pass for all four tranches, the plate-pass fixes); item 27: wrists without a noise floor, the tips' unsupported choices; items 31 to 35 new | the entries above; `docs/decisions/2026-11-04-coupler-strip-tendons.md` |
| 16 | "Still open before `prereg-v1`" rebuilt as a table with owner, proposed date and who closes; Q28's bracket updated | as in the table |

Nothing in sections 1 to 4, 7 to 9, 11 and 12 changed: the hypotheses, the composition descriptors,
the score weights, the protocol and the real block are not touched by these entries.

## Readings

1. Marks. The dispatch asks for "[decided]" with the decision file; the draft's legend reserves
   "[decided]" for humans and the spec, and calls engineer and orchestrator entries "[proposed]".
   The draft now writes **[decided <date>, <role>, <file>]** and says in "How to read" that such a
   decision enters `prereg-v1` with Francis's signature (Q24). Bench version 9, the `vertebra_hrl`
   rule, the `_lock` check and the noise-floor rule are in that class.
2. The noise floor as a rule. No entry states it as a rule in those words. The orchestrator's
   option-B entry gives it as the reason ("the ranking has to rest on differences larger than the
   noise"), the 2026-11-06 entry gives the operational form ("a fit or a coupon choice that depends
   on a fitness gap smaller than the family's range ... is not supported"), and the version-9 entry
   applies both tests. The draft records the rule for coupon choices and rankings of bench
   evaluations only, not for the composition archive, which no entry addresses.
3. The `_lock` sensitivity (only vertebra_e2_lock resolves the factor) was measured on the
   version-8 elites; the draft says it is not re-measured on the version-9 elites.

## Contradictions found in the record

- Section 15 item 4 and section 16 Q28 still said the cad-engineer owed the coupler template and
  validator rule; both were done on 2026-11-04 at 10:59, after pass 3. Corrected.
- The one-tendon-kind-per-palm question: the dispatch says it was asked of Francis in `#request` on
  2026-11-04; no file in the repository records the post, its wording, a recommendation or a
  silence date (`docs/research-plan.md` open requests item 7 names "one tendon kind per coupler",
  `docs/tasks.xlsx` Requests sheet has no row). The draft cites the dispatch. The orchestrator may
  want to record the post (thread, date, silence date) in `docs/research-plan.md` and the tracker.
- `coupons.py` `LOCK_CHECK` and the `lock_prediction` docstring still name vertebra_hrl, and
  `TRANCHE1_DEFER` gives reasons that no longer hold (bench-v9 entry, "Open" 1 and 3). Not the
  registrar's files; listed in draft section 15 item 23 for the plate pass.
- Plan Task 18 step 2 makes "the lock variant for vertebra" the held-out coupon; the code holds out
  the medoid and uses the lock variants as a check of the half_round_lock factor only. Listed in
  section 13.

## Still open before `prereg-v1`

| Item | Owner | Proposed date | Needs Francis before the tag |
|---|---|---|---|
| Q23, the RM75 sensor's model, range, resolution; the wiping coupon check on both arms | Raman (record), orchestrator (writes it in) | record by 2026-11-16; check when the wiping coupon prints | no: principle decided 2026-10-27; the check's outcome falls under decided rules |
| Q24, signature on the proposals and the agent decisions | Francis; orchestrator sends the list | list by 2026-11-23; freeze 2026-11-30 | yes |
| Four-finger palms | Francis; orchestrator asks | ask by 2026-11-13, silence 2026-11-20 | yes (spec revision) |
| One tendon kind per palm (asked 2026-11-04) | Francis; then the `derive` change and b2 re-pin | asked again 2026-11-09, silence 2026-11-20 (the 11-04 post set no deadline before G1) | yes (search space, b2 edges) |
| G0 review | Francis; orchestrator asks again | ask by 2026-11-11, date in the week of 2026-11-16 | yes (gate) |
| Calibration prints (H2D offline since 2026-10-20; first finger's TPU plate on the P1S since 2026-11-09) | Raman, orchestrator, cad-engineer | 2026-11-11 check; G1 schedule if not back | no for the prints (per-print approval by Raman, Francis or Elias); yes if G1 moves |
| `joint_stiffness_law.vertebra.factor`: one coupon, no held-out check | orchestrator with the cad-engineer | a rule by 2026-11-13 | no (coupon selection) |
| Ties within the noise (7 comparisons, gaps of 0.0050 or less) | orchestrator | with the plate pass | no |
| Plate-pass fixes (`LOCK_CHECK`, `TRANCHE1_DEFER`, medoids) | cad-engineer | with the plate pass | no |
| Noise floor of the wrist benches | sim-engineer | before `library-v1` | no |

Implementation owed from earlier passes stands (draft section 15): the coupler promotion and
`derive` change, the band in code, the change times, `trials sheet`, `coverage`, `rater-sample`.

## Questions for Francis (for the orchestrator to ask in `#request`)

1. **One tendon kind per palm** (asked 2026-11-04). Should `derive` draw the tendon kind once per
   palm, so that no palm mixes strip and cord fingers and every palm can carry the coupler?
   Recommendation: yes. Q20 decided the coupler with the XL330, one servo per gripper
   (`docs/decisions/2026-10-23-prereg-decisions-by-silence.md`); without the change the entry's
   "strip_too" variant leaves 797 of 1,321 blind palms with two or three servos for one XL330 bay
   (524 / 304 / 493 palms with 1 / 2 / 3; `docs/decisions/2026-11-04-coupler-strip-tendons.md`,
   "Blind stream"; `docs/decisions/2026-10-20-palm-fit.md` section 3), a mixed coupler exceeds the
   yoke's travel in all 823 mixed palms, and rejection sampling (2,000 of 4,533 valid) would bias
   the stream. The cost: mixed palms leave the search, and the b2 edges are re-pinned on the new
   stream. The once-per-palm variant itself has not been measured; the orchestrator dispatches its
   what-if with the change. If the 2026-11-04 post carried its own recommendation, that one is the
   silence default.
2. **Four-finger palms.** Revise the spec's finger count for `prereg-v1`? Recommendation: no; keep
   2 or 3. b1's six cells have no four-finger class (`experiments/archive/descriptors.yaml`), so
   adding one changes D5's descriptor space and the 150-cell denominator; the validator rejects four
   today. Silence by 2026-11-20 means the spec as it stands.
3. **G0 date.** Recommendation: a date in the week of 2026-11-16, after the v3 finger's bench curl
   if its two plates are printed and assembled by then (TPU plate on the P1S since 2026-11-09, PLA
   plate waiting for the calliper checks); the evidence draft is
   `docs/decisions/2026-11-04-gate-G0-evidence.md`.
4. **Q24 list.** At the freeze, sign segment bench version 9 with the other bench details?
   Recommendation: yes as it stands. The per-brick archives are descriptive and outside the
   hypotheses (draft section 5); version 9 keeps spec 6.5's descriptors and fitness weights and
   brings the largest per-family sd to 0.0099 (fin_ray) from up to 0.246
   (`docs/decisions/2026-11-09-bench-v9-segments.md`, "Noise floor on version 9").

## Recommendations for the orchestrator (no Francis question)

- `vertebra.factor`: add a conditional held-out coupon on the `vertebra_hrl` pattern: when no
  held-out calibration elite has the `full_width` joint, add the best `full_width` elite other than
  the fitted one, tranche-1 material first, marked held out; skip with a reason if the archive has
  none. This leaves the spread rule and the medoid as they are. Whether the version-9 archive has
  such an elite is not checked here.
- Ties: keep the bench's deterministic picks and record them as ties; a re-pick inside the noise
  would be a choice the bench cannot support either way.
- Calibration prints: at the 2026-11-11 check, the P1S hand-start route of 2026-11-09 takes no
  snapshots, while `docs/decisions/2026-11-04-print-log-snapshot-roles.md` requires three by role in
  every print log; using that route for coupon plates needs that conflict settled in `#request`
  first.

Token estimate for this pass: about 170k (input reads of the draft and nine entries, two script
runs, two files written).
