# 2026-11-16: the corner scraper's lip on a neck hinge in MJCF; archive re-run

Brick: `tip_corner_scraper` with `form: tooth` (the catfish-tooth lip of
`2026-11-14-tip-corner-scraper-catfish-lip.md`, merge 8843ef0). Decided by the sim-engineer (Opus)
on the orchestrator's dispatch of 2026-11-16. Open to change by Francis. No geometry code was
changed (`compiler/cad/tips.py` and `coupons.py` read only). No Qwen worker was used. CPU MuJoCo
only. Nothing was printed.

## Why

Since 2026-11-14 the template draws a lip that hangs on a thin neck and bends one way, but the
MJCF back end built it as the rigid wedge, and the per-brick archive held wedge genomes (bench
version 7, five parameters, no `form`). The cad-engineer's entry listed what the sim needed (its
section "What the sim needs"); this entry does items 1 to 3 and 5 and re-runs the archive.

## What is modelled

`biogripper/compiler/mjcf/build_mjcf.py` `_Builder.corner_tooth_tip`, called from `corner_tip`
when `TipCornerScraperCAD.neck_geometry(p)` returns a neck that fits:

| Item | Model |
|---|---|
| bodies | `f{i}_tip` (welded to the last segment as before) holds the body mesh behind the keyhole centre x_k; child body `f{i}_tip_lip` (the crown) at the hinge |
| crown meshes | `f{i}_tip_lip_geom` (edge to x_b, the same polygon as the wedge's lip) and `f{i}_tip_neck_geom` (the shoulder band from x_b back to x_k, which `_pose` turns with the crown); keyhole and slit stay filled, as in `profile()` |
| joint | `f{i}_tip_neck`, hinge, axis y, at `neck_geometry(p)["hinge"]` (CAD x, z; body x = CAD z, z = CAD x + L/2): x = 4.04, z = -1.77 mm at the defaults |
| range | [-90 deg, +theta_stop_deg], limited with the stiff limit of every printed joint (`LIMIT`, solref 0.002). Positive is the edge toward +x (CAD +Z, the flexion side): the stop, 7.81 deg at the defaults. Negative is the free, dorsal side; 90 deg (`CORNER_FREE_DEG`) stands for the entry's "-large" |
| stiffness | `CalibParams.corner_neck_stiffness`, the prior below |
| damping, armature | `joint_damping_nmm_s_per_rad.default` (1.0 N mm s/rad, `source: default`); armature from `_armature` as for every printed joint |
| mass | the compiled part's mass (or density x fill) split over the three meshes by profile area, as the wedge's two |
| site | `f{i}_tip` on the edge, now on the crown |
| contacts | `f{i}_tip_lip` joins the finger's exclude list (no contact with its own finger) |

Not modelled: the neck's yield (PETG, about 6 deg nominal), the slit's contact stiffness (the stop
is a joint limit), the neck's axial and shear compliance, stiffening at large bends (the spring is
linear to -90 deg), and the TPU neck's loss of zero after overload bends.

Designs without `form` (the wedge) and a tooth whose neck does not fit (which `check()` fails)
take the old path. Checked: the MJCF of the wedge fixture `tests/fixtures/corner_scraper_finger.json`
(951f5850a4ff) with `--scene ur5e` and with no arm, and the bench tip of the default wedge, of the
60 deg blunt wedge and of the first wedge calibration elite are byte-identical before (5676b5c)
and after; two of them are pinned by sha256 in the new test file.

### The tips bench

`biogripper/sim/bench.py` `corner_model` and `_corner` (corner run of `tips.corner`): the cloth
strips ahead of x_k now ride on the crown body (so the cloth loads the neck), each strip's tangent
is read in its own body's frame, the body gap counts the shoulder band as body (as
`TipCornerScraperCAD.corner_gap(..., bend_deg)` does), and three metrics are added per tilt:
`neck_deg` (mean neck angle over the scored steps), `neck_min_deg` and `neck_on_stop_fraction`
(steps within 0.25 deg of the stop). `bench()` marks a lip whose neck does not fit on the bench
section invalid (see the archive section). The plane and textured runs read the profile and are
unchanged. A note under bench version 9 in `experiments/bricks/bench.yaml` records this; the
wedge and every other family are unchanged.

## The stiffness prior

`hardware/calibration/params.yaml` `joint_stiffness_law.tip_corner_scraper.factor`:
`{value: 1.0, source: default-law}`. The law: the neck as a beam clamped at both ends of the
keyhole,

k = factor x E w t^3 / (12 l)

with w = `lip_width_mm`, t = `neck_mm`, l = 1.6 mm (the keyhole diameter, `tips.NECK_KEY_MM`) and
E from `materials:` in the same file (TPU 95A 26 MPa, PETG 2,000 MPa, both `source: default`).

| Case | E (MPa) | w (mm) | t (mm) | k (N mm/rad) |
|---|---|---|---|---|
| TPU 95A, defaults | 26 | 16 | 1.2 | 26 x 16 x 1.728 / 19.2 = 37.4 |
| TPU 95A, `neck_mm` 0.8 | 26 | 16 | 0.8 | 11.1 |
| TPU 95A, `neck_mm` 2.0 | 26 | 16 | 2.0 | 173.3 |
| PETG, defaults | 2,000 | 16 | 1.2 | 2,880 |

This equals the template's own estimate (`neck_geometry(p)["k_nmm_per_rad"]`, from
`tips.CORNER_E_MPA`) while the factor is 1; the MJCF reads params.yaml, not the template. The
prior is uncalibrated: the modulus is a default, the clamped-beam length is the keyhole diameter
(the real neck is a curved web, thinnest at one point), and no part has been measured.

## What remains uncalibrated

- The factor: the `neck_bend` measurement of `hardware/calibration/coupons.yaml`
  `coupons.tip_corner_scraper` (free-side moment-angle slope on `csl_tpu_default`, `csl_tpu_neck08`,
  `csl_tpu_neck20` held out, `csl_petg_default`) fits it through `biogripper calibrate fit`.
- The stop angle: taken from the template's geometry (`theta_stop_deg`); the same measurement's
  slit-closing angle checks it. If it differs, the stop needs its own params.yaml key; today it has
  none.
- Damping (the family default) and the free-side bound (90 deg).
- The overload behaviour (PETG yield, TPU zero drift).

## Behaviour in simulation (bench section 10 mm, defaults, prior)

From `tests/mjcf/test_corner_scraper_lip_hinge.py` and the corner run:

| Load | Result |
|---|---|
| 1 N on the edge toward the dorsal side, tip fixed | the TPU crown bends 7.89 deg; moment 5.15 N mm, k x angle 5.15 N mm (the 2026-11-14 entry: about 1.3 N for 10 deg) |
| 5 N on the edge toward the stop (moment 23.3 N mm; a spring alone: about 36 deg) | the crown stops at 7.86 deg against `theta_stop_deg` 7.81 |
| 1 N dorsal, PETG | 0.10 deg |
| corner run, 5 N press, TPU, tilt 0 / 5 / 10 deg | crown on its stop in every scored step (7.84 deg); body gap 1.38 / 0.93 / 0.44 mm, equal to `corner_gap(p, tilt, bend)` within 0.01 mm; body touch at 5 and 10 deg |
| corner run, PETG, tilt 0 / 5 / 10 deg | neck 0.2 deg; body gap 1.98 / 1.58 / 1.18 mm (the wedge's 2.00 / 1.61 / 1.21) |

The press turning the TPU crown onto its stop is the 2026-11-14 entry's estimate (8.9 N mm press
moment against 5.0 N mm to reach the stop). On the stop the body comes within 1.0 mm of a wall at
the 5 and 10 deg rungs of the ladder, so those rungs score zero for every TPU lip at the defaults:
the entry's item 5 ("that is the geometry, not a model error").

## Archive re-run

`uv run --env-file ~/.config/biogripper/env biogripper bricks qd tip_corner_scraper --evals 2000
--seed 6001`, 16 CPU processes, 284 s. The genome is six-dimensional (`form` fixed at tooth,
`neck_mm` added). Same descriptors, bins and fitness weights as bench version 7.

| | Before: wedge, bench v7 (commit 3a4d117) | After: lip with hinge, bench v9 (this entry) |
|---|---|---|
| evaluations / invalid | 2,000 / 114 | 2,000 / 169 |
| elites (of 64 cells) | 12 | 14 |
| coverage | 0.1875 | 0.2188 |
| QD score | 7.3379 | 8.0914 |
| best fitness | 0.740 | 0.709 |
| cost reference (heaviest corner) | 8.71 g | 8.52 g |
| elites with body touch on the ladder | 1 of 12 | 12 of 14 |
| mean `corner_row_fraction` over the elites | 0.312 | 0.233 |

Files: `experiments/bricks/tip_corner_scraper/elites.yaml`, `archive.parquet`, `evals.csv`,
`heatmap.png`. The wedge archive stays in git (3a4d117 to 5676b5c).

Reading the numbers:

- The cost term is normalised by the heaviest corner of the box, which the keyhole lowers from
  8.71 to 8.52 g, so fitness and QD score are not strictly comparable across the two runs.
- 12 of the 14 elites touch a wall with the body at the 10 deg rung of the tilt ladder (that rung
  scores 0); the two that do not are the PETG elite [6, 0] (neck 0.14 deg) and the TPU elite
  [1, 2] with a 30 deg lip and the stiffest neck (2.0 mm). In the wedge archive only one elite
  touched. The search now favours lips that score high at 0 and 5 deg and give up the 10 deg rung.
- TPU elites sit at 3.9 to 5.4 deg on their necks at 0 deg tilt (longer lips than the default:
  less press moment about the neck), not on the stop; the default lip goes onto its 7.8 deg stop.
  Correction (2026-11-16 09:25, `2026-11-16-scraper-lip-tilt-wall-contact.md`): this is wrong. Their
  stops are 3.8 to 5.3 deg and all six TPU elites are on them.
- Calibration elites (three, the medoid held out by `coupons.expand`):
  e1 [0, 0] PETG, length 20.5, 60 deg, neck 1.58 mm, fitness 0.709, body touch at 10 deg;
  e2 [6, 0] PETG, length 30.0, 48 deg, neck 1.37 mm, 0.559, no touch;
  e3 [3, 1] TPU 95A, length 29.9, 51 deg, neck 1.19 mm, 0.559, body touch at 10 deg.
  With the lip in the archive, `coupons.expand` now builds them as coupons
  (`tip_corner_scraper_e1` to `e3`) instead of skipping them; the coupon-plate manifest and
  README (`hardware/calibration/coupon-plates/`) are stale for this brick until the next
  `coupons build` and `coupons tables` (not edited here).

A first run of the re-run (same seed, 2,000 evaluations) kept one elite whose neck does not fit
on the 10 mm bench section: the validator checks the tip on the bench design's 20 mm section,
the corner run builds it on the bench section, and a tooth without a neck took the rigid wedge
path. `bench()` now marks such a lip invalid ("no neck fits on the 10 mm bench section"); the
numbers above are from the run after that change (first run: 14 elites, coverage 0.2188, QD
8.1058, best 0.709, 144 invalid). The same section mismatch applies to the other `check()` terms
of this brick (body within 1.0 mm of a wall), which the corner run scores through body touch.

## Files

- `biogripper/compiler/mjcf/build_mjcf.py` (`CORNER_FREE_DEG`, `corner_neck`,
  `corner_tooth_meshes`, `_Builder.corner_tooth_tip`, the finger's exclude list),
  `biogripper/compiler/mjcf/calibration.py` (`corner_neck_stiffness`)
- `biogripper/sim/bench.py` (`corner_model`, `_corner`, the bench-section neck check in `bench`)
- `hardware/calibration/params.yaml` (`joint_stiffness_law.tip_corner_scraper`)
- `experiments/bricks/bench.yaml` (comment under version 9)
- `experiments/bricks/tip_corner_scraper/` (`archive.parquet`, `elites.yaml`, `evals.csv`,
  `heatmap.png`)
- `tests/mjcf/test_corner_scraper_lip_hinge.py` (new), `tests/sim/test_bench_corner_scraper.py`
  (archive test), `tests/cad/test_tip_corner_scraper.py` (coupon expectation after the re-run)
