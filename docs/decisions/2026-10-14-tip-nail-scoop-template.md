# 2026-10-14: `tip_nail_scoop` brick template (first promotion of scouting batch 1)

Brick: `tip_nail_scoop` (`grammar/bricks/tip_nail_scoop.yaml`; template
`biogripper/compiler/cad/tips.py:TipNailScoopCAD`; dimensions in
`biogripper/compiler/cad/nail_geometry.py`, shared with the MJCF builder). Decided by the
cad-engineer (Opus) in the dispatch for /scout-bricks step 6, from the promotion in
`docs/decisions/2026-10-14-promotions-batch-01.md` (section "blk_nail_backed_slanted_peeling_lip
(rank 3)") and its five source cards. Open to change by Francis. No code went through Qwen.
Status stays `template`; the brick-curator decides status changes after the coupon.

## Geometry

Part frame of `base.py` (+X distal, +Z the contact side, centred). The tip takes the last
segment's width and height from the compiler (16 x 10 mm standalone), as every tip.

- **Two parts.** The TPU 95A pad (part suffix "", so the compiler names it `f<i>_tip` like every
  other tip, and the readiness guide's "Pin f<i>_tip" step still applies) and the nail
  (`f<i>_tip_nail`, PETG or PLA from `material`). `compile.json` records each part's own
  material (`part_materials(p)`, new hook in `assemble.py`); before this every part of a brick
  took the brick's `material`.
- **`length_mm` is the brick's overall length**, pad face to edge, so the bounding box is
  `length_mm` like the other tips; the pad is `length_mm - protrusion_mm` long. The promotion
  text calls it the pad length; the orchestrator's dispatch asked for the total. Ranges are
  unchanged.
- **Nail.** A side profile extruded over `nail_width_mm`: a tang in a closed slot in the pad
  and a blade that projects `protrusion_mm` past the pad face. Nail thickness `edge_mm + 1.2`
  mm (three 0.4 mm lines behind the edge land; 2.0 to 3.2 mm over the range). The wedge: the
  contact-side face is flat; the dorsal face slants up to the edge at `wedge_deg`; the edge
  land is `edge_mm` thick. The slant runs 1.2 / tan(`wedge_deg`) mm (1.2 to 6.8 mm); where it
  runs longer than the protrusion, it continues inside the pad slot (a void under the nail at
  the slot mouth, at most 1.1 mm deep tapering to nothing over 6.3 mm, at 10 degrees and 0.5 mm
  protrusion; the nail is held by the rest of the tang).
- **Pad.** Box of the pad length, height `height_mm` and width `max(width_mm, nail_width_mm +
  2.4)`: 1.2 mm TPU walls beside the slot, so the slot is closed on all sides and the nail
  stays a pure extruded profile. At the defaults the pad is 18.4 mm wide on a 16 mm finger
  (`pad_pocket` grows its pad the same way). `pad_mm` of TPU over the nail; the dorsal TPU
  under it must keep 0.8 mm. The mech_in pin hole (2 mm, 2.2 mm from the proximal and dorsal
  faces) and the blind tendon channel are those of the other tips; the channel is 3.2 mm deep
  and the slot starts 4.0 mm from the proximal face, so neither meets the slot.
- **No step into the pad.** The pad's distal contact edge is a 45 degree ramp from the contact
  plane down to the nail's top face at the pad face (source card
  `blk_primate_fingernail_leading_edge`: `edge_to_pad_step` 0). A cloth that the edge lifts
  rides onto the nail top and up the ramp onto the pad.
- **No dorsal relief** behind the blade in this version: the pad's dorsal-distal corner is
  square. A clearance chamfer for a tilted scoop pose is a candidate after the coupon.

## Print orientation and the bond question

`orientation: edge_flat`: both parts lie on their side with the side profile on the bed (+Y
up). The wedge, the edge land and the ramp are then traced by perimeters in the bed plane, not
stair-stepped by layers (the contract's "edge built from perimeters"); the pin hole is
vertical; the slot roof bridges at most 3.2 mm. `edge_flat` was added to `ORIENT_UP` in
`biogripper/critics/dfm.py` (+Y up), so the DfM critic and the slicer step lay the parts this
way; before, an unknown key fell back to `flat`.

**Press fit, no printed bond.** The contract allows a two-material bonded print with the
press-fit tab (Zhou 2024) as the fallback. The template takes the press-fit route as the build:
the kit rule keeps soft and hard parts separate (repairability; a blunted nail is swapped
without reprinting the pad), and TPU-to-PETG bond strength on the H2D is unmeasured. The two
parts still print in one H2D job (nail on the hard nozzle, pad on the TPU nozzle) side by side.
The slot is the nail's nominal size plus `fit_mm` (default 0 until the Task 18 fit classes);
the coupon measures the pull-out force.

## The one-way hinge (`yield_deg` > 0)

Source: `blk_one_way_compliant_fingertip_edge` (Donaire 2020): the edge yields when dragged
along a surface and is rigid when pressed against it.

- **Flexure.** A slit of width `s` across the pad, 3 mm distal of the nail tail. It cuts the
  contact layer above the slot and the dorsal layer below it; it leaves the two 1.2 mm TPU side
  walls beside the slot over the nail's thickness. Those two webs are the flexure, on the
  nail's mid-plane. `s = max(1.6, (T / 2) yield / 0.25)` keeps the webs' bending strain at the
  stop at or under 25 % (T the nail thickness). The dorsal half of the slit is relieved
  (its proximal face slanted) so the TPU faces never close before the stop.
- **Direction.** The blade may turn toward the dorsal side only (the edge moves away from the
  contact side). A drag of the edge along a surface in the closing direction, or a load on the
  nail's contact-side face, turns it. A press of the edge into the surface along the finger, or
  the surface pushing on the dorsal slant face, drives it into the rigid stop.
- **Hard stops in the nail body.** The nail's tail (3 mm proximal of the hinge) sits in a
  pocket in the pad base. Rigid direction: the tail bears on the pocket floor with zero
  clearance. Yield direction: the tail rises until its top corner meets the pocket roof at
  `yield_deg`. The roof clearance is 3 sin(yield) - (T / 2)(1 - cos(yield)) mm; the pocket end
  has the tail's travel plus 0.2 mm. The roof keeps 0.8 mm of TPU under the contact face, so a
  thin pad caps the stop (`check` says so, the template builds the reduced stop).
- **Stiffness** for the MJCF: E w T^3 / (12 s), w the two webs (2.4 mm at the defaults), E of
  TPU 95A (26 MPa, params.yaml). Defaults with `yield_deg` 20 (T 2.0 mm, s 1.6 mm): 26 N
  mm/rad, about 0.9 N at the edge (10.7 mm from the hinge) to reach the stop. Factor `joint_stiffness_law.tip_nail_scoop.factor` (1.0, `default-law`) in
  `hardware/calibration/params.yaml`; the coupon fits it.
- **Risk.** With the hinge, the distal pad (the sleeve) is joined to the base only by the two
  webs and the press-fitted nail. The coupon's pull-out test covers this variant too.

## Parameter ranges

No range was narrowed. All 128 corners of the seven numeric ranges build two valid single-solid
parts with the bounding box within 0.3 mm (`tests/cad/test_templates.py`), on the standalone
16 x 10 mm section. `check(params)` reports the combinations that build but do not work; the
validator turns them into design errors:

| Message | Where in the corner sweep |
|---|---|
| pad (`length_mm - protrusion_mm`) holds under 3 mm of nail tang | 32 corners: `length_mm` 12 with `protrusion_mm` 6 (2 mm of tang) |
| `yield_deg` needs about 11.3 to 12.3 mm of pad; built rigid | 24 corners: `length_mm` 12 with `yield_deg` 30 and too short a pad |
| `pad_mm` 1.5 leaves room for a stop at about 14 deg, not 30 | 20 corners: `pad_mm` 1.5 with `yield_deg` 30 |
| too little TPU under the nail; pad over the nail reduced | none at 10 mm height; a last segment under 8.5 mm with `pad_mm` 4.5 and `edge_mm` 2 |

`check` is clean at the YAML defaults and at `yield_deg` 30 with the default length and pad.
As for every tip, the validator's `brick_geometry` checks the tip on the standalone 16 x 10 mm
section (it passes no segment context to tips); the compiler builds it on the last segment's
section, where the height message can appear.

## MJCF

`build_mjcf` (`_Builder.nail_tip`): body `f<i>_tip` with the pad as a box geom `f<i>_tip_geom`
(pad length, pad width, segment height; TPU density with the wall and infill fill;
`pad_friction.tip_nail_scoop` 0.6, `default`), and the nail as a convex mesh of its side profile
(`f<i>_tip_nail_geom`, inline vertices, so the wedge angle and edge land are exact in contact;
nail material density and `segment_friction`). Site `f<i>_tip` sits on the edge. With
`yield_deg` > 0 the nail is child body `f<i>_tip_nail` on hinge `f<i>_nail_yield` at the
template's hinge, range [-stop, 0] (0 the rigid stop), stiffness from the law above. The name
has no `_j`, so the finger-joint sums of the smoke run and the benches leave it out.

`scene.py` (rq85 scenes): each finger is re-parsed and attached on its own, and `attach_body`
copied every mesh asset each time, so a per-finger mesh failed with "repeated name". Each
finger's parse now keeps only its own `f<i>_`/`m_f<i>_` meshes; this also fixes `--mesh-dir`
visual meshes on the Robotiq scene.

## Other changes

- `biogripper/grammar/effective.py`: `parts_of("tip_nail_scoop") = 2` and `part_count` counts
  the tip with `parts_of`, so the validator's part budget matches the compiler (pinned in
  `tests/cad/test_assemble.py`).
- `hardware/calibration/coupons.yaml` (new, Task 18 completes it): the coupon of the
  contract. Four variants (defaults in PETG and PLA, the wide-wedge corner, `yield_deg` 20) on a
  Robotiq 2F-85 finger set of six stiff PETG flexures. Inspection (edge, angle, protrusion,
  pull-out), the pick test of the flat microfibre cloth (M1) and the sponge (M3) off the tile from
  the table plane (10 attempts each), and the hinge press for the stiffness factor.

## Tests

`tests/cad/test_templates.py` (defaults, 128 range corners, check messages, one-way hinge stop,
TPU nail rejected, watertight STL at three parameter sets, the stub list without
`tip_nail_scoop`), `tests/cad/test_assemble.py` (part count rule; a compiled finger with the
pad in TPU and the nail in PLA, `edge_flat`, watertight in the DfM critic),
`tests/mjcf/test_build_mjcf.py` (pad box and wedge mesh, the finger curls; the hinge yields
under a dorsal push on the blade and holds against the opposite push).

## Open for the coupon and the sim-engineer

1. The tips bench of Task 14b (`experiments/bricks/bench.yaml` `groups.tips`) does not include
   `tip_nail_scoop`; its cell layout from template geometry has no blade. A scoop bench (edge
   under a cloth on the plane) is the sim-engineer's.
2. The readiness guide (`biogripper/critics/readiness.py`) has no step "press the nail into the
   pad"; the part list shows `f<i>_tip_nail`.
3. A dorsal clearance chamfer behind the blade, and whether the scoop needs it, after the pick
   test.
