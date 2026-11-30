# 2026-11-04: four stale segment archives re-run; palm fingers at the CAD radius; the coupled strip as an elastic member

Sim-engineer (Opus), on the orchestrator's dispatch of 2026-11-04. Branch `sim-stale-archives` from
main cb578b5, written 2026-11-04 from 12:31 CET. CPU only (MuJoCo 3.15.x, 16 processes per
archive), no GPU, no Qwen. No bench.yaml, brick YAML, template, fitness or params.yaml change.
Inputs: `docs/decisions/2026-10-26-finray-dxl-archive-rerun.md` open point 3,
`docs/decisions/2026-11-04-palm-root-hole-alignment.md` "Open" (MJCF),
`docs/decisions/2026-11-04-coupler-strip-tendons.md` "For the sim-engineer" and "Readiness".

## 1. Stale per-brick archives

### Test

For each family: the committed `evals.csv` (2,000 rows, seed 6001) against a full re-run with the
current code at the archive's seed (`biogripper bricks qd <family> --evals 2000 --seed 6001
--procs 16`), compared row by row without the `ms` timing column, plus the `archive.parquet`
bytes. Byte-identical evaluations mean not stale. The cause is found by replaying the first
differing evaluations (`B.bench` on the committed parameters) on `git archive` exports of the
commits since the archive was written. The re-run into a scratch folder and the in-place re-run
committed here give identical evaluations and identical `archive.parquet` bytes for all four.

### Cause

All four were last written by e5f08bb (2026-10-20 10:19, the print-profile infill rule) and are
stale since 20a2ce5 (2026-10-20 10:32, the mass model fitted to 617 sliced parts), 13 minutes
later. That commit re-scored their elites (`scripts/rescore_segment_elites.py`, cells kept) and
re-ran only vertebra, fin_ray and tip_nail_scoop (4820260). Replays of evaluations 0 and 1:

| Family | eval | committed fitness, curl | e5f08bb | 20a2ce5 and every later commit to cb578b5 |
|---|---|---|---|---|
| flexure | 0 | 0.290807, 84.927 deg | 0.290807, 84.927 | 0.276796, 85.011 |
| jamming_string | 0 | 0.324910, 180.794 | 0.324910, 180.794 | 0.317057, 180.803 |
| jamming_string | 1 | 0.219685, 180.486 | 0.219685, 180.486 | 0.207073, 180.490 |
| log_spiral | 1 (0 invalid) | 0.187273, 48.162 | 0.187273, 48.162 | 0.182119, 48.163 |
| rolling_contact | 0 | 0.447771, 282.956 | 0.447771, 282.956 | 0.434338, 283.015 |
| rolling_contact | 1 | 0.425225, 231.631 | 0.425225, 231.631 | 0.414421, 231.643 |

Commits replayed: e5f08bb, 20a2ce5, 7d6fe9e, 8678913, 52c4d25, 6dcb2ae, a4636b7, cab8fc8, f4b0c96,
cb578b5. None after 20a2ce5 moves these evaluations (the tip rule, the built-section box, the root
box and the one-piece chain do not reach them). The fitness falls through the cost term (heavier
fitted part masses) and the curl moves by under 0.1 deg (body masses).

### Before and after (seed 6001, 2,000 evaluations)

| Family | elites | invalid | coverage | QD score | best fitness | kept cells with the same elite | fitness change in kept cells (min, max, mean) |
|---|---|---|---|---|---|---|---|
| flexure | 33 -> 33 | 494 -> 550 | 0.5156 -> 0.5156 | 15.7433 -> 14.5013 | 0.7222 -> 0.7141 | 0 of 33 | -0.140, +0.018, -0.038 |
| jamming_string | 8 -> 8 | 2 -> 4 | 0.1250 -> 0.1250 | 4.2381 -> 4.0353 | 0.8455 -> 0.8402 | 0 of 8 | -0.137, +0.038, -0.025 |
| log_spiral | 15 -> 15 | 718 -> 621 | 0.2344 -> 0.2344 | 8.5629 -> 8.7401 | 0.9120 -> 0.8491 | 0 of 15 | -0.123, +0.290, +0.012 |
| rolling_contact | 4 -> 4 | 26 -> 25 | 0.0625 -> 0.0625 | 3.7280 -> 3.6842 | 0.9874 -> 0.9774 | 0 of 4 | -0.012, -0.010, -0.011 |

Every family keeps exactly its occupied cells; every elite is a new parameter set (the emitter's
parents differ from the first differing evaluation on). The invalid counts differ for the same
reason (different draws), not through a changed check.

### Calibration elites (coupons)

| Family | Coupon | Before: cell, fitness, parameters | After: cell, fitness, parameters |
|---|---|---|---|
| flexure | e1 | (0,7), 0.7222, pitch 14.761, hinge 1.2, len 7.124, w 6.0, TPU | (0,7), 0.7141, pitch 14.916, hinge 1.166, len 6.898, w 6.0, TPU |
| flexure | e2 | (4,0), 0.5344, pitch 10.956, hinge 0.4, len 2.0, w 24.949, PLA | (2,0), 0.5182, pitch 11.24, hinge 0.878, len 2.059, w 25.0, TPU |
| flexure | e3 | (1,4), 0.5639, pitch 14.783, hinge 1.2, len 7.273, w 11.112, TPU | (1,4), 0.5814, pitch 15.281, hinge 1.2, len 7.931, w 11.672, TPU |
| jamming_string | e1 | (0,3), 0.8455, pitch 7.681, bead 5.282 x 4, string 0.518, PLA | (1,3), 0.8402, pitch 7.694, bead 5.04 x 7, string 0.57, PLA |
| jamming_string | e2 | (1,3), 0.8026, pitch 7.94, bead 5.911 x 5, string 0.68, PETG | (0,3), 0.7798, pitch 7.459, bead 4.206 x 4, string 0.536, PLA |
| log_spiral | e1 | (2,4), 0.9120, pitch 10.996, ratio 0.881, start 20.435, count 4, TPU | (2,4), 0.8491, pitch 10.818, ratio 0.87, start 21.119, count 8, TPU |
| log_spiral | e2 | (4,1), 0.7826, pitch 9.614, ratio 0.936, start 14.523, count 8, PETG | (5,0), 0.7681, pitch 9.514, ratio 0.95, start 16.956, count 7, PETG |
| log_spiral | e3 | (3,3), 0.7379, pitch 10.183, ratio 0.942, start 25.0, count 11, TPU | (4,1), 0.7710, pitch 9.79, ratio 0.918, start 14.609, count 6, PETG |
| rolling_contact | e1 | (2,5), 0.9874, cam 9.631, ratio 0.987, range 79.3, band 1.473 x 13.673 TPU | (2,5), 0.9774, cam 8.815, ratio 0.938, range 90.0, band 1.451 x 6.261 PETG |
| rolling_contact | e2 | (2,7), 0.9802, cam 12.11, ratio 0.949, range 89.4, band 1.415 x 14.537 TPU | (2,7), 0.9681, cam 12.953, ratio 0.917, range 90.0, band 1.423 x 9.129 PETG |
| rolling_contact | e3 | (2,6), 0.9839, cam 11.762, ratio 0.954, range 80.9, band 1.674 x 13.278 TPU | (2,6), 0.9735, cam 12.247, ratio 0.897, range 88.3, band 0.957 x 9.188 PETG |

jamming_string has two calibration elites (eight elites, the spread rule). All 11 coupon designs
change, so `hardware/calibration/coupon-plates/manifest.yaml` (`flexure_e1` to `rolling_contact_e3`,
flexure on tranche t1) no longer matches the archives. The plates are not regenerated here (the
plate regeneration after question 27). The flexure e2 change from a PLA elite at (4,0) to a TPU
elite at (2,0) is the one the 2026-10-26 entry predicted. All four rolling_contact coupons move
from TPU to PETG bands (narrower, lighter bands win on cost under the fitted mass model).

Kit catalogue regenerated (`scripts/make_catalogue.py`): the README and the four family pages.

### Other families by the same test

All 22 archives in `experiments/bricks/` were re-run with the same command into a scratch folder.

Identical (evaluations without `ms` and `archive.parquet` bytes): pad_plain, pad_scales,
pad_pocket, pad_bristle, tip_bistable, tip_nail_scoop, pad_microspine, pad_tread, pad_core.

Stale, not re-run here (first differing evaluation replayed on the same commits plus 8cb453c,
82c5caa, efdeea3, 0b10ab8, 6d55d8d, 0cabfef, f4cd21d, 4b4bb2c, 0378148; scratch re-run numbers,
not committed):

| Family | archive written | first differing eval: committed -> now | moves at | scratch re-run: elites, coverage, QD, best |
|---|---|---|---|---|
| wrist_cross_flexure | 8cb453c (2026-10-14) | eval 0: 0.213513 -> 0.197987 | 6d55d8d (+0.0017, infill rule), 20a2ce5 (-0.0172, mass model) | 16 -> 15, 0.2500 -> 0.2344, 9.8073 -> 8.8359, 0.9524 -> 0.9504 |
| wrist_waterbomb | 8cb453c (2026-10-14) | eval 2: 0.593968 -> 0.568361 | 6d55d8d (+0.0024), 20a2ce5 (-0.0282), a4636b7 (+0.0002, root box) | 6 -> 6, 0.0938 -> 0.0938, 3.5412 -> 3.4397, 0.8852 -> 0.8686 |
| wrist_buckle_ring | 0b10ab8 (2026-10-20 00:26) | eval 0: 0.243368 -> 0.223697 | 6d55d8d (+0.0017), 20a2ce5 (-0.0214), a4636b7 (+0.00003) | 9 -> 9, 0.1406 -> 0.1406, 5.8667 -> 5.7061, 0.9138 -> 0.8983 |
| dxl_wrist | 8cb453c (2026-10-14) | eval 0: 0.865577 -> 0.867285 | 20a2ce5 (+0.0017) | 7 -> 7, 0.1094 -> 0.1094, 6.2414 -> 6.1873, 0.9446 -> 0.9351 |
| wrist | 4b4bb2c (2026-10-23) | eval 0: 0.604338 -> 0.604499 | a4636b7 (+0.0002, root box) | 5 -> 5, 0.0781 -> 0.0781, 4.2972 -> 4.2973, 0.9020 -> 0.9020 |
| fin_ray | 0378148 (2026-10-26) | eval 5: 0.705057 -> 0.694307 | a4636b7 (-0.0108, root box) | 28 -> 30, 0.4375 -> 0.4688, 19.7485 -> 21.0247, 0.7914 -> 0.7580 |
| vertebra | 4820260 (2026-10-20) | eval 3: 0.434641 -> 0.434594 | a4636b7 (-0.00005) | 21 -> 20, 0.3281 -> 0.3125, 15.0257 -> 14.5300, 0.8789 -> 0.8332 |
| dxl_joint | 0378148 (2026-10-26) | eval 17: curl 389.269241 -> 389.269319 deg, fitness equal | a4636b7 | 19 -> 19, 0.2969 -> 0.2969, 12.7434 -> 12.7434, 0.7991 -> 0.7991 (elites and summary equal, 1 evaluation's curl differs) |

The three passive wrists and dxl_wrist are stale for the same reason as the four (the 2026-10-20
infill rule and mass model; the wrist benches were not in e5f08bb or 4820260). They are four
families, not one, and moving them moves their coupons (`wrist_cross_flexure_e*`,
`wrist_waterbomb_e*`, `wrist_buckle_ring_e*`, `dxl_wrist_e*` in the plate manifest), so they are
listed, not committed: the orchestrator's call. The same command re-runs each (the scratch
re-runs above are deterministic: for the four committed families the scratch and in-place runs
give identical bytes). wrist, fin_ray, vertebra and dxl_joint are stale through the 2026-10-28
root box (a4636b7), a different change: the root's mass and cost move the fitness by 5e-5 to
0.011 on the replayed evaluations, and through the emitter that becomes a different archive (fin_ray
gains two cells; vertebra loses one and its best falls 0.879 to 0.833). This is the bench's
sensitivity to rounding noted in the 2026-10-28 entry (a noise floor before the fits rank coupons).

## 2. Palm fingers at the CAD radius in the MJCF

`build_mjcf.finger` put every palm finger at `spacing_mm / 2` from the axis; the CAD palm cuts
the pockets at `hub.finger_radius(n, spacing)`, `spacing / 2` for two fingers and
`spacing / (2 sin(pi / n))` for three or more (0.577 x spacing for three, 15.5 % farther out).
New `build_mjcf.palm_finger_radius_m(n, hp)` returns the CAD radius; for two fingers it keeps the
old expression `spacing / 2000` so the floats are the same bits. Host-jaw designs (`rq85_finger`)
keep the host stroke.

- Blind stream, seed 1001, 2,000 designs (`sample_blind`): 666 three-finger palms move, 2.02 to
  3.85 mm outward (median 2.77, p10 2.32, p90 3.24 mm; spacing 26.12 to 49.82 mm). The 705
  two-finger palms and 629 finger sets build byte-identical MJCF.
- Fixtures: `vertebral_3finger` and `first_finger_cfd08e0de7ef` 20.00 -> 23.09 mm,
  `blind_long_return_strip` 17.00 -> 19.63 mm, `coupler_strip_3finger_16a9aed2c916` 20.29 ->
  23.43 mm. Identity check: `build_mjcf` sha256 of all 9 fixtures, the coupler test design and the
  2,000 blind designs on cb578b5 and after: the 6 two-finger fixtures and the 1,334 one- and
  two-finger blind designs identical, the 4 three-finger designs and the 666 three-finger blind
  palms changed, 0 build errors either side. `build_scene(..., arm="ur5e")` of the 6 two-finger
  fixtures is identical once the absolute repository path in the mesh file names is masked.
- Still different from the CAD: the angles. The MJCF puts finger i at 360 i / n degrees, the CAD at
  90 + 360 i / n (and the bird layouts at their table), so the MJCF hand is the CAD hand turned
  90 degrees about the palm axis. The palm is a cylinder in the MJCF, so this changes the hand's
  orientation against the arm and the task, not the grasp geometry; the bird layouts need
  `finger_count` 4, which the validator rejects for a complete gripper today. Not changed (it
  would change every two-finger MJCF).
- What depends on it: no per-brick bench (segments and wrists bench a one-finger design, r = 0;
  the tips benches do not build a palm), so no archive in `experiments/bricks/`. The composition
  simulation does (protocol trials, the b3 probe, the task critic) for three-finger palms. No
  agent round, arm or library run is stored yet. The b3 probe records in `experiments/archive/`
  (`b3-probe-designs-2026-10-19.json`: 17 of 40 designs three-finger palms; `-2026-10-21.json`:
  13 of 40) predate this and the 2026-10-28 root box; they are not re-run.

Tests: `tests/mjcf/test_palm_finger_radius.py` (19).

## 3. A strip tendon on the coupler as an elastic member

Before: a `tpu_strip` on the coupler was an inextensible flexor at stall / (r n)
(`strip_flexor_section` returned None for a non-spool actuator). Now
(`build_mjcf.strip_flexor_section`, `coupler_input_local`, `coupler_strip_springs`):

- The strip is the tension-only spring of the spool strip (`_resolve_strip_flexors`): k = E w t / L,
  deadband [0, L], damping 0.04 s x k. w = `coupler_context(d, reg)["input_strip_w_mm"]` of this
  input, t from the route (`spool_context`, 1.5 mm), E = params.yaml `materials.tpu95a.modulus_mpa`
  (26 MPa, `source: default`).
- L runs from the yoke input through the palm hole to the anchor with every joint at 0: the reel
  slide `f{i}_reel` (site `f{i}_s_spool`) sits at the yoke input, on the coupler's
  `pitch_radius_mm` circle at the finger's angle, `COUPLER_YOKE_DROP_M` = 12 mm under the palm's
  lower face; a new site `f{i}_s_hole` at the palm's lower face under the root's channel. The
  12 mm is `scripts/assembled_render.py` `YOKE_DROP`, a render choice in the 20.3 mm bay; the bay
  layout is Task 26, so it is not a CAD dimension.
- Moment arm on the drum: r (the output to the round drum is the cord), not r + t / 2; the gear
  stays stall / (r n), 17.333 N per input at XL330-M288, r 10 mm, n 3. Current mode as before.

Design 16a9aed2c916 (`tests/cad/data/coupler_strip_3finger_16a9aed2c916.json`, finger radius
23.43 mm after section 2): strips 4.0 / 3.4 / 3.6 x 1.5 mm, L 149.1 / 150.2 / 203.2 mm, k 1,046 /
883 / 691 N/m. Curl per finger (sum of joint angles after a 1 s ramp and a 2 s hold; travel is the
ctrl fraction of stall / (r n), as the protocol drives it):

| ctrl | inextensible (bf58fc0) f0 / f1 / f2 | elastic strip f0 / f1 / f2 | yoke travel f0 / f1 / f2 | strip tension |
|---|---|---|---|---|
| 0.5 | 34.8 / 15.9 / 31.7 deg | 35.5 / 16.3 / 34.9 deg | 15.1 / 14.4 / 20.0 mm | 9.42 / 9.25 / 9.08 N |
| 1.0 | 42.5 / 16.8 / 45.0 deg | 43.3 / 17.1 / 47.1 deg | 24.8 / 24.8 / 34.6 mm | 18.17 / 17.90 / 17.82 N |

In current mode the held curl is set by the force, so the series strip moves it by 0.3 to 3.2
deg (the lean adds tension, below); what the strip changes is the travel: at full pull the yoke
input moves 24.8 to 34.6 mm, of which 17.4 / 20.3 / 25.8 mm is stretch (70 / 82 / 75 %). The
tension is above the vertical share (8.67 / 17.33 N) because each strip leans from its palm hole
to the yoke input (9.8 to 11.6 mm inward over the 12 mm drop, 39 to 44 deg at rest): the reel
slides along the palm axis, so the strip carries share / cos(lean); as the input moves down the
lean falls (about 17 deg at 25 mm travel), and the held tension is 3 to 9 % over the share (with
the 0.3 N tendon frictionloss either way). The readiness `strip_strain` row still uses the
vertical share.

The travel does not fit the bay as rendered: the render hangs the yoke's +Z face 12 mm under the
plate in the 20.3 mm deep bay, so at most 8.3 mm remain (4.3 mm below the 4 mm yoke), against
24.8 to 34.6 mm of yoke travel at full pull (14.4 to 20.0 mm at half pull). The MJCF reel has 0.3 m of range and no bay
stop. With E at its 26 MPa default this says the strip coupler, as drawn, runs out of travel
before stall; the coupon's stretch reading at 10 N per input (`cp_n3_r6_strip`) decides it. All other MJCF is unchanged: the 2,010 designs of section 2 build byte-identical except
16a9aed2c916, and the cord-coupler variants of the 8 fixtures with two or more tendons are
identical before and after.

Readiness, new row `coupler_stretch` (only for a coupler with strip inputs): the stretch of each
strip at the servo row's per-tendon limit 0.6 x stall / (r n) over k, the largest difference
against `CouplerCAD.equalise_mm`; over it `pending` while E is a default, `fail` once fitted. On
16a9aed2c916: 10.4 N, stretch 9.94 / 11.78 / 15.05 mm, difference 5.11 mm against 4.50 mm,
`pending`. The yoke would hit its tilt limit before the inputs equalise, so the equal share
does not hold for this design at that load (the MJCF does not model the tilt limit, as before).

Tests: `tests/mjcf/test_coupler_strip_mjcf.py` (9).

## Open

1. Coupon plates for flexure, jamming_string, log_spiral and rolling_contact: all 11 coupon designs
   changed (section 1); regenerate with the plate pass after question 27 (cad-engineer).
2. Other stale archives (section 1, "Other families"): wrist_cross_flexure, wrist_waterbomb,
   wrist_buckle_ring and dxl_wrist by the 2026-10-20 mass model and infill rule (re-run with their
   coupons); wrist, fin_ray, vertebra and dxl_joint by the 2026-10-28 root box (re-run after the
   bench noise floor, or with it). Orchestrator's call.
3. The MJCF finger angles (section 2): 90 degrees off the CAD; a change moves every multi-finger
   MJCF, so it waits for a decision on whether the hand's orientation against the arm matters
   before `prereg-v1` (the protocol's poses are set against the tool frame).
4. Yoke drop, travel and tilt (section 3, cad-engineer and Task 26): the 12 mm drop and the strip
   lean come from the render; the yoke travel at full pull (24.8 to 34.6 mm) exceeds the room
   under it in the rendered bay (at most 8.3 mm). Task 26 sets the bay, then `COUPLER_YOKE_DROP_M` follows the
   layout and the reel gets the bay as its stop. The yoke tilt limit is still not modelled.
   `strip_strain` could take share / cos(lean) once the drop is fixed.
5. The b3 probe records in `experiments/archive/` predate the palm radius and the root box.
