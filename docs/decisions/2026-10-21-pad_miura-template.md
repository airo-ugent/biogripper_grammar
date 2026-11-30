# 2026-10-21: `pad_miura` template

Brick: `pad_miura` (family tip), template `PadMiuraCAD` in `biogripper/compiler/cad/tips.py`
(row rule `miura_rows`). Decided by the cad-engineer (Opus) on the orchestrator's dispatch of
2026-10-21 (plan Task 12 follow-up), from the promotion in
`docs/decisions/2026-10-21-promotions-batch-04.md` (blk_rough_face_miura_pinch_panels, rank 4)
and its sources: the merged cards blk_miura_origami_curve_adaptive_textile (SAE 2024),
blk_pla_tpu_printed_bimaterial_bond_line (rank 48) and blk_double_hook_soft_hard_printed_interface
(rank 30), and blk_petg_miura_thin_fold_panel_chain (earlier batch). Open to change by Francis
and the brick-curator. Written by the cad-engineer, no Qwen code. Status stays `template` until
the coupon; the brick goes `unavailable` if it beats `pad_plain` on no pick and no hold.

## Parameters (8, the curator's set and ranges, unchanged)

| Parameter | Range | Default | Meaning in the template |
|---|---|---|---|
| `length_mm` | 20 to 50 | 36 | overall tip length (bounding box X) |
| `panel_mm` | 8 to 18 | 12 | the panel's zigzag edge (the Miura cell side along the zigzag crease) |
| `acute_deg` | 35 to 55 | 40 | angle between the zigzag edge and the straight creases |
| `panel_t_mm` | 1.6 to 3.0 | 2.4 | panel plate thickness |
| `hinge_mm` | 0.8 to 1.6 | 1.2 | crease gap between panels, bridged by the TPU sheet |
| `hinge_t_mm` | 0.4 to 1.0 | 0.6 | TPU hinge sheet thickness |
| `relief_mm` | 0 to 1.2 | 0.4 | ridges on the panel faces; 0 is a plain face |
| `material` | pla, petg | pla | panels; the body is always TPU 95A |

No range was unbuildable as such; the combination limits below are clauses of `check()`, and
`rules._couple_miura` keeps a blind draw inside them. The curator called `panel_mm` the short
side; on a 16 mm section the panel's other side is set by the width (two columns), so the
template defines `panel_mm` as the zigzag edge and the decision says so.

## Geometry

Part frame of `base.py` (+X distal, +Z contact side), section width and height from the last
segment (16 x 10 mm standalone), as every tip.

- **Mount**: a TPU block of full section height from the proximal face to the first crease, at
  least 4 mm (the pin hole edge at 3.2 mm plus 0.8 mm of wall) plus half a crease gap. It
  carries the pin2 hole (2.2 mm from the proximal and dorsal faces) and the blind tendon channel
  at the chain's height, ending 0.8 mm before the first crease; `pin_holes()` and
  `channel_ports()` as `pad_plain`; `pad_miura` joins `PIN_LINKED`.
- **Miura face**: `rows` rows along X behind the mount block, two panels across. The straight
  creases run across the finger at the row boundaries; one zigzag crease runs along the finger
  on the mid-plane, each row's segment `panel_mm` long at `acute_deg` to the straight creases and
  alternating, so a row is `panel_mm sin acute_deg` long (7.71 mm at the defaults) and the zigzag
  amplitude across is `panel_mm cos acute_deg` (9.19 mm). The panels are the Miura cells clipped
  by the section's sides (right trapezoids), `hinge_mm` apart at every crease. Two columns is
  the smallest strip with an interior Miura vertex; a 16 mm section with 8 to 18 mm panels holds
  no more.
- **Row-count rule**: rows = floor((`length_mm` - 4 - `hinge_mm`/2) / (`panel_mm` sin
  `acute_deg`)). Fewer than 2 is invalid (the promotion's rule). More than 4 is reduced to fit:
  four rows are built and the mount block takes the rest ("reduced to fit", a validator
  warning), because each row is two more parts. Parts: 1 + 2 rows, 5 to 9 (`effective.parts_of`).
- **Stack** (contact plane down): ridges `relief_mm` high, 0.8 mm wide at 2 mm pitch across the
  finger (along Y, across the wiping stroke), 0.4 mm inside the panel edges; the panel plate
  `panel_t_mm`; the TPU hinge sheet `hinge_t_mm`, continuous over the face and exposed only in
  the crease gaps; under it one TPU pedestal per panel, the panel's footprint down to the
  dorsal face, so the pedestals are split along the same creases. At least 1.6 mm of pedestal is
  needed (`check()`).
- **Joining**: each panel sits on a TPU key, 1.2 mm along X and up to 3.2 mm across (shortened
  to fit a narrow panel, down to 1.6 mm), that stands on the sheet and passes through a slot in
  the panel, flush with the plate top. The key is placed on the panel's mid-line between its
  straight creases, across where the footprint is widest, with 0.8 mm of panel wall round the
  slot. Line to line (`fit_mm` 0 until the Task 18 fit classes): TPU prints oversize, so the
  key presses in, as the nail tang of `tip_nail_scoop`.
- **Section width**: a section narrower than the face needs (`need_width`: every panel end at
  least 1.6 mm beside the zigzag and every key with its walls) is widened, centred on the
  finger, with a "pad grown to" warning, as `pad_pocket` grows for its taxel. Sections under
  about 10 mm need it; the smallest zigzag in range (8 mm at 55 deg) is 4.6 mm across.

## Decisions against the promotion text

1. **Separate parts, no printed bond.** The promotion's printability contract is a two-material
   print with the panels bonded on a continuous TPU sheet. The kit rule (soft and hard parts
   separate, bolted or pinned, for repairability) and the dispatch ("parts per material as in
   `tip_nail_scoop`") take the press-fit route: a cracked panel or a torn sheet is replaced
   alone, and the PLA-TPU bond on the H2D is unmeasured (rank 48 gives no MPa value). The
   rank-48 rules still apply where the parts touch: the panel-sheet contact is flat and stacked,
   the slicer's rasters at 0 deg are the profile's. The rank-30 double-hook cell is not drawn:
   its multiplier was measured with a hydrogel soft phase; the key is the mechanical
   counterpart, and the pull-off force is the coupon's inspection item. Both parts still print
   on one H2D plate per material, panels on the hard nozzle, body on the TPU nozzle.
2. **Rest fold: flat as printed, with stops.** The face prints flat (every part contact face
   up, relief as top layers, keys and slots vertical, no support) and is held flat by the
   sheet's own stiffness; no pre-crease and no backing web. Each straight crease folds concave
   (the face wrapping a pipe) until the panel plate edges meet, and convex (the face pressed into
   a bowl, or a pinch bending the tip back) until the pedestal feet meet: 2 atan((`hinge_mm`/2) /
   e), e the height of the plate top, or the depth of the dorsal face, from the sheet mid-plane:
   25.1 deg concave and 9.9 deg convex per crease at the defaults (`geometry()`
   `stop_concave_deg`, `stop_convex_deg`; 19.5 and 12.9 deg at the thickest stack). The convex
   stop makes the face stiff against the pinch after about 10 degrees per crease; the coupon's
   fold run (c) checks both. Printing the panels folded would put the panel faces at an angle to
   the bed and the relief on a slope.
3. **Rows capped at four** by part count (above), not by the curator's "two to four rows"
   alone.

## Materials, parts per nozzle, mass, DfM

At the defaults on a 16 x 10 mm section: 9 parts, the TPU 95A body (`f<i>_tip`, 3532 mm3,
4.16 g by the shell-area model) and eight PLA panels (`f<i>_tip_panel<row><col>`, 106 to 123
mm3, 0.13 to 0.15 g each, 1.07 g together); 5.24 g in all. Slice ok
(`--env-file ~/.config/biogripper/env`, design e65e685e6713 below): body 39.9 min 3.91 g, each
panel about 7 min 0.15 g, 0.18 g estimated support on the body (the pin hole), none on the
panels. DfM `pass`: body minimum thickness 0.6 mm (the hinge sheet; TPU limit 0.4 mm), overhang
fraction 0.044 (the crease bridges and the pin hole); panels 0.8 mm, overhang 0. Mass model
against the slicer: body +6 %, panels -13 %.

## Blind draws (`rules._couple_miura`)

Uniform draws of the eight ranges on derived chains (300 draws, seed 20261021): 33 fail a hard
clause before coupling, none after; 41 grow the pad (sections 6 to 10 mm wide); rows 2, 3 and 4
in 96, 109 and 95 draws, none capped. Clauses, redrawn only where broken: the stack against the
section height; the pair (`panel_mm`, `acute_deg`) by rejection so the face fits the width
without growing, else the narrowest zigzag and growth; `length_mm` so 2 to 4 rows fit.
`tests/grammar/test_couplings.py` checks 120 coupled draws against `check()`. The brick is
`template`, so `derive` does not draw it yet.

## Coupon

`hardware/calibration/coupons.yaml` `coupons.pad_miura` (test `pick`, pairs on two tip holders
in the 2F-85): `mi_default`, `mi_petg` (held out), `mi_flat_face` (relief 0), `mi_soft_hinge`
(`hinge_mm` 1.6, `hinge_t_mm` 0.4), and the controls `mi_plain_reference` (pad_plain, 30 mm, its
longest) and `mi_tread_reference` (pad_tread, 36 mm). It measures (a) picks of the flat and the
crumpled microfibre cloth and the kitchen sponge, 10 each, at the 2F-85's lowest force; (b)
slip of the cloth folded in eight under a 100 mm wipe at 5 N on the 63 mm pipe and in the bowl;
(c) fold cycles onto the pipe to the first crease crack, sheet tear or panel off its key (stop
at 2000); plus panel pull-off force and the two stop angles. Accept: two or more extra picks of
10 on one target, or less slip on one surface, against `mi_plain_reference`.
`coupons.py`: `FIXED_TESTS` maps the entry to `pick`; `_tip_params` builds a tip with no bench
on the 16 x 10 mm section (pad_miura is not in `bench.yaml` yet).

## Checks run

- `tests/cad/test_pad_miura.py`: the YAML (8 parameters, ranges, template class); the defaults
  (9 parts named and ordered, one valid solid each, bounding box, parts per material, `flat`
  orientations, a TPU panel material rejected); the geometry and stop formulas; all 128 corners
  of the seven numeric ranges (each builds with one solid per part and its bounding box, or names
  one of the four clauses); watertight STL of every part at four parameter sets; the row-count
  rule over six sets (fit, cap, reduced-to-fit mount, error under 2, `parts_of`); the section
  clauses and width growth (a 7 mm section builds all eight keyed panels); key and slot line to
  line with no overlap; channel and pin in the mount block; masses in `compile.json` equal the
  shell-area model of each part (compiled on `tests/fixtures/vertebral_3finger.json`, whose
  7 mm last section grows the pad) and the validator's part count equals the compiled parts.
- `tests/cad/test_assemble.py`: `parts_of` against `parts()` at three sets.
- Compile, slice and DfM of design e65e685e6713 (`tests/fixtures/tread_finger.json` with
  finger 0 a default `pad_miura` and finger 1 a PLA-framed `tip_bistable`): the only validator
  error is `pad_miura has status template`; 33 parts, 83.8 g; slice ok, 626 min, 81.0 g; DfM
  pass. Output `build/cad-2026-10-21/e65e685e6713/` (not committed).

## What the bench and the MJCF need (sim-engineer)

- `experiments/bricks/bench.yaml` `groups.tips` does not list `pad_miura`. First pass, as the
  promotion allows: a box of `length_mm` x `geometry()["W"]` x height (the width may be grown)
  with `pad_friction.pad_miura`, which `hardware/calibration/params.yaml` does not have yet (the
  code fallback is 0.8; `pad_plain` is 0.6, and PLA on cloth is likely lower). The contact cells
  should sit on the ridge tops (`relief_mm` > 0) or the plate tops; the mount block is TPU at
  the contact plane.
- Second pass: panel boxes from `geometry()["panels"]` joined by hinge joints on the crease lines
  with the limits `stop_concave_deg` and `stop_convex_deg` and a stiffness from coupon (c).
- `mjcf: {geom: box}` in the YAML until then; the 9 parts make it one body.

## Open points

- Part count: a three-finger palm with three default Miura tips adds 21 parts against a
  `pad_plain` design; `rules._part_budget` still counts two parts per tip. When the brick is
  `available`, the budget (validator 60 parts) needs the tip's own count, which changes the
  derive stream (orchestrator).
- The key's retention under the cloth pull is unmeasured; a barbed key or a 2 mm pin per panel
  is the fallback if the pull-off force in the inspection is low.
- Folded-state print and a pre-creased sheet stay open; the stops are geometric only.

## Addendum 2026-10-21 03:00: panel walls clear of the PLA floor

Brick `pad_miura`, template `PadMiuraCAD`; geometry change by the cad-engineer (Opus) on the
orchestrator's dispatch, no Qwen code, parameter ranges unchanged. Reason: the key wall and the
ridges were 0.8 mm, exactly the PLA/PETG `min_wall_mm`, so the bench's quick DfM
(`critics.dfm.min_thickness`, 5th percentile of 100 inward rays, tolerance 0.02 mm) put the
default panels at 0.78 to 0.80 mm and made `bench("pad_miura", {})` invalid or valid by sample
(`tests/sim/test_bench_batch04.py::test_miura_bench_media_metrics_and_the_fitness_option` failed
on main). The slicer DfM route above did not flag it. The sampled estimator also found the acute
panel corners at the zigzag (35 to 55 deg wedges) and the ridge ends cut on the slant: 0.24 mm at
the worst range corner.

Changes (`biogripper/compiler/cad/tips.py`):
- `MIURA_KEY_WALL_MM` 0.8 to 1.2 (three lines) round the key slot, measured square to every
  panel edge (the footprint inset by the wall, `_offset`), not along Y as before.
- Along X the panel geometry forces less on the shortest panels: `panel_mm` 8 at 35 deg with
  1.6 mm creases leaves 2.99 mm between the straight creases, under 1.2 + 2 x 1.2. There the X
  walls keep `MIURA_KEY_WALL_MIN_MM` 1.0 and the key narrows along X (0.99 mm at that corner,
  floor `MIURA_KEY_X_MIN_MM` 0.8); every other panel keeps the 1.2 mm key with 1.2 mm walls.
  So: 1.2 mm round the slot everywhere, 1.0 mm along X on panels shorter than 3.6 mm.
- `MIURA_RIDGE_W_MM` 0.8 to 1.2 (three lines), pitch 2 mm kept. Ridges are now square-ended
  rectangles inside the footprint inset by 0.4 mm (`ridges()`), one on the key's centre line,
  that one stopping 0.4 mm short of the slot, pieces under `MIURA_RIDGE_LEN_MIN_MM` 1.2 left
  out. At the defaults the centre pieces are under 1.2 mm, so each panel has two ridges at
  +-2 mm from the key (ridge top area per panel unchanged: 2 x 1.2 against 3 x 0.8 mm).
- `MIURA_BLUNT_MM` 1.2: the acute corner of every panel footprint (and so its TPU pedestal) is
  cut by a 1.2 mm flat square to the bisector (`_blunt`); the panel end check
  (`MIURA_PANEL_END_MIN_MM`) still reads the uncut trapezoid.
- Keys in `geometry()["keys"]` are (x, y, length across, width along X).

Unchanged: panel count, row rule, stack, stops, `MIURA_PANEL_END_MIN_MM`, `MIURA_KEY_Y_MIN_MM`,
the pad growth rule. The same 32 corners fail as before (`length_mm` 20 with `panel_mm` 18: one
row) on the 16 x 10, 18 x 20, 12 x 10 and 7 x 10 mm sections; on a 10 x 10 mm section all 129
sets now grow the pad (113 before), as the wider key walls need more width.

Sampled thickness, `min_thickness(mesh, 100)` on the bench STL (tolerance 0.05, angular 0.3),
default and the 128 range corners, sections 16 x 10 (bench) and 18 x 20 mm (validator):

| | before (seed 0) | after (min of seeds 0 to 9) |
|---|---|---|
| default panels, 16 x 10 / 18 x 20 | 0.782 / 0.793 mm | 1.200 / 1.200 mm |
| worst panel at a corner | 0.242 / 0.243 mm | 1.000 / 1.000 mm (panel_mm 8, 35 deg, hinge 1.6: the X walls) |
| TPU body, default | 0.598 mm (the 0.6 mm sheet) | 0.600 mm (sheet); 1.17 mm on 18 x 20 |
| TPU body, worst corner | 0.303 / 0.383 mm (pedestal wedges) | 0.400 mm (the 0.4 mm sheet at hinge_t_mm 0.4) |

Every panel clears 0.8 + 0.1 mm; the body's thinnest wall is the hinge sheet. Bench default
(three runs, cache cleared): valid, pieces 0.6 (body), 1.2 to 1.41 mm (panels).

Mass at the defaults on 16 x 10 mm (shell-area model): 5.09 g, the body 3479 mm3 4.03 g and the
eight panels 104 to 121 mm3, 1.06 g together (before: 5.24 g, 4.16 and 1.07 g). Nine parts.

Tests: `tests/cad/test_pad_miura.py` adds `test_sampled_wall_thickness_clears_the_floor` (default
and 128 corners on both sections, seeds 0 and 1: panels >= 0.9 mm, body >= min(hinge_t, 0.6)
- 0.02 and >= 0.38 mm, the default body at 0.6 mm) and
`test_short_panel_narrows_its_key_and_ridges_are_square_ended`; the key test reads the key width.

## Addendum 2026-10-21: part budget

The open point on the part count is answered in `docs/decisions/2026-10-21-part-budget-per-tip.md`:
the budget counts each tip with `parts_of`, and `derive` fits a design over the 60-part cap by
taking Miura rows first; no derive-stream change.
