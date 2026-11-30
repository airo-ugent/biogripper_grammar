# 2026-11-09: segment bench version 9 (option B) and the segment archives re-run

Sim-engineer (Opus), dispatched by the orchestrator (`bench-v9-segments`). Branch
`bench-v9-segments` from main ed2211c, written 2026-11-09 from 13:12 CET. CPU only (MuJoCo 3.15.0,
16 processes), no GPU, no Genesis, no Qwen. Implements the orchestrator's decision
`2026-11-06-bench-v9-option-b.md` after the measurement in `2026-11-06-segment-bench-noise-floor.md`.

## What

`experiments/bricks/bench.yaml` goes to `version: 9`. New keys under `groups.segments`, read by
`biogripper/sim/bench.py` (no code constants):

| Key | Version 8 | Version 9 |
|---|---|---|
| `cone` | absent (build_mjcf's pyramidal) | `elliptic` |
| `average_steps` | 200 | 1000 (= `hold_steps`, the whole hold) |
| `replicates` | absent (1) | 8 |
| `qpos0_jitter` | absent (0) | 1.0e-9 (rad or m) |
| `replicate_seed` | absent | 20261106 |

`bench_segments` computes d1 (tip stiffness at rest) once, on the unjittered model. It then runs
the free curl and the grasp `replicates` times. Each run starts from `qpos0` of every hinge and
slide joint + N(0, `qpos0_jitter`), the set the noise floor perturbed. The generator is
`replicate_rng(family, params, gc)`: seeded by `replicate_seed`, the CRC32 of the family and the
CRC32 of the canonical parameter JSON (sorted keys). The same candidate therefore gets the same
score in any run, process or order. Fitness, d2 (curl), enclosing force, force term and
conformity are the means over the runs. The population sd goes into the metrics: `fitness_sd`,
`curl_sd_deg`, `enclosing_force_sd_n`, `conformity_sd`, plus `replicates`. If any run is unstable,
the evaluation is invalid and the reason names the replicate. `evals.csv` carries a
`fitness_sd` column when the bench reports it (segment archives only). Each elite's metrics in
`elites.yaml` carry it too. `archive.parquet` has no metrics columns, so it is unchanged.
Without the version-9 keys the bench is one unjittered run on the compiled cone, which is
version 8.

Tips and wrists are unchanged. The first 50 evaluations of `pad_core` (tips, bench version 6
archive) and `wrist_cross_flexure` (wrists, version 8 archive), rerun at seed 6001 on this branch,
are identical to the committed `evals.csv` in every field except `ms` (0 differing fields of 50 x 12).

## Families re-run

The seven segment families were re-run at their committed seed 6001, 2,000 evaluations,
`--procs 16`, in place (13:20 to 13:33 CET, 12.7 min in total).

## Before and after (seed 6001, 2,000 evaluations)

| Family | elites | invalid | coverage | QD score | best fitness | kept cells with the same elite | fitness change in kept cells (min, max, mean) |
|---|---|---|---|---|---|---|---|
| vertebra | 20 -> 22 (gained (1,4), (1,5)) | 217 -> 297 | 0.3125 -> 0.3438 | 14.5300 -> 14.7246 | 0.8332 -> 0.8902 | 1 of 20 | -0.4210, +0.1065, -0.0621 |
| fin_ray | 30 -> 28 (lost (6,0), (6,1)) | 0 -> 0 | 0.4688 -> 0.4375 | 21.0247 -> 18.8014 | 0.7580 -> 0.7208 | 0 of 28 | -0.3539, +0.0246, -0.0282 |
| flexure | 33 -> 32 (lost (1,7), (2,0); gained (3,5)) | 550 -> 544 | 0.5156 -> 0.5000 | 14.5013 -> 13.9408 | 0.7141 -> 0.7054 | 1 of 31 | -0.0608, +0.1224, +0.0067 |
| jamming_string | 8 -> 8 | 4 -> 0 | 0.1250 -> 0.1250 | 4.0353 -> 3.5071 | 0.8402 -> 0.5063 | 0 of 8 | -0.3349, +0.1221, -0.0660 |
| log_spiral | 15 -> 12 (lost (0,4), (3,4), (4,3)) | 621 -> 688 | 0.2344 -> 0.1875 | 8.7401 -> 5.9059 | 0.8491 -> 0.6419 | 1 of 12 | -0.3413, +0.1155, -0.1218 |
| rolling_contact | 4 -> 4 | 25 -> 302 | 0.0625 -> 0.0625 | 3.6842 -> 3.4039 | 0.9774 -> 0.9657 | 0 of 4 | -0.2516, -0.0025, -0.0701 |
| dxl_joint | 19 -> 19 | 384 -> 338 | 0.2969 -> 0.2969 | 12.7434 -> 12.7245 | 0.7991 -> 0.7960 | 14 of 19 | -0.0440, +0.0309, -0.0010 |

The "kept cells" are the cells filled in both archives. "Same elite" means identical
parameters. Wall time per family: vertebra 64 s, fin_ray 70 s, flexure 45 s, jamming_string 60 s,
log_spiral 143 s, rolling_contact 273 s, dxl_joint 95 s. That is 1.2 to 2.9 times the version-8
wall time for 8 times the simulation, because the constraint checks and the CAD are not repeated.

Every invalid evaluation of the seven archives is a constraint rejection: `brick_geometry` or
the quick DfM. None is an unstable run or a bench error (0 rows with `unstable` or `bench error`
in the seven `evals.csv`). So the changes in the invalid counts come from the emitter. It now
mutates other parents, for example rolling_contact 25 -> 302, every one "the distal cam's flats
reach the band". They do not come from the bench rejecting more designs.

The jamming_string and log_spiral bests fall the most: 0.840 -> 0.506 and 0.849 -> 0.642. The
2026-11-06 entry measured both families as the noisiest, with stored fitness above the perturbed
mean. The version-8 bests were high single draws: jamming_string_e1 had a perturbed mean of
0.573. vertebra's best rises (0.833 -> 0.890, a new elite in cell (1,5)). dxl_joint has no noise
on either bench; it moves by the cone change alone and keeps 14 of 19 elites. The within-evaluation sd
(`fitness_sd`, over the 8 replicates) on the valid evaluations: median 0 to 0.0016 per family,
largest fin_ray 0.056 and rolling_contact 0.140 (single evaluations; the elites are lower, below).

## Noise floor on version 9

`scripts/bench_noise_floor.py --only <the 21 segment coupons>`: the same perturbation sets and
seed as 2026-11-06 (per entity: one unperturbed run, 10 root_bottom draws of [-1e-7, 1e-7] m, 10
qpos0 draws of N(0, 1e-9)). Each perturbed run is now an 8-replicate bench score. It covers the
coupons and every comparison the coupon choice rests on (best vs runner-up, the 0.7 x best pool,
each coupon's cell runner-up): 146 entities, 3,066 runs, 122 s. Output:
`experiments/calibration/noise-floor-v9/`. The 2026-11-06 files in `experiments/calibration/`
are unchanged. The tip families were not re-measured because the tips bench is unchanged.

Reproduction: all 146 unperturbed runs give the stored fitness exactly. No perturbed run is invalid.

Largest per-entity sd and largest max - min of the fitness, per family:

| Family | Coupons: sd, range (v9) | All entities: sd, range (v9) | Entities with any spread (v9) | 2026-11-06 coupons: sd, range | 2026-11-06 all entities: sd, range |
|---|---|---|---|---|---|
| fin_ray | 0.0053, 0.0199 | 0.0099, 0.0373 | 23 of 31 | 0.030, 0.067 | 0.068, 0.240 |
| vertebra | 0.0015, 0.0064 | 0.0070, 0.0321 | 19 of 25 | 0.044, 0.149 (with vertebra_hrl) | 0.054, 0.227 |
| rolling_contact | 0.0035, 0.0124 | 0.0035, 0.0124 | 5 of 7 | 0.005, 0.017 | 0.016, 0.034 |
| flexure | 2.1e-6, 8e-6 | 0.00033, 0.0014 | 13 of 35 | 0.012, 0.036 | 0.020, 0.046 |
| jamming_string | 0, 0 | 0.00054, 0.0019 | 1 of 11 | 0.246, 0.511 | 0.246, 0.511 |
| log_spiral | 2.5e-5, 9e-5 | 8.5e-5, 0.00029 | 5 of 15 | 0.141, 0.398 | 0.141, 0.398 |
| dxl_joint | 0, 0 | 6.3e-6, 2.1e-5 | 3 of 22 | 0, 0 | 8.5e-6, 3.1e-5 |

Every family is at 0.01 or under in sd. The largest is fin_ray at 0.0099 over all entities and
0.0053 over its coupons. No family is above 0.02. The 2026-11-06 estimate for option B was
0.0084 or less (sd / sqrt(8)). fin_ray over all entities is slightly above that, and its range
(0.037) remains the widest. fin_ray is the family whose hold chattered most on version 8.

Per coupon (stored = the archive's 8-replicate score; mean, sd, min and max of 20 perturbed
scores):

| Coupon | Cell | Held out | Stored | Mean | sd | Min | Max |
|---|---|---|---|---|---|---|---|
| dxl_joint_e1 | 3,7 | | 0.7960 | 0.7960 | 0 | 0.7960 | 0.7960 |
| dxl_joint_e2 | 5,2 | | 0.6995 | 0.6995 | 0 | 0.6995 | 0.6995 |
| dxl_joint_e3 | 5,5 | yes | 0.6996 | 0.6996 | 0 | 0.6996 | 0.6996 |
| fin_ray_e1 | 0,1 | | 0.7208 | 0.7161 | 0.0046 | 0.7119 | 0.7277 |
| fin_ray_e2 | 5,2 | | 0.6921 | 0.6791 | 0.0053 | 0.6682 | 0.6882 |
| fin_ray_e3 | 2,4 | yes | 0.6297 | 0.6297 | 0 | 0.6297 | 0.6297 |
| flexure_e1 | 0,7 | | 0.7054 | 0.7054 | 2.1e-6 | 0.7054 | 0.7054 |
| flexure_e2 | 1,4 | | 0.5324 | 0.5324 | 5.9e-7 | 0.5324 | 0.5324 |
| flexure_e3 | 0,5 | yes | 0.5912 | 0.5912 | 1.7e-6 | 0.5912 | 0.5912 |
| jamming_string_e1 | 0,4 | | 0.5063 | 0.5063 | 0 | 0.5063 | 0.5063 |
| jamming_string_e2 | 2,3 | | 0.5039 | 0.5039 | 0 | 0.5039 | 0.5039 |
| jamming_string_e3 | 1,4 | yes | 0.5061 | 0.5061 | 0 | 0.5061 | 0.5061 |
| log_spiral_e1 | 2,4 | | 0.6419 | 0.6419 | 0 | 0.6419 | 0.6419 |
| log_spiral_e2 | 4,2 | | 0.4674 | 0.4674 | 0 | 0.4674 | 0.4674 |
| log_spiral_e3 | 3,3 | yes | 0.6351 | 0.6351 | 2.5e-5 | 0.6350 | 0.6351 |
| rolling_contact_e1 | 2,7 | | 0.9657 | 0.9653 | 0.00045 | 0.9637 | 0.9657 |
| rolling_contact_e2 | 2,5 | | 0.9603 | 0.9603 | 0 | 0.9603 | 0.9603 |
| rolling_contact_e3 | 2,6 | yes | 0.9643 | 0.9596 | 0.0035 | 0.9519 | 0.9643 |
| vertebra_e1 | 1,5 | | 0.8902 | 0.8902 | 4.9e-7 | 0.8902 | 0.8902 |
| vertebra_e2 | 6,0 | | 0.7299 | 0.7285 | 0.0015 | 0.7239 | 0.7302 |
| vertebra_e3 | 3,2 | yes | 0.7486 | 0.7482 | 0.00029 | 0.7478 | 0.7487 |

Every perturbed run stays in the coupon's cell.

Comparisons (`bench-noise-floor-ranks.csv`): 112 of 119 are supported by the measured ranges (on
2026-11-06: 221 of 252). 96 of 119 are supported by the family floor. Seven are not, and all
seven have a stored gap of 0.0050 or less:

- fin_ray_e1 as the family best against eval 1919 (0.7208 against 0.7176; means 0.7161 against
  0.7170, order reverses). Its cell win against eval 485 also reverses (0.7208 against 0.7190;
  means 0.7161 against 0.7183).
- fin_ray_e2 cell win against eval 950 (0.6921 against 0.6872; means 0.6791 against 0.6871).
- rolling_contact_e1 as best against e3 (0.9657 against 0.9643; means keep the order) and its cell
  win against eval 1420 (gap 0.0004, order kept). rolling_contact_e3 cell win against eval 1263
  (gap 0.0002, reverses on means).
- vertebra_e2 cell win against eval 1535 (0.7299 against 0.7252, order kept).

These choices are ties within the noise: a gap of 0.005 or less against a range of up to 0.020
on fin_ray. Choosing another fin_ray or rolling_contact elite would give a coupon of about the
same fitness. The order of e1 and e2 (fin_ray 0.721 against 0.692) and the 0.7 x best pool
memberships are supported in every family.

## Calibration coupons

`coupons.elite_coupons` and `half_round_lock_coupon` applied to the archives before (version 8,
committed) and after this re-run. The tranche is `tranche_of`, plus t3 where the coupon has PETG
bricks, as the plate pass splits it: a PETG segment, or the rolling_contact blocks. The plate pass
recomputes it.

| Coupon | Before: cell, fitness, eval, material, tranche | After: cell, fitness, eval, material, tranche | After: parameters (lengths mm, angles deg) |
|---|---|---|---|
| dxl_joint_e1 | (5,7), 0.7991, eval 332, PLA, hold | (3,7), 0.7960, eval 1041, PLA, hold | xl330_m288, pitch 48, range 180, horn axial |
| dxl_joint_e2 | (4,2), 0.6987, eval 1687, PLA, hold | (5,2), 0.6995, eval 622, PLA, hold | xc330_m288, pitch 34, range 38, horn axial |
| dxl_joint_e3 | (3,5), 0.5885, eval 1187, PLA, hold, held out | (5,5), 0.6996, eval 313, PLA, hold, held out | xc330_m288, pitch 34, range 75, horn axial |
| fin_ray_e1 | (5,2), 0.7580, eval 1344, PLA, t1 | (0,1), 0.7208, eval 1766, TPU 95A, t1 | pitch 5.0, length 40.0, base 31.813, 4 ribs x 1.121, wall 0.805 |
| fin_ray_e2 | (0,0), 0.7194, eval 1939, TPU 95A, t2 | (5,2), 0.6921, eval 224, PETG, t2+t3 | pitch 8.729, length 56.223, base 31.95, 6 ribs x 2.0, wall 1.407 |
| fin_ray_e3 | (1,4), 0.6589, eval 1134, TPU 95A, t1, held out | (2,4), 0.6297, eval 1276, TPU 95A, t1, held out | pitch 13.164, length 40.0, base 24.926, 6 ribs x 1.734, wall 1.177 |
| flexure_e1 | (0,7), 0.7141, eval 483, TPU 95A, t1 | (0,7), 0.7054, eval 1703, TPU 95A, t1 | pitch 16.0, hinge 1.136 x 8.0, width 6.0 |
| flexure_e2 | (2,0), 0.5182, eval 1526, TPU 95A, t1 | (1,4), 0.5324, eval 1806, TPU 95A, t1 | pitch 15.281, hinge 1.2 x 7.931, width 11.672 |
| flexure_e3 | (1,4), 0.5814, eval 1806, TPU 95A, t1, held out | (0,5), 0.5912, eval 799, TPU 95A, t1, held out | pitch 16.0, hinge 1.08 x 8.0, width 9.921 |
| jamming_string_e1 | (1,3), 0.8402, eval 1033, PLA, t2 | (0,4), 0.5063, eval 1816, PLA, t2 | pitch 10.653, bead 12.0 x 4, string 0.5, collar tpu |
| jamming_string_e2 | (0,3), 0.7798, eval 902, PLA, t2, held out | (2,3), 0.5039, eval 1181, PLA, t2 | pitch 10.111, bead 12.0 x 4, string 1.0, collar none |
| jamming_string_e3 | none (two calibration elites) | (1,4), 0.5061, eval 1259, PLA, t2, held out | pitch 10.58, bead 12.0 x 4, string 0.5, collar tpu |
| log_spiral_e1 | (2,4), 0.8491, eval 533, TPU 95A, t2 | (2,4), 0.6419, eval 1872, TPU 95A, t2 | pitch 11.783, ratio 0.862, start 24.56, count 5 |
| log_spiral_e2 | (5,0), 0.7681, eval 957, PETG, t2+t3 | (4,2), 0.4674, eval 1040, TPU 95A, t2 | pitch 6.026, ratio 0.927, start 25.0, count 9 |
| log_spiral_e3 | (4,1), 0.7710, eval 1748, PETG, t2+t3, held out | (3,3), 0.6351, eval 791, TPU 95A, t2, held out | pitch 10.795, ratio 0.943, start 25.0, count 9 |
| rolling_contact_e1 | (2,5), 0.9774, eval 1572, band PETG, t2+t3 | (2,7), 0.9657, eval 1613, band PETG, t2+t3 | pitch 23.195, cam 15.696, ratio 0.75, range 90, band 0.8 x 10.402, width 12.0 |
| rolling_contact_e2 | (2,7), 0.9681, eval 1801, band PETG, t2+t3 | (2,5), 0.9603, eval 1996, band TPU 95A, t2+t3 | pitch 19.727, cam 20.0, ratio 0.756, range 56.116, band 1.561 x 11.796, width 12.273 |
| rolling_contact_e3 | (2,6), 0.9735, eval 1942, band PETG, t2+t3, held out | (2,6), 0.9643, eval 1889, band PETG, t2+t3, held out | pitch 20.855, cam 18.55, ratio 0.832, range 67.527, band 0.8 x 7.803, width 12.0 |
| vertebra_e1 | (2,5), 0.8332, eval 1544, TPU 95A, full_width, t1 | (1,5), 0.8902, eval 1580, TPU 95A, half_round_lock, t1 | pitch 20.0, h 25.287, w 6.0, wedge 88, wall 0.8, infill 45 |
| vertebra_e2 | (6,0), 0.7649, eval 669, PETG, full_width, t2+t3 | (6,0), 0.7299, eval 928, PLA, full_width, t2 | pitch 4.09, h 30.0, w 15.243, wedge 53, wall 0.949, infill 93 |
| vertebra_e3 | (3,2), 0.7615, eval 1471, TPU 95A, full_width, t1, held out | (3,2), 0.7486, eval 1319, TPU 95A, half_round_lock, t1, held out | pitch 6.323, h 27.407, w 6.0, wedge 50, wall 1.464, infill 12 |
| vertebra_hrl | (3,3), 0.7245, eval 366, TPU 95A, t1 | none | skipped: "not needed: calibration elite vertebra_e1, vertebra_e3 has joint half_round_lock" |

Every segment coupon changes parameters. jamming_string has three calibration elites now (all
eight elites are within 0.7 x best). The medoid, e3, is held out instead of e2.

`vertebra_hrl` no longer exists. vertebra_e1 and vertebra_e3 are `half_round_lock` elites, so
`half_round_lock_coupon` skips it as covered. `joint_stiffness_law.vertebra.half_round_lock` is
fitted on vertebra_e1: tendon curl, expected tip force 0.011 N at 20 mm. vertebra_e3 is its
held-out coupon: thread and mass, 0.19 N at 20 mm. `joint_stiffness_law.vertebra.factor` keeps one
coupon, vertebra_e2: PLA now, full_width, 3.9 N at 20 mm, thread and mass, formerly `ur_press` at
28.6 N. It has no held-out check, because the held-out medoid is e3, which fits the
half_round_lock key.

`_lock` predictions with the new elites (`lock_prediction`): keys default, then 5 x
half_round_lock, as before. The lock variant of a half_round_lock elite is built full_width
(`_bench_seg_design`).

| Coupon | Tip stiffness (N/mm), elite / lock | Tip force at 20 mm (N), lock | Method |
|---|---|---|---|
| vertebra_e1_lock | 0.000531 / 0.000529 | 0.0106 | tendon_curl |
| vertebra_e2_lock | 0.194 / 0.241 | 4.82 | thread_mass |
| vertebra_e3_lock | 0.009441 / 0.009344 | 0.187 | thread_mass |

`hardware/calibration/coupon-plates/README.md`: the paragraph that named vertebra_hrl at cell
(3,3), fitness 0.724, now names the new vertebra coupons and states that vertebra_hrl is skipped.
The protocol row now says the `_lock` check is against the factor fitted on vertebra_e1. The plate
tables and `manifest.yaml` are those of the committed plates and are not regenerated here.

## Tests

- `tests/sim/test_bench_v9_segments.py` (new, 7 tests): bench.yaml version-9 keys; elliptic cone
  on the segment model; no replicate keys on tips and wrists; an evaluation reproduces bit for bit;
  the seed depends on family and parameters, not on key order; an 8-run score equals the mean of 8
  single runs, run i jittered by the i-th draw of the evaluation's generator, with d2 the mean curl,
  `fitness_sd` the sd and d1 unchanged; version-8 settings give one unjittered pyramidal run.
- `tests/sim/test_bench_tips_options.py`: version 9 accepted.
- `tests/cad/test_coupons.py`, `tests/cad/test_coupon_lock_keys.py`: these tests assumed
  full_width vertebra elites and a vertebra_hrl coupon in the committed archive. They now follow
  the archive. vertebra_hrl is expected only while no calibration elite has the joint; otherwise
  the skip reason is checked. The `_lock` key and stiffness checks branch on the elite's joint.
  `test_hrl_coupon_builds_in_tranche_1` skips while the committed archive has no vertebra_hrl.
  `build_coupons` has no bricks-dir argument, so the build cannot run on a synthetic archive.
  The selection rule keeps its synthetic-archive tests.

## Alternatives

- Seed per evaluation index instead of per parameter vector: rejected. A re-evaluation of the same
  parameters outside the search would not reproduce, for example the noise-floor reproduction
  run, a coupon re-check or the composition search.
- d1 averaged over the replicates: rejected. It is a rest-state quantity, and on 2026-11-06 it had
  no spread on any coupon.
- Hold the old coupons and only re-score them: rejected. The decision of 2026-11-06 re-runs the
  archives, and the coupons follow from the archives.

## Open

1. `coupons.py` `LOCK_CHECK` and the `lock_prediction` docstring say the half_round_lock factor is
   "fitted on vertebra_hrl". After this re-run it is fitted on vertebra_e1, with vertebra_e3 as
   its held-out check. vertebra_e1_lock now checks the factor on the same elite's geometry it was
   fitted on. This is cad-engineer code and is not changed here.
2. `joint_stiffness_law.vertebra.factor` has a single coupon (vertebra_e2) and no held-out check.
   The spread rule picks the coupons without looking at the joint. Whether a full_width held-out
   coupon is added is a coupon-selection question for the orchestrator and the cad-engineer.
3. `TRANCHE1_DEFER` names coupon ids: fin_ray_e2 because of 42 g of TPU, vertebra_e2 because of
   PETG. The new fin_ray_e2 is PETG and the new vertebra_e2 is PLA, so the deferrals need a look
   in the plate pass. The plates and `manifest.yaml` were not regenerated; the plate pass comes
   later.
4. The prereg draft's bench description (section 5) is the registrar's next pass.
5. fin_ray and rolling_contact keep 7 cell or best choices that are ties within the noise (gap
   0.005 or less). The bench resolves them deterministically, but the order is not a physical
   difference.

## Files

- `experiments/bricks/bench.yaml` (version 9 keys and history line)
- `biogripper/sim/bench.py` (`segment_model` cone, `replicate_rng`, `_jitter_joints`,
  `bench_segments`), `biogripper/search/brick_qd.py` (`fitness_sd` in evals.csv)
- `experiments/bricks/{vertebra,fin_ray,flexure,jamming_string,log_spiral,rolling_contact,dxl_joint}/`
  (archive.parquet, elites.yaml, evals.csv, heatmap.png); `experiments/bricks/README.md`
- `scripts/bench_noise_floor.py` (docstring), `experiments/calibration/noise-floor-v9/`
- `hardware/calibration/coupon-plates/README.md` (prose)
- `tests/sim/test_bench_v9_segments.py`, `tests/sim/test_bench_tips_options.py`,
  `tests/cad/test_coupons.py`, `tests/cad/test_coupon_lock_keys.py`
- `docs/kit/catalogue/` regenerated (`scripts/make_catalogue.py`)
