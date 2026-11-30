# 2026-10-19: `pad_microspine` template

Brick: `pad_microspine` (family tip), template `PadMicrospineCAD` in
`biogripper/compiler/cad/tips.py`. Decided by the cad-engineer (Opus) on the orchestrator's
dispatch of 2026-10-19 22:25; open to change by Francis and the brick-curator. Written by the
cad-engineer, no Qwen code. Status `template` -> `available` (the dispatch asks for it; the
curator still decides `printed_ok` after the coupon).

## Finding from the source cards

- `blk_hinged_microspine_array_in_soft_pad` (Ervin 2025, arXiv 2502.12347; promotion entry
  2026-10-14): a TPU 95A pad with rows of individually hinged carriers, each holding a rigid
  spine inserted at a print pause; only spines that meet a feature load up.
- `blk_squirrel_claw_asperity_hook_lock` (merged): engagement grows with load; metal hooks.
- `blk_independently_sprung_hook_cassette` (merged 2026-10-15, T-RHex): 1.5 to 3 mm blades,
  0.6 mm hook wire, 1 to 3 mm independent tip travel, hooks laid in at a print pause.
- None measures cloth or sponge: engagement on microfibre and sponge is the curator's argument.

## Geometry choices

- **Pad**: the `pad_plain` body (pin hole 2.2 mm from the proximal and dorsal faces, blind
  tendon channel), contact-face edge kept sharp; length `length_mm`, width and height from the
  last segment (16 x 10 mm standalone). The body stays flush with the chain's flexion face and
  the spines stand above it, so the bounding box is length x width x (height + spine height).
- **Spines**: `rows` rows along X, `pitch_mm` apart, the distal row's root 1.0 mm from the distal
  face; `spines_per_row` blades across the width, outer faces 1.0 mm in from the sides, spread
  evenly. Each blade is `hinge_mm` thick across Y and stands `protrusion_mm` over the face; its
  axis (root centre to tip centre) leans `rake_deg` from the face normal toward the proximal
  end, so a cloth pulled distally out of the grip (the slip seen when a wipe stroke drags the
  medium) runs into the throats. Tip land 0.8 mm along X (min feature), root 2.0 mm.
- **Individual compliance**: the blade root is the hinge. A separate carrier on a hinge, as in
  the source, needs a slot under the carrier, which would print as a bridge anchored at one end;
  a blade standing on the pad prints, and each blade bends on its own.
- **Printability (orientation `spines_up`, contact face up)**: the throat face (under the lean)
  must stay at most 45 deg from vertical. For a rake above that the root widens along X,
  b = max(2.0, 0.8 + 2 h (tan rake - 1)), so the axis keeps `rake_deg` while the throat stays at
  45 deg; the back face faces up. At the defaults (rake 45, h 3 mm) b = 2.0 mm and the throat
  leans 38.7 deg; at rake 60 and h 6 mm b = 9.6 mm (one row then).
- **Fit rules** (the template builds, `check()` reports): spines across that would leave under
  0.4 mm between them are dropped to the number that fits; a row whose tip would run past the
  proximal end (0.5 mm margin) is dropped; rows closer than root + 0.4 mm fuse (reported).
  These three messages say "reduced to fit": the pad still works with fewer or merged spines,
  so the validator counts them as warnings (`GEOMETRY_WARNINGS` in
  `biogripper/grammar/validate.py`, extended for the three bricks of 2026-10-19); a steel post
  under 0.5 mm stays an error.
- **`hook: steel_insert`**: the blade becomes a post at least 3.0 mm across Y, with a tip land of
  2 x (0.5 + 0.8) / cos(min(rake, 45 deg)) + 0.1 mm (3.78 mm at rake 45) so 0.8 mm of TPU
  surrounds a 1.0 mm pilot along the axis; the pilot runs 2 mm into the body (0.8 mm above the
  tendon channel where it crosses it). A 0.8 mm spring-steel wire is pressed in after printing
  and stands 1.0 mm proud, so `protrusion_mm` is the wire tip and the post is 1.0 mm lower.
  The wires are BOM items (`hardware()`: `spine_wire`, `spring_steel_0.8x<L>`).

## Parameters and ranges (8)

`length_mm` 15 to 40 (25), `rows` 1 to 3 (2), `spines_per_row` 3 to 8 (5), `pitch_mm` 4 to 10
(5, row pitch along X), `rake_deg` 30 to 60 (45), `protrusion_mm` 1.5 to 6 (3), `hinge_mm` 0.8
to 2.5 (1.2, blade thickness across Y), `hook` [`tpu95a`, `steel_insert`] (`tpu95a`).

Changed against the promotion stub (each a template change):

| Key | Was | Now | Why |
|---|---|---|---|
| `hook` enum | `printed_petg`, `steel_insert`, default `printed_petg` | `tpu95a`, `steel_insert`, default `tpu95a` | a PETG hook printed into the TPU pad breaks the kit rule that soft and hard parts are separate, bolted or pinned parts; separate PETG hooks would be up to 24 parts per tip against the 60-part budget; steel wires are BOM items |
| `hinge_mm` meaning | carrier hinge | blade thickness across Y (the blade root is the hinge) | carriers on hinges do not print (see above) |
| `printability.max_overhang_deg` | 50 | 45 | the throat rule above |
| `printability.material` | carriers TPU, hooks PETG or steel | pad and spines TPU 95A, steel wires optional | as `hook` |

The dispatch asked for a base thickness parameter: the pad body height is the last segment's
height (the compiler passes it, as for every tip), so no parameter is added. Ports: `mech_in:
pin2` (unchanged); `pin_holes()` as `pad_plain` (the brick joins the joint-link rule,
`PIN_LINKED` in `biogripper/grammar/effective.py`); `channel_ports()` the blind `tendon_in`.
`part_materials()` returns TPU 95A (the brick has no `material` key; the compiler would
otherwise take PLA).

## Checks run

- `tests/cad/test_pad_microspine.py` (28 tests): defaults (25 x 16 x 13 mm, one solid,
  `check()` clean, no hardware); range corners (all minima and all maxima per hook, each range
  at both ends: valid single solid, bounding box, throat at most 45 deg, axis at `rake_deg`);
  watertight STL (defaults, steel, maxima); sensitivity (height, lean, blade thickness, count,
  rows, pitch); `check()` messages; steel pilots and BOM; coupon variants in range; pin hole and
  channel. The full 2 x 2^7 corner grid built once (256 valid single solids). Also
  `tests/cad/test_templates.py` (CASES now includes it: bounding box, watertight, clean check).
- Compile of `tests/fixtures/microspine_finger.json` (design 28ee8fa47ae5: two six-vertebra
  fingers, finger 0 TPU spines, finger 1 steel hooks with 3 per row): 24 parts, 8 inserts,
  76.1 g; validator ok. DfM `pass` with the slice (tips: TPU 95A, min thickness 1.18 and
  1.02 mm, overhang fraction 0.036 and 0.034). Slice ok: `f0_tip` 21.7 min 2.37 g, `f1_tip`
  24.8 min 2.65 g, about 0.07 g of support each (estimated; the pin hole and channel, not the
  spines, by the overhang check). Output `build/cad-2026-10-19/28ee8fa47ae5/` (not committed).

## What the tips bench needs (sim-engineer)

`experiments/bricks/bench.yaml` `groups.tips` does not list `pad_microspine`; `_pad_cells` in
`biogripper/sim/bench.py` would lay rigid cells over the whole face. For this brick the cells
are the spine tips: one cell per spine at the tip land, `protrusion_mm` above the face, each on
its own compliant mount (blade bending, k = E t b^3 / (4 h^3) with E of TPU 95A from
`params.yaml`, b the root length, t `hinge_mm`), the face itself touching only when the spines
are pressed flat. The drag must run both ways (distal-first and proximal-first) because the
brick is anisotropic by design; on the plane the spines give friction only, on the ridge grid
the ratio of the two directions is the interlocking signal. MuJoCo has no hook contact, so the
bench result is a lower bound and the coupon (drag on microfibre and sponge) decides. The MJCF
tip stays the generic pad box (`pad_friction` falls back to 0.8).

## Coupon

`hardware/calibration/coupons.yaml` `coupons.pad_microspine`: four variants plus a plain pad
control, `ms_rake30_h15` held out; drag on microfibre and sponge both ways at 5 N, force ratio
and anisotropy against the plain pad; accept at 1.5 x the plain pad on one medium and direction.

## Open points

- Whether TPU 95A tips engage microfibre at all: a 0.8 mm land is coarse against 10 to 20 um
  fibres; sponge pores are closer. If the TPU hook fails the coupon, the curator may restrict
  the brick to `steel_insert`.
- Spring-steel wire of 0.8 mm in a 1.0 mm printed TPU pilot is an estimated press fit (TPU
  holes print about 0.2 mm small); a Task 18 fit class should replace it.
- The steel hook is a cut wire end, not a sharpened hook; the source's hook geometry (tip
  radius) is not in the cards.
- Hooks must never touch the tile or the stainless bowl (contract note): a task-level rule for
  the policy, not geometry.
