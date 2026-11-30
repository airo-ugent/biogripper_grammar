# 2026-10-20: `pad_tread` template

Brick: `pad_tread` (family tip), template `PadTreadCAD` in `biogripper/compiler/cad/tips.py`.
Decided by the cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-20 06:25; open to
change by Francis and the brick-curator. Written by the cad-engineer, no Qwen code. Status stays
`template` until the friction coupon, as the promotion asked
(`docs/decisions/2026-10-20-promotions-batch-03.md`, `blk_knurled_tpu_friction_insert_face`); it
goes `unavailable` if no pattern beats `pad_plain` on any medium.

## Geometry

- **Pad**: the `pad_plain` body (pin hole 2.2 mm from the proximal and dorsal faces), contact
  face edge kept sharp; length `length_mm`, width and height from the last segment (16 x 10 mm
  standalone). The lands are flush with the chain's flexion face, so the bounding box is
  length x width x height.
- **Relief zone**: the whole width, from 4.4 mm behind the proximal face (the pin zone,
  `TREAD_ZONE_X0_MM`) to the distal face. Grooves run out at the sides and the distal face, so
  every channel drains (the tree-frog argument of the promotion).
- **Grooves**: `relief_mm` deep, vertical walls, flat floors. Printed contact face up
  (orientation `flat`, as `pad_plain`), floors are top surfaces and walls are perimeters: no
  overhang. Vertical walls rather than the curator's "crossed V-ridges" because a V-flank makes
  the contact area grow with load, so `contact_frac` would stop being the land fraction.
- **Patterns** (P = `pitch_mm`, c = `contact_frac`, all rotated by `direction_deg` from the
  finger's long axis, 90 = across the wiping stroke):
  - `ridge`: parallel lands along `direction_deg`, land c P, groove (1 - c) P.
  - `knurl`: two groove families at `direction_deg` +/- 30 deg (a 60 deg diamond knurl), each
    with land fraction a = sqrt(c), so the diamonds cover c; their long axis is `direction_deg`.
  - `hex_channel`: hexagonal lands on a triangular lattice of spacing P, one channel family
    along `direction_deg`, across-flats a P with a = sqrt(c), channels (1 - a) P wide.
- **Print floor**: lands at least 0.8 mm (two lines), grooves at least 0.4 mm (one line). A
  `contact_frac` the pitch cannot hold is clamped and `check()` says "reduced to fit" (a
  validator warning, `GEOMETRY_WARNINGS`). At P = 1.2 mm, ridges are fixed at c = 0.67 and the
  two 2D patterns at 0.44. Partial lands cut by the zone border can be under 0.8 mm; the slicer
  drops what it cannot print, and the coupon inspection counts lifted ones.
- **Solid layers under the relief**: the contract's "four solid layers" is met by the TPU 95A
  process profile, which gives every top surface, including each groove floor, five top shell
  layers (`hardware/print-profiles/materials.yaml`, `top_shell_layers: "5"`). No geometry needed.
- **Tendon channel**: the blind channel stops 0.8 mm before the relief zone (3.6 mm deep, as
  `tip_nail_scoop`), so a 1.6 mm groove never opens into it; `channel_ports()` reports the
  depth. `pin_holes()` as `pad_plain`; the brick joins the joint-link rule (`PIN_LINKED` in
  `biogripper/grammar/effective.py`, which `tests/cad/test_links.py` checks against the
  templates).
- **Construction**: knurl diamonds and hexagons wholly inside the zone are inner wires of one
  face, the border lands one boolean; per-land booleans took 11 s (knurl) and 54 s (hex) at
  P = 1.2 mm on a 40 mm pad, now 1.6 s and 3.5 s. `on_land(p, x, y)` answers land or groove
  at a face point for the tips bench.

## Parameters (7, the curator's set, unchanged)

`length_mm` 10 to 40 (20), `pattern` knurl | hex_channel | ridge (knurl), `pitch_mm` 1.2 to 8.0
(2.4), `relief_mm` 0.4 to 1.6 (0.8), `contact_frac` 0.3 to 0.9 (0.6), `direction_deg` 0 to 90
(90), `material` tpu95a. The dispatch named a pad thickness: it is the last segment's height,
which the compiler passes to every tip, so no eighth parameter (as for `pad_microspine`).

## MJCF contact

A box (`mjcf: {geom: box}`) as every pad, friction `pad_friction.pad_tread` (0.6, `source:
default`, the pad_plain value) times `pad_tread_friction_multiplier.<pattern>` (1.0 for each
pattern, `source: default`) in `hardware/calibration/params.yaml`. `CalibParams.pad_friction`
takes the tip parameters as an optional second argument and `build_mjcf.py` passes them. Until
the coupon the simulated tread grips exactly as the plain pad: the sim gives no credit to an
unmeasured claim. MuJoCo friction is isotropic per geom here, so the across/along anisotropy is
a coupon number, not a simulated one.

## Coupon

`hardware/calibration/coupons.yaml` `coupons.pad_tread`: `tr_knurl` (defaults), `tr_hex`
(hex, P 4.0, relief 1.2), `tr_ridge`, `tr_ridge_c04` (held out) and `tr_plain_reference`
(pad_plain, 20 mm). The coupon measures the sliding friction (tangential over normal force,
static and kinetic) of each tread at 5 N normal load on the microfibre cloth (M1), the 50 mL PP
tube, a wetted tile and a wetted PS petri dish lid, with the stroke along and across the
finger, three repeats, against the plain pad at the same load; it fits the per-pattern
multiplier. Accept: a pattern beats the plain pad on at least one medium; if none does on any
medium the brick goes `unavailable`.

## Checks run

- `tests/cad/test_pad_tread.py` (56 tests): defaults per pattern (one valid solid, bounding box,
  measured land fraction within 0.05 of `contact_frac`); every range corner per pattern (all
  minima, all maxima, each range at its ends): valid single solid, bounding box, lands and
  grooves at or above the floor, every `check()` message a "reduced to fit" warning; watertight
  STL for three variants; land fraction at c = 0.4 and 0.8; clamping; `direction_deg` turns the
  ridges; `on_land` agrees with `contact_frac`; channel clear of the relief; the MJCF
  multiplier. `tests/cad/test_templates.py`: no template stubs left.
- Fixture `tests/fixtures/tread_finger.json` (design d05a25e44d73, the microspine fixture with
  finger 0 a default knurl tread and finger 1 a hex tread, P 4.0, relief 1.2, 25 mm). Validator:
  the only error is `pad_tread has status template`. Compile: 24 parts, 8 inserts, 75.5 g.
  Slice ok (`--env-file ~/.config/biogripper/env`): `f0_tip` 23.2 min 2.09 g, `f1_tip` 22.2 min
  2.39 g, 0.06 g estimated support each (the pin hole). DfM `pass`: tips min thickness 0.95 and
  1.67 mm, overhang fraction 0.035 and 0.029 (pad_plain 0.044). Output
  `build/cad-2026-10-20/d05a25e44d73/` (not committed).

## What the tips bench needs (sim-engineer)

`experiments/bricks/bench.yaml` `groups.tips` does not list `pad_tread`. In `_pad_cells` the
cells that are grooves (`PadTreadCAD().on_land(p, x, y)` false) should carry `recess =
relief_mm`, so the patch area (descriptor) is the land area and a ridge grid or the cloth sees
the relief; the lateral-to-normal ratio then takes `pad_friction("pad_tread", p)`. The bench's
2 mm cell grid under-resolves pitches below about 4 mm; a finer grid for this family or the
analytic land fraction is the sim-engineer's choice.

## Open points

- Wet friction (the drainage claim) has no simulated counterpart; only the coupon tests it.
- Fuzzy skin (parked card `blk_fff_fuzzy_skin_hair_carpet`) would be a slicer option on this
  brick, not a pattern; it waits for an H2D TPU coupon.
- The parked aspect-ratio card (`blk_aspect_ratio_tuned_directional_wet`, pillar ratio 0.25 to
  0.64) maps to `relief_mm` over the land width; the coupon variants span 0.39 (tr_hex) to
  0.62 (tr_ridge_c04), inside that window, with tr_knurl at 0.43 and tr_ridge at 0.56.
