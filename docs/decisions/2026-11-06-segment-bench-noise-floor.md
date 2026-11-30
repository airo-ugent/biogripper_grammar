# 2026-11-06: segment and tip bench noise floor; the `_lock` coupons' joint key

Sim-engineer (Opus), dispatched by the orchestrator. Branch `noise-floor-lock-key` from main
ea606bb, written 2026-11-06 from 08:59 CET. CPU only (MuJoCo 3.15.0, 16 processes), no GPU, no
Qwen. No bench.yaml, bench code, fitness, archive, template, params.yaml or plate change. Part A
measures; the bench change it proposes is for the orchestrator to decide. Part B changes how the
`vertebra_e*_lock` coupons are predicted.

## Part A: noise floor

### What was measured

Open point 2 of `2026-10-28-sim-root-box-height.md`: a 1e-7 m change to the fixed, non-contacting
root moved `fin_ray` elite 22 from 0.678 to 0.486. Script `scripts/bench_noise_floor.py` runs
`biogripper.sim.bench.bench` unchanged and perturbs the models where the bench compiles them
(`mujoco.MjModel.from_xml_string`, patched in the worker processes only). Perturbation set, per
entity, seeded with 20261106 and the CRC32 of the entity id:

- `none`: one unperturbed run;
- `root_bottom` (segment bench, 10 draws): the root box `f0_root_geom` grows at its bottom face by
  delta, uniform in [-1e-7, 1e-7] m. Top face, bodies and the cylinder stay where they are; only
  the root's inertia changes (the root is fixed and touches nothing);
- `qpos0` (segment bench 10 draws, tip bench 20 draws): every hinge and slide joint's reset
  position + N(0, 1e-9) rad or m.

Entities: the calibration elites e1 to e3 of the 7 segment families and the 10 tip
families with an archive (49 coupons; pad_miura has none), `vertebra_hrl`, and every elite or evaluation a coupon choice is compared
with (below): 334 entities, 7,014 runs, 343 s. The `_lock` coupons have no bench run.

Reproduction: all 334 unperturbed runs give the stored fitness exactly. The archives are
reproducible bit for bit; the noise appears only under a perturbation.

### Per coupon (segments; perturbed runs: 20 each)

| Coupon | Cell | Held out | Stored | Mean | sd | Min | Max | Enclosing force mean, sd, range (N) | Curl sd (deg) | Cells of the perturbed runs |
|---|---|---|---|---|---|---|---|---|---|---|
| dxl_joint_e1 | 5,7 | | 0.7991 | 0.7991 | 0 | 0.7991 | 0.7991 | 58.4, 0.0, 58.4 to 58.4 | 0 | (5,7) |
| dxl_joint_e2 | 4,2 | | 0.6987 | 0.6987 | 0 | 0.6987 | 0.6987 | 44.9, 0.0 | 0 | (4,2) |
| dxl_joint_e3 | 3,5 | yes | 0.5885 | 0.5885 | 0 | 0.5885 | 0.5885 | 24.3, 0.0 | 0 | (3,5) |
| fin_ray_e1 | 5,2 | | 0.7580 | 0.7580 | 0 | 0.7580 | 0.7580 | 33.7, 0.0 | 0 | (5,2) |
| fin_ray_e2 | 0,0 | | 0.7194 | 0.6894 | 0.0298 | 0.6531 | 0.7201 | 96.6, 17.5, 81.3 to 142.8 | 12.8 | (0,0) (0,1) |
| fin_ray_e3 | 1,4 | yes | 0.6589 | 0.6589 | 0 | 0.6589 | 0.6589 | 16.3, 0.0 | 0 | (1,4) |
| flexure_e1 | 0,7 | | 0.7141 | 0.6964 | 0.0122 | 0.6777 | 0.7140 | 15.5, 0.6, 14.4 to 16.2 | 0 | (0,7) |
| flexure_e2 | 2,0 | | 0.5182 | 0.5182 | 0 | 0.5182 | 0.5182 | 23.0, 0.0 | 0 | (2,0) |
| flexure_e3 | 1,4 | yes | 0.5814 | 0.5814 | 0 | 0.5814 | 0.5814 | 10.6, 0.0 | 0 | (1,4) |
| jamming_string_e1 | 1,3 | | 0.8402 | 0.5730 | 0.2457 | 0.3298 | 0.8404 | 18.4, 16.8, 2.3 to 37.1 | 0 | (1,3) |
| jamming_string_e2 | 0,3 | yes | 0.7798 | 0.6296 | 0.1978 | 0.2762 | 0.7798 | 18.7, 10.5, 1.9 to 27.0 | 0 | (0,3) |
| log_spiral_e1 | 2,4 | | 0.8491 | 0.8491 | 0 | 0.8491 | 0.8491 | 27.6, 0.0 | 0 | (2,4) |
| log_spiral_e2 | 5,0 | | 0.7681 | 0.7681 | 0 | 0.7681 | 0.7681 | 31.2, 0.0 | 0 | (5,0) |
| log_spiral_e3 | 4,1 | yes | 0.7710 | 0.7096 | 0.1413 | 0.3734 | 0.7710 | 27.1, 8.5, 6.9 to 30.7 | 0 | (4,1) |
| rolling_contact_e1 | 2,5 | | 0.9774 | 0.9774 | 0.00005 | 0.9772 | 0.9774 | 40.8, 0.5, 40.2 to 41.5 | 0 | (2,5) |
| rolling_contact_e2 | 2,7 | | 0.9681 | 0.9621 | 0.0052 | 0.9511 | 0.9681 | 37.5, 3.2, 31.5 to 43.5 | 0 | (2,7) |
| rolling_contact_e3 | 2,6 | yes | 0.9735 | 0.9735 | 0 | 0.9735 | 0.9735 | 41.9, 1.1, 39.2 to 45.9 | 0 | (2,6) |
| vertebra_e1 | 2,5 | | 0.8332 | 0.8332 | 0 | 0.8332 | 0.8332 | 26.0, 0.0 | 0 | (2,5) |
| vertebra_e2 | 6,0 | | 0.7649 | 0.7649 | 0 | 0.7649 | 0.7649 | 30.9, 0.0 | 0 | (6,0) |
| vertebra_e3 | 3,2 | yes | 0.7615 | 0.7480 | 0.0038 | 0.7425 | 0.7550 | 53.2, 4.9, 43.6 to 64.5 | 0 | (3,2) |
| vertebra_hrl | 3,3 | | 0.7245 | 0.5956 | 0.0445 | 0.5093 | 0.6578 | 21.4, 2.4, 16.5 to 24.5 | 0.9 | (3,3) |

"0" means the 20 perturbed fitness values are identical to 6 decimals. The tip stiffness (d1) of
every segment coupon is identical in all runs (it is computed at rest). On rolling_contact_e1
and e3 the enclosing force moves but the fitness does not: the force term saturates at the
reference (31.2 N).

Tip coupons with any spread (the other 19 tip coupons give identical fitness in all 20 runs):

| Coupon | Cell | Held out | Stored | Mean | sd | Min | Max | Cells of the perturbed runs |
|---|---|---|---|---|---|---|---|---|
| pad_bristle_e2 | 4,6 | | 0.6528 | 0.6501 | 0.0024 | 0.6480 | 0.6528 | (4,3) (4,4) (4,6) (4,7) |
| pad_core_e1 | 2,1 | | 0.7997 | 0.7999 | 0.0008 | 0.7989 | 0.8031 | (1,1) (2,1) |
| pad_core_e2 | 6,7 | | 0.7180 | 0.7153 | 0.0024 | 0.7125 | 0.7180 | (6,1) (6,4) (6,5) (6,6) (6,7) |
| pad_core_e3 | 7,2 | yes | 0.7104 | 0.7100 | 0.0007 | 0.7086 | 0.7106 | (7,1) (7,2) (7,3) (7,4) |
| pad_pocket_e1 | 1,1 | yes | 0.8213 | 0.8114 | 0.0044 | 0.8086 | 0.8213 | (1,1) |
| pad_tread_e2 | 4,2 | | 0.8559 | 0.8520 | 0.0047 | 0.8457 | 0.8559 | (4,1) (4,2) |
| tip_corner_scraper_e1 to e3, tip_nail_scoop_e2 | | | | | under 0.00002 | | | stored cell |

### Per family

Noise floor = the largest per-entity sd and the largest max - min (range), over the coupons and
over all measured entities of the family (`bench-noise-floor-families.csv`).

| Family | Coupons: largest sd | Coupons: largest range | All entities: largest sd | All entities: largest range | Entities with any spread |
|---|---|---|---|---|---|
| jamming_string | 0.246 | 0.511 | 0.246 | 0.511 | 5 of 10 |
| log_spiral | 0.141 | 0.398 | 0.141 | 0.398 | 6 of 18 |
| vertebra (incl. vertebra_hrl) | 0.044 | 0.149 | 0.054 | 0.227 | 12 of 23 |
| fin_ray | 0.030 | 0.067 | 0.068 | 0.240 | 26 of 33 |
| flexure | 0.012 | 0.036 | 0.020 | 0.046 | 3 of 36 |
| rolling_contact | 0.005 | 0.017 | 0.016 | 0.034 | 4 of 7 |
| dxl_joint | 0 | 0 | 0.00001 | 0.00003 | 1 of 22 |
| pad_tread | 0.0047 | 0.010 | 0.0090 | 0.022 | 11 of 19 |
| pad_core | 0.0024 | 0.0055 | 0.0054 | 0.016 | 25 of 50 |
| pad_pocket | 0.0044 | 0.013 | 0.0044 | 0.013 | 2 of 9 |
| pad_plain | 0 | 0 | 0.0043 | 0.013 | 2 of 10 |
| pad_bristle | 0.0024 | 0.0049 | 0.0024 | 0.0049 | 2 of 20 |
| tip_nail_scoop | 0.00004 | 0.0001 | 0.0013 | 0.0036 | 8 of 21 |
| tip_corner_scraper | 0.00002 | 0.00006 | 0.00002 | 0.00008 | 12 of 15 |
| pad_microspine, pad_scales, tip_bistable | 0 | 0 | 0 | 0 | 0 |

The noise is not uniform: within a family most entities are exactly reproducible and a few have a
spread up to the family's range. A stored fitness is a single draw, and the archive keeps the
best draw it saw. Of the 119 entities with any spread, 97 have a stored fitness above their
perturbed mean (mean excess 0.019, median 0.004) and 45 sit at or above their perturbed maximum.
The largest: jamming_string_e1 (0.840 stored, 0.573 mean), jamming_string_e2 (0.780, 0.630),
vertebra_hrl (0.7245 stored, perturbed range 0.509 to 0.658), log_spiral_e3 (0.771, 0.710).

### Which coupon choices the noise does not support

`bench-noise-floor-ranks.csv` lists 252 comparisons the choice rests on (the best elite, which
`pick_calibration_elites` makes e1, against the runner-up elite; every elite against the
0.7 x best pool threshold where either side has a spread or the gap is within the family's
range; each coupon against the best other evaluation in its cell in `evals.csv`; vertebra_hrl
against the next tranche-1 half_round_lock elite). `supported_measured` = the two perturbed
ranges do not overlap and the means keep the stored order: 221 of 252. `supported_family_floor` =
the stored gap exceeds the family's largest range: 133 of 252. The coupon-relevant failures of the
measured test:

- `vertebra_hrl` (eval 366, cell (3,3)): picked as the best tranche-1 half_round_lock elite at
  0.7245. Its perturbed range is 0.509 to 0.658; the next one, eval 578 (cell (2,3)), is
  deterministic at 0.663. On means the order reverses (0.596 against 0.663). The choice is not
  supported.
- `jamming_string_e1` as the family best (e1): 0.840 against e2 0.780 stored, means 0.573 against
  0.630, ranges overlap. Its cell win against eval 838 (0.744 stored, mean 0.721, range 0.696 to
  0.750) reverses on means. The e1/e2 order and the e1 cell are not supported. e2's pool
  membership (0.7 x best) is not supported either: its range reaches 0.276.
- `log_spiral_e3`: its cell win against eval 1983 (0.771 against 0.764 stored, mean 0.710 against
  0.764 deterministic) reverses on means; its pool membership holds on means but its range
  reaches 0.373.
- `fin_ray_e2`: cell win against eval 1313 (0.7194 against 0.7154; means 0.689 and 0.691) not
  supported; its cell also moves to (0,1) in some runs. `fin_ray_e1` as the family best against
  eval 1567 (0.758 against 0.736 stored): e1 is deterministic, the runner-up's range reaches 0.762,
  so the overlap is on the runner-up's side; means keep the order (0.758 against 0.728).
- `flexure_e1`: cell win against eval 744 (0.714 against 0.704) reverses on means (0.696 against
  0.715). Its role as best elite holds (next elite 0.601).
- `vertebra_e2`, `vertebra_e3`, `rolling_contact_e2`: cell wins with overlapping ranges, order kept
  on means (gaps 0.0002 to 0.018 on means).
- Tips: `pad_pocket_e1` as best (0.8213 against 0.8177; means 0.8114 against 0.8177, reverses),
  `pad_tread_e2` cell win (reverses on means, gap 0.0025), `pad_core_e2` cell win (overlap, order
  kept).
- Held-out medoid: over the cells the perturbed runs visit, the medoid stays e3 for fin_ray and
  e1 for pad_tread; for pad_bristle (e2 or e3) and pad_core (e2 in 18, e3 in 22 of 40 cell
  combinations) it is not fixed by the bench.

Supported (deterministic and separated): the e1 choices of vertebra (0.833 against 0.805),
log_spiral (0.849 against 0.776), flexure (0.714 against 0.601), rolling_contact (0.9774 against
0.9735, ranges 0.00025 and 0), dxl_joint, and all tip families except pad_pocket; all dxl_joint cells.

### Where the amplification comes from

`trace_segment` (in the script) replays a segment run with a per-step trace. Solver: Newton,
pyramidal cones, implicitfast, dt 1 ms, 100 iterations, tolerance 1e-8. In the grasp run the
solver needs at most 2 to 12 iterations per step (by coupon); it never reaches the cap. Comparing the unperturbed run with a
root_bottom +1e-7 m run on the 21 segment coupons:

1. Discrete events. A joint-limit or contact constraint switches on one step earlier or later.
   vertebra_hrl, free curl: the joint difference is 1e-16 rad up to step 113, 6.6e-9 at step 113
   (constraint rows 1 to 5, the wedge stops), 1e-3 by step 521. jamming_string_e1, grasp: 1e-15 up
   to step 65, then above 1e-6 in that step, when the contact count first differs.
2. Multiple end states. jamming_string_e1 ends either wrapped (enclosing force 36.9 N, joint 2
   at -4.5 deg) or not (2.3 N, joint 2 at +0.8 deg), both at rest (joint speeds under 0.4 rad/s).
   The event in 1 picks the branch. jamming_string_e2 and rolling_contact_e2 end at rest too, in
   different states; log_spiral_e3 diverges at an event at grasp step 490 and is still moving in
   the window (joint speeds up to 9 rad/s).
3. Chatter in the hold. fin_ray_e1, fin_ray_e2, vertebra_e3 and vertebra_hrl never come to rest:
   in the 200-step averaging window the enclosing force has a coefficient of variation of 1.2 to
   1.9, the contact count varies by 10 to 12 and the joint speeds reach 81 to 260 rad/s. The
   perturbation grows from 1e-20 to 1e-3 rad within about 200 steps of contact (fin_ray_e2: 1e-12
   at grasp step 28, 1e-6 at 154, 1e-3 at 213), and the window samples a different part of the
   oscillation. fin_ray_e1 chatters too but stays reproducible in these 20 runs and its force term
   is saturated (33.7 N over the 31.2 N reference).

The fitness then takes the spread through the force term (min(1, F / 31.2 N)) and the conformity
term (the fraction of segments over 0.01 N, averaged over the window).

### Candidate bench changes (measured on the 149 segment entities, 20 perturbed runs each)

Exploratory runs with `--variant` (option overrides on every compiled bench model, written to the
scratchpad, not committed). Largest per-entity sd per family, then the estimated sd of a mean
over 8 perturbed replicates (sd / sqrt(8) x finite-population factor), and the shift of the
entity means against the current bench:

| Variant | fin_ray | flexure | jamming_string | log_spiral | rolling_contact | vertebra | Shift of means (mean, largest) |
|---|---|---|---|---|---|---|---|
| current | 0.068 / 0.019 | 0.020 / 0.006 | 0.246 / 0.069 | 0.141 / 0.040 | 0.016 / 0.004 | 0.054 / 0.015 | |
| average over the whole hold (1000 steps) | 0.042 / 0.012 | 0.008 / 0.002 | 0.214 / 0.060 | 0.143 / 0.040 | 0.013 / 0.004 | 0.021 / 0.006 | -0.001, 0.130 |
| dt 0.5 ms (steps doubled) | 0.085 / 0.024 | 0.005 / 0.001 | 0.002 / 0.001 | 0.007 / 0.002 | 0.020 / 0.006 | 0.058 / 0.016 | -0.027, 0.401 |
| dt 0.5 ms, whole hold | 0.032 / 0.009 | 0.001 / 0.000 | 0.014 / 0.004 | 0.008 / 0.002 | 0.011 / 0.003 | 0.052 / 0.015 | -0.027, 0.370 |
| joint-limit time constant 4 ms (LIMIT has 2 ms), whole hold | 0.037 / 0.011 | 0.016 / 0.004 | 0.090 / 0.025 | 0.143 / 0.040 | 0.013 / 0.004 | 0.024 / 0.007 | -0.013, 0.395 |
| elliptic cones, whole hold | 0.021 / 0.006 | 0.000 / 0.000 | 0.001 / 0.000 | 0.000 / 0.000 | 0.017 / 0.005 | 0.030 / 0.008 | -0.068, 0.459 |

dxl_joint stays at 0 in every variant.

Proposal for the orchestrator (not applied; a bench version with its own entry, a bench.yaml
change and a re-run of all segment archives):

- Option A, the levels kept: average the enclosing force and conformity over the whole hold and
  score each candidate as the mean of 8 runs with `qpos0` jitter N(0, 1e-9), the sd stored as a
  metric. Entity means move by -0.001 on average (largest 0.130). Remaining estimated sd of the
  score: up to 0.060 (jamming_string) and 0.040 (log_spiral), whose two-branch end states the
  mean averages but does not remove; 0.012 or less elsewhere.
- Option B, the lowest noise: elliptic friction cones on the segment bench (the tips bench already
  uses them), the whole-hold average and the mean of 8 runs. Estimated sd of the score 0.0084 or
  less in every family. Entity means move by -0.068 on average and up to 0.459 (jamming_string,
  log_spiral and fin_ray scores fall), so the archives and the coupons change more than under A.

Either costs 8 bench runs per evaluation (segment bench median 0.1 to 1.6 s per run). B is my
recommendation if a re-run of all segment archives is accepted; A if the current levels must be
kept. Until a bench change: a fit or a coupon choice that depends on a fitness gap smaller than
the family's range in the table above is not supported, and vertebra_hrl, jamming_string_e1/e2
and log_spiral_e3 should be taken as single draws of a spread distribution. The bench d1 (tip
stiffness at rest), which the press fits compare with, has no spread on any segment coupon; the
bench curl (d2), which the gravity-curl fits compare with, has 12.8 deg sd on fin_ray_e2 and
0.9 deg on vertebra_hrl, under 2e-5 deg elsewhere.

## Part B: the `_lock` coupons' joint key

`build_mjcf.joint_stiffness_key(seg_type, p, j, locked_after)` and `finger_joint_keys(f, seg_ps)`
hold the one rule: the joint at the base of segment j takes `half_round_lock` when a lock sits
after joint j - 1, or, except on a rolling_contact module, when the segment's own `joint` is
half_round_lock; else `default`. The segment loop calls it in both places that had the rule
inline (plain joints and the rolling_contact module). The MJCF output is unchanged: identical XML
for the 11 test fixture and sim data designs plus three bench designs with locks (vertebra
half_round_lock, vertebra full_width, rolling_contact), compared against HEAD. The rolling
module's proximal hinge (`pk`, the previous segment's own joint) is not part of this rule and is
unchanged.

`coupons.predict` for `vertebra_e*_lock` now calls `lock_prediction`: the locked bench design
(`_bench_seg_design`, the same design the coupon CAD builds), its keys from `finger_joint_keys`,
the law stiffness per joint with that key, and the MJCF rest tip stiffness of the locked design
(segment bench mount, `tip_stiffness_n_per_mm`). New prediction fields: `joint_keys`,
`joint_stiffness_nmm_per_rad_by_joint`, `joint_stiffness_nmm_per_rad_after_lock`,
`tip_stiffness_n_per_mm`, `tip_stiffness_source`, `check`; `joint_stiffness_nmm_per_rad` keeps
joint 0's value (no lock before it), the value it had. `tip_force_n_at_20mm` and `method` follow
from the tip stiffness. The coupon's `note` and the `check` field say it is a held-out check of
`joint_stiffness_law.vertebra.half_round_lock` fitted on vertebra_hrl, not a fit; `fits` still
names no params.yaml key, so `scripts/fit_coupons.py` skips it.

| Coupon | Joint keys | Joint stiffness, joint 0 and after the lock (N mm/rad) | Tip stiffness (N/mm), elite / lock coupon | Method |
|---|---|---|---|---|
| vertebra_e1_lock | default, then 5 x half_round_lock | 1.4186, 2.1279 | 0.000889 / 0.000898 | tendon_curl |
| vertebra_e2_lock | same | 2778.0, 4167.0 | 0.5328 / 0.6830 | ur_press |
| vertebra_e3_lock | same | 2.6268, 3.9402 | 0.007978 / 0.008061 | thread_mass |

With the factor set to 1.0 the lock prediction equals the elite's stored bench d1 for all three.
Sensitivity of the check: raising the factor from 1.0 to 2.0 raises the predicted tip stiffness by
2.0 % (e1_lock), 51.1 % (e2_lock) and 2.1 % (e3_lock). On e1 and e3 the return strip dominates
the joint stiffness, so only vertebra_e2_lock (PETG, tranche t2+t3) can check the factor at the
20 % acceptance.

## Alternatives

- Measure the noise through the root height in the MJCF builder (the 2026-10-28 change): rejected,
  it moves the cylinder through `base_h` and would need a builder option; growing the root at its
  bottom face in the compiled XML changes the same inertia arrays and nothing that touches.
- Perturb gravity or the timestep: rejected, the tips bench runs without gravity and a timestep
  change alters the discretisation, not only round-off.
- Change bench.yaml or the bench here: excluded by the dispatch.
- Fit the factor on the `_lock` coupons: rejected as in the 2026-11-05 entry (tranches, the lock's
  stop and play); they are a check.
- Keep the key rule inline in both files: rejected, the two copies had already diverged.

## Open

1. The bench change (A or B above) is the orchestrator's decision. It re-runs all segment
   archives and changes the coupon picks.
2. vertebra_hrl is picked on a lucky draw (0.7245 against a perturbed range of 0.509 to 0.658);
   eval 578 (cell (2,3), 0.663, deterministic) wins on means. A re-pick belongs to the plate pass
   after the bench decision (cad-engineer).
3. The held-out medoid of pad_bristle and pad_core is not fixed by the bench.
4. Only vertebra_e2_lock resolves the half_round_lock factor; e1_lock and e3_lock move by 2 % for
   a factor change from 1 to 2.
5. The coupon plates and `manifest.yaml` are not regenerated; the new `_lock` predictions enter
   with the next plate pass.

## Files

- `scripts/bench_noise_floor.py` (measurement, `--variant`, `trace_segment`)
- `experiments/calibration/bench-noise-floor.csv` (per coupon),
  `bench-noise-floor-families.csv`, `bench-noise-floor-ranks.csv`,
  `bench-noise-floor-entities.csv`, `bench-noise-floor-runs.csv` (7,014 runs)
- `biogripper/compiler/mjcf/build_mjcf.py` (`joint_stiffness_key`, `finger_joint_keys`)
- `biogripper/compiler/cad/coupons.py` (`lock_prediction`, `LOCK_CHECK`, the `_lock` note)
- `tests/cad/test_coupon_lock_keys.py` (12 tests)
- `hardware/calibration/coupon-plates/README.md` (the press row's `_lock` sentence)
