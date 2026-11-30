# Sheet pad: mesh convergence, held rule, bending, press-then-pick (2026-10-20)

Sim-engineer, dispatched 2026-10-20 01:37 (night, CPU only, at most 12 processes, no GPU, no
Qwen). Follows `docs/research/2026-10-17-cloth-sheet.md` and the G1 list of
`docs/decisions/2026-10-16-wiping-loose-pad.md` (addendum 14:38: the draping sheet is the model
to converge on; mesh convergence, bending stiffness, a press-then-pick rule). Control
`ee87183ac012` (`tests/sim/data/rq85_pinch_control.json`, g* 0.1406), pairs S1 (tile) and S2
(bowl), poses 0 to 4, 375 trials. Data: `experiments/sim/2026-10-20-sheet-convergence/` (`E/`
below; file list and keys in `E/README.md`), script `scripts/sheet_convergence.py`. MuJoCo 3.15.0.
All protocol defaults are unchanged (`PAD_MODEL` "block", `PAD_FOLD` "eight", `PAD_SHEET_ELEM_M`
10 mm, Newton at 1 ms, the held-vertex rule, the close); everything below is an option.

## Short answer

No pair of successive spacings agrees per pose, for either fold, under any held rule, solver
setting or bending value tried: pass/fail and coverage within 0.1 agree in 0 to 4 of 10 poses for
every pair from 12.5 to 6.25 mm (fold in eight) and 10 to 5 mm (fold in four). Halving the
timestep on a fixed grid gives the same scatter (1 to 5 of 10), while a repeat run is
bit-identical (10 of 10): the per-pose outcome of a sheet wipe changes with any change of the
discretisation, so there is no finest converged pair to report. On top of the scatter there are
two mesh trends: folded in eight, the jaw tips reach the tile through the cloth more often on
finer grids (4 of 10 trials at 10 mm, 10 of 10 at 7.1 and 6.25 mm) and the mean coverage falls
from 0.74 to 0.45; folded in four, fewer cloths are lifted (7 of 10 at 10 mm, 2 of 10 at 5 mm).
The held-vertex rule is itself grid-dependent and, folded in four, marks 15 of 27 carried cloths
as lost; a weight-share rule removes that. Bending stiffness, CG and press-then-pick do not give
convergence. Proposals and costs in sections 5 and 6.

## 1. Convergence study

Pass = protocol success (coverage >= 0.9, peak < 20 N, held). "Agree" = same pass/fail and coverage
within 0.1 on the same pose, out of 10 (S1 and S2, 5 poses), protocol rules unless stated
(`scripts/sheet_convergence.py converge`, `summary`).

Fold in eight (50 x 100 x 5.6 mm; 5 mm is not possible, MuJoCo needs the spacing above the 5.6 mm
vertex diameter):

| Spacing | Grid | Held (vertex / mass rule) | Successes | Mean coverage (protocol / pressure threshold) | Peak N, min-max | Peaks >= 20 N | Tips on fixture | s per S1 trial, mean (max) | Agree with next finer |
|---|---|---|---|---|---|---|---|---|---|
| 12.5 mm | 5 x 9 | 9 / 10 | 1 | 0.77 / 0.72 | 13.8-31.0 | 7 | 5 | 29 (34) | 2/10 |
| 10 mm | 6 x 11 | 10 / 10 | 3 | 0.74 / 0.73 | 13.6-27.3 | 2 | 4 | 48 (56) | 3/10 |
| 8.3 mm | 7 x 13 | 10 / 10 | 1 | 0.71 / 0.78 | 12.5-24.4 | 4 | 8 | 69 (98) | 1/10 |
| 7.1 mm | 8 x 15 | 10 / 10 | 1 | 0.69 / 0.79 | 12.1-33.3 | 4 | 10 | 106 (119) | 1/10 |
| 6.25 mm | 9 x 17 | 10 / 10 | 0 | 0.45 / 0.56 | 13.7-21.6 | 4 | 10 | 126 (150) | - |

Files: `E/mesh8.jsonl`, `E/mesh8_rep.jsonl` (repeat, identical in every field of the result),
`E/mesh8_fine.jsonl`; times from `E/cost.jsonl` (no recorder; S2 trials are 9 to 12 % cheaper,
`E/mesh8.jsonl`). "Tips on fixture": trials in which the gripper itself pushes on the tile or bowl
with more than 1 N from the descent on (`diag.peak_grip_env_n`, `E/mesh8_rep.jsonl`,
`E/mesh8_fine.jsonl`). Non-successive pairs do no better: 10 against 7.1 mm 1 of 10, 10 against
6.25 mm 0 of 10.

Fold in four (100 x 100 x 2.8 mm):

| Spacing | Grid | Held (vertex / mass rule) | Successes (protocol / mass rule) | Mean coverage | Peak N, min-max | s per trial with recorder, mean (max) | Agree with next finer (protocol / mass rule) |
|---|---|---|---|---|---|---|---|
| 10 mm | 11 x 11 | 4 / 7 | 3 / 4 | 0.59 | 10.7-21.6 | 96 (137) | 3/10 / 3/10 |
| 8.3 mm | 13 x 13 | 2 / 9 | 2 / 5 | 0.83 | 11.7-20.8 | 192 (241) | 0/10 / 3/10 |
| 7.1 mm | 15 x 15 | 4 / 6 | 4 / 6 | 0.59 | 12.2-27.2 | 247 (416) | 3/10 / 4/10 |
| 6.25 mm | 17 x 17 | 0 / 3 | 0 / 2 | 0.49 | 12.1-22.1 | 289 (506) | 3/10 / 4/10 |
| 5 mm | 21 x 21 | 2 / 2 | 1 / 1 | 0.30 | 12.0-27.2 | 617 (1,200) | - |

Files: `E/mesh4.jsonl`, `E/mesh4_fine.jsonl`, `E/mesh4_5.jsonl`, `E/wad4.jsonl` (10 mm S1 repeat,
identical). The recorder adds about 12 % (fold eight 10 mm S1: 53.6 s with, 47.6 s without).

Solver settings (fold eight, `E/solver8.jsonl`, `E/solver8_more.jsonl`):

| Setting | 12.5 mm | 10 mm | 8.3 mm | 7.1 mm |
|---|---|---|---|---|
| Newton, 1 ms (protocol): successes, mean coverage | 1, 0.77 | 3, 0.74 | 1, 0.71 | 1, 0.69 |
| Newton, 2 substeps of 0.5 ms: successes, mean coverage | 2, 0.77 | 3, 0.82 | 1, 0.70 | 1, 0.62 |
| Agreement, 1 ms against 0.5 ms on the same grid | 1/10 | 1/10 | 5/10 | 3/10 |
| CG, default 100 iterations | - | diverges, 0 of 10 held | - | diverges, 0 of 10 held |

- Newton at 1 ms: none of the 203 trials without bending raises a MuJoCo warning; the largest
  solver iteration count of a step over all 283 Newton trials with the recorder is 12 to 28 (limit
  100). There was nothing to raise iterations for, so the third setting is the halved timestep
  (`sim_opt` "substeps": two MuJoCo steps per protocol step, so every protocol timing, filter and
  controller keeps its 1 ms period). With bending D = 1e-2 N m at 7.1 mm all 10 trials raise
  `mjWARN_INERTIA`.
- CG, which halves the step cost at rest (`docs/research/2026-10-17-cloth-sheet.md`), diverges in
  the lift on S1 (`mjWARN_BADQACC`, peaks up to 397,868 N) and stops every S2 trial at the start
  with "mj_stackAlloc: out of memory". It is not usable for the sheet.
- The 1 ms against 0.5 ms agreement (1 to 5 of 10) is no better than between spacings; the mean
  coverage moves 0.00 to 0.08 between the two timesteps.

Finest pair that agrees: none. Every planned spacing ran (fold eight to 6.25 mm, fold four to 5 mm).

## 2. Physics behind the disagreement

Per trial the recorder logs the held set, the share of the cloth's weight the gripper carries at
the end of each phase, the extent of the cloth in the hand, the cloth-on-tile contacts during the
raster and the split of the peak force (`E/README.md`).

- Grasp, lift and carry, fold in eight: no flip. In all 50 trials (12.5 to 6.25 mm) the gripper
  carries 0.71 to 1.00 of the cloth's weight at the end of the final raise; no cloth is dropped.
- Grasp and lift, fold in four: drops (weight share under 0.5 at the end, every one lost in the
  lift) are 3, 1, 4, 7 and 8 of 10 at 10, 8.3, 7.1, 6.25 and 5 mm, and not on the same poses: S1
  pose 0 is dropped at 10 mm and carried at 8.3 mm, S1 pose 1 the other way round. The jaws close
  on the cloth's top (it is wider than they open) and the finer grids slide out of them more often.
- Raster, both folds: this is where the outcome flips for the cloths that are carried. The cloth
  hangs gathered under the jaws (fold eight, 10 mm, end of carry: 28 x 44 x 53 mm mean in the
  flange frame, 15 to 36 mm along flange x), and whether its face or the jaw tips meet the tile
  decides the coverage: with the tips on the tile the mean coverage is 0.42 to 0.69 per spacing,
  without 0.92 to 0.95 (fold eight, `E/mesh8_rep.jsonl`, `E/mesh8_fine.jsonl`). The share of
  trials with the tips on the fixture rises with refinement: 5, 4, 8, 10 and 10 of 10 from 12.5 to
  6.25 mm. Without bending stiffness the smallest fold the sheet can form is set by its grid, so a
  finer grid lets the cloth gather tighter between the jaws and leaves the tips bare. This is a
  trend, not noise, and it is why the 6.25 mm mean falls to 0.45. Of the poses that disagree
  between 10 and 8.3 mm, 5 of 7 change from cloth-only to tips-on-tile contact.
- Coverage threshold: a pad contact counts for coverage only above 0.05 N. The median
  cloth-on-tile contact force during the raster is 0.15 and 0.20 N at 12.5 and 10 mm and 0.043,
  0.027 and 0.016 N at 8.3, 7.1 and 6.25 mm (`diag.raster_fn_median`), so on finer grids the
  threshold drops contacts that carry the same pressure. A pressure threshold (0.05 N per 1 cm2 of
  vertex area) moves the 8.3 and 7.1 mm means from 0.71 and 0.69 to 0.78 and 0.79, back to the
  12.5 and 10 mm values (0.72, 0.73), and 6.25 mm from 0.45 to 0.56. It removes the threshold's
  own grid dependence; it does not change the per-pose agreement.
- Peak force: over 20 N in 2 to 7 of 10 trials per spacing. At 12.5 and 10 mm the cloth alone is
  over 20 N in 6 of the 9 (the cloth pressed on the fixture); from 8.3 to 6.25 mm neither the
  cloth nor the tips alone is over 20 N in 9 of the 12, their sum is.
- The held-vertex rule. The protocol tracks the mean of the vertices within 8 mm of a gripper
  contact at the end of the close and calls the cloth lost when that point moves 2 cm in the hand.
  That set is 20 % of the cloth's vertices at 12.5 mm, 29 % at 10 mm, 28 % at 8.3 mm, 48 % at
  7.1 mm and 53 % at 6.25 mm (fold eight), so the rule tracks a different part of the cloth on each
  grid. Fold eight: it agrees with the weight share in 49 of 50 trials (12.5 mm S2 pose 3: drift
  22.6 mm in the raster, weight share 0.84 at the end). Fold four: the held vertices drift 19 to
  50 mm while the 100 mm cloth gathers in the lift, so the rule calls 15 of the 27 carried cloths
  lost (10 to 5 mm; held 12 by the vertex rule, 27 by weight), 7 of 9 at 8.3 mm. On the fold in four
  the vertex rule flips with the vertex count, not with the physics.

Proposed mesh-independent held rule, implemented as `protocol.PAD_HELD_RULE` "mass" (option): held
when the gripper carries at least half the cloth's weight (vertical part of the full
gripper-on-cloth contact force, friction included, `backend.force_vector_full`), averaged over the
last 0.2 s of the final 3 cm raise, when the cloth hangs clear of the surface. Every wipe trial now
reports this share as `pad_support` (the block reads 1.00, `E/cost.jsonl`). Tested on every trial
above (the "mass rule" columns): it removes the false losses but not the per-pose disagreement
(fold four, successive pairs: 3, 3, 4 and 4 of 10 agree). Limit: after a protective stop the cloth
may still touch the surface during the raise, and the share then reads low (fold eight, D = 1e-3:
7 of 10 by weight, 10 of 10 by vertices). A contact-area rule was not tried; the area of a flex
contact patch is itself a vertex count.

## 3. Bending stiffness

No sourced value for the bending stiffness of a microfibre cloth was found (this dispatch had no
web access and no scouting worker; the 2026-10-17 report found none either). Option
`tasks.PAD_SHEET_BEND_NM` / `obj["pad_bend_nm"]`: the flexural rigidity D of the folded pad in
N m, given to MuJoCo's 2D flex bending (`elastic2d="bend"`) through the Young's modulus that yields
D on the sheet's grid. MuJoCo's discrete bending gives 0.26 (12.5 mm) to 0.34 (5 mm) times the
plate value E t^3 / (12 (1 - nu^2)) on a cantilever strip under its own weight (`E/bend-cal.json`),
so the modulus is corrected per spacing (`tasks.SHEET_BEND_RATIO`;
`tests/sim/test_sheet_options.py` checks the droop within 10 %). An elastic flex switches the scene
to the `discrete` integrator (MuJoCo 3.15 refuses flex elasticity under implicitfast), so the
bending rows also change the integrator.

Sweep: D = 1e-4, 1e-3, 1e-2 N m, a bending length c = (D / w)^(1/3) of 1.6, 3.5 and 7.5 cm for the
fold in eight (weight per area w = 23.5 N/m2) and 2.0, 4.4 and 9.5 cm for the fold in four. If the
layers of the fold bend independently, c of the pad equals c of one layer, so the sweep runs from
a soft fabric (1.6 cm) to a card (7.5 cm). The value stays an assumption until the wiping coupon
(Task 18) measures c on the lab cloth, one layer and folded in eight, with the fabric cantilever
test (ASTM D1388), which needs a ruler and minutes.

Fold in eight (`E/bend8.jsonl`, `E/bend8_more.jsonl`, `E/bend8_dt.jsonl`):

| D, N m | Spacing | Held (mass rule) | Successes | Mean coverage | Peaks >= 20 N | Protective stops (S2) | Agree with next finer |
|---|---|---|---|---|---|---|---|
| none | 12.5 / 10 / 8.3 / 7.1 mm | 10 / 10 / 10 / 10 | 1 / 3 / 1 / 1 | 0.77 / 0.74 / 0.71 / 0.69 | 7 / 2 / 4 / 4 | 0 | 2, 3, 1 of 10 |
| 1e-4 | 12.5 / 10 / 8.3 / 7.1 mm | 10 / 10 / 10 / 10 | 0 / 1 / 0 / 2 | 0.51 / 0.51 / 0.46 / 0.57 | 8 / 7 / 9 / 4 | 0 | 4, 3, 4 of 10 |
| 1e-3 | 10 / 7.1 mm | 7 / 8 | 1 / 0 | 0.54 / 0.43 | 8 / 10 | 5 / 4 | 3 of 10 |
| 1e-2 | 10 / 7.1 mm | 8 / 10 | 1 / 2 | 0.56 / 0.74 | 7 / 6 | 2 / 1 | 3 of 10 |

With D = 1e-4 at 10 mm, 1 ms against 0.5 ms agree in 5 of 10 (without bending 1 of 10).

Fold in four, 10 mm (`E/bend4.jsonl`, `E/wad4.jsonl`, `E/mesh4.jsonl`):

| D, N m | Held (mass rule) | Successes | Mean coverage | Peaks >= 20 N | Cloth in the hand at the end of the carry (flange frame, mean) |
|---|---|---|---|---|---|
| none | 7 | 3 | 0.59 | 1 | 45 x 65 x 57 mm (36 to 54 by 34 to 89 mm; S1, 3 carried) |
| 1e-4 | 3 | 1 | 0.37 | 6 | 29 x 110 x 58 mm (101 to 114 mm across; 3 carried) |
| 1e-3 | 0 | 0 | 0.00 | 7 | never lifted |

- Convergence: D = 1e-4 raises the agreement between successive spacings from 1 to 3 of 10 to 3 to
  4 of 10, and between timesteps from 1 to 5 of 10, but at a mean coverage of 0.46 to 0.57 against
  0.69 to 0.77 and with more peaks over 20 N. D = 1e-3 and 1e-2 agree in 3 of 10 and stop 1 to 5 of
  the 5 bowl trials over 60 N: the stiffer cloth stands out of the hand and is driven into the
  bowl on the descent.
- Rope-like collapse (Raman, fold four): without bending the carried 100 mm cloth is a gathered wad
  of 45 x 65 x 57 mm. With D = 1e-4 it stays 101 to 114 mm across, folded once over the jaws, the
  broad fold Raman described; but the jaws lift it in 3 of 10 trials against 7 of 10 without
  bending, and with D = 1e-3 it slides out of the jaws in the lift in 10 of 10.

## 4. Press-then-pick

Option `protocol.PAD_GRASP` / `obj["pad_grasp"]` = {"rule": "press", "depth_m": d}: the hand ignores
the cloth's footprint, aims the lowest finger point at the cloth top minus d (not below the table),
the descent guard counts the table and fixture (1 N) and the cloth only above `PRESS_MAX_N` =
10 N, and the hand holds that depth while closing (yielding to the table as before). S1, 10 mm,
5 poses (`E/press.jsonl`; the close from `E/mesh4.jsonl` and `E/mesh8.jsonl`):

| Fold | Grasp | Held (vertex / mass rule) | Successes (protocol / mass rule) | Mean coverage | Peak N, min-max |
|---|---|---|---|---|---|
| four | close (protocol) | 2 / 3 | 1 / 2 | 0.59 | 12.1-19.4 |
| four | press 1.4 mm (half the thickness) | 3 / 3 | 0 / 0 | 0.49 | 13.5-27.1 |
| four | press 2.8 mm (the thickness) | 0 / 3 | 0 / 3 | 0.67 | 11.7-23.4 |
| eight | close (protocol) | 5 / 5 | 1 / 1 | 0.72 | 14.5-26.3 |
| eight | press 2.8 mm | 5 / 5 | 1 / 1 | 0.58 | 17.5-28.4 |
| eight | press 5.6 mm (the thickness) | 5 / 5 | 0 / 0 | 0.66 | 16.9-34.7 |

Folded in four, pressing lifts the cloth as often as the close (3 of 5 by weight), on other poses
(press 1.4 mm drops poses 1 and 4, press 2.8 mm poses 1 and 2, the close poses 0 and 3). With
2.8 mm the three carried cloths reach coverage 0.91 to 1.00 under 20 N, 3 successes under the mass
rule against 2 for the close; with 5 poses and the scatter of section 1 that is no evidence either
way. Folded in eight the jaws straddle the 50 mm side, so pressing only changes the height of the
pinch, and the coverage falls. Francis's remark (a pressed cloth can usually be picked up) is not
reproduced by this sheet model; holding the pressed fold in place may need bending measured on the
real cloth or self-collision of the layers, both open.

## 5. Proposals (for the experiment-registrar; none adopted)

1. Spacing: 10 mm stays. No spacing converges per pose; 12.5 mm has 7 of 10 peaks over 20 N against
   2 of 10; the finer grids cost 1.4 to 2.6 times as much and move the mean coverage down (tips on
   the tile, fold eight) or the picks down (fold four). A sheet trial is reported as one draw of a
   discretisation-sensitive outcome, never as a converged value.
2. Solver: Newton at 1 ms stays. CG diverges; the halved timestep costs 1.5 times and converges
   nothing.
3. Held rule and coverage threshold: for the sheet, "mass" (at least half the cloth's weight carried
   at the end of the final raise) replaces the 8 mm held-vertex rule, and the coverage threshold
   becomes a pressure (0.05 N per 1 cm2 of vertex area) instead of 0.05 N per contact. Both remove
   a grid dependence of the rule; neither makes the trial converge.
4. Bending: none in the protocol until the wiping coupon measures the cloth's bending length; with
   that value, re-run sections 1 and 3 (about 40 min on 12 processes).
5. Grasp: the close stays; press-then-pick shows no gain on 5 poses.
6. Question 7 (`experiments/prereg/prereg-v1-draft.md`, section 16): for one design the mean surface
   coverage over S1 and S2 (10 trials) on the sheet moves 0.69 to 0.77 between 12.5 and 7.1 mm,
   falls to 0.45 at 6.25 mm, and moves up to 0.08 with the timestep; the standard error of a 10-trial
   mean is 0.07 to 0.12 (per-trial standard deviation 0.21 to 0.39). Folded in eight the sheet gives
   1 to 3 successes in 10 at the grids up to 7.1 mm, the block 5 of 5 on S1 (`E/cost.jsonl`) and 8 of
   10 on S1 and S2 (2026-10-17). Differences between designs below about 0.1 in mean surface coverage
   are not resolved by the sheet, and the sheet's level depends on the grid. Which ranking selects
   when block and sheet disagree stays with Francis; these numbers say that a sheet re-ranking of the
   shortlist would rank on a quantity with a grid-dependent level and a per-design resolution of
   about 0.1. If the sheet is used at the shortlist anyway, run each surface trial on the grids 12.5,
   10 and 8.3 mm and average (the three grids whose means agree within 0.06), at the cost below.

## 6. Cost per candidate

S1 trial CPU without the recorder (`E/cost.jsonl`, 5 poses, one core each): block 14 s, sheet 29,
48, 69, 106 and 126 s at 12.5, 10, 8.3, 7.1 and 6.25 mm; S2 trials are 9 to 12 % cheaper and S3 and
S4 (not run with the sheet) are assumed to cost as S1. A candidate's other 40 trials (instrument
and media) cost 133 s for the control (`experiments/sim/2026-10-17-pad-size/full-four-ee87183ac012.json`).
CPU per candidate = 20 surface trials + 133 s; wall on 12 processes = CPU / 12, at least the longest
trial (sheet at 10 mm: 66 s).

| Pad model | CPU per candidate | Shortlist, 6 designs | 10 rounds x 10 candidates | Agent, blind and MAP-Elites arms (300) | Library run (2,000) |
|---|---|---|---|---|---|
| block | 413 s | 3.4 min | 1.0 h | 2.9 h | 19 h |
| sheet 12.5 mm | 713 s | 5.9 min | 1.7 h | 5.0 h | 33 h |
| sheet 10 mm | 1,093 s | 9.1 min | 2.5 h | 7.6 h | 51 h |
| sheet 7.1 mm | 2,253 s | 19 min | 5.2 h | 15.6 h | 104 h |
| sheet 6.25 mm | 2,653 s | 22 min | 6.1 h | 18.4 h | 123 h |
| sheet, mean of 12.5, 10 and 8.3 mm | 3,053 s | 25 min | 7.1 h | 21.2 h | 141 h |

All on 12 processes; on 16 the times scale by 0.75. The fold in four costs about twice the fold in
eight per trial at the same spacing.

## Not run

Every planned set ran. Not tried: self-collision of the folded layers (a model change; four to
eight times the vertices, 2026-10-17 estimate), a contact-area held rule (section 2), the fixture
design `a460bbd39fbb` (it does not touch the sheet, 2026-10-17), bending on fold four below 10 mm.

## Reproduce

```
uv run python scripts/sheet_convergence.py run --set <name> --jobs 12   # names in E/README.md
uv run python scripts/sheet_convergence.py summary | converge | bend-cal
```
Tests: `tests/sim/test_sheet_options.py` (defaults unchanged, option validation, the bending
calibration on a cantilever, `sim_opt` solver and substeps, the full contact force, the flex mass of
block and sheet, one press-grasp trial under the mass rule).
