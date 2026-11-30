# 2026-10-20: `pad_plain` split into `pad_plain` and `pad_core`

Bricks: `pad_plain` (changed: two parameters), `pad_core` (new, family tip, template
`PadCoreCAD` in `biogripper/compiler/cad/tips.py`). Decided by the cad-engineer (Opus) on the
orchestrator's dispatch of 2026-10-20 06:25, on the brick-curator's instruction in
`docs/decisions/2026-10-20-promotions-batch-03.md` ("`pad_plain` now carries seven core or skin
variants from three batches. The cad-engineer should split it ... rather than exceed eight
parameters"). No new card is promoted: `pad_core` takes ten of `pad_plain`'s 25 source cards.
Open to change by Francis and the brick-curator, who decides `pad_core`'s library membership
(status `template` until its coupon). Written by the cad-engineer, no Qwen code.

## The split

The rule: what the slicer can make out of the plain body (infill density and pattern under a
solid skin) or what is bought and stuck on (tape) stays on `pad_plain` as a parameter that
does not change the geometry; what has to be drawn (sheets, ribs, posts in the section) is a
new brick. A lattice core is the slicer's infill: printing a CAD lattice inside a TPU pad
would only redraw the gyroid the profile already prints.

| # | Variant (batch, cards) | Goes to | As |
|---|---|---|---|
| 1 | `core` lattice, `cell_mm`, through-thickness gradient (batch 1: blk_heel_pad_compartmented_lattice, blk_mammalian_fingertip_digital_pulp; batch 3: blk_microfoamed_fdm_lattice_pad_body, blk_rebounding_graded_tpu_lattice_backing) | `pad_plain` | `infill_pct` 5 to 100 (default 15); the cell size follows the density; the gradient is open (below) |
| 2 | `face_infill_pct` 10 to 100 (batch 2: blk_infill_graded_tpu_friction_face; batch 3: blk_foamed_tpu_infill_independent_friction, rule blk_solid_skin_over_sparse_infill_grip_face) | `pad_plain` | the same `infill_pct` (one infill per part; a holding and a gliding patch on one pad is open) |
| 3 | `skin` none or tape (batch 2: blk_printed_foam_tpu_pad_with_taped_friction) | `pad_plain` | `skin` none or tape; tape is a BOM row (`hardware()`: `skin_tape`, length x width), geometry unchanged |
| 4 | `core` lamella (batch 2: blk_spring_array_tpu_fingertip_pad, blk_spring_lamella_tpu_fingertip_pad; batch 3: blk_spring_array_thin_sheet_tpu_pad, blk_printed_tpu_pad_over_pla_jaw) | `pad_core` | `core: lamella` |
| 5 | `core` auxetic_rib (batch 2: blk_auxetic_rib_conforming_contact_liner; batch 3: blk_tpu_auxetic_rib_conformal_liner) | `pad_core` | `core: auxetic_rib` |
| 6 | `core` buckling_post (batch 3: blk_buckling_gated_printed_tpu_post_array) | `pad_core` | `core: buckling_post` |
| 7 | `mount` slip_cap (batch 2: blk_tpu_fingertip_cap_over_rigid_link) | open | needs a tip without the pin2 port (a cap over the last segment's end) and compiler support for it; the card stays on `pad_plain` |

Zoology cards: the septum and column cards (blk_dermis_to_bone_tethered_piston_columns,
blk_septal_strain_stiffening_heel_fat_pad, blk_elephant_digital_cushion_compartment) describe
walls anchored on both faces and go to `pad_core`; the compartment, confinement, depth and
layer cards (blk_body_mass_scaled_plantar_pad_depth, blk_fascia_bounded_plantar_fat_compartment,
blk_heel_fat_pad_microchamber_macrochamber, blk_lateral_confinement_ring_for_soft_pad,
blk_microchamber_macrochamber_layered_pad, blk_paw_pad_trilayer_hydrostatic_cushion) stay on
`pad_plain` with the lattice they ground. Card counts: `pad_plain` 15, `pad_core` 10, together
the 25 of before (checked in `tests/cad/test_pad_core.py`).

## `pad_plain` after the split

Parameters (4): `length_mm` 8 to 30 (18), `material` tpu95a | petg | pla (tpu95a), `infill_pct`
5 to 100 (15), `skin` none | tape (none). Defaults reproduce the old brick exactly: the geometry
is unchanged, `infill_pct` 15 is the value the compiler mass, the MJCF density (`_fill`) and the
benches already assumed when the key was absent, and `skin: none` adds nothing. Every existing
design (the six fixtures, the first finger `first_finger_cfd08e0de7ef.json`, the archives) stays
valid; `tests/cad/test_pad_core.py` checks every fixture's tips against the new ranges.

The rule "at least four solid layers over sparse infill under a friction face" (card 14) is
met by the print profiles (five top shells for TPU 95A, PETG and PLA); it is a printability note.

## `pad_core` geometry

The section is a side profile (XZ) extruded over the width: a dorsal base 4.4 mm thick
(`2 x PIN_EDGE`, the pin hole with 1.2 mm over it), a solid skin `skin_mm` under the contact
face, end walls `wall_mm` thick, and the core between them, cells centred along the pad:

- `lamella`: sheets `wall_mm` thick at `cell_mm` pitch, leaning 45 deg toward the distal end, so
  they bend rather than buckle.
- `auxetic_rib`: a row of re-entrant (bow-tie) cells `cell_mm` wide, inner vertices pulled in by
  0.25 `cell_mm` (less where the waist would close under 0.4 mm), ribs `wall_mm`.
- `buckling_post`: upright posts `wall_mm` thick at `cell_mm` pitch; stiff until they buckle.

Printed on its side (orientation `edge_flat`, Y up), the part is its profile stacked in layers:
no bridge over a cell, no overhang (DfM overhang fraction 0.000 on both fixture tips). The cells
are open at both side faces. There is no tendon channel (as `tip_bistable`): the core leaves no
room for one, and the fixtures anchor the tendon in the last segment. `pin_holes()` as
`pad_plain` (the base keeps the pin hole); the brick joins `PIN_LINKED` in
`biogripper/grammar/effective.py`. Gaps under 0.8 mm widen the
cell, a core under 2 mm high (a last segment under about 7.6 mm) is built solid; both say
"reduced to fit" (validator warnings).

Parameters (6): `length_mm` 8 to 30 (18), `core` lamella | auxetic_rib | buckling_post
(lamella), `cell_mm` 2 to 6 (3), `wall_mm` 0.8 to 1.6 (0.8), `skin_mm` 0.8 to 2.0 (1.2),
`material` tpu95a. The InstaGrasp sheets are 0.4 mm, under our two-line floor; a 0.4 mm coupon
would decide whether to lower `wall_mm`.

MJCF: a box as every pad; `pad_friction.pad_core` 0.6 (`source: default`, the pad_plain
value, added to `hardware/calibration/params.yaml`; without it the code fallback 0.8 would have
applied). The core's compliance is not in the MJCF tip (a welded box); the press coupon fits it.

## Checks run

- `tests/cad/test_pad_core.py` (47 tests): card split and parameter counts; `pad_core` at the
  defaults per core (one valid solid, bounding box 18 x 16 x 10, at least three cells, volume
  under 0.9 of the plain pad) and at every range corner per core (valid single solid, bounding
  box, gaps at or above 0.8 mm, every message a "reduced to fit" warning); watertight STL per
  core; a 6 mm segment builds solid with the warning; `pad_plain` defaults equal the pre-split
  volume, tape is a BOM row with no geometry change; every fixture's tip in range.
- Fixture `tests/fixtures/core_finger.json` (design 690eeb3908a9: finger 0 lamella, finger 1
  auxetic_rib with 4 mm cells, 22 mm): validator error only `pad_core has status template`;
  compile 24 parts, 74.5 g; slice ok (`f0_tip` 30.7 min 2.38 g, `f1_tip` 33.3 min 2.78 g, no
  support); DfM `pass` (tips min thickness 0.8 and 1.2 mm, overhang fraction 0.000). A first
  slice run lost `f0_seg05` to a missing slicer result file in /tmp; the re-run was clean.
- Coupon: `hardware/calibration/coupons.yaml` `coupons.pad_core` (pc_lamella, pc_auxetic,
  pc_post, pc_post_thick held out, pc_plain_reference): force-travel press on the tile, the pipe
  and the bowl to 2 mm or 15 N, patch at 5 N; `coupons.py` gives these the
  `force_compression` test.

## Open variants and points

- `mount: slip_cap` (variant 7): a tip without pin2 needs a port type and assembly support; not
  done tonight.
- `infill_pct` reaches the mass, the MJCF density and the benches today, not the slicer: the
  slice wrapper (`biogripper/compiler/slice/slice_sh.py`) uses one process profile per material
  (TPU 95A: 8 % gyroid), as it already does for `vertebra.infill_pct`. A per-part override
  (`sparse_infill_density` from `infill_pct`) belongs to the slice wrapper's owner.
- A through-thickness gradient (fine cells under the face, coarse below) and two infill patches
  on one face are per-region slicer modifiers; open with the item above.
- Tips bench (sim-engineer): `pad_plain`'s new keys change only the cost (mass) in the bench, so a
  re-run of the pad_plain archive would push `infill_pct` to its minimum with no friction or
  stiffness counterweight. Until the bench models infill (the friction ladder 1.17 at 10 % to
  0.37 at 100 % is 98A TPU on steel), the sim-engineer should hold `infill_pct` and `skin` at
  their defaults in the pad_plain search. `pad_core` is not in `bench.yaml` `groups.tips`.
