# 2026-11-05: the eight remaining stale archives re-run (`wrist_cross_flexure`, `wrist_waterbomb`, `wrist_buckle_ring`, `dxl_wrist`, `wrist`, `fin_ray`, `vertebra`, `dxl_joint`)

Sim-engineer (Opus), on the orchestrator's dispatch of 2026-11-05 (open point 2 of
`docs/decisions/2026-11-04-stale-archive-reruns.md`). Branch `sim-stale-8` from main 8dd95b4,
written 2026-11-05 from 06:03 CET. CPU only (MuJoCo 3.15.x, 16 processes per archive), no GPU, no
Qwen. No bench.yaml, brick YAML, template, geometry, fitness or params.yaml change; the coupon
plates are not regenerated.

## Test

As in the 2026-11-04 entry: for each family the committed `evals.csv` (2,000 rows, seed 6001, the
seed in every one of the eight `elites.yaml`) against a re-run with the current code
(`biogripper bricks qd <family> --evals 2000 --seed 6001 --procs 16`) into a scratch folder,
compared row by row without the `ms` column, plus the `archive.parquet` bytes.

None of the eight is identical, so all eight are stale and were re-run in place. For all eight the
in-place run and the scratch run give identical evaluations (0 of 2,000 rows differ without `ms`)
and identical `archive.parquet` bytes.

| Family | Archive written | Rows that differ (of 2,000) | First differing eval |
|---|---|---|---|
| wrist_cross_flexure | 8cb453c (2026-10-14) | 1,901 | 0 |
| wrist_waterbomb | 8cb453c (2026-10-14) | 1,772 | 2 |
| wrist_buckle_ring | 0b10ab8 (2026-10-20 00:26) | 1,934 | 0 |
| dxl_wrist | 8cb453c (2026-10-14) | 2,000 | 0 |
| wrist | 4b4bb2c (2026-10-23) | 1,826 | 0 |
| fin_ray | 0378148 (2026-10-26) | 1,880 | 5 |
| vertebra | 4820260 (2026-10-20 10:44) | 1,645 | 3 |
| dxl_joint | 0378148 (2026-10-26) | 109 | 17 |

On parameter sets evaluated in both runs, validity and the invalid reason never differ (for
example 575 shared sets for wrist_waterbomb, 1,236 for dxl_joint). The invalid counts in the
tables below differ because the emitter draws differ, not because a check changed.

## Cause

The first two differing evaluations of each family (one for vertebra and dxl_joint) were replayed
(`B.bench` on the committed parameters) on `git archive` exports of every commit from 8cb453c to
8dd95b4 that touches `biogripper/`, `grammar/`, `hardware/calibration/`, `hardware/servos.yaml`
or `experiments/bricks/bench.yaml` (133 commits), plus the parents of 11 commits whose parent
tree was not in that list. Each commit was compared with its first parent. Each replay reproduces
the committed value at the archive's commit. Three commits move the values (the merge 6838d07
carries 6d55d8d):

- 6d55d8d (2026-10-20 10:02, infill from the print profile),
- 20a2ce5 (2026-10-20 10:32, the mass model fitted to 617 sliced parts),
- a4636b7 (2026-10-28 09:18, the MJCF root box takes the CAD root's section).

No other commit moves any replayed evaluation. That includes bf58fc0 (palm finger radius) and
a282efe (coupled strip): the benches use one finger, and no bench has a coupler.

| Family | eval | committed fitness | after 6d55d8d | after 20a2ce5 | after a4636b7 (= now) |
|---|---|---|---|---|---|
| wrist_cross_flexure | 0 | 0.213513 | 0.215197 | 0.197987 | 0.197987 (d2 13.001664 -> 13.001665) |
| wrist_cross_flexure | 1 | 0.492734 | 0.492737 | 0.487940 | 0.488099 |
| wrist_waterbomb | 2 | 0.593968 | 0.596320 | 0.568164 | 0.568361 |
| wrist_waterbomb | 3 | 0.230664 | 0.232615 | 0.209824 | 0.209849 |
| wrist_buckle_ring | 0 | 0.243368 | 0.245100 | 0.223672 | 0.223697 |
| wrist_buckle_ring | 1 | 0.681207 | 0.683921 | 0.649617 | 0.649859 |
| dxl_wrist | 0 | 0.865577 | 0.865577 | 0.867285 | 0.867285 |
| dxl_wrist | 1 | 0.856508 | 0.856513 | 0.850614 | 0.850841 |
| wrist | 0 | 0.604338 | (archive after) | (archive after) | 0.604499 |
| wrist | 1 | 0.893723, d2 56.727670 | | | 0.893723, d2 56.733610 |
| fin_ray | 5 | 0.705057 | (archive after) | (archive after) | 0.694307 |
| fin_ray | 7 | 0.670698 | | | 0.667698 |
| vertebra | 3 | 0.434641 | (archive after) | (archive after) | 0.434594 |
| dxl_joint | 17 | 0.743838, d2 389.269241 | (archive after) | (archive after) | 0.743838, d2 389.269319 |

The four wrist families of the first group are stale through all three commits. The cost term
moves with the fitted part masses (20a2ce5, -0.034 to +0.0017 on the replayed evaluations), and the root box adds +0.00024 at
most through the finger root's mass on the wrist. This adds to the 2026-11-04 table, which named
6d55d8d and 20a2ce5 for wrist_cross_flexure and 20a2ce5 for dxl_wrist from eval 0 only: on eval 1,
a4636b7 also moves both. wrist, fin_ray, vertebra and dxl_joint are stale through a4636b7 alone.

## Before and after (seed 6001, 2,000 evaluations)

| Family | elites | invalid | coverage | QD score | best fitness | kept cells with the same elite | fitness change in kept cells (min, max, mean) |
|---|---|---|---|---|---|---|---|
| wrist_cross_flexure | 16 -> 15 (lost (1,0)) | 262 -> 274 | 0.2500 -> 0.2344 | 9.8073 -> 8.8359 | 0.9524 -> 0.9504 | 2 of 15 | -0.0068, +0.0098, -0.0013 |
| wrist_waterbomb | 6 -> 6 | 525 -> 644 | 0.0938 -> 0.0938 | 3.5412 -> 3.4397 | 0.8852 -> 0.8686 | 0 of 6 | -0.0248, -0.0083, -0.0169 |
| wrist_buckle_ring | 9 -> 9 | 82 -> 85 | 0.1406 -> 0.1406 | 5.8667 -> 5.7061 | 0.9138 -> 0.8983 | 2 of 9 | -0.0279, -0.0085, -0.0178 |
| dxl_wrist | 7 -> 7 | 0 -> 0 | 0.1094 -> 0.1094 | 6.2414 -> 6.1873 | 0.9446 -> 0.9351 | 6 of 7 | -0.0094, -0.0013, -0.0077 |
| wrist | 5 -> 5 | 174 -> 174 | 0.0781 -> 0.0781 | 4.2972 -> 4.2973 | 0.9020 -> 0.9020 | 5 of 5 | 0, +1.4e-4, +2.8e-5 (1 elite changes) |
| fin_ray | 28 -> 30 (gained (6,0), (6,1)) | 1 -> 0 | 0.4375 -> 0.4688 | 19.7485 -> 21.0247 | 0.7914 -> 0.7580 | 0 of 28 | -0.0705, +0.0281, -0.0056 |
| vertebra | 21 -> 20 (lost (1,5)) | 318 -> 217 | 0.3281 -> 0.3125 | 15.0257 -> 14.5300 | 0.8789 -> 0.8332 | 0 of 20 | -0.0664, +0.1183, +0.0027 |
| dxl_joint | 19 -> 19 | 384 -> 384 | 0.2969 -> 0.2969 | 12.7434 -> 12.7434 | 0.7991 -> 0.7991 | 19 of 19 | -1.8e-5, 0, -9.5e-7 (1 elite changes; d2 of 3 elites by under 1.4e-6 deg) |

wrist and dxl_joint keep every elite and every coupon. Their archives differ from the committed
ones only by these small fitness and d2 changes and by the 1,826 and 109 non-elite rows they
cause. fin_ray gets back the stiff column (6,0) and (6,1), which it lost on 2026-10-26. Its best
falls from 0.791 to 0.758, and its old best cell (1,1) now holds a 0.721 elite.

## Calibration elites (coupons)

| Family | Coupon | Before: cell, fitness, parameters | After: cell, fitness, parameters |
|---|---|---|---|
| wrist_cross_flexure | e1 | (3,0), 0.9524, 1 axis, blade 10.0 x 2.014 x 4.0, taper 0.64, d 52, range 35, PLA | (2,0), 0.9504, 1 axis, blade 10.0 x 2.5 x 4.0, taper 0.903, d 52, range 35, PLA |
| wrist_cross_flexure | e2 | (4,2), 0.7340, 1 axis, blade 20.025 x 1.901 x 4.911, taper 0.538, d 52, range 45, PLA | (4,2), 0.7400, 1 axis, blade 20.402 x 1.904 x 4.419, taper 0.573, d 52, range 45, PLA |
| wrist_cross_flexure | e3 | (1,0), 0.9521, 1 axis, blade 10.0 x 2.487 x 6.118, taper 0.914, d 52, range 28, PLA | (4,0), 0.9496, 1 axis, blade 15.273 x 2.073 x 4.0, taper 0.61, d 52, range 45, PLA |
| wrist_waterbomb | e1 | (3,1), 0.8852, 4 panels, h 30.0, base 37.5, taper 16, protr. 2.0, crease 1.1, facet 1.725, TPU | (3,1), 0.8686, h 30.0, base 37.5, taper 15, protr. 2.0, crease 1.1, facet 1.676, TPU |
| wrist_waterbomb | e2 | (3,0), 0.8846, h 30.169, base 37.731, taper 16, protr. 2.003, crease 1.1, facet 1.78, TPU | (3,0), 0.8668, h 30.0, base 38.976, taper 16, protr. 2.0, crease 1.062, facet 1.698, TPU |
| wrist_waterbomb | e3 | (4,1), 0.8837, h 32.049, base 37.5, taper 16, protr. 2.104, crease 1.1, facet 1.915, TPU | (4,1), 0.8656, h 31.886, base 39.777, taper 15, protr. 2.0, crease 1.1, facet 1.6, TPU |
| wrist_buckle_ring | e1 | (2,0), 0.9138, 12 modules, tilt 5, beam 0.8, h 20, d 52, TPU | (2,0), 0.8983, same parameters |
| wrist_buckle_ring | e2 | (1,1), 0.9131, 12 modules, tilt 5, beam 0.914, h 20, d 52, TPU | (1,1), 0.8964, 12 modules, tilt 5, beam 0.934, h 20, d 52, TPU |
| wrist_buckle_ring | e3 | (3,1), 0.8670, 10 modules, tilt 27, beam 1.6, h 20, d 55.017, TPU | (3,1), 0.8585, 10 modules, tilt 29, beam 1.6, h 20, d 60.254, TPU |
| dxl_wrist | e1 | (2,4), 0.9446, XM430, flex, range 180, PLA | (2,4), 0.9351, same parameters |
| dxl_wrist | e2 | (0,0), 0.9283, XC330, roll, range 180, PLA | (0,0), 0.9271, XL330, roll, range 30, PLA |
| dxl_wrist | e3 | (2,1), 0.9445, XM430, flex, range 95, PLA | (2,1), 0.9351, same parameters |
| wrist | e1 to e3 | (7,1) 0.9020, (7,4) 0.8847, (7,2) 0.9000 | unchanged (same elites, same fitness to 6 decimals) |
| fin_ray | e1 | (1,1), 0.7914, pitch 6.305, len 42.793, base 34.788, 8 ribs x 1.031, wall 1.027, TPU | (5,2), 0.7580, pitch 10.037, len 52.753, base 28.267, 4 ribs x 1.901, wall 1.139, PLA |
| fin_ray | e2 | (4,4), 0.6111, pitch 15.363, len 46.493, base 28.149, 11 ribs x 0.851, wall 1.726, PLA | (0,0), 0.7194, pitch 5.0, len 44.397, base 38.972, 4 ribs x 0.819, wall 0.8, TPU |
| fin_ray | e3 | (5,0), 0.7460, pitch 17.834, len 63.224, base 21.524, 7 ribs x 1.963, wall 1.947, PETG | (1,4), 0.6589, pitch 14.167, len 45.255, base 25.273, 8 ribs x 1.005, wall 1.555, TPU |
| vertebra | e1 | (2,5), 0.8789, pitch 20.0, h 25.528, w 7.432, wedge 87, half_round_lock, wall 1.094, infill 5, TPU | (2,5), 0.8332, pitch 19.235, h 27.804, w 8.94, wedge 77, full_width, wall 1.121, infill 16, TPU |
| vertebra | e2 | (6,0), 0.7778, pitch 3.78, h 30.0, w 8.004, wedge 34, full_width, wall 2.222, infill 41, PETG | (6,0), 0.7649, pitch 3.737, h 28.101, w 17.702, wedge 30, full_width, wall 1.521, infill 79, PETG |
| vertebra | e3 | (3,1), 0.7516, pitch 6.32, h 27.764, w 6.0, wedge 33, full_width, wall 0.819, infill 5, TPU | (3,2), 0.7615, pitch 6.605, h 29.368, w 6.0, wedge 43, full_width, wall 1.101, infill 5, TPU |
| dxl_joint | e1 to e3 | (5,7) 0.7991, (4,2) 0.6987, (3,5) 0.5885 | unchanged (same elites, same fitness to 6 decimals) |

Lengths in mm, angles in degrees. The full parameter sets are in each `elites.yaml`
`calibration_elites`.

## Coupon plates to regenerate (after the printer is back; not done here)

`hardware/calibration/coupon-plates/manifest.yaml`, compared with the new `calibration_elites`
(parameters):

- Changed by this re-run: `wrist_cross_flexure_e1` to `e3` (t2), `wrist_waterbomb_e1` to `e3`
  (t2+t3), `wrist_buckle_ring_e2` and `e3` (t2+t3), `dxl_wrist_e2` (hold), `vertebra_e1` and
  `vertebra_e3` (t1), `vertebra_e2` (t2+t3), and the lock variants `vertebra_e1_lock` to
  `e3_lock` (t2, t2+t3), which are built from them. `fin_ray_e1` to `e3` (t1, t2) change again.
  The manifest already disagreed with them from 2026-10-26.
- Unchanged in parameters: `wrist_buckle_ring_e1`, `dxl_wrist_e1` and `e3`. Their predicted values
  are computed from parameters and params.yaml, which did not change.
- Already stale before this re-run, not moved by it: `dxl_joint_e1` to `e3` (the manifest names
  the 2026-10-14 elites; the archive has carried other elites since 2026-10-26) and `wrist_e1`
  (manifest cell (7,0) without a servo; the archive's e1 has been (7,1), XC330, since 2026-10-23).

So tranches t1, t2, t3 and hold all need the plate pass (cad-engineer, `biogripper coupons build`
after question 27), together with the 11 flexure, jamming_string, log_spiral and rolling_contact
coupons of the 2026-11-04 entry. The held-out medoid of each family is recomputed by that pass.
The `held_out` flags in the manifest are not checked here.

Two consequences for the fits:

- `joint_stiffness_law.vertebra.half_round_lock`: according to the plate README, only vertebra_e1
  fits it (gravity curl fit, tranche 1), and `coupons.py` assigns that key to a vertebra coupon
  only when its `joint` is `half_round_lock`. All three new vertebra coupons are `full_width`, so
  after regeneration no elite coupon fits the half-round lock. The archive still has three
  half_round_lock elites, at (5,2) 0.775, (3,3) 0.724 and (2,3) 0.663; the spread rule does not
  pick them. Choosing that coupon is a coupon-selection question for the orchestrator and the
  cad-engineer. Nothing is changed here.
- Wrist stiffness: the passive wrist coupons fit `joint_stiffness_law.wrist_cross_flexure.factor`,
  `.wrist_waterbomb.factor` and `.wrist_buckle_ring.factor`. dxl_wrist_e2 is the servo test, now
  an XL330 instead of an XC330. Those params.yaml values are still `source: default` and
  unchanged. Only the coupon geometry they will be fitted on moves. No per-family wrist stiffness
  figure in `docs/decisions/` depends on these archives. `2026-10-23-wrist-archive-drive.md`
  (per-family stiffness, load and margin rule; its wrist elite table, which still holds because
  the wrist elites are unchanged) and `2026-10-14-passive-wrist-stiffness-laws.md` (200-evaluation
  scratch runs) do not. Superseded archive rows, kept as history:
  `2026-10-20-rolling-microspine-buckle-benches.md` (wrist_buckle_ring 9 elites, QD 5.87, best
  0.914) and the 2026-11-04 entry's scratch numbers for these eight, which match the archives
  committed here.

## Files

- `experiments/bricks/{wrist_cross_flexure,wrist_waterbomb,wrist_buckle_ring,dxl_wrist,wrist,fin_ray,vertebra,dxl_joint}/`
  (`evals.csv`, `archive.parquet`, `elites.yaml`, and the heat map where it changed; the wrist
  and dxl_joint heat maps are unchanged).
- `experiments/bricks/README.md`: the archive table refreshed from every committed `elites.yaml`.
  Besides the eight, the table still showed the pre-2026-11-04 numbers for flexure,
  jamming_string, log_spiral and rolling_contact, the pre-bench-v6 numbers for the tip
  families, and no row for tip_corner_scraper.
- `docs/kit/catalogue/` regenerated (`scripts/make_catalogue.py`).

## Open

1. Coupon plates (above): regenerate t1, t2, t3 and hold with the plate pass after question 27.
2. The half-round lock fit has no elite coupon after regeneration (above).
3. `docs/research-plan.md` (orchestrator) still quotes the 2026-10-14 to 10-26 archive numbers
   for these families.
4. The archives move by 1e-5 to 0.03 in fitness under mass-model and root-box changes. Through the
   emitter that becomes a different archive, so each later change to masses or MJCF bodies on
   the benches makes these archives stale again. Re-running all 22 with the same test after each
   such merge, as here, keeps them current.
