# 2026-10-16: chain-joint links (new kit part `link_loop`, return strip yoke ends, pin lengths)

Bricks: `link_loop` (new, `grammar/bricks/link_loop.yaml`, `biogripper/compiler/cad/links.py`),
`return_strip` (geometry change, `biogripper/compiler/cad/tendon.py`), and a query method
`pin_holes(p)` without geometry change on `vertebra`, `finger_root` and the tips `pad_plain`,
`pad_scales`, `pad_pocket`, `pad_bristle`, `tip_bistable`, `tip_nail_scoop`. Decided by the
cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-16 15:10; open to change by
Francis. No parameter range of an existing brick changed.

## Finding

From the assembled render of the first finger (design cfd08e0de7ef,
`scripts/assembled_render.py`, `scratchpad/render/assembled_cfd08e0de7ef.json` on main):

1. Neighbouring segments have no mechanical connection. Vertebrae, root and tip each carry
   their own 2 mm pin holes 2.2 mm from their own end faces, so at a joint the two holes are
   4.4 mm apart and one pin cannot join two parts. The kit interface `pin2` had no mating
   element. In the Nijs P5 (thesis p. 62) TPU loops link the pins of neighbouring vertebrae
   and the tendon and the return strip hold the chain in compression; the library had the
   holes but no loop.
2. The return strip's 1.8 mm holes ran across its 6 mm width at mid-thickness, 3 mm from each
   end, so with the strip on the dorsal face they sat about 1.75 mm outside the vertebra while
   the pins sit 2.2 mm inside it; and `length_mm` was the chain length, so the strip ended at
   the tip joint. On cfd08e0de7ef: root-end hole at (x 3.0, z -26.25) against the root pin at
   (-2.2, -22.3) and seg00's at (2.2, -22.3); distal hole at (86.9, -10.4) against seg10's pin
   (87.4, -5.8) and the tip's (92.1, -5.8).

## Options weighed

- **Loops over the pin ends (P5), chosen.** No change to the vertebra's joint concept; the
  holes are already there. Cost: a pin length rule and one more printed part per finger.
- **One pin per joint through overlapping lugs (a true hinge), rejected.** The 2026-10-14
  vertebra decision put the joint axis at the notch apex, near the flexion face, with the end
  faces abutting below it over a 40 % band for out-of-plane freedom (thesis p. 61). A hinge
  pin would have to sit on that axis, where the lock boss and the tendon channel are, and its
  lugs would replace the contact band and remove the out-of-plane freedom. It is a different
  brick, not a fix.
- **Strip in a dorsal channel through every segment (the P5 proximal section), rejected** as
  not the smallest change: every segment template would get a channel.
- **Strip ends**: a yoke (two cheeks straddling the anchor part, the hole across both) was
  chosen over a hook (it would slip off as the strip stretches in flexion) and a one-sided
  offset lug (it would take one pin end only and twist the strip). The pins run across the
  full width inside the part, so only the pin ends outside the side faces can take the strip.

## What changed

1. **`link_loop` kit part**, family `interface` (it belongs to the pin2 interface like the pins
   and the M3 inserts; no sampler or mutation draws that family, so the search cannot place
   one), status `available`. A flat stadium ring in the XZ plane, 1.2 mm thick along the pin
   (8 layers at 0.15 mm), 1.0 mm wall, slot 2.3 mm wide (2.0 mm pin plus the kit's 0.3 mm fit
   clearance until the Task 18 fit classes), slot centres at the pin spacing minus that 0.3 mm,
   so the loop is just taut on nominal pins with the end faces in contact (TPU holes print about
   0.2 mm small: a light preload). Printed flat (`pin_axis_vertical`). Two per joint, one per
   side. The compiler prints all loops of a finger on one sheet `f<i>_loops` (one STL, one part
   in the budget); the BOM has one row per loop size with `qty`, `centre_mm` and the joints.
2. **Joint rule** (`links.chain_links`, used by `assemble.py`): joint k links the distal-most
   pin of part k and the proximal-most pin of part k + 1 (root, segments, tip), with the pin
   spacing taken from the templates' own hole positions in the finger frame, flexion faces
   flush (`pin_holes(p)`). Loops lie outside the wider of the two parts (inner face at
   max(W) / 2 + 0.2 mm); on a part with one central pin the loops of its two joints take the
   lowest free plane, which alternates inner and outer along a run of such segments, so the
   stack never grows (a first version stacked them outward and asked for a 35 mm pin on the
   7 mm seg10).
3. **Pin length rule** (was "part width", no protrusion; the bench guide said width minus
   0.5 mm): pin length = 2 x (outermost loop or strip cheek face + 0.5 mm), rounded up to
   0.5 mm. For a two-pin part next to a narrower one this is width + 2 x (0.2 + 1.2) + 2 x 0.5;
   the rule folds in the wider neighbour, stacked loops and the strip cheeks. One BOM row per
   length (`f<i>_pin_2x<L>`, steel, `length_mm`, the parts it goes into).
4. **Return strip**: each end is a yoke, a crossbar `yoke_in_mm` + 2 x 1.2 mm wide with two
   1.2 mm cheeks rising `rise_mm` + 1.7 mm over the contact face; the 1.8 mm hole crosses both
   cheeks `rise_mm` above the contact face, 3 mm from the end (0.8 mm walls kept: 2.1 mm to the
   end, 0.8 mm to the cheek top). Printed flat, back on the bed, cheeks up. The compiler sets
   `length_mm` = the hole span + 6 mm, the span being the length of the strip's contact line
   from the root pin's foot to the tip pin's foot, taut over the dorsal corners between them
   (lower convex hull), so the strip is just taut in the straight pose; `rise_mm` is each pin's
   height over that line (2.2 mm on cfd08e0de7ef at both ends); `yoke_in_mm` clears the loops
   on the anchor pin by 0.2 mm. **Anchors: the root's pin and the tip's pin**, not seg10's:
   the tendon runs into the tip, so it flexes the seg10-to-tip joint too, and only a tip anchor
   gives that joint the antagonist; seg10 has one central pin that already carries two loops
   per side.
5. **Compiler output** (`assemble.py`): `joints.json` next to `channels.json`, per finger the
   joints (pins, spacing, loop size and plane, the joint axis, the pin spacing at full notch
   closure), the pins (position, part width, loop planes, strip cheek, length) and the strip
   (anchors, hole span, rise, yoke widths, contact line). Assembly steps count one per pin and
   one per loop. The shared part-count rule (`biogripper/grammar/effective.py`: `PIN_LINKED`,
   `linked_joints`) adds the loop sheet, so the validator's part count still equals the
   compiler's.
6. **Assembly guide job** (`biogripper/critics/readiness.py` `guide_template`): the steps now
   read the BOM: pins by length, loops by size and joint, and the strip with the root and tip
   pins pushed last through cheek, loop, part, loop and cheek (the cheek holes are closed).
7. **Render** (`scripts/assembled_render.py`): with a `joints.json` the strip follows the
   compiler's contact line by arc length, its holes on the root and tip pins; output keys
   unchanged (holes now at (-2.2, -22.3) and (92.1, -5.8)).

## New BOM for cfd08e0de7ef (finger 0, `build/first-finger-v3/cfd08e0de7ef/`)

The design id stays **cfd08e0de7ef**: it hashes the design (parameters and tree), not the
templates. Same design, new compile; the v2 folder holds the printed geometry.

| Joint | Parts | Pin spacing, mm | Loop centre, mm | Spacing at notch closure, mm |
|---|---|---|---|---|
| 0 | root to seg00 | 4.40 | 4.1 | 11.53 (30 deg, one half-notch) |
| 1 | seg00 to seg01 | 5.06 | 4.8 | 17.72 |
| 2 | seg01 to seg02 | 5.01 | 4.7 | 15.97 |
| 3 | seg02 to seg03 | 5.06 | 4.8 | 14.84 |
| 4 | seg03 to seg04 | 5.01 | 4.7 | 13.26 |
| 5 | seg04 to seg05 | 6.69 | 6.4 | 13.02 |
| 6 | seg05 to seg06 | 6.75 | 6.4 | 10.61 |
| 7 | seg06 to seg07 | 5.89 | 5.6 | 8.39 |
| 8 | seg07 to seg08 | 5.25 | 5.0 | 7.20 |
| 9 | seg08 to seg09 | 5.00 | 4.7 | 6.93 |
| 10 | seg09 to seg10 | 5.00 | 4.7 | 6.93 |
| 11 | seg10 to tip | 4.70 | 4.4 | 5.89 (30 deg) |

The spacing is 4.4 mm only where both sides are equally high; the height taper steps the pins
up by 2.4 to 2.5 mm per proximal joint (5.0 to 5.1 mm), and a one-pin segment (pitch under
8.8 mm, seg05 to seg10) has its pin at mid-pitch.

- **Loops**: 24 (12 joints x 2) in 7 sizes: 4.1 x 2, 4.4 x 2, 4.7 x 8, 4.8 x 4, 5.0 x 2, 5.6 x 2,
  6.4 x 4 mm; one sheet `f0_loops`, 87.9 x 26.2 x 1.2 mm, 0.71 g.
- **Pins**: 18 (was "12 hinge pins" in the first bench guide; the corrected guide already
  counts 18 holes): 27 mm x 1 (root), 24 x 3, 22.5 x 2, 21 x 4, 19.5 x 2, 18 x 3, 16 x 2,
  14 mm x 1 (tip); 9.1 g of 2 mm steel.
- **Return strip**: 102.02 mm long (was 89.9), hole span 96.02 mm along the contact line
  (-2.2, -24.5), (13.6, -24.5), (25.9, -22.0), (37.4, -19.6), (92.1, -8.0); yokes 23.2 mm
  (root) and 10.2 mm (tip) between the cheeks, holes 2.2 mm over the contact face; 25.6 mm
  wide and 7.4 mm high overall; 1.51 g (was 1.01 g).
- **Finger build**: 16 printed parts (was 15), 20.0 g printed (was 18.8 g), 59 assembly
  steps (was 17). Whole three-finger design: 50 parts (was 47).
- Root, segments, tip and spool are unchanged: the v3 loops and strip fit the chain printed
  on 2026-10-16 (`hardware/prints/2026-10-16-a.yaml`).

DfM and slicing of the v3 finger build: see `build/first-finger-v3/cfd08e0de7ef/dfm.json` and
`slice.json`; every part slices (the strip 2.68 g and 24 min, the loop sheet 0.75 g and 14 min
on the TPU plate; plates PLA 31 min, TPU 156 min). Nothing was printed.

## Bench assembly meanwhile

The printed chain stays as it is. Until the loop sheet and the new strip are approved and
printed (calibration class, `#request`), the bench finger uses the corrected guide
(`hardware/assembly/first-finger-cfd08e0de7ef.md` steps 4 and 6): pins in every hole, soft
elastic loops (3 mm orthodontic elastics or tied 0.7 mm nylon) over neighbouring pin ends, the
v2 strip glued at the root and on seg10 or the tip. Pins can already be cut to the lengths above.

## What stays open

- **The loops are antagonists, probably too stiff when taut.** The joint axis is the notch
  apex, 9 to 15 mm above the pins on seg00 to seg04, so the pins move apart as a joint flexes:
  by 12.7 mm at full closure on joint 1 (`loop_stretch_closed_mm` in `joints.json`), 250 %
  strain on a taut 5 mm loop. Estimate, not measured: 13 N/mm per loop (26 MPa from
  `hardware/calibration/params.yaml`, 2.4 mm2 of band, 4.8 mm). At joint 1 and 16 degrees
  (the simulated 190 degrees over 12 joints) two loops stretch about 4 mm, some 100 N on a
  15 mm lever, about 1.6 N m, against the tendon's 31 N (XL330 at the 10 mm spool) on its
  6.3 mm moment arm over the apex, 0.2 N m (`VertebraCAD.geometry` `moment_arm_mm`: 6.3 mm on
  seg00 down to 1.25 mm on seg05 to seg10). The orchestrator asked for loops that hold the
  chain in compression, which they do; taut, they will likely stall the proximal curl. The coupon
  `link_loop` in `hardware/calibration/coupons.yaml` measures the joint moment with no loops,
  printed loops and orthodontic elastics; the bench curl with elastics gives the first answer.
  If the printed loops are too stiff, the next step is either slack loops (slot centres at the
  closed-notch spacing: retainers only, compression from tendon and strip as P5 p. 62 says) or
  link pins on the joint axis (a vertebra geometry change with its own entry). The P5 distal
  vertebrae may differ here; their hinge position is in the NX parts, not measured yet.
- The same geometry makes the return strip a dorsal tension member 15 mm below the axis on
  seg00, while the MJCF builder models it as distributed bending stiffness E W t^3 / 12 / L per
  segment (`build_mjcf.py`). Sim-engineer: reconcile, with the strip's stretch along the
  contact line as the finger curls.
- MJCF does not model the loops.
- The loop sheet is one part per finger: the part budget and the MAP-Elites part term
  (`search/map_elites.py`, 1 - parts / 60) see one more part per finger with a pin-linked
  chain. Before `prereg-v1`, so no amendment.
- Segment families without `pin_holes` (`flexure`, `fin_ray`, `log_spiral`, `jamming_string`)
  get no loops; their own pin2 faces get the same treatment when someone needs them.
- Two loops in one plane on a two-pin segment of the minimum pitch for two holes (8.8 mm) keep
  0.1 mm between them; the rule does not check neighbouring pins of the same part.
- Pins: steel 2 mm rod cut to length; the pin fit in TPU holes (printed about 1.8 mm, ream to
  2.0) and the loop eye clearance are Task 18 fit classes.

Tests: `tests/cad/test_links.py` (every joint of the fixture and of cfd08e0de7ef linked by two
loops sized from the pin spacing; every loop builds as one solid with its slot open at the
pins; every pin protrudes past its loops and cheeks, planes never overlap, at most two loops and
a cheek per side; BOM rows; the exported strip's length and both holes on the anchor pins
within 0.1 mm along the contact line; the hole open through both cheeks; `PIN_LINKED` equals the
templates with `pin_holes`), `tests/cad/test_templates.py` (bounding boxes of `link_loop` and
the yoke strip), `tests/cad/test_assemble.py` (part counts with the loop sheet).

## Addendum 2026-10-17 (Francis, `#request` 12:35)

Elastic loops are too small to assemble. The bench build of the first finger uses no loops:
the tendon under pretension and the return strip glued at both ends hold the chain. The loop
sheet is not printed until the link-loop coupon has measured the joint moment and Seppe Nijs has
said how the P5 vertebrae were linked. Options kept open: slack retainer loops, link pins on the
bending axis.
