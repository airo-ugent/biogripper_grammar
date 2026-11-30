---
id: blk_v_arranged_roller_brush_bristle_flap
name: V-arranged roller brush bristle-flap rows
organism: none - hTetro reconfigurable tiling floor-cleaning robot, per-module sweeping
  brush unit
structure: Four independently driven roller brushes mounted tangentially on the four
  sides of a block, laid out in a V-formation that funnels swept debris toward the
  vacuum inlet; each roller carries alternating axial rows of short bristles and longer
  flexible flaps. The previous iteration used four TPU roller brushes with straight
  bristle rows of unequal length, one motor driving all four through bevel gears at
  the block corners.
function: Dry-sweeps litter ahead of a HEPA-filtered vacuum so the suction only has
  to carry already-loose debris; the bristle rows dislodge particles by friction,
  the flap rows add a wiping stroke, and the brushing motion itself generates an air
  flow that suppresses dust. Independent per-brush drive lets each side run at the
  speed suited to the surface and litter type.
mechanism: Each bristle is a cantilever that deflects on contact, so the brush's normal
  and tangential cleaning forces follow from bristle stiffness, deflection and drum
  speed; the paper derives its loads from an analytical force model and then runs
  FE static and modal analysis on a single bristle and on the rolling brush to check
  deformation, stress and natural frequencies. Removing the bevel-gear chain both
  raises torque transmission efficiency and lets the brushes be speed-controlled individually
  for different floors.
bio_scale_mm:
- 250.0
- 250.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Four 250 mm x 250 mm platform blocks and the locomotion-module encoder coupler,
  3D-printed Industrial Nylon PA-12 (process not stated), Parween 2020
actuation:
- servo
- vacuum
- passive
parameters:
- name: brush_count_per_module
  min: 4
  max: 4
  unit: count
  note: four rollers mounted tangentially to each side of the block and orthogonally
    to each other
- name: v_formation_angle_deg
  min: null
  max: null
  unit: deg
  note: V-layout that directs dirt toward the bin inlet; angle not quantified in the
    excerpt
- name: module_footprint_mm
  min: 250
  max: 250
  unit: mm
  note: printed block that carries the brush unit
- name: bristle_length_mm
  min: null
  max: null
  unit: mm
  note: bristles alternate with longer flaps on the same roller; numeric lengths fall
    past the 20k-character excerpt
- name: flap_length_mm
  min: null
  max: null
  unit: mm
  note: the wiping element; described qualitatively as flap rows alternating with
    bristle rows
- name: brush_supply_voltage_V
  min: 6
  max: 14.4
  unit: V
  note: 14.4 V battery stepped to 6 V for the brush micro-metal gear motors and to
    12 V for the fans
- name: vacuum_bin_volume_m3
  min: 0.001
  max: 0.001
  unit: m^3
  note: about 5 times the previous bin, with 4 pairs of Sunon PF40281B1-0000-A99 axial
    fans and HEPA filters
- name: hinge_rotation_deg
  min: 0
  max: 180
  unit: deg
  note: each printed block rotates 180 deg at its 3 spring-suspended hinge points
references:
- doi: 10.1109/access.2020.3009120
  arxiv: null
  title: Modeling and Analysis of the Cleaning System of a Reconfigurable Tiling Robot
  year: 2020
  resolved: true
tags:
- brush
- wipe
- clean
- conform
confidence: 0.62
status: verified
restricted: false
notes: 'The only source in this seed that names TPU for the bristle element (''four
  TPU roller brushes with bristles in straight rows'', previous iteration), but it
  never says those rollers were printed, so fdm_evidence stays empty under the brief''s
  rule; the printed items it does state are the PA-12 blocks and the coupler with
  no process named, hence other_print_evidence. Recorded values as the paper gives
  them: 250 mm x 250 mm block footprint, 4 brushes, 3 hinge points each rotating 180
  deg, 0.001 m^3 bin about 5x the predecessor, 14.4 V stepped to 6 V (brush motors)
  and 12 V (fans), 12 VDC gearmotor plus 12 VDC centrifugal fan and Y-channel bin
  in the previous iteration, 4 pairs of Sunon PF40281B1-0000-A99 axial fans with HEPA.
  No force, deflection or cleaning-fraction value is available: the open-access excerpt
  ends inside Section III, before the analytical force analysis and the FE/CFD results,
  so bristle deformation and stress numbers could not be transcribed. Overlaps pad_bristle
  (bristles) and pad_core (lamella): the transferable brick idea is alternating SHORT
  BRISTLE rows and LONG FLEXIBLE FLAP rows on one rolling element, a combined brush-plus-wipe
  surface on a single printed drum, plus per-brush independent drive instead of a
  geared chain. print_scale_mm 60-120 mm is my proposal (a finger-length roller segment
  carrying 2-3 bristle/flap rows); the source''s own 250 mm scale is a floor module
  far too large for a gripper brick, so I scaled to the library''s finger size while
  keeping the row-alternation pattern. No embedded instructions found.'
provenance:
  query: cylindrical brush cleaning robot contact force
  seed: w011
  source: openalex
  worker: w011
  batch: 4
---

# V-arranged roller brush bristle-flap rows

Organism: none - hTetro reconfigurable tiling floor-cleaning robot, per-module sweeping brush unit.

Structure. Four independently driven roller brushes mounted tangentially on the four sides of a block, laid out in a V-formation that funnels swept debris toward the vacuum inlet; each roller carries alternating axial rows of short bristles and longer flexible flaps. The previous iteration used four TPU roller brushes with straight bristle rows of unequal length, one motor driving all four through bevel gears at the block corners.

Function. Dry-sweeps litter ahead of a HEPA-filtered vacuum so the suction only has to carry already-loose debris; the bristle rows dislodge particles by friction, the flap rows add a wiping stroke, and the brushing motion itself generates an air flow that suppresses dust. Independent per-brush drive lets each side run at the speed suited to the surface and litter type.

Mechanism. Each bristle is a cantilever that deflects on contact, so the brush's normal and tangential cleaning forces follow from bristle stiffness, deflection and drum speed; the paper derives its loads from an analytical force model and then runs FE static and modal analysis on a single bristle and on the rolling brush to check deformation, stress and natural frequencies. Removing the bevel-gear chain both raises torque transmission efficiency and lets the brushes be speed-controlled individually for different floors.

Scale: organism 250 to 250 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Four 250 mm x 250 mm platform blocks and the locomotion-module encoder coupler, 3D-printed Industrial Nylon PA-12 (process not stated), Parween 2020

References:
- Modeling and Analysis of the Cleaning System of a Reconfigurable Tiling Robot (2020), doi:10.1109/access.2020.3009120

Notes. The only source in this seed that names TPU for the bristle element ('four TPU roller brushes with bristles in straight rows', previous iteration), but it never says those rollers were printed, so fdm_evidence stays empty under the brief's rule; the printed items it does state are the PA-12 blocks and the coupler with no process named, hence other_print_evidence. Recorded values as the paper gives them: 250 mm x 250 mm block footprint, 4 brushes, 3 hinge points each rotating 180 deg, 0.001 m^3 bin about 5x the predecessor, 14.4 V stepped to 6 V (brush motors) and 12 V (fans), 12 VDC gearmotor plus 12 VDC centrifugal fan and Y-channel bin in the previous iteration, 4 pairs of Sunon PF40281B1-0000-A99 axial fans with HEPA. No force, deflection or cleaning-fraction value is available: the open-access excerpt ends inside Section III, before the analytical force analysis and the FE/CFD results, so bristle deformation and stress numbers could not be transcribed. Overlaps pad_bristle (bristles) and pad_core (lamella): the transferable brick idea is alternating SHORT BRISTLE rows and LONG FLEXIBLE FLAP rows on one rolling element, a combined brush-plus-wipe surface on a single printed drum, plus per-brush independent drive instead of a geared chain. print_scale_mm 60-120 mm is my proposal (a finger-length roller segment carrying 2-3 bristle/flap rows); the source's own 250 mm scale is a floor module far too large for a gripper brick, so I scaled to the library's finger size while keeping the row-alternation pattern. No embedded instructions found.
