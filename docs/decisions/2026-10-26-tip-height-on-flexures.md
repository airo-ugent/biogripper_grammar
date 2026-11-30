# 2026-10-26: the tip takes the last segment's distal section on `flexure`, `fin_ray`, `dxl_joint` and `log_spiral`

Bricks: every tip (`pad_plain`, `pad_scales`, `pad_pocket`, `pad_bristle`, `pad_microspine`,
`pad_tread`, `pad_core`, `pad_miura`, `tip_bistable`, `tip_nail_scoop`, `tip_corner_scraper`) on
a finger whose last segment is `flexure`, `fin_ray`, `dxl_joint` or a `log_spiral` below its
6 mm floor. No tip template and no YAML range changes; the change is the compiler's context
rule, plus a `distal_section(p)` read-out on `FlexureCAD`, `FinRayCAD`, `LogSpiralCAD` and
`DxlJointCAD` (no geometry change in those templates). Written by the cad-engineer (Opus) on the
orchestrator's dispatch of 2026-10-26 (open point of
`docs/decisions/2026-10-26-tip-corner-scraper.md`), branch `tip-height-on-flexures` from main
9b8131f, no Qwen code.

## Diagnosis

The tips' docstring (`biogripper/compiler/cad/tips.py`) says every tip takes the last segment's
`width_mm` and `height_mm`. Four places built that context, each as
`effective.section_mm(last segment params)` with `TIP_DEFAULT_WH` (16 x 10 mm) for a missing
value: `effective.brick_contexts` (validator), `rules._tip_section` (couplings),
`assemble.compile_design` and `readiness._strip_route_ports`. `section_mm` reads parameters only.
`flexure` has no `height_mm` parameter (its template builds height = width), so its height was
None and the tip got 10 mm; `fin_ray` and `dxl_joint` have no width parameter; `section_mm` does
not hold the `log_spiral` section at the template's 6 mm floor. The MJCF tip box used a fifth
rule (`build_mjcf.seg_dims`, which already had flexure height = width).

Measured, not read off the code: one finger of two segments (one for `fin_ray` and
`jamming_string`), taper ratio 1.0, defaults, a `pad_plain` tip, compiled on main and on the
branch; the last segment's section is its STL bounding box (Y x Z), its distal face the solid in
the last 0.6 mm; the tip from its STL (length 18 mm in every case).

| Family | Distal face (measured, W x H mm) | Tip on main | Tip now | MJCF tip box on main |
|---|---|---|---|---|
| `vertebra` | 18 x 20 section (the wedge relief leaves 18 x 16.5 in the last 0.6 mm) | 18 x 20 | 18 x 20 | 18 x 20 |
| `flexure` | 16 x 16, a rectangle | **16 x 10** | 16 x 16 | 16 x 16 |
| `fin_ray` | an 18 x 2.2 edge (`TIP_MM`), no pin block; ray section 18 x 25 | **16 x 25** | 18 x 25 | 20 x 25 |
| `log_spiral` (index 1) | 15.84 x 15.84 | 15.84 x 15.84 | same | same |
| `log_spiral` (start 6, ratio 0.8, index 3) | 6 x 6 (held at `MIN_SECTION_MM`) | **3.07 x 3.07** | 6 x 6 | 3.07 x 3.07 |
| `jamming_string` | bead 8 x 8 bounding box (6.4 round in the last 0.6 mm) | 8 x 8 | 8 x 8 | 8 x 8 |
| `dxl_joint` (XL330, axial) | fork cross plate 37 x 38.9, the pin2 face | **16 x 10** | 37 x 38.9 | 15 x 15 |
| `dxl_joint` (XL330 offset; XM430 axial, offset) | 48.2 x 38.9; 45 x 51.4; 56.2 x 51.4 | **16 x 10** | as measured | 15 x 15 |
| `rolling_contact` | distal block 18 x 16 (`cam_ratio` 0.75 and 1.0 alike) | 18 x 16 | 18 x 16 | 18 x 16 |

Bold: the tip did not match. `pad_plain` tip mass on these fingers: flexure 1.78 to 2.46 g,
fin_ray 3.47 to 3.79 g, dxl_joint 1.78 to 9.88 g.

A correction to the observation: the coupon carriers are not 16 mm tall at the tip. The
`tip_nail_scoop` carrier and `tests/fixtures/corner_scraper_finger.json` carry the default
`sequence` taper (ratio 0.9), so their sixth flexure is 16 x 0.9^5 = 9.45 mm square. The tip got
9.45 x 10 (0.55 mm proud on the dorsal side) and now gets 9.45 x 9.45. The 16 x 10 mismatch is
the untapered case: the flexure bench (taper 1.0), its archive elites and coupons.

## Rule

The tip takes the last segment's distal section, `effective.tip_section_mm(finger, reg)`:

- a segment template with `distal_section(p)` reports it: `flexure` width x (`height_mm` if
  passed, else the width); `log_spiral` the built section (held at 6 mm); `dxl_joint` the fork's
  cross plate, 2 x `y_out` across and the housing height `Z_h` high (it carries the pin2 holes
  2.2 mm from the dorsal face, as a tip does);
- `fin_ray`: its distal end is an 18 mm x 2 mm edge with no pin block, not a section a tip can be
  pinned to. The bounding box of that face (18 x 2.2) leaves no room for a tip's pin hole
  (`PIN_EDGE` 2.2 mm from the dorsal face needs at least 4.4 mm) or channel. The closest
  definition that builds is the ray's bounding section, `width_mm` (template 18) x `base_mm`; the
  height stays what it was, the width goes from 16 to the ray's 18;
- the others: `section_mm` of the last segment (vertebra, rolling_contact, jamming_string);
- 16 x 10 mm without a section (unchanged).

One function serves `brick_contexts` (validator `brick_geometry`), `rules._tip_section` (the
four tip couplings of `derive`), `compile_design`, the readiness strip ports, the MJCF tip
(`build_mjcf`: the box, the nail pad, the Miura panels and the corner-scraper profile take
`tip_section_mm`, so the MJCF tip box follows the CAD tip for every family) and
`scripts/assembled_render.py`. Tip templates are untouched; explicit tip parameters still win.

## Code change

- `biogripper/grammar/effective.py`: `tip_section_mm`; `brick_contexts` uses it.
- `biogripper/grammar/rules.py`: `_tip_section` returns `tip_section_mm`.
- `biogripper/compiler/cad/assemble.py`, `biogripper/critics/readiness.py`,
  `biogripper/compiler/mjcf/build_mjcf.py`, `scripts/assembled_render.py`: the tip context from
  `tip_section_mm`.
- `biogripper/compiler/cad/{flexure,fin_ray,log_spiral,dxl}.py`: `distal_section(p)` (read-out
  only, no geometry change); `tips.py`: module docstring.

## Pin rows and link loops

`flexure` has pin holes but no `pin_holes(p)` and is not in `effective.PIN_LINKED`, so the joint
rule links no flexure joint: on main and on the branch `joints.json` of the corner fixture says
"no pin2 hole data for f0_seg05" at the flexure-to-tip joint, with no loops, and the loop sheets
of every compiled design are byte-identical. The tip's own pin moves with its height (2.2 mm from
its dorsal face): on the fixture from z = -7.8 to -7.248 mm below the flexion face. The flexure's
block pins sit 1.8 mm off the dorsal face (3.0 mm on an untapered 16 mm block), so tip and
flexure pin rows differ by 0.4 mm on the carrier (0.15 mm on main) and by 0.8 mm on a 16 mm
flexure (5.2 mm on main); they are separate holes in separate parts either way. `fin_ray` and
`dxl_joint` are not `PIN_LINKED` either. Where a return strip anchors on the tip pin (fin_ray and
flexure fingers with a `return_strip`), the strip's rise and yoke follow the tip pin: 54 strip
STLs change, as the `links.antagonist_context` rule says they should.

## Identity

`compile_design` on main 9b8131f and on the branch, sha256 of every STL, over 246 designs: the
nine `tests/fixtures/*.json`, the 80 designs of `experiments/archive/b3-probe-designs-2026-10-19.json`
and `-21.json`, the bench designs of the 129 distinct elites of the seven segment
archives (`experiments/bricks/<family>/elites.yaml`), and the 28 coupon designs that compile a
finger (26 segment coupons on their bench design, `nail_carrier`, `ll_carrier`).

- 72 designs with no finger ending in `flexure`, `fin_ray`, `dxl_joint` or `log_spiral`: 1,980 of
  1,980 STLs byte-identical.
- Per finger: fingers ending in `flexure` (69) or `dxl_joint` (21) change, in their tip (171 STLs: pad and nail of the
  `tip_nail_scoop` carrier count twice) and, with a return strip, the strip (54). No other part
  changes. Overall 4,840 of 5,065 STLs identical, 225 changed.
- No design_id changes (the context is not in the design JSON). No new geometry message.

Blind stream (seed 1001, 2,000 draws, as `scripts/range_validity.blind`): 2,000 valid before and
after. Draw 73 is the first to change (a `flexure` finger with `tip_bistable`, whose coupling now
sees the 16 mm section), and the stream shifts from there: 1,031 of 2,000 design_ids change,
allowed before `prereg-v1`. No arm has run.

## Affected designs and their numbers

Tip mass (all tip parts of the design) and compiled mass of the design, main to branch:

| Design | Last segment | Tip section mm | Tip g | Design g |
|---|---|---|---|---|
| `tests/fixtures/corner_scraper_finger.json` (951f5850a4ff) | 6 PETG flexures, taper 0.9 | 9.45 x 10 to 9.45 x 9.45 | f0 1.560 to 1.524, f1 1.484 to 1.438 | 26.77 to 26.69 |
| `nail_carrier` (e90006c302b2), coupons.yaml tip_nail_scoop carrier | same | same | pad 2.214 to 2.149 (x2), nail 0.46 | 29.08 to 28.95 |
| `tests/fixtures/blind_long_return_strip.json` (2ea185969dba) | fin_ray, flexure 7.4, log_spiral | f0 16 x 20.03 to 18 x 20.03; f1 7.4 x 10 to 7.4 x 7.4 | f0 4.569 to 5.054, f1 1.087 to 0.863 | 206.31 to 206.61 |
| `flexure_e1` / `e2` / `e3` (tranche 1) | flexure, taper 1.0 | W x 10 to W x W | 0.92 to 0.66 / 2.58 to 4.91 / 1.35 to 1.45 | 21.77 to 21.51 / 44.67 to 47.01 / 27.03 to 27.13 |
| `fx_h04`, `fx_h06`, `fx_h08` (tranche 2) | flexure 16 | 16 x 10 to 16 x 16 | 1.78 to 2.46 | +0.67 each |
| `fin_ray_e1` / `e3` (tranche 1), `fin_ray_e2` (tranche 2) | fin_ray | 16 x B to 18 x B | +0.39 / +0.36 / +0.36 | +0.36 to +0.39 |
| `dxl_joint_e1` to `e3` (held) | dxl_joint XC330 axial | 16 x 10 to 37 x 38.9 | 1.78 to 9.88 | +8.09 each (106.4 to 108.1 g before, 114.5 to 116.2 g after) |

Plate totals (tip deltas of the coupons above): tranche 1 +2.9 g on 295 g, tranche 2 +2.4 g on
664 g, tranche 3 -0.1 g (the carrier's PETG tips are lighter, 9.45 mm instead of 10), the held
Dynamixel plates +24.3 g on 413 g. The plates and `coupons.yaml` are not regenerated here; the
plates (and `hardware/calibration/coupon-plates/manifest.yaml`) regenerate with the tranche after
prereg question 27. No coupon has been printed (`hardware/prints/` holds only the first finger).

Archives: the flexure segment archive (36 elites) is unaffected in simulation, since the bench's
MJCF tip box was already 16 x 16 and the bench gives compiled masses to the brick's own parts,
not the tip; its elites' compiled tips change (0.66 to 4.93 g, mostly heavier). The fin_ray bench
tip box narrows from 20 to 18 mm; the dxl_joint bench tip box grows from 15 x 15 to 37 x 38.9 mm
(about 6.4 times the mass at the box estimate). Those two archives are not re-run here; the
sim-engineer decides whether the seed-6002 re-run covers them. 51 of the 80 b3 probe designs
change (design mass -0.05 to +6.17 g).

## Tip checks on the new sections

`check()` through the validator's `brick_geometry` for every coupon variant and elite coupon of
the four coupled tips, on the bench's 16 x 10, the carrier's 9.45 x 9.45 and a 16 x 16 section:

- `tip_corner_scraper`: `csc_tpu_default`, `csc_tpu_sharp`, `csc_tpu_blunt`, `csc_petg_default`
  and the three elites pass on all three. Body gap and tilt tolerance at 16 x 16: 2.0 mm and
  10.5 deg, 2.0 and 11.5, 2.0 and 7.5, 2.0 and 10.5 (16 x 10: 11, 12.5, 7, 11 deg); on the
  carrier's 9.45 mm section 2.0/11, 2.0/12.5, 1.81/6.5, 2.0/11. All clear the 1.0 mm floor; the
  shortest clearing length at 16 mm is 14 mm (entry of 2026-10-26) and every variant is 18 mm.
- `tip_nail_scoop`: `nail_rigid_petg`, `nail_rigid_pla`, `nail_wide_wedge_petg` and the three
  elites pass on all three. `nail_yield20_petg` passes on 16 x 10 and 9.45 x 9.45; on 16 x 16 it
  gives the warning "relief clause: ... hinge moved distally by 0.3 mm" (a warning since
  2026-10-20, the part builds).
- `tip_bistable`: the four `bs_*` variants and two elites pass on all three.
- `pad_miura`: the four `mi_*` variants pass on 16 x 10 and 16 x 16; on 9.45 x 9.45 each gives
  the warning "pad grown to 14.26 mm across" (14.88 for `mi_soft_hinge`), as on main for any
  section under the two panel columns.

The tip coupons themselves are built on the tip bench's 16 x 10 section
(`coupons._tip_params`), not on the carrier, so this change does not alter them.

## Tests

`tests/cad/test_tip_section.py` (17): per segment family (vertebra, flexure at 16 and 9 mm,
log_spiral, jamming_string, rolling_contact, fin_ray, dxl_joint) a compiled `pad_plain` tip whose
STL height and width equal the last segment's built section within 0.3 mm, and
`rules._tip_section`, `brick_contexts` and `tip_section_mm` agreeing; the flexure tip no longer
10 mm; the tapered carrier at 9.45 mm; log_spiral held at 6 mm;
the dxl_joint cross plate for XL330 and XM430, axial and offset, against the fork's bounding box;
the MJCF tip box equal to the section for flexure, fin_ray and a held log_spiral. No existing
test pinned the old 10 mm. `pytest tests/cad tests/grammar tests/mjcf tests/critics tests/kit`
on the branch: 1,744 passed, 1 skipped (10 min 9 s); the full suite was not run.

## What remains

1. The coupon plates and the manifest regenerate with the tranche after prereg question 27
   (above); the carrier's own tips then come out 9.45 mm tall.
2. The swapped tips on the `tip_nail_scoop` carrier (the other nail variants, `csc_*`) are built
   on the bench's 16 x 10 section, the carrier's own tips on its 9.45 x 9.45 last flexure: the
   swapped tips are 6.55 mm wider and 0.55 mm taller than the flexure they pin to. This predates
   the change; whether the carrier should be untapered (16 mm, matching the bench) or the swapped
   tips built on the carrier's section is for the coupon owner (sim-engineer and cad-engineer)
   with the tranche.
3. `flexure` is not `PIN_LINKED` and has no `pin_holes(p)`: no flexure joint gets loops, and its
   pins sit 1.8 or 3.0 mm off the dorsal face against 2.2 mm for every tip, root and vertebra. A
   template change with its own entry.
4. `fin_ray` has no distal block: a tip on a fin ray is glued, not pinned. A distal pin block is
   a template change with its own entry, after which the tip takes that block's section.
5. Other section readers still disagree for the same families and are not tip context, so not
   changed here: `finger_context["seg_h"]` (root height and palm pocket) is 20 mm for a first
   `flexure` (no `height_mm`) and for `dxl_joint`; `build_mjcf.seg_dims` draws fin_ray 20 mm wide
   (CAD 18) and dxl_joint 15 x 15; `validate.segment_section_mm` takes fin_ray as base x base and
   is what the search descriptors read.
6. A `dxl_joint` as the last segment now gets a 37 x 38.9 mm tip (9.9 g as `pad_plain`): correct
   for its cross plate, heavy as a pad. The bench and the held coupons carry it; the design pattern
   of the spec (servo proximal, tendon chain distal) does not end on the servo.
