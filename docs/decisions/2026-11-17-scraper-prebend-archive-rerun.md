# 2026-11-17: the corner scraper archive re-run with the pre-bent lip

Brick: `tip_corner_scraper`, after `2026-11-17-scraper-lip-prebend.md` (merge f86ff8b: `form:
tooth_prebent`, TPU 95A only). Done by the sim-engineer (Opus) on the orchestrator's dispatch of
2026-11-17. CPU MuJoCo only, no Qwen, no GPU, nothing printed or sliced. No geometry code changed
(`compiler/cad/` read only). Francis can change any of this.

## What was run

| Run | Command | Output |
|---|---|---|
| per-brick archive | `uv run --env-file ~/.config/biogripper/env biogripper bricks qd tip_corner_scraper --evals 2000 --seed 6001` (16 processes, 276 s) | `experiments/bricks/tip_corner_scraper/` (`elites.yaml`, `evals.csv`, `archive.parquet`, `heatmap.png`), replacing the archive of 2026-11-16 (in git at f86ff8b) |
| control | `scripts/tip_corner_scraper_prebend_control.py`: the same 8-dimensional genome, seed, budget and bench, with every pre-bent genome decoded as `form: tooth` (254 s) | `experiments/calibration/tip-corner-scraper-prebend/control-no-prebend/` (not a per-brick archive, never a coupon source) |
| probe | `scripts/tip_corner_scraper_prebend_archive.py probe`: each new elite's corner run at -10, 0, +5, +10 deg | `experiments/calibration/tip-corner-scraper-prebend/archive_probe.csv` |
| plane check | `... plane-ab`: plane and textured runs of 25 TPU pre-bent genomes (seed 11), cells from the pressed outline against the as-drawn crown | `experiments/calibration/tip-corner-scraper-prebend/plane_ab.csv` |
| figure | `... fig` | `docs/decisions/fig/2026-11-17-scraper-prebend-archive.png` |

The control separates two effects. The genome went from 7 to 8 dimensions (`archive.parquet`
columns `x_*`; the 2026-11-16 entry counted 6 before and the pre-bend entry 7 after, both
leaving out `material`), so the seed draws different designs than on Monday even where no pre-bend is
involved. Monday against the control
is the search's own variance. The control against today's archive is the pre-bend.

## Review of the sim-side changes in f86ff8b

All checked against `TipCornerScraperCAD`; one fix (the cost reference, below).

| Item | Finding |
|---|---|
| hinge reference | The joint's zero is the as-drawn pose: lip and band meshes, the site and the crown's cloth strips (position, normal, tangent) are turned by -`prebend_deg` about the hinge. The spring rests at zero, the stress-free printed part. Correct. |
| stop | Range [-90 deg, +`theta_stop_deg`] with `theta_stop_deg` = `prebend_deg` for the pre-bent form. The stop pose puts every crown point on the wedge outline (test `test_stop_puts_site_and_crown_on_the_wedge`). Correct. |
| gap | `_corner` measures body and band against the lip in the current pose, so the run's gap is `corner_gap(p, tilt, neck angle)` with the angle counted from the as-drawn pose. In the probe, all 15 elites reproduce the archive's gap to 0.0000 mm at every tilt. `neck_on_stop_fraction` compares with `theta_stop_deg` - 0.25, the right threshold for both forms. |
| neck angle metric | `corner_neck_deg_*` counts from the as-drawn pose. For `tooth` that is the wedge outline, for `tooth_prebent` the pre-bent crown. Neck angles of the two forms are therefore not directly comparable; subtract `prebend_deg` to compare. Recorded, not changed. |
| plane and textured runs | Kept on the pressed outline (`_pad_cells` reads `_h`). Reason below. |
| cost reference | **Fixed.** `cost_ref_g` (the heaviest corner of the parameter box, the cost term's normaliser) tries every enum combination, so it picked the PETG pre-bend: 8.609 g, a part `check()` refuses. It now weighs that combination as the search evaluates it (the PETG tooth): 8.524 g, the same reference as on 2026-11-16. Without the fix, every fitness would have risen by 0.3 x `cost_norm` x 0.0099 (up to 0.0014) against Monday's, with no design having changed. Test `test_cost_reference_is_the_heaviest_offered_design`. |

**Why the pressed outline in the plane and textured runs.** The bench's pad face is the tip's
flexion side (+Z). The as-drawn crown is turned dorsally, away from that face. A crown cell that
touches the plane is pushed dorsally, the direction in which the neck is free. So neither the
as-drawn nor the pressed outline is the loaded pose there. The tooth's crown has the same
simplification (rigid cells on `_h`). What matters is whether the choice moves the numbers. With
the as-drawn crown on the contact face, 16 valid genomes changed by at most 0.0022 in fitness,
0.79 mm2 in d1 and 0.032 in d2. With the as-drawn crown on the dorsal side, the most protruding
case, they changed by at most 0.0037, 2.26 mm2 and 0.020. The bins are 32 mm2 and 0.2 wide.
The largest d2 differences come from pads pitched to the 20 deg hinge limit. The cells that
carry load are the pin block's flat behind the keyhole. Keeping the pressed outline means one
cell model for both forms. Test `test_plane_cells_read_the_pressed_outline` pins it.

## Decisions

**(a) No bench version bump: a note under version 9.** Every evaluation of the archive of
2026-11-16 scores the same today. Only a new enum value and the genome changed, which is the
precedent of the 2026-11-16 note (`form: tooth` added under version 9). `experiments/bricks/bench.yaml`
received one comment block under `version: 9`, after the 2026-11-16 note: pre-bent crown meshes
and strips as drawn, the neck's zero at the as-drawn pose, the plane and textured runs on the
pressed outline, `form` as the eighth genome dimension, a PETG pre-bend decoded as `form: tooth`
(also in the cost reference), the archive re-run at seed 6001. No key or value changed. The
retired-brick entries and their comment were not touched. A re-run at seed 6002 is not due: that
seed is for the re-run with fitted parameters after the coupons.

**(b) PETG pre-bend genomes: repaired at decode, logged.** `ParamSpace.decode`
(`biogripper/search/brick_qd.py`) applies `bench.couple_params`, which maps `form: tooth_prebent`
with a material outside `PREBEND_MATERIALS` to `form: tooth`. That is the sampler's rule
(`rules._couple_corner_scraper`). `bench()` stays strict: a PETG pre-bend passed to it directly
is invalid. Each evaluation whose genome was mapped carries `coupled = 1` in `evals.csv`, and
`elites.yaml` records `n_coupled`. Reasons for repairing rather than rejecting:

- Budget: every one of the 2,000 evaluations is a design the library offers, as on Monday. With
  rejection, about a quarter of the random start and of the mutations that cross the material or
  form boundary would have been spent on cheap refusals. The invalid count would then mix those
  refusals with geometry failures and could not be compared with Monday's 169.
- Proposal distribution: PETG keeps half of the random draws, as on Monday (PETG tooth 1/2, TPU
  tooth 1/4, TPU pre-bent 1/4). With rejection, PETG would have dropped to a third of the valid
  draws.
- Honesty: the logged parameters are the evaluated design. The genome keeps its raw value, so a
  PETG elite whose form gene sits on the pre-bent half yields a TPU pre-bend if a mutation flips
  its material. That is neutral drift, not a hidden design.

Counts: 535 of 2,000 evaluations were coupled (PETG genomes on the pre-bent half). 18 of those
were invalid for other reasons. Invalid in total: 148, all from geometry or the bench section,
none from the material rule. By reason: 41 "as drawn" (the pre-bent edge does not seat or the
body comes within 1.0 mm as drawn), 32 "on its stop", 30 "no neck fits on the 10 mm bench
section", 9 "no neck fits behind the lip", and the rest the body-gap rule of the wedge outline.

## Archive against Monday's

| | 16 Nov (f86ff8b) | control, 17 Nov, no pre-bend | 17 Nov archive |
|---|---|---|---|
| genome | 7-d (form fixed at tooth) | 8-d, pre-bend decoded as tooth | 8-d |
| evaluations / invalid | 2,000 / 169 | 2,000 / 177 | 2,000 / 148 |
| elites (of 64) / coverage | 14 / 0.2188 | 14 / 0.2188 | 15 / 0.2344 |
| QD score | 8.0914 | 7.9492 | 8.7090 |
| best fitness | 0.7093 (PETG tooth, 60 deg) | 0.7315 (PETG tooth) | 0.7268 (PETG tooth, 45 deg) |
| cost reference | 8.524 g | 8.524 g | 8.524 g |
| elites by kind | 7 PETG tooth, 7 TPU tooth | 6 PETG tooth, 8 TPU tooth | 7 PETG tooth, 6 TPU pre-bent, 2 TPU tooth |
| elites clear of the +10 deg rung (no body-touch step) | 2 of 14 | 7 of 14 (5 PETG, 2 TPU) | 8 of 15 (5 PETG, 3 TPU pre-bent) |
| best TPU elite | 0.6868 [0,1] tooth 54 deg, +10 gap 0.41 mm | 0.6858 [0,1] tooth, 0.45 mm | 0.6822 [0,1] pre-bent 60 deg, 0.55 mm |
| sum of TPU elite fitness | 3.638 | 4.022 | 4.221 |
| mean `corner_row_fraction` | 0.233 | 0.259 | 0.256 |

What the numbers say:

- **The pre-bend did not raise the best TPU design.** The best TPU elite went from 0.6868 to
  0.6822, and it still touches at +10 deg (0.55 mm). It is a 60 deg lip, and a 60 deg outline
  touches as a rigid wedge (finding 1 of the 2026-11-16 tilt entry). The pre-bend restores the
  wedge's gap. It does not widen a wide wedge's gap.
- **Most of the change in the +10 deg count is search variance, not the pre-bend.** Monday's 2
  of 14 became 7 of 14 in the control, which has no pre-bend. In both runs of today five PETG
  elites clear the rung, 0.00 to 0.10 mm above the floor (in the archive: 45 to 49 deg, 0.01 to
  0.05 mm), where six of Monday's seven PETG elites sat at 60 deg. The pre-bend
  adds one clearing elite against the control (8 against 7). Six of the eight clearing elites are
  within 0.06 mm of the floor.
- **The pre-bend does help the TPU cells.** It takes 6 of the 8 TPU cells. Against the control,
  five of those cells gained 0.006 to 0.033 in fitness and one lost 0.004 ([0,1]). Three pre-bent
  elites clear +10 deg: [1,1] at 23 deg with 1.39 mm, [0,2] with 1.11 mm and [1,2] with 1.00 mm.
  The TPU fitness sum rises by 0.20 over the control, and the QD score by 0.76 (one extra cell,
  [5,1], is a TPU tooth).
- The best fitness (0.7268) and its cell [0,0] are a PETG tooth in all three runs. The pre-bend
  cannot reach it.

## Probe of the new elites (`archive_probe.csv`)

Least body gap over the scored steps (mm) at 0 / +5 / +10 deg, gap at -10 deg (mm), mean neck
angle at 0 deg (deg from the as-drawn pose), stop angle, and the on-stop fraction at +10 deg.

| Rank, cell | Material, form | Wedge (deg), length (mm), neck (mm) | 0 / +5 / +10 | -10 | Neck, stop | On stop |
|---|---|---|---|---|---|---|
| 1 [0,0] | PETG tooth | 45, 24.3, 1.15 | 1.95 / 1.50 / 1.05 | 1.13 | 0.54, 6.17 | 0.0 |
| 2 [1,0] | PETG tooth | 46, 24.4, 1.09 | 1.95 / 1.48 / 1.02 | 1.11 | 0.50, 6.03 | 0.0 |
| 3 [0,1] | TPU pre-bent | 60, 24.1, 0.80 | 1.68 / 1.11 / 0.55 | 0.56 | 3.63, 3.58 | 1.0 |
| 4 [2,0] | PETG tooth | 49, 30.0, 2.00 | 1.98 / 1.50 / 1.01 | 1.03 | 0.13, 4.65 | 0.0 |
| 5 [1,1] | TPU pre-bent | 23, 28.3, 1.40 | 2.00 / 1.70 / 1.39 | 1.39 | 7.48, 7.46 | 1.0 |
| 6 [3,0] | PETG tooth | 60, 28.7, 1.47 | 1.64 / 1.08 / 0.52 | 0.59 | 0.35, 3.71 | 0.0 |
| 7 [2,1] | TPU pre-bent | 59, 28.4, 1.47 | 1.76 / 1.19 / 0.62 | 0.63 | 3.76, 3.71 | 1.0 |
| 8 [4,0] | PETG tooth | 60, 29.6, 0.99 | 1.56 / 1.00 / 0.44 | 0.67 | 1.03, 3.62 | 0.0 |
| 9 [5,0] | PETG tooth | 49, 30.0, 1.39 | 1.98 / 1.50 / 1.01 | 1.03 | 0.15, 5.51 | 0.0 |
| 10 [3,1] | TPU pre-bent | 60, 29.1, 1.36 | 1.73 / 1.15 / 0.57 | 0.58 | 3.74, 3.69 | 1.0 |
| 11 [6,0] | PETG tooth | 49, 30.0, 1.74 | 1.99 / 1.51 / 1.02 | 1.03 | 0.06, 5.63 | 0.0 |
| 12 [4,1] | TPU tooth | 49, 30.0, 1.68 | 1.49 / 1.00 / 0.43 | 1.17 | 5.03, 5.14 | 1.0 |
| 13 [5,1] | TPU tooth | 41, 30.0, 1.66 | 1.64 / 1.19 / 0.70 | 1.29 | 3.96, 6.36 | 0.0 |
| 14 [0,2] | TPU pre-bent | 45, 16.0, 1.55 | 2.00 / 1.56 / 1.11 | 1.12 | 4.88, 4.84 | 1.0 |
| 15 [1,2] | TPU pre-bent | 52, 16.1, 1.90 | 1.80 / 1.54 / 1.00 | 0.75 | 3.75, 5.40 | 0.0 |

- Five of the six pre-bent elites sit on their stop at every tilt, and their -10 deg gap equals
  their +10 deg gap within 0.01 mm: pressed, the outline is symmetric.
- [1,2] has the stiffest neck (1.90 mm, 16 mm long lip) and does not reach its stop (3.75 to
  4.46 of 5.40 deg). It keeps 1.00 mm at +10 deg but only 0.75 mm at -10 deg. That is the
  "light press" case of the cad-engineer's entry, and the one-sided ladder does not score it.

## Coupons: what the re-slice needs next (not done here)

`coupons.expand` on the new archive (read only, nothing built) takes three calibration elites.
They should become the `tip_corner_scraper_e*` coupons:

| Coupon | Cell | Parameters | Fitness | Held out |
|---|---|---|---|---|
| `tip_corner_scraper_e1` | [0,0] | PETG, tooth, length 24.266, lip_width 8.0, lip 1.394, wedge 45, lip_radius 1.386, neck 1.146 | 0.7268 | no |
| `tip_corner_scraper_e2` | [6,0] | PETG, tooth, length 30.0, lip_width 22.988, lip 1.659, wedge 49, lip_radius 0.776, neck 1.737 | 0.5579 | no |
| `tip_corner_scraper_e3` | [3,1] | TPU 95A, tooth_prebent, length 29.103, lip_width 12.207, lip 2.76, wedge 60, lip_radius 1.217, neck 1.36 | 0.5791 | yes |

- **The manifest's status for these three.** `hardware/calibration/coupon-plates/manifest.yaml`
  lists `tip_corner_scraper_e1` to `e3` under `skipped` ("legacy elite without form"). That
  reason was already wrong after the 2026-11-16 archive. The right status is `coupons`, with the
  parameters above. The e1 to e3 of 2026-11-16 (all `form: tooth`: two PETG at 60 and 48 deg,
  one TPU at 51 deg) must not be built: their archive is replaced. A regeneration of the manifest
  on this tree gives the right entries. It was not run here, and no tranche 1 file was touched.
- **e3 is a 60 deg pre-bent lip that touches at +10 deg (0.57 mm).** It is a valid calibration
  coupon (neck stiffness, stop angle, pre-bend as printed), but it does not show the pre-bend's
  gain at the corner.
- **`csl_tpu_prebent` makes sense** at the defaults (`{form: tooth_prebent}`), on the same plate
  as `csl_tpu_default`, as proposed in the cad-engineer's entry. Its probe numbers are 2.00 /
  1.61 / 1.21 mm against the tooth's 1.38 / 0.93 / 0.44 mm. It measures the two things the
  archive now rests on. First, the as-printed crown angle (7.0 deg target). Second, whether a
  5 N press closes the stop: [1,2] shows that a stiff neck does not close it in simulation. The
  `neck_bend` test needs the slit-closing angle under the stop-side load for both forms.
- If a second pre-bent coupon is wanted for the archive, [1,1] (23 deg, 1.39 mm at +10 deg) is
  the elite that shows the gain most clearly. Choosing it would be a manual addition, not the
  rule of `pick_calibration_elites`. That is the orchestrator's call.

## Open points

- The ladder is one-sided (+ tilts toward the stop side). A pre-bent lip that does not close
  its stop ([1,2]) loses on the - side, which the archive does not see. This is the 2026-11-16
  "signed ladder" question, now with a concrete case. Changing it is a bench change before
  `prereg-v1`.
- Six of the eight elites that clear +10 deg sit 0.00 to 0.06 mm above the 1.0 mm floor. The
  count of elites clearing the rung is therefore sensitive to small changes, such as a fitted
  stiffness or a different seed.
- Stiffness, stop and pre-bend are uncalibrated (`joint_stiffness_law.tip_corner_scraper.factor`
  `source: default-law`). After the coupon fit, the archive is re-run at seed 6002.
- The plane and textured runs keep the crown rigid on the pressed outline for both forms (see
  the review). If the coupon wipes show crown contact on flat tiles, the crown needs its hinge in
  those runs too.

## Files

- `biogripper/sim/bench.py`: `couple_params`, and its use in `cost_ref_g`.
- `biogripper/search/brick_qd.py`: `ParamSpace.decode(couple=True)`, `coupled()`, `n_coupled`,
  and the `coupled` column of `evals.csv`.
- `experiments/bricks/bench.yaml`: the note under version 9.
- `experiments/bricks/tip_corner_scraper/`: the archive.
- `experiments/calibration/tip-corner-scraper-prebend/`: `archive_probe.csv`, `plane_ab.csv`,
  `control-no-prebend/`.
- `scripts/tip_corner_scraper_prebend_archive.py`, `scripts/tip_corner_scraper_prebend_control.py`.
- `docs/decisions/fig/2026-11-17-scraper-prebend-archive.png`: the +10 deg body gap of every
  elite in the three runs, with the 1.0 mm floor.
- `tests/sim/test_bench_corner_scraper.py`: the coupling, the cost reference, the plane cells,
  and the committed-archive test (now accepts `tooth_prebent`, TPU only, and checks the coupled
  log).
