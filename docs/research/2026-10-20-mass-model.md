# Mass model fitted to the slicer, the infill in the stiffness laws, the scoop bench

Sim-engineer, 2026-10-20, dispatched by the orchestrator at 10:10 after
`docs/decisions/2026-10-20-default-infill.md`. CPU only (at most 12 processes). Branch
`worktree-agent-ad1bffa7642b7dc3e`, not merged.

## 1. Mass model

### Data

Every sliced part on the machine: the 7 `build/**/slice.json` (coupon groups t1, t2, t3, hold;
first-finger-pla, first-finger-v2; the 2026-10-14 first-finger has no G-code left), 617 parts
with their per-part `.gcode.3mf`. Per part, from the 3MF as sliced
(`scripts/mass_model_fit.py gather`, table `experiments/mass-model/slicer-parts-2026-10-20.csv`):

- volume and surface area of the mesh in `3D/Objects/object_1.model`;
- the process values the part was sliced with: TPU 95A 320 parts (8 % gyroid, 3 walls,
  0.15 mm layers), PETG 165 and PLA 132 (15 %, 2 walls, 0.2 mm); top shell 1.0 mm (5 layers
  or `top_shell_thickness` 1.0), bottom 3 layers, for all;
- the target: plastic volume of the part's own G-code features (net extrusion per
  `; FEATURE:` block x 1.75 mm filament section), without Support, Brim, Prime tower and the
  custom start code.

Two findings on the slicer's per-part numbers. The reported `grams` exceed the G-code part plus
support by a near-constant 0.032 g per part (10th to 90th percentile 0.027 to 0.037 g; the
start code's purge), which is 12 % of a 0.27 g segment. The flag `support_estimated: true` is
set on all 617 parts, but 68 of them carry real support in the G-code (71.0 g in total; 4.3 g on
each dxl_wrist housing), which the reported grams include. The slicer's TPU density is
1.24 g/cm3 (Generic TPU), ours 1.21; the fit is done in volume.

### Model

`effective.fill_fraction(material, explicit, volume_mm3=V, area_mm2=A)`:

    wall  = (0.42 - h) + pi h / 4  +  (n - 1) [(0.45 - h) + pi h / 4]     (deposited, mm)
    shell = SHELL_SCALE x wall                     TPU 95A 0.971 mm, PLA and PETG 0.622 mm
    s     = min(1, A x shell / V)
    fill  = s + (1 - s) x min(1, INFILL_SCALE x infill)

n is the profile's `wall_loops` (an explicit `wall_loops` wins), h its `layer_height`
(`effective.profile_process`, materials.yaml overrides, else the H2D system process: 2 loops,
0.2 mm), 0.42 and 0.45 mm the outer and inner wall line widths of "0.20mm Standard @BBL H2D".
Fit by least squares on log(predicted / target) over the 617 parts:
`SHELL_SCALE = 0.794`, `INFILL_SCALE = 1.655` (the core carries the internal solid infill under
the skins and the bridges besides the sparse infill: 15 % and 4 % of all extrusion).

### Fit

Relative error of the predicted plastic volume against the G-code target
(`uv run python scripts/mass_model_fit.py fit`):

| | n | median | median abs | p90 abs | max abs |
|---|---|---|---|---|---|
| old rule (0.35 shell share) | 617 | -0.385 | 0.385 | 0.588 | 0.631 |
| shell-area model | 617 | +0.003 | 0.052 | 0.109 | 0.407 |
| TPU 95A old / new | 320 | -0.453 / +0.005 | 0.453 / 0.052 | 0.590 / 0.118 | 0.631 / 0.407 |
| PLA old / new | 132 | -0.303 / -0.055 | 0.306 / 0.062 | 0.484 / 0.109 | 0.553 / 0.217 |
| PETG old / new | 165 | -0.203 / +0.021 | 0.203 / 0.049 | 0.402 / 0.104 | 0.521 / 0.137 |
| new, 5-fold cross-validation | 617 | +0.002 | 0.052 | 0.109 | 0.407 |
| new, fitted on coupons only (0.794, 1.653), tested on the 30 finger parts | 30 | +0.009 | 0.044 | 0.103 | 0.158 |
| new against the reported grams (start purge, support included) | 617 | -0.043 | 0.067 | 0.157 | 0.440 |

By surface-to-volume ratio (median signed error, old -> new): A/V under 0.5/mm (n 116) -0.031 ->
+0.018; 0.5 to 1 (351) -0.385 -> -0.037; 1 to 1.5 (90) -0.484 -> +0.039; 1.5 to 2.5 (24)
-0.588 -> +0.024; above 2.5 (36) -0.589 -> +0.022. The old rule was right only for bulky parts.

Worst parts under the new model: pad_bristle_e2/e3 tips +0.41 and +0.39 (bristles thinner than
a wall line are dropped by the slicer, `detect_thin_wall` 0), the return strips of the vertebra
coupons and `ll_carrier__strip` +0.23 to +0.29 (2 mm flat strips: the top and bottom skins are
1.0 + 0.45 mm and the core prints at 8 %, where the area model saturates at solid), the 9 kg
mass hanger fixture -0.22, the two PLA root clamps +0.20. A split of the area by facet
orientation on the bed (sides x walls, up x top skin, down x bottom skin) improves PLA (p90 0.069)
and the strips but needs the bed orientation at compile time; it lowers the overall median
absolute error only from 0.052 to 0.041 (0.050 cross-validated), so it is not used.

Printed first finger (cfd08e0de7ef, the 13 TPU parts as sliced on 2026-10-15, slicer density):
G-code 16.12 g (reported 16.52 g), old rule 10.85 g, new 17.10 g. Per part, model at our density
against the slicer scaled to it: f0_seg00 3.07 g sliced, 2.75 old, 3.22 new; f0_seg05 0.75,
0.39, 0.81; f0_seg10 0.23, 0.09, 0.24; f0_tip 0.79, 0.46, 0.87. The return strip compiles to a
different part since the 2026-10-20 pin-layout change (2,792 mm3 against 1,857 mm3 sliced) and is
not comparable.

### Inputs and readers

The compiler provides the solid's `area` next to its `volume` (build123d `Part.area`, mm2), the
material and the design's explicit parameters (`infill_pct`, `wall_loops`). Readers:

- `assemble._mass` (part and BOM masses) and `coupons._rec`: the solid's area;
- the brick benches' `print_grams`: each piece's volume and area (`cad_part` now also returns
  `pieces_va`); the cost normaliser at 100 % infill is unchanged (solid);
- the validator's `segment_mass_g`: the box pitch x section with its box area
  (`effective.box_area_mm2`); first finger segments within -0.02 to +0.36 of the slicer (old
  -0.43 to +0.06); the box overestimates the small distal segments;
- the MJCF `_fill`: a prism of the box section (area per length 2 (w + h)); the brick's
  geometric `wall_mm` no longer stands for the print shell. Its effect is small (first finger
  segment bodies +1 to +6 %); the MJCF segment bodies stay 31 to 38 % under the compiled mass on
  f0_seg00 to f0_seg03 (f0_seg00 2.23 g against 3.22 g) because the box geoms are smaller than the
  solids, not because of the fill;
- `effective.MASS_RULE = "shell35"` (or `fill_fraction(..., rule="shell35")`, or no area) gives
  the old rule for comparison; the MJCF then also returns to its old wall_mm section.

The infill coefficient is identified from two infill values only (8 % TPU, 15 % PLA and PETG);
a part with an explicit 30 % or more is extrapolated. A coupon plate sliced at another infill
would close that.

## 2. Stiffness laws

Vertebra (`calibration.segment_stiffness`, params.yaml `joint_stiffness_law.vertebra`):
k = k0 E phi w t^3 / (12 p). Until today phi = 0.35 + 0.65 x `infill_pct` of the effective
parameters, i.e. the YAML default 15 % unless the genome set one: phi = 0.4475; k0 = 1.0
(`default-law`, not fitted) was defined against that phi. Now phi is the printed solid fraction
of the web of thickness t = `wall_mm`, the mass model on a plate (`effective.web_fill_fraction`,
area over volume 2 / t), at the infill the part prints at (explicit, else the profile's, through
the new `explicit` argument that `build_mjcf` and the coupon predictions pass). A TPU 95A web up
to 2 x 0.971 = 1.94 mm prints solid: phi = 1 at any infill (`wall_mm` range 0.8 to 3.0, default
1.2). k0 keeps its meaning (the factor on beam theory with the printed solid fraction, 1.0 until
the Task 18 fit). The old predictions equal the new law with k0 = 0.4475 / phi, 0.4475 for
every web up to 1.94 mm; at the profile's 8 % the old form would have given phi 0.402. The
default vertebra goes from 3.016 to 6.739 N mm/rad (x 2.235). The genome's `infill_pct` no longer
changes the vertebra joint below 1.94 mm, only its mass; in the old law it did (x 1.36 from 8 to
30 %), which the print does not support.

`b3_predicted` (`search/descriptors.py`): the section fill is `fill_fraction` on the box pitch x
section with the segment's explicit infill, instead of 0.35 + 0.65 x the YAML 15 %. The placeholder
constants (`_E_MPA`, `_JOINTED`, `_K_WRIST`) are unchanged; for the default vertebra box (10 x 18
x 20 mm) the fill goes from 0.4475 to 0.479. b3_predicted feeds the funnel's prediction and the
toy evaluator only.

### Do the archives change further

The elites of the six segment archives in this worktree (`experiments/bricks/`, as of f474ca5)
re-scored in one process under three states, nothing written
(`scripts/rescore_segment_elites.py`): head (f474ca5: 0.35 rule, old vertebra law), mass (new
mass model, old law), new (both).

| Family | elites | fitness change, mass vs head: mean (min, max) | new vs head | max d2 change | cells changed (new) |
|---|---|---|---|---|---|
| fin_ray | 31 | -0.030 (-0.083, +0.016) | same | 34.1 deg | 5 |
| flexure | 32 (1 invalid in both) | -0.028 (-0.072, +0.071) | same | 0.73 | 0 |
| jamming_string | 8 | +0.017 (-0.030, +0.216) | same | 0.20 | 0 |
| log_spiral | 15 | -0.018 (-0.087, -0.005) | same | 0.10 | 0 |
| vertebra | 22 | -0.016 (-0.130, +0.139), 2 cells | -0.069 (-0.383, +0.133) | 25.9 deg | 6 |
| rolling_contact | 4 | -0.027 (-0.078, -0.008) | same | 0.48 | 0 |

Yes: the vertebra archive changes again through the law (6 of 22 elites change cell), and
fin_ray through the mass (5 of 31; its curl d2 moves up to 34 deg for a mass change of a few
percent, the same sensitivity the default-infill entry saw). The other four keep every cell. The
segment re-run under way on main uses the old law and the 0.35 rule; vertebra and fin_ray need
one more run after this branch is merged. Tips and wrists move only by the cost term.

## 3. The scoop bench

### Diagnosis

The scoop scene is not the cloth grid: the M1 cloth is a rigid 2 mm sheet on a free joint with
a hinged 20 mm flap whose free edge is a 1 mm capsule lying on the table
(`bench.scoop_model`). The tip is pushed 14 mm in 700 steps (20 mm/s) while its carriage presses
down with at most `press_n` = 1 N, then lifted 10 mm. Reproduced with the 0.35 rule: SCOOPER
(protrusion 5, pad 4, length 24 mm) lifts at pad infill 10, 13 and 15 % and not at 8, 9, 11, 12.

Trace at 11 % (contacts of the flap every 50 steps, a scratch script on `_scoop`): the nail edge sits 0.23 mm above the
table and meets the capsule below its centre (contact normal -0.82 x, -0.57 z); the whole cloth
slides ahead (pushed 10.9 mm, resisted only by its 12 g on the table) and the edge stops 1 mm
behind the capsule's centre line with the flap raised 0.2 mm. During the lift the flap rides up
on the nail's slanted face to 4.5 mm and slides off. Where the edge ends -0.1 to +1.3 mm from the
centre line at the end of the push the flap stays on (lift 0.92 to 1.0). The end position
depends on the push dynamics, so a 0.25 g change of the pad (0.0025 N on a 1 N press) decides it.

Single-factor variants on the 7 infill values (0.35 rule):

| Variant | lift fraction at 8, 9, 10, 11, 12, 13, 15 % |
|---|---|
| bench (1 N, 20 mm/s, dt 1 ms) | 0, 0, 0.92, 0, 0, 1.00, 0.97 |
| timestep 0.5 ms | 0 at all |
| push at 10 mm/s | 0 at all |
| push at 40 mm/s | 1.00 at all but 13 % (0.97) |
| press 2 N | 1.00 at all |
| contact margin 0.5 mm | 0 at all (0.01 at 12 %) |
| press 0.5 / 1.5, 2, 3 N, at 20 and at 10 mm/s (8, 10, 12, 15 % only) | 0 / 1.00 at all |

So the bench sits on SCOOPER's press threshold, between 1.0 and 1.5 N: below it the edge rides
onto the capsule and pushes the cloth, above it the edge stays on the table and goes under. At
the threshold the outcome is decided by the dynamics of the push (speed, timestep), not by a
grid, a margin or a bistable contact in the static sense. Away from it, speed and timestep do
not matter.

### Robust measure

`bench._scoop_ladder`: the scoop run at each press of `press_ladder_n` from a fresh state (the
lift actuator's force limit set per rung), lift fraction = mean over the ladder, each rung
reported (`scoop_lift_at_<p>n`), the other numbers from the 1 N run. Without the key the bench
is unchanged (one run at `press_n`). Over 18 nearby geometries (protrusion 4, 5, 6; pad 3, 4, 5;
length 22, 26 mm) at pad infill 8, 12 and 15 %, new mass model:

| Measure | geometries whose lift fraction changes with infill | largest change |
|---|---|---|
| single 1 N, 20 mm/s (bench) | 9 of 18 | 1.00 |
| ladder 0.5, 1, 1.5, 2 N, 20 mm/s | 10 of 18 | 0.25 (one rung) |
| single 1 N, 10 mm/s | 1 of 18 | 0.01 |
| ladder 0.5, 1, 1.5, 2 N, 10 mm/s | 0 of 18 | 0 |

The ladder alone bounds a flip to one rung; the slower push removes it.
`tests/sim/test_bench.py::test_nail_scoop_robust_measure_does_not_flip_with_pad_infill` pins it
for SCOOPER (0, 0, 1, 1 on the rungs at 8, 10, 11 and 15 %).

### Candidate archive

`scripts/scoop_robust_candidate.py`, 2,000 evaluations, seed 6001, 12 processes, current code
(new mass model), into `experiments/bricks/_candidates/`:

| Archive | elites | coverage | QD | best | invalid | elites that lift | wall |
|---|---|---|---|---|---|---|---|
| stored `tip_nail_scoop/` (older code) | 16 | 0.250 | 10.62 | 0.975 | 363 | 5 of 16 | 64 s |
| `tip_nail_scoop-single-1n/` (bench as is) | 19 | 0.297 | 12.79 | 0.954 | 433 | 9 of 19 | 90 s |
| `tip_nail_scoop-robust/` (ladder, 10 mm/s) | 20 | 0.312 | 13.60 | 0.954 | 430 | 11 of 20 | 101 s |

The robust archive keeps every cell of the single-press run and adds (7, 0). In 17 of the 19
shared cells the fitness changes by -0.054 to +0.029 and the elite stays in the same region
(protrusion 4.1 to 5.5 mm, pad 1.5 to 2.4 mm in the lifting cells); none has identical
parameters (the runs diverge after the first differing score). Two cells move: (0, 3) 0.581 ->
0.933 and (1, 3) 0.595 -> 0.795, where the single-press run kept a non-lifting elite. The lifting
elites lift on all four rungs (lift fraction 1.00), so they are clear of the threshold.
Calibration coupons: (0, 1), (4, 1), (2, 1) in the single-press run; (1, 2), (4, 1), (0, 0) in the
robust one.

Proposed default for `experiments/bricks/bench.yaml` `tips.scoop`: `push_steps: 1400`
(10 mm/s) and `press_ladder_n: [0.5, 1.0, 1.5, 2.0]`, `press_n: 1.0` kept as the nominal run;
then the robust archive replaces `tip_nail_scoop/`. Not changed in bench.yaml here; the decision
is the orchestrator's.

## Files

`biogripper/grammar/effective.py` (model, `profile_process`, `wall_mm`, `shell_mm`,
`box_area_mm2`, `web_fill_fraction`), `biogripper/compiler/cad/{assemble,coupons}.py`,
`biogripper/grammar/validate.py`, `biogripper/compiler/mjcf/{build_mjcf,calibration}.py`,
`biogripper/search/descriptors.py`, `biogripper/sim/bench.py`, `hardware/calibration/params.yaml`
(comment only), `scripts/{mass_model_fit,rescore_segment_elites,scoop_robust_candidate}.py`,
`experiments/mass-model/slicer-parts-2026-10-20.csv`, `experiments/bricks/_candidates/`,
`tests/grammar/test_mass_model.py`, `tests/mjcf/test_calibration.py`, `tests/sim/test_bench.py`.
