# 2026-10-14: passive wrist templates, `wrist_cross_flexure` and `wrist_waterbomb`

Decided by the cad-engineer (Claude Opus 5.5) in the dispatch for plan Task 12 follow-up and
`/scout-bricks` step 6, for the Fable orchestrator; open to change by Francis. Promotions:
`docs/decisions/2026-10-14-promotions-batch-01.md` (cards
`blk_cross_axis_flexural_pivot_wrist_joint` and `blk_constant_force_tapered_waterbomb_panel`).
Conventions followed: `docs/decisions/2026-10-14-task-12-templates.md` (kit interfaces, frames,
multi-part bricks). No code was generated through Qwen. Both bricks keep `status: template`;
the brick-curator changes status after the coupons.

Files: `biogripper/compiler/cad/passive_wrist.py` (`WristCrossFlexureCAD`,
`WristWaterbombCAD`), `grammar/bricks/wrist_cross_flexure.yaml`,
`grammar/bricks/wrist_waterbomb.yaml`, `hardware/calibration/coupons.yaml` (new; Task 18
completes it), grammar and compiler changes listed under "Shared rules". Tests:
`tests/cad/test_templates.py` (defaults, 38 range corners, watertight parts, per-part
material and orientation, counts, check messages, crease width in a print layer),
`tests/cad/test_assemble.py` (part-count rule, a compiled design with each wrist, DfM rows).

## Frame and stack (both bricks)

Frame as `wrist.py`: +X along the flange normal away from the robot, x = 0 on the mount face.
Mount-side disk 8 mm thick with the kit hub pattern as M3 inserts from its proximal face (the
`iso50` screws go into them); hub-side disk 6 mm with the kit pattern as 3.4 mm clearance
holes counterbored from its proximal face (screws into the palm's inserts). Rigid disks PETG
(PLA for a cross flexure whose `material` is PLA); soft or flexing parts are separate parts
(kit rule: soft and hard parts bolted or pinned, not printed in one job). `build()` is the
stack centred on the origin; `parts()` gives the printed parts in their assembled pose.

The axial length is `passive_wrist_depth_mm(p)` in `biogripper/grammar/bricks.py`, which the
template, the MJCF passive wrist body and the validator's TCP offset all use. It now includes
the disks (it was `height_mm`, or `axes x blade_len_mm`, which left out 20 to 40 mm of disks and
feet). The constants it needs (`PW_MOUNT_DISK_MM` 8, `PW_DISK_MM` 6, `CF_FOOT_MM` 6,
`CF_CROSS_DEG` 90, `WB_TAB_MM` 5, `WB_DISK_D_MM` 63) live there, next to the function.

| Brick at the YAML defaults | Depth | Disks | Parts | Mass, compiler rule | Mass, solid |
|---|---|---|---|---|---|
| `wrist_cross_flexure` (2 axes, 20 mm blades) | 72.3 mm | 56 mm | 5: disk0, blades0, disk1, blades1, disk2 | 33.5 g | 70.4 g |
| `wrist_waterbomb` (4 panels, 32.5 mm) | 56.5 mm | 63 mm | 3: disk0, ring, disk1 | 31.9 g | 69.7 g |

Mass includes the heat-set inserts (12 and 4); the compiler rule is volume x density x
(0.35 + 0.65 x 15 % infill), the solid column volume x density (the blades and the ring
print nearly solid: 4.0 g per blade set, 10.4 g for the ring).

## `wrist_cross_flexure`

- **Pivot**: two blades of `blade_len_mm` crossing at their midpoints at 90 deg (the symmetric
  cross-axis flexural pivot, whose centre stays near the crossing). The crossing angle is a
  constant (`CF_CROSS_DEG`), not a parameter: the promotion fixed eight parameters, a ninth
  is the curator's call. Thickness `blade_t_mm` at the roots, `taper x blade_t_mm` at the
  crossing (linear between), width `blade_w_mm` along the pivot axis.
- **Blade set**: one part per axis, the two blades between two feet (6 mm along the wrist
  axis, at least 8 mm wide along the pivot axis, long enough for two M3 inserts clear of the
  blade roots and of the other pivot's foot). Printed with the pivot axis vertical
  (`pin_axis_vertical` for blades0, `flat` for blades1): the blades are built from perimeters
  and bend along the extrusion lines, as the card asks; the blades sit flush with the foot
  face that goes on the bed, so no blade starts in mid-air.
- **Second axis**: the same blade set turned 90 deg about the wrist axis on a shared 6 mm
  middle disk (the promotion said "two pivots bolted with M3"; a shared disk saves a disk
  and 6 mm and keeps the two blade sets identical). The pivot axes are part-frame Y (pivot 0)
  and Z (pivot 1), the MJCF hinges `w_j0` and `w_j1`.
- **Fixing**: two M3 screws per foot through the disk, counterbored from the disk's far face,
  into heat-set inserts in the foot (2.5 mm pilots for thread-forming screws when the blades
  are TPU 95A, where inserts do not hold). Assembly order exists for every screw and is
  reversible: blade set to hub disk, hub disk to palm (through the last pivot), blades0 to
  the middle disk, middle disk to blades1, mount disk last. Each blade set is cut clear of
  the four hub screws so their heads pass (cut radius 3.5 mm); `check` reports if the cut
  reaches a blade's free length (it never does inside the ranges).
- **Hard stop**: two posts on the proximal foot, at the foot ends, whose top edge meets the
  distal foot face turned by `range_deg` about the crossing (gap 5.4 mm at rest at the
  defaults). Part of the blade set, so the disks stay plain plates.
- **Cable**: 8 mm passage through every disk on the 45 deg diagonal, clear of feet, posts and
  screws (`channel_ports` names it `cable`).
- **check** messages: crossing thinner than the 0.8 mm minimum feature (`taper x blade_t_mm`);
  disk too small for the kit pattern; feet outside the disks; `range_deg` beyond the feet's own
  contact or a stop gap under 0.5 mm; no room for the cable; hub screw access cutting a blade.
  Blade thickness off the 0.4 mm line multiple is not a message (it would reject most of the
  continuous range); the coupon fits stiffness against `blade_t_mm`.

## `wrist_waterbomb`

- **Shape**: a ring of `panels` trapezoidal panels on the faces of a polygonal frustum: lower
  side `base_mm` (the polygon side, so the source's four 40 mm panels sit at its 20 mm radial
  offset), legs at `taper_deg` in the panel plane, free height `height_mm` between the tabs.
  Each panel has its waterbomb vertex C at mid-height pushed `protrusion_mm` inwards along the
  panel normal: four facets around C, six creases from C (to the four corners and,
  horizontally, to the two edge midpoints), and creases along the panel's top and bottom edges
  and along the ring's corner edges. Inwards keeps the footprint inside the disks and the fold
  towards the axis, where the 10 mm cable passage leaves room.
- **Printed folded, not flat**: the ring is one TPU 95A part printed axis vertical in its
  protruded shape, as the source printed its modules (`orientation: axis_vertical` in the
  promotion). The dispatch suggested a flat net folded after printing; I did not do that. A flat
  print has zero protrusion, and the card says the plateau collapses below 2 mm protrusion (the
  panel buckles to one side), so the protrusion has to be printed in. Printed upright, a crease
  is a wall one extrusion line thick in every layer (the source's 0.43 to 1.08 mm), which is
  what "one line at the creases" means for the slicer. Overhang fraction at that orientation
  0.04 (DfM limit 0.25).
- **Crease geometry**: the whole ring at crease thickness is one closed polyhedron, the
  mid-surface offset by +-`crease_mm`/2 with mitred vertices (exact where two faces meet,
  least squares where more do), so the ring's corners keep the full crease thickness. Facets
  are pads of `facet_mm` on it, inset half a 1.2 mm crease band from every crease; the tabs are
  `facet_mm` rings. A first version built the crease layer from overlapping slabs: at the
  ring corners a layer's wall dropped to `crease_mm`/sqrt(2) (0.38 mm at 0.54), and 7 of the 128
  range corners gave valid solids whose STL leaked at the vertex C. The polyhedron has neither
  problem.
- **Minimum crease the template enforces: 0.40 mm** (one 0.4 mm line; Bambu Studio's Arachne
  wall generator, its default, keeps beads down to 85 % of the nozzle, 0.34 mm). Measured on
  the section through the horizontal creases (a print layer): wall at least 0.400 mm at
  `crease_mm` 0.40 and 0.542 mm at 0.54, ring corners included
  (`test_waterbomb_crease_is_one_line_in_a_print_layer`). `check` also reports a crease above
  0.75 of `facet_mm` (the source's ratios are 0.29 to 0.72); at that ratio the creases do not
  lead the fold. The slice step must keep the Arachne generator for this brick.
- **Disks and tabs**: 63 mm disks (`WB_DISK_D_MM`, the iso50 footprint; the source used 62 and
  65 mm). Each end of the ring is a 5 mm vertical tab that slides over a polygonal boss on its
  disk (0.15 mm per side) and takes one radial 2 mm pin per panel (2 x 6 mm dowels, 8 at the
  defaults, in the BOM). The panels are clocked so the pins sit farthest from the hub screws;
  the hub screws' counterbores run through the hub boss, so the screws go in before the ring is
  pinned and come out after it is pulled off. The hub disk prints boss up
  (`wrist_axis_reversed`), the mount disk and the ring `wrist_axis_vertical`.
- **check** messages: crease under 0.40 mm or above 0.75 of the facet; ring corners outside
  the 63 mm disks (with the base it would need); upper side too small for the hub boss around
  the cable passage; a pin running into a hub screw counterbore.

## Ranges and contracts changed (YAML, each marked there)

| Brick | Change | Why |
|---|---|---|
| `wrist_cross_flexure` | `outer_d_mm` 30-80 (default 50) -> 52-63 (default 56) | the kit hub pattern (42 mm circle, 6.5 mm counterbores) needs 50.1 mm with a 0.8 mm wall outside the counterbores (52 mm leaves 1.75 mm); the dispatch asks for the iso50 footprint, 63 mm |
| `wrist_waterbomb` | `panels` 3-6 -> 3-4 | five or six panels with `base_mm` >= 37.5 put the ring corners 32 mm or more from the axis, outside a 63 mm disk at every base in the range |
| `wrist_waterbomb` | `printability.min_wall_mm.tpu95a` 0.8 -> 0.38 | the creases (0.40 mm minimum) are the brick's walls; 0.02 mm is the STL chord the DfM thickness sampler sees |

Not narrowed, reported by `check` instead because they depend on another parameter:
`base_mm` above 41.8 to 42.3 mm with four panels (three fit to 50 mm); `range_deg` 45 with
`blade_len_mm` 10 (the feet touch at about 36 deg); `taper x blade_t_mm` under 0.8 mm;
`crease_mm` above 0.75 x `facet_mm`; a small upper side at large `taper_deg` and `height_mm`.

Range corners (full factorial, every part one valid watertight solid, bbox X equal to
`passive_wrist_depth_mm` within 0.3 mm in all): `wrist_cross_flexure` 384 corners, 216 clean;
96 report a thin crossing (`blade_t_mm` 0.8 with `taper` 0.4), 96 report `range_deg` 45
beyond the feet (`blade_len_mm` 10). `wrist_waterbomb` 128 corners, 48 clean; 32 report
`crease_mm` 1.1 over `facet_mm` 1.2, 32 the four-panel 50 mm ring outside the disks, 32 a too
small upper side (all at `taper_deg` 16: three panels except the 30 mm height on a 50 mm base,
and four panels at 45 mm on a 37.5 mm base); 80 corners have at least one message.

## Shared rules and compiler (grammar code, so changed here with this note)

- `biogripper/grammar/bricks.py`: `passive_wrist_depth_mm` includes disks and feet (above).
- `biogripper/grammar/validate.py`: the passive branch of `_wrist_depth_mm` drops its +10 mm
  allowance, since the depth now includes the disks.
- `biogripper/grammar/effective.py`: `parts_of` gives `2 x axes + 1` for the cross flexure and
  3 for the waterbomb; `wrist_inserts` gives the wrist's inserts (4, plus 4 per axis for a
  cross flexure unless its blades are TPU 95A); `insert_count` uses it, so the validator and
  the compiler still agree.
- `biogripper/compiler/cad/assemble.py`: a template's `part_materials(p)` and
  `part_orientations(p)` set each part's material (and mass) and print orientation;
  `hardware(p)` adds screws or pins to the BOM. Templates without them are unchanged.
- `biogripper/critics/dfm.py`: `ORIENT_UP` gains `wrist_axis_vertical` (part-frame X up) and
  `wrist_axis_reversed` (X down); the slicer wrapper reads the same table.
- `tests/grammar/test_validate.py`: the waterbomb stub test used `panels: 5`, now 3.

## Coupons

`hardware/calibration/coupons.yaml`: the cross flexure's moment against angle (three single-axis
PETG pivots at `blade_t_mm` 0.8, 1.2 and 2.0, and the default two-axis wrist for coupling and the
stops; prediction 2 E I / L, 230 N mm/rad at 1.2 mm, derived not measured), and the waterbomb's
force against compression (the source's 20 N and 15 N modules, the 0.43 mm crease and a
three-panel ring; the plateau, within +-10 % over strain 0.1 to 0.6, must show before the brick
enters an archive). The held-out coupon of each is named there.

## Questions for the orchestrator

1. MJCF: the waterbomb is an axial constant-force element; `passive_wrist` gives it two tilt
   hinges and no slide joint, so its plateau is not simulated. The sim-engineer should add a
   slide joint (and the bench a force-against-compression curve, as the promotion's
   implementation order says) before its archive.
2. The existing `wrist`, `dxl_wrist` and the mounts declare `orientation: flange_down`, which
   `ORIENT_UP` does not know, so the slicer and DfM lay them Z-up although their axis is X.
   The new `wrist_axis_vertical` key fits them; changing them is outside this dispatch.
   Resolved in `2026-10-14-print-orientation-keys.md`.
3. A crossing-angle parameter for `wrist_cross_flexure` (now fixed at 90 deg) would be a ninth
   parameter: curator's decision.
