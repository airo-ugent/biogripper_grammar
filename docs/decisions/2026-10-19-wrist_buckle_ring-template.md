# 2026-10-19: `wrist_buckle_ring` template

Brick: `wrist_buckle_ring` (family wrist, passive), template `WristBuckleRingCAD` in
`biogripper/compiler/cad/buckle_ring.py`. Decided by the cad-engineer (Opus) on the
orchestrator's dispatch of 2026-10-19 22:25; open to change by Francis and the brick-curator.
Written by the cad-engineer, no Qwen code. Status `template` -> `available`. No parameter
range changed.

## Finding from the source card

`blk_buckling_honeycomb_bimodal_stiffness` (BiFlex, Jeong 2025, doi:10.1109/lra.2025.3605095,
arXiv 2509.17666; promotion 2026-10-15): a ring of V-shaped honeycomb beam modules around a
crossed-hinge core between two plates. Below a designed load it carries the gripper stiffly;
when one diagonal beam buckles the ring drops to a much lower stiffness and returns when the
contact ends. TPU 95A honeycomb (4 h print) with PLA plates on a Raise3D Pro3, three tunings
(one for a Robotiq 2F-85), about 20 mm of positional error absorbed, 500 g payload, switch
torques 0.96 to 1.38 N m. Tilt and beam width set the threshold, cubic in the width (card).
The curator's printability contract: honeycomb axis vertical so the beams are perimeters, beam
width whole 0.4 mm lines.

## Geometry choices

- **Stack** in the passive-wrist frame (`passive_wrist.py`: +X away from the flange, x = 0 on
  the mount face): mount disk 8 mm, ring tab 5 mm, `height_mm` of cells, ring tab 5 mm, hub
  disk 6 mm; 47 mm at the defaults. This is the waterbomb's axial rule
  (`passive_wrist_depth_mm` reads `height_mm`), so the MJCF body, the validator's TCP offset
  and the template agree without a code change (docstring updated).
- **Disks** (PETG, diameter `outer_d_mm`): the kit hub pattern as the waterbomb (mount disk:
  four inserts from its proximal face; hub disk: clearance holes with counterbores from its
  inner face, continued through its boss so the screws go in before the ring); an annular boss
  4.5 mm high and 4 mm wall that the ring's tab slides over (0.15 mm fit); 10 mm cable passage.
- **Ring** (TPU 95A, one part): two full tabs 2.0 mm thick at 0.5 mm inside the disk rim, each
  pinned to its boss with four radial 2 mm pins at 67.5 + 90 k deg (45 deg from the kit screws);
  between them `modules` chevron walls separated by 1.0 mm radial slits. Each wall is the
  revolved V of two diagonal beams leaning `tilt_deg` from the wrist axis with the apex inward
  at mid-height (apex outward would push the ring outside the disks: at the defaults the apex
  moves 5.4 mm, at 50 deg and 40 mm 23.8 mm). The wall is `beam_w_mm` wide in every print
  layer, so the slice has whole 0.4 mm lines (contract); its normal thickness is
  `beam_w_mm cos(tilt)` (1.09 mm at the defaults), and the overhang is the tilt, at most 50 deg
  (YAML `max_overhang_deg`).
- **Apex clamp**: the apex stays outside r = 7 mm (cable passage plus 2 mm); a tilt that would
  pass it is built at the largest tilt that fits and `check()` reports it (for example 50 deg
  at 40 mm on a 52 mm ring builds 40.2 deg; on a 60 mm ring 46.3 deg). The message says
  "reduced to fit", a validator warning (`GEOMETRY_WARNINGS`): the ring works, at a higher
  threshold than the tilt asked for; too narrow a module at the apex stays an error.
- Interpretation: the card's "V-shaped honeycomb modules" are taken as chevron walls revolved
  around the axis, one cell per module; the source's exact cell drawing is not in the card.
  The crossed-hinge core is left out (see open points).

## Parameters (6, as promoted)

`modules` 8 to 12 (12), `tilt_deg` 5 to 50 (25), `beam_w_mm` 0.8 to 1.6 (1.2), `height_mm` 20
to 40 (23), `outer_d_mm` 52 to 63 (60), `material` tpu95a.

The dispatch lists a buckle threshold among the parameters. It stays a consequence of tilt and
width, as the curator decided (2026-10-15): a threshold parameter would duplicate them and need
an inverse of a law that is not calibrated yet. `buckle_model(p, modulus_mpa, factor)` gives it
for the bench instead.

## Ports and parts

`mech_in: m3insert` (mount disk inserts), `mech_out: m3insert` (hub disk clearance holes), as
the other wrists; `channel_ports()`: the 10 mm cable passage. Parts `disk0` (PETG,
`wrist_axis_vertical`), `ring` (TPU 95A, `wrist_axis_vertical`), `disk1` (PETG,
`wrist_axis_reversed`): three (`effective.parts_of`), four inserts (`wrist_inserts`), eight
2 x 7 mm pins (`hardware()`). Passive by the `wrist_kind` rule.

## Stiff until the threshold: what the wrist bench needs (sim-engineer)

`buckle_model(p)` (estimates, E = 26 MPa from `params.yaml`, factor 1, not measured):

- Stiff branch: a module's chevron halves bend as guided cantilevers (12 E I / l^3, their share
  of the axial shortening sin^2 tilt) in series with the beams' axial stiffness
  (E b tn cos^2 tilt / 2 l); tilt stiffness k = k_module r_t^2 n / 2. Defaults: 2.96 N m/rad.
- Threshold: the most loaded module (2 M / (r_t n)) reaches the Euler load of the chevron as a
  column of length 2 l clamped at both ends, pi^2 E I cos(tilt) / l^2. Defaults: 0.37 N m at
  about 7 deg; 0.65 N m at tilt 5 (0.7 deg, a sharp switch), 0.05 N m at tilt 50 (soft from the
  start, 0.12 N m/rad); cubic in `beam_w_mm` (0.11, 0.37, 0.87 N m at 0.8, 1.2, 1.6 mm). The
  source's 0.96 to 1.38 N m is two to four times the default estimate; the coupon fits the
  factor.
- Bench behaviour to model: below the threshold the wrist holds the pad within k^-1 M; at the
  threshold the moment stops rising (a knee to a compliant branch, the source's ratio to fit);
  on unloading it returns to the stiff branch. Today the MJCF passive wrist is two spring
  hinges at the 500 N mm/rad placeholder with a warning (no law in `params.yaml`). A two-branch
  hinge needs no new MuJoCo feature: joint stiffness k_stiff plus a fixed tendon on the joint
  with a dead band of +-theta_th and stiffness -(k_stiff - k_soft), the same construction as the
  waterbomb's axial plateau (`build_mjcf.axial_plateau`); the hysteresis of the snap is not
  modelled. The wrists bench (D5 load) should report the switch moment and the deflection under
  the task loads on either side of it.

## Checks run

- `tests/cad/test_wrist_buckle_ring.py` (40 tests): every corner of the five numeric ranges
  (32: three valid single-solid parts, depth and diameter), print layers of radial width
  `beam_w_mm` and `modules` arcs, sensitivity (tilt, width, height, diameter), the apex clamp,
  the threshold scaling (cubic in width, monotone in tilt, linear factor), pins between the
  screws, material, coupons. `tests/cad/test_templates.py`: the passive-wrist tests now include
  the brick (defaults, one-at-a-time corners, watertight parts, materials and orientations) and
  CASES (bounding box, watertight). `tests/cad/test_assemble.py`: part count rule.
- Fixture `tests/fixtures/buckle_ring_wrist.json` (design 2a20d1ae7f0f: iso50, buckle ring at
  the defaults, palm, two six-vertebra fingers): validator ok, 27 parts, 12 inserts, 104.7 g.
  DfM `pass` with the slice (ring TPU 95A min thickness 1.08 mm, overhang fraction 0.014;
  disks 4.0 mm). Slice ok: ring 118 min, 12.5 g, 0.22 g estimated support; disks 31 and 29 min,
  12.6 and 11.3 g PETG. MJCF builds (placeholder stiffness warning).

## Open points

- No crossed-hinge core: the ring carries the axial load (gripper and payload) and the tilt
  centre is not fixed. The axial switch force is part of the coupon (`also:`); if the ring sags
  under the D5 load, a core (two PETG parts on a pinned cross hinge through the cable passage)
  is the next template change.
- The contract note says plates bolted with M3 or a second material; the template pins the
  ring to the disk bosses (the waterbomb's route), which keeps soft and hard parts separate and
  the kit screws reachable. The curator may want the note updated.
- The estimate's 2 to 4 x gap to the source torques; the TPU 95A modulus (26 MPa) is a default,
  not a measurement (Task 18).
- Under 10 modules the chevrons' chord at the apex grows; the source's honeycomb probably has
  more, smaller cells per module.
