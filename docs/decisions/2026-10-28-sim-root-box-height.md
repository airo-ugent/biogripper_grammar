# 2026-10-28: the MJCF `finger_root` box takes the section of the printed root

Bricks: `finger_root` (its MJCF box, not its template) on every finger; the section follows the
first segment (`flexure`, `dxl_joint`, `fin_ray`, `log_spiral`, `vertebra`, `rolling_contact`,
`jamming_string`) as in the 2026-10-27 table. No template, YAML, bench.yaml, archive or b2 change.
Written by the sim-engineer (Opus) on the orchestrator's dispatch of 2026-10-28 (open point 3 of
`docs/decisions/2026-10-27-root-height-built-section.md`), branch `sim-root-height` from main
7143442, started 2026-10-28 09:04 CET, no Qwen.

## What read what

`build_mjcf._Builder.finger` built the root as a box of `base_w_mm` x `base_w_mm` x `base_h_mm`
(18 x 18 x 20 mm at the defaults) and gave it the box estimate's mass (density x `_fill` of the
18 x 18 section) unless `part_masses` carried the compiled root. It did not read `seg_h`.

Since this entry `build_mjcf.root_section(f, reg)` returns `FingerRootCAD.dims` on the
compiler's root context (`with_context(root, {"seg_height_mm": finger_context["seg_h"]})`, as
`assemble.compile_design` and `effective.brick_contexts` build it). `seg_h` is
`first_segment_height_mm` (`proximal_section_mm`, 20 mm `ROOT_DEFAULT_H` without one), and the
template applies its floors. So the MJCF box is the same box the CAD root is cut from:

- local x (ventral +x to dorsal -x, the axis the segments' `seg_dims` height uses): the
  section height, max(`seg_h`, `ROOT_MIN_H_MM` 12 mm);
- local y (the hinge axis, +y): the width, max(`base_w_mm`, `ROOT_MIN_W_MM` 17.6 mm);
- local z (distal): the length, `base_h_mm`, as before.

The box mass follows the new section through `_fill(root_w, root_h)`. With `part_masses` the
body keeps the compiled root's mass, as before. No helper was added to `effective.py`.

Two deviations from the dispatch:

1. The width is `base_w_mm`, not the first segment's proximal width. The dispatch asked for "the
   values the CAD root uses", and the CAD root is `base_w_mm` wide whatever the segment.
   Taking the segment width would make an XL330 root 29.8 mm wide in simulation and 18 mm
   printed.
2. The root sites stay where they were. `f{i}_s_root` (flexor) was already at segment 0's arm,
   `H0 / 2 - offset_mm`, and `f{i}_r_root` (tension strip) at `-(H0 / 2 + t / 2)`, with H0 the
   first segment's built height. Both lie on the new root faces wherever the root height equals
   H0, which is every case except the 12 mm floor. At the floor, moving them to the raised root
   face would add a step at joint 0 that the printed chain does not have:
   `FingerRootCAD.pin_holes` puts root and segments on one flexion face, so the channel runs
   straight. On the segment bench that step would change the joint-0 flexor moment arm from
   1.00 to 1.53 mm (jamming_string, 8 mm beads) and from 1.725 to 2.10 mm (9.45 mm flexure). The
   reel slide of a strip flexor stays under `s_root`.

## Per family (defaults, root `base_w_mm` 18, `base_h_mm` 20, PETG)

Box estimate = `build_mjcf` without `part_masses`; CAD = `assemble._mass` on the built
`FingerRootCAD` solid (the compiled root, without inserts), the 2026-10-27 table.

| First segment | Root section, main (H x W, mm) | Now | Box mass, main (g) | Now (g) | CAD (g) | Now against CAD |
|---|---|---|---|---|---|---|
| `flexure` 16 | 18 x 18 | 16 x 18 | 2.90 | 2.62 | 3.17 | -17.1 % |
| `flexure` under 12, `jamming_string` 8 | 18 x 18 | 12 x 18 | 2.90 | 2.08 | 2.53 | -17.9 % |
| `log_spiral` 18 | 18 x 18 | 18 x 18 | 2.90 | 2.90 | 3.48 | -16.8 % |
| `vertebra` 20 | 18 x 18 | 20 x 18 | 2.90 | 3.17 | 3.80 | -16.5 % |
| `fin_ray` 25 | 18 x 18 | 25 x 18 | 2.90 | 3.86 | 4.60 | -16.0 % |
| `dxl_joint` XL330 or XC330 38.9 | 18 x 18 | 38.9 x 18 | 2.90 | 5.77 | 6.80 | -15.2 % |
| `dxl_joint` XM430 51.4 | 18 x 18 | 51.4 x 18 | 2.90 | 7.48 | 8.78 | -14.8 % |
| `rolling_contact` 16 | 18 x 18 | 16 x 18 | 2.90 | 2.62 | 3.17 | -17.1 % |

On main the box estimate was -67.0 % (XM430) to +14.7 % (12 mm floor) off the CAD root. Now it
is 14.8 to 17.9 % under it at every height. The remaining gap is the fill model. The box has
no screw bores, counterbores, pin hole or channel, and the CAD mass counts their walls as shell
(`fill_fraction` from the solid's area).

## Identity

`build_mjcf` (no arm, so the vendored UR5e is not involved) of the 9 `tests/fixtures/*.json`
designs on main 7143442 and on the branch, in two modes: box masses, and compiled masses
(`compile_masses` of one `compile_design` per fixture, shared by both runs). Compared tag by tag
(`difflib` over the XML tags, then attribute by attribute):

- All 9 designs change, and every one of the 21 finger roots changes. The only tags that differ
  are `f{i}_root_geom`. Its `size` differs in both modes, and its `density` in the box mode. Tag
  counts are equal (180 to 563 per design). No body, site, joint, tendon, actuator, segment, tip,
  hub, wrist or mount tag differs; `f{i}_s_root` and `f{i}_r_root` are unchanged.
- The MJCF root box (H, W, L) equals the bounding box of the compiled root STL for all 21 roots.

| Fixture (fingers) | First segment | Section, main (mm) | Now (mm) | Box mass, main (g) | Now (g) | Compiled (g, both) |
|---|---|---|---|---|---|---|
| `corner_scraper_finger` (2) | flexure 16 | 18 x 18 | 16 x 18 | 2.90 | 2.62 | 3.77 |
| `blind_long_return_strip` f0 | fin_ray, base 20.03 | 19 x 19 | 20.03 x 19 | 3.82 | 3.97 | 5.26 |
| `blind_long_return_strip` f1 | flexure 7.4 (floor) | 20 x 20 | 12 x 20 | 5.09 | 3.33 | 3.71 |
| `blind_long_return_strip` f2 | log_spiral 21.96 | 18 x 18 | 21.96 x 18 | 2.28 | 2.63 | 3.79 |
| `core_finger`, `microspine_finger`, `tread_finger`, `buckle_ring_wrist` (2 each) | vertebra 14 | 18 x 18 | 14 x 18 | 2.83 | 2.29 | 2.78 |
| `first_finger_cfd08e0de7ef` (3) | vertebra 24.5 | 18 x 18 | 24.5 x 18 | 2.83 | 3.70 | 4.41 |
| `vertebral_3finger` (3) | vertebra 24.5 | 18 x 18 | 24.5 x 18 | 2.90 | 3.79 | 4.52 |
| `rolling_contact_finger` f0 | vertebra 16 | 18 x 18 | 16 x 18 | 2.83 | 2.56 | 3.09 |
| `rolling_contact_finger` f1 | vertebra 18 | 18 x 18 | 18 x 18 | 2.83 | 2.83 | 3.40 |

(PLA roots for the fixtures that set `material: pla`; the compiled masses include each root's
two brass inserts from the BOM. `rolling_contact_finger` f1 keeps its numbers: its 18 mm root
was 18 x 18 before.)

## The bench root

The bench goes through the same path. `segment_model` and `wrist_model` call `build_mjcf`, so
the bench root takes the new section. The tips benches (`tip_model`, the scoop and corner scenes)
build their own scenes without a finger root. bench.yaml has `body_mass: box`, so its
mass is the box estimate in the table. `segment_model` reads `f0_root_geom` size[2] for
`base_h`, which is still the length (z). Nothing in the bench builds its own root.

Would the archive scores move? Every elite of the 23 archives (335) was evaluated with
`bench()` on main and on the branch. No archive was written or re-run.

| Families | Elites | Changed | Max abs. fitness change | Mean abs. | Cell changes |
|---|---|---|---|---|---|
| pads and tips (10 families) | 164 | 0 | 0 | 0 | 0 |
| `fin_ray` | 28 | 26 | 0.249 | 0.018 | 2 |
| `vertebra` | 21 | 21 | 0.147 | 0.023 | 0 |
| `flexure` | 33 | 33 | 0.016 | 0.0005 | 0 |
| `rolling_contact` | 4 | 4 | 0.009 | 0.006 | 0 |
| `jamming_string` | 8 | 8 | 0.003 | 0.001 | 0 |
| `log_spiral` | 15 | 13 | 0.0004 | < 0.0001 | 0 |
| `dxl_joint` | 19 | 4 | 0.00002 | < 0.0001 | 0 |
| `wrist`, `dxl_wrist`, `wrist_buckle_ring`, `wrist_cross_flexure`, `wrist_waterbomb` | 43 | 42 | 0.0003 | 0.0001 | 0 |

The wrist changes are physical: the finger root rides on the wrist under gravity and its mass
changes (wrist bench: MIN_SEGMENT vertebra 6 mm, so the root is 12 mm high instead of 18).
Descriptors move by up to 5.1 % (`wrist_buckle_ring`) and 3.1 % (`wrist_cross_flexure`), with
no cell change.

The segment changes are not physical. On the segment bench the root is fixed, has no degree of
freedom and touches nothing: across the grasp run of `vertebra` elite 12, every contact is
between `bench_cyl` and a segment or the tip. Three checks show the bench is ill-conditioned:

- A root height change of 1e-7 m (18 to 18.0001 mm) moves `fin_ray` elite 22 from fitness
  0.678 to 0.486 (enclosing force 33.3 to 19.5 N) and `vertebra` elite 12 from 0.746 to 0.760.
- The same numbers come out with the root geom taken out of collision (`contype` and
  `conaffinity` 0).
- Between the two models, only the root's own body arrays and these dof arrays differ:
  `dof_M0` by 1.4e-20, `dof_invweight0` by 7.6e-10 and `actuator_acc0` by 1.7e-10. These are
  rounding effects of the composite-inertia pass.

So the grasp run amplifies floating-point differences into fitness changes of up to 0.25. Any
change to the model shows this sensitivity, not only this one (open point 2). The calibration
coupons affected: `fin_ray` eval 569 from 0.7914 to 0.7097 (the archive's best `fin_ray` becomes
another elite at 0.7608), `flexure` eval 1690 from 0.6469 to 0.6627, `vertebra` eval 1767 from
0.7778 to 0.7818 and eval 1942 from 0.7516 to 0.7473, `rolling_contact` eval 1243 from 0.9726 to
0.9636, eval 1493 from 0.9571 to 0.9663 and eval 1267 from 0.9683 to 0.9720. All other coupons
move by 0.003 or less.

## Protocol scenes

The task protocol (`sim/protocol.py`) builds the same root box as a collision geom, so its
results move where a root touches the object. On the 2F-85 pinch control
(`tests/sim/data/rq85_pinch_control.json`) the roots carry one 17.1 mm vertebra per finger. The
root boxes are now 17.1 mm high instead of 18 mm toward the pinch, and they take part in the
closing: with root collisions off, `g*` drops from 0.1406 to 0.125.

| Control, main 7143442 to branch | Main | Branch |
|---|---|---|
| Force at `g*` 0.1406 | 10.51 N | 11.46 N |
| Default probe (`held_ramp`): b3 | 329.2 N/mm | 51.3 N/mm |
| `held_ramp` displacement | 0.02 and -0.01 mm | 0.02 and 0.18 mm |
| b3 bin (edges 0.1, 0.3, 1, 3) | 4 | 4 |
| `step` probe (not the default since 2026-10-23) | cylinder lost on y | held, 47.05 mm on y, 0.106 N/mm |

On `vertebral_3finger` both probes lose both axes before and after (b3 0.05 N/mm).

## Tests

New: `tests/sim/test_mjcf_root_section.py` (22). It covers:

- the root box section per family against `root_section` and `first_segment_height_mm`:
  flexure 16 x 18, a 9.45 mm flexure and an 8 mm jamming_string at the 12 mm floor, dxl_joint
  XL330 38.9 and XM430 51.4, vertebra 20, fin_ray 25; length 20 = `base_h_mm`;
- `base_h_mm` 26 and `base_w_mm` 22 read as length and width;
- the 12 mm floor for a 6 mm flexure;
- the flexor site 16 / 2 - 3 = 5 mm under the ventral face, at 0.8 of the length, and on segment
  0's line (1.725 mm) inside the box at the floor;
- the box mass at 0.80 to 0.90 of the CAD root mass for the `corner_scraper_finger` flexure
  root (CAD 3.17 g) and dxl_joint XL330 (6.80 g) and XM430 (8.78 g) roots; with `part_masses`
  the body takes the CAD mass and keeps the new section;
- the root box (H, W, L) against `FingerRootCAD.dims` for every finger of the 9 fixtures.

Updated: no test pinned the 18 mm square section (`tests/viz/test_viz.py` writes its own
`f0_root_geom`). Two tests in `tests/sim/test_protocol.py` pinned the control's step-probe loss:

- `test_probe_cap_default_opens_b3_bin_zero` keeps its assertions for the fixture. For the
  control it now asserts 0 lost axes, a maximum displacement between 20 and 50 mm, and the same
  stiffness under both caps.
- `test_held_ramp_probe_holds_where_the_step_probe_loses` now asserts that the step probe moves
  the control's cylinder by more than 20 mm with at most one axis lost, where it asserted
  exactly one lost axis and `b3_lost`. The held_ramp assertions are unchanged and pass.

Both docstrings name this entry.

`pytest tests/sim tests/mjcf tests/cad tests/grammar tests/kit` on the branch (`tests/compiler`
does not exist; `tests/mjcf` holds the MJCF compiler's tests): 2,008 passed, 2 skipped,
1 xfailed, 0 failed (17 min 7 s). `tests/critics` and `tests/search` passed in an earlier run on
the branch (the only failures there were the two protocol tests above, before their update).
The full suite was not run.

Figure: `docs/decisions/fig/2026-10-28-sim-root-box-height.png`. It shows `corner_scraper_finger`
finger 0 on main and on the branch, MJCF primitives seen along the hinge axis, root box in blue
(`mujoco.Renderer`, EGL). On main the 18 mm box stands 1 mm proud of the 16 mm flexure on each
side; on the branch it is flush.

## What remains

1. The archives re-run with the plate regeneration after prereg question 27 (2026-10-30), as
   planned. Expected differences from the stored values are in the bench table: wrists by
   0.0003 or less; segment families by up to 0.25 (`fin_ray`) and 0.15 (`vertebra`), from the
   bench sensitivity, not from the root. The `fin_ray` coupon eval 569 (0.7914 to 0.7097) is the
   one coupon whose rank changes.
2. Segment bench sensitivity: a 1e-7 m change to a body that touches nothing moves fitness by
   up to 0.19 (0.25 across this change). The archives' segment fitness is reproducible only
   bit for bit. Before the calibration fits rank coupons by fitness, the noise floor needs a
   number (for example the spread over a set of 1e-7 m perturbations per coupon) and a bench
   change if it is large. That is a bench version with its own entry and bench.yaml change,
   not taken here.
3. The MJCF root box is centred on the finger axis like every segment box. The printed chain
   aligns the flexion faces instead. At the 12 mm floor the simulated root therefore stands
   (12 - H0) / 2 proud of segment 0 on both faces, where the printed root stands 12 - H0 proud
   on the dorsal face only: up to 3 mm for a 6 mm log_spiral prism. Self-contact inside a finger
   is excluded, so this affects only contact with the scene.
4. Composition-level and trial simulations move where a root touches the object (the
   control's b3 from 329 to 51 N/mm, same bin). No arm has run. The b3 probe records in
   `experiments/archive/` (`b3-probe-*`, `b3-bin-analysis.md`) were made with the 18 mm square
   roots and are not re-run here.
5. Without `part_masses` the root's box mass is 15 to 18 % under the CAD root (no holes in the
   box). The bench uses the box estimate (`body_mass: box`); the compiled-mass path is exact.
