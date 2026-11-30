# 2026-11-09: coupon held-out rule per vertebra joint key, tranche-1 deferral by rule, tie notes

Cad-engineer (Opus), dispatched by the orchestrator (`coupon-fixes-v9`). Branch `coupon-fixes-v9`
from main 0185c40, written 2026-11-09 from 14:30 CET. Coupon-selection code and docs only: no
template geometry, archive, bench, spread rule, brick YAML or params.yaml change. No plate, STL,
slice or `manifest.yaml` regenerated (the plate pass comes later). CPU only, no Qwen.

Follows "Open" 1, 2, 3 and 6 of `docs/decisions/2026-11-09-bench-v9-segments.md`.

## What

All in `biogripper/compiler/cad/coupons.py`.

1. **Lock-check text from the coupon list.** `LOCK_CHECK` (a constant saying the half_round_lock
   factor is "fitted on vertebra_hrl") is replaced by `lock_check(cs, base_id)`. It names the
   coupons with `fits == joint_stiffness_law.vertebra.half_round_lock` (not held out) and the
   held-out ones, and flags a lock coupon whose own elite is a fitting coupon. `expand` writes it
   into each `vertebra_e*_lock` coupon's `note` and `prediction["check"]` after the selection is
   final; `lock_prediction` no longer sets `check` (`predict` keeps the coupon's). Today:
   "fitted on vertebra_e1; its held-out coupon vertebra_e3", and on vertebra_e1_lock "vertebra_e1
   is a fitting coupon, so this lock variant checks the factor on the geometry it was fitted on".
   The `lock_prediction` docstring, the module docstring and the README follow.
2. **A fitting coupon and a held-out check per vertebra joint key.** `vertebra_key_coupons`
   replaces the body of `half_round_lock_coupon`. The keys come from the MJCF's own rule,
   `build_mjcf.joint_stiffness_key`, over the YAML `joint` enum (`vertebra_joint_keys`):
   `default` (full_width, rectangular, round) -> `joint_stiffness_law.vertebra.factor`, and
   `half_round_lock` -> `.half_round_lock`, also the key of every joint after a lock. Per key,
   fit before check:
   - fit: a coupon (not `_lock`) with that `fits` and not held out exists: nothing added, skip
     entry "not needed"; else `vertebra_<label>` from the archive (`fw` for default, `hrl`);
   - check: one held out exists: nothing added; else `vertebra_<label>_check`, held out;
   - the archive coupon is the first `archive.parquet` elite whose joint takes the key and that
     is not already a coupon (same parameters or the cell of a vertebra coupon), ordered by PLA
     or TPU 95A first, then fitness (descending), then eval index and cell;
   - no such elite or no archive: a skip entry with the reason.
   `half_round_lock_coupon` stays as the `vertebra_hrl` role of the rule (called by
   `scripts/bench_noise_floor.py`). On the bench v9 archive the rule adds one coupon,
   `vertebra_fw_check`.
3. **Tranche-1 deferral by rule.** `TRANCHE1_DEFER` named five coupon ids. An archive coupon
   (source elite or archive) of a tranche-1 family now goes to tranche 2 when either holds:
   - its own material (its `material`, else the brick YAML default) is not PLA or TPU 95A;
   - its built TPU 95A parts weigh `TRANCHE1_MAX_TPU_G` = 42 g or more. The 42 g is the 2026-10-20
     reason: fin_ray_e2's 42 g of TPU 95A at about 8 g/h, deferred to keep tranche 1 under 24 h.
   The grams are the compiled parts' model masses (`PartRecord.mass_g`). `build_coupons` assigns
   the tranche after the build from the built parts. `tranche_of` builds once into a temporary
   folder when called without grams (`tpu_grams`, cached). `TRANCHE1_DEFER` keeps only fx_h04,
   fx_h06 and fx_h08, fixed hinges that are not archive coupons, deferred by id as before. PETG
   parts still go to t3 by part (`_tranche_parts`), as before.
4. **Ties within the noise.** `elite_coupons` reads
   `experiments/calibration/noise-floor-v9/bench-noise-floor-ranks.csv` (`NOISE_RANKS`,
   `noise_ties`). An elite whose choice the measured ranges do not support (`supported_measured`
   0) gets a note: the comparisons, the gaps, and "kept for determinism". The coupon side is
   matched by family, eval index and stored fitness (within 1e-5), so a later re-run that reuses
   an eval index for another elite gets no stale note. Five coupons, seven comparisons, every
   gap 0.005 or less: fin_ray_e1 (best vs eval 1919, cell vs eval 485), fin_ray_e2 (cell vs eval
   950), rolling_contact_e1 (best vs e3 eval 1889, cell vs eval 1420), rolling_contact_e3 (cell vs
   eval 1263), vertebra_e2 (cell vs eval 1535). The picks are unchanged.
5. **README.** `hardware/calibration/coupon-plates/README.md`: the tranche-1 bullet states the
   rule and its effect. A hand-written table lists the vertebra coupons of the next plate pass.
   A paragraph covers the ties. The `press` row names the four possible archive coupons. The
   generated tables (`biogripper coupons tables`) read `manifest.yaml` and `plates.json`, which
   exist only for the committed plates. They stay those of the committed plates and are labelled
   so; no generator updates them without a build.

## Why

- The constant text named a coupon that the selection no longer makes. Generated text cannot
  drift from the list.
- After bench v9, `joint_stiffness_law.vertebra.factor` had one coupon (vertebra_e2) and no
  held-out check. The spread rule ignores the joint and put the held-out medoid (e3) on the
  other key. The half_round_lock gap of 2026-11-05 was the same problem on the fitting side; one
  rule covers both roles and both keys. The `default` key's fidelity number now exists.
  vertebra_fw_check resolves the factor. Doubling the factor raises its MJCF rest tip stiffness
  by 84.1 % (vertebra_e2: 72.9 %), measured on the bench mount with the return strip.
- The id list encoded reasons (TPU grams, PETG) that the new picks no longer match. fin_ray_e2 is
  PETG now and vertebra_e2 PLA, so the list kept a PLA coupon out of tranche 1 for a PETG reason.
  It also let a 44 g TPU coupon (fin_ray_e3) in, past the grams reason.
- Ties: the bench v9 noise floor (`docs/decisions/2026-11-09-bench-v9-segments.md`, "Noise floor
  on version 9") measured them. Changing the picks would be arbitrary within the noise.
  Recording them keeps the fit-residual reading honest.

## Coupon list before and after

"Before" is main 0185c40 on the bench v9 archives (the "After" column of the bench v9 entry).
"After" is this branch. Grams are model masses of the built coupon (PLA includes the root anchor
printed in PLA). The tranche is `tranche_of`, plus t3 where the coupon has PETG parts. Only
coupons of the tranche-1 families whose list entry or tranche changes, or that the rule judges,
are listed. Every other coupon keeps its selection and tranche: all other segment, tip and wrist
coupons, the fixed and extra entries and the `_lock` coupons (t2).

| Coupon | Cell | Fitness | Material, joint | Fits | Held out | Grams PLA / TPU 95A / PETG | Tranche before | Tranche after |
|---|---|---|---|---|---|---|---|---|
| vertebra_e1 | (1,5) | 0.8902 | TPU 95A, half_round_lock | `.vertebra.half_round_lock` | | 4.6 / 22.9 / - | t1 | t1 |
| vertebra_e2 | (6,0) | 0.7299 | PLA, full_width | `.vertebra.factor` | | 18.6 / 6.1 / - | t2 (id list: "PETG") | t1 |
| vertebra_e3 | (3,2) | 0.7486 | TPU 95A, half_round_lock | `.vertebra.half_round_lock` | yes | 5.0 / 10.2 / - | t1 | t1 |
| vertebra_fw_check | (6,1) | 0.7497 (eval 874) | PLA, full_width | `.vertebra.factor` | yes | 24.6 / 6.5 / - | none | t1 (new) |
| fin_ray_e1 | (0,1) | 0.7208 | TPU 95A | `.fin_ray.factor` | | 5.7 / 38.8 / - | t1 | t1 |
| fin_ray_e2 | (5,2) | 0.6921 | PETG | `.fin_ray.factor` | | 5.7 / 4.6 / 49.2 | t2+t3 (id list: "42 g TPU") | t2+t3 (material) |
| fin_ray_e3 | (2,4) | 0.6297 | TPU 95A | `.fin_ray.factor` | yes | 4.6 / 44.0 / - | t1 | t2 (44.0 g >= 42 g) |
| flexure_e1 | (0,7) | 0.7054 | TPU 95A | `.flexure.factor` | | 2.5 / 3.1 / - | t1 | t1 |
| flexure_e2 | (1,4) | 0.5324 | TPU 95A | `.flexure.factor` | | 2.5 / 8.8 / - | t1 | t1 |
| flexure_e3 | (0,5) | 0.5912 | TPU 95A | `.flexure.factor` | yes | 2.5 / 7.2 / - | t1 | t1 |
| fx_h04, fx_h06 (held out), fx_h08 | fixed | - | TPU 95A | `.flexure.factor` | | 3.2 / 15.1 / - each | t2 (id) | t2 (id) |

vertebra_fw_check: pitch 5.533, height 30.0, width 16.369, wedge 56, wall 1.189, infill 78 (mm,
degrees, percent). Prediction: tip stiffness 0.1936 N/mm, 3.87 N at 20 mm (`thread_mass`),
joint stiffness 1450 N mm/rad with the default key, bench curl 57.6 degrees. It sits next to
vertebra_e2 in descriptor space (cell (6,1) against (6,0), tip stiffness 0.1936 against 0.1944
N/mm) but differs in geometry (pitch 5.53 against 4.09, wall 1.19 against 0.95, law stiffness
1450 against 929 N mm/rad). Skip entries: `vertebra_fw` (not needed: vertebra_e2), `vertebra_hrl`
(not needed: vertebra_e1), `vertebra_hrl_check` (not needed: vertebra_e3).

### Tranche table, coupons per tranche label (before the PETG parts move to t3)

| Tranche | Before (0185c40, 146 coupons) | After (147 coupons) |
|---|---|---|
| t1 | 27 | 28 (+ vertebra_e2, + vertebra_fw_check, - fin_ray_e3) |
| t2 | 113 | 113 (+ fin_ray_e3, - vertebra_e2) |
| hold | 6 | 6 |

Tranche-1 segment cantilevers (fin_ray, flexure, vertebra), model grams: TPU 95A 135.0 g ->
103.6 g (about 16.9 h -> 13.0 h at 8 g/h), PLA 27.4 g -> 66.0 g. In tranche 1 both vertebra keys
now have a fit and a check. The fin_ray factor keeps its fit (fin_ray_e1) and loses its held-out
check (fin_ray_e3) to tranche 2. flexure is unchanged.

## Other families with the same gap

The joint-key rule is applied to the vertebra only, the one segment family whose law has two
keys. Grouping today's coupons by family and `fits` key, two archive families have a key with a
fit and no held-out coupon: dxl_joint (`servos.xl330_m288.kp_nm_per_rad`, dxl_joint_e1 alone;
xc330_m288 has e2 and the held-out e3) and dxl_wrist (`servos.xl330_m288.kp_nm_per_rad`,
dxl_wrist_e2 alone). Both are held (pending_drawing) and fit by the MJCF step response. The
fixed pad_tread entries `pad_tread_friction_multiplier.knurl` and `.hex_channel` (tr_knurl,
tr_hex) have no held-out coupon either. They are coupons.yaml entries, not archive picks. Two
single extra coupons fit a params.yaml value without a held-out coupon, as planned since
2026-10-20: strip_tensile (`antagonist_modulus_mpa.tpu95a`, three specimens) and wipe_pinch
(`media.pad_friction`, `media.pad_young_pa`). Every other key with a fit has a held-out coupon or
fits no params.yaml value (inspection, comparison and reference coupons).

## Alternatives

- Pick the held-out check farthest from the fitting coupon in descriptor space instead of the
  best elite: not done. The dispatch asked for the best elite with tranche-1 materials first,
  as for vertebra_hrl. The chosen check is a neighbour cell of vertebra_e2, which makes it a weak
  test of extrapolation. It is still a different geometry, and it is sensitive to the factor
  (above). Recorded under Open.
- Change the spread rule to pick per joint key: rejected (out of scope; it moves every vertebra
  calibration elite and the medoid).
- Threshold on slicer grams or printer minutes: not possible without slicing, which the
  selection must not need. Model grams are known at build time.
- A TPU threshold of 45 g, which keeps fin_ray_e3 in tranche 1: not taken. The 2026-10-20 reason
  deferred 42 g; 45 g would be a new budget choice. That choice is the orchestrator's (Open 2).
- Generate the tie list from the coupon ids in the CSV: rejected. The ids name different
  elites after any re-run; matching on eval and stored fitness does not.

## Open

1. vertebra_fw_check is the archive's best default-key elite in a tranche-1 material, and it
   sits one cell from vertebra_e2. If the orchestrator wants the factor's check away from its
   fit, change the ordering (for example, the farthest cell); that is a rule change for the
   plate pass.
2. fin_ray_e3, the held-out fin_ray coupon, moves to tranche 2 under the 42 g rule. Raising
   `TRANCHE1_MAX_TPU_G` to 45 g keeps it in tranche 1 for about 5.5 h of TPU printing.
3. The half_round_lock factor is fitted on vertebra_e1, whose rest tip stiffness moves by 1.8 %
   when the factor doubles (vertebra_e3: 9.9 %). The return strip dominates both. The fit
   resolves the factor only through the tendon-curl MJCF fit, as the 2026-11-06 entry noted for
   the `_lock` coupons.
4. dxl_joint and dxl_wrist have a servo-model key without a held-out coupon (above); for the
   Dynamixel inventory step.
5. The plate pass regenerates the plates, `manifest.yaml`, the generated README tables and the
   approval texts with these rules.

## Tests

- `tests/cad/test_coupon_lock_keys.py`: `test_lock_check_text_follows_the_coupon_list` (new; the
  committed text names only coupons that exist and every fitting and held-out coupon of the key;
  synthetic lists for the fit, the check, the same-geometry flag and no fit); the `_lock`
  prediction test compares `check` with `lock_check` of the coupon list.
- `tests/cad/test_coupons.py` (new): `test_vertebra_keys_follow_the_mjcf_rule`,
  `test_heldout_check_added_when_missing`, `test_heldout_check_not_added_when_present`,
  `test_heldout_check_skipped_without_candidate`, `test_every_vertebra_key_has_fit_and_check_or_a_reason`,
  `test_tranche_by_rule_not_by_id`, `test_tie_notes_follow_the_noise_floor_file`,
  `test_tie_note_not_applied_to_another_elite`. Changed: `test_tranche_rules` (rule-based,
  vertebra_e2 no longer asserted out of t1, the grams rule on the built fin ray coupons),
  `test_hrl_coupon_no_duplicate_when_an_elite_has_the_joint` (the archive row is now its held-out
  check).

## Files

- `biogripper/compiler/cad/coupons.py`
- `tests/cad/test_coupons.py`, `tests/cad/test_coupon_lock_keys.py`
- `hardware/calibration/coupon-plates/README.md`
- this entry
