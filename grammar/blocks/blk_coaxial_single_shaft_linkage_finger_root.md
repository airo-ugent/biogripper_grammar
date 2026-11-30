---
id: blk_coaxial_single_shaft_linkage_finger_root
name: Coaxial single-shaft linkage finger root
organism: none surveyed (engineered coaxial link stack; the abstraction is one knuckle
  driving a whole digit, as a single flexor does)
structure: A finger-root block on one shaft carrying the Hoeckens crank, the output
  rocker, both parallelogram loops and the four-bar push links as coaxial printed
  plates, with the chute limit and the spring anchors built into the same block. Two
  mirrored blocks make a whole hand from one linear actuator.
function: Puts the entire multi-link finger on one axis and one input, so a single
  printed module bolts to a gripper base and gives pinch, scoop and envelop modes
  without routing tendons along the finger or adding wrist hardware. It also gives
  a tool or pad carried on the tip a fixed datum.
mechanism: Sharing axes collapses the linkage set into one planar chain with a common
  ground, so input crank, orientation-preserving parallelogram and mode-switch four-bar
  all pivot on the same pin and their relative angles become the design variables.
  A vertical stopper with a tension spring and an end-chute limit replace position
  control with geometry, and the springs reset the stack between strokes. Two mirrored
  modules on one actuator let one finger block a sheet while the other scoops under
  it.
bio_scale_mm:
- 40.0
- 122.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence:
- Hockens-A Hand disassembled into individual parts and printed as PLA on a Bamboo
  Lab A1 or P1S filament printer, one hand of two symmetrical fingers driven by a
  single linear actuator, Guo Wang Zhang 2025
other_print_evidence: []
actuation:
- other
- servo
- passive
- host_jaw
parameters:
- name: fingers_per_hand
  min: 2
  max: 2
  unit: count
  note: the embodiment is two symmetrical fingers
- name: actuators_per_hand
  min: 1
  max: 1
  unit: count
  note: one linear actuator drives every link through the shared axis
- name: shared_shaft_diameter
  min: 4.0
  max: 4.0
  unit: mm
  note: the named steel shaft; print the bores to press-fit or bearing-fit it
- name: grasp_span
  min: 0.0
  max: 122.0
  unit: mm
  note: measured linear grasping range of the printed hand
- name: vertical_lift
  min: 0.0
  max: 87.0
  unit: mm
  note: measured lifting height of the printed hand
- name: tip_workspace_area
  min: 153.95
  max: 153.95
  unit: mm^2
  note: area swept by one 55 mm tip path
- name: coarse_angle_sensitivity
  min: 0.3174
  max: 0.3174
  unit: deg/mm
  note: 'crank-length sensitivity: set the scoop angle by lengthening this bar'
- name: fine_angle_sensitivity
  min: -0.62
  max: -0.62
  unit: deg/mm
  note: 'rocker-length sensitivity below 60 mm: set it by shortening this bar'
references:
- doi: null
  arxiv: '2510.13535'
  title: A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping
    and Self-Adaptive Grasping in Environmental Constraints
  year: 2025
  resolved: true
tags:
- grasp
- reach
confidence: 0.75
status: parked
restricted: false
notes: 'Integration brick, not new physics: it states which of the other linkage cards
  go on one shaft and how the pair mirrors, the part a template library must get right
  and which the paper states plainly (single actuator, coaxial configuration, two
  symmetrical fingers, parts printed individually in PLA). Overlap: competes with
  finger_root, dxl_joint, dxl_wrist and rq85_finger mounts for the same slot, and
  with blk_single_servo_linkage_coupled_finger (parked) and blk_single_dof_four_bar_finger_linkage
  for the one-input-per-finger role; it adds the coaxial-stack pattern plus printed
  evidence and the span, lift and sensitivity numbers those lack. It is also the cheapest
  mount for a tool-carrying finger, since the shared axis is the datum. print_scale_mm
  [50,120] and bio_scale_mm [40,122] both derive from the source''s own printed hand
  (122 mm span, 87 mm lift, 55 mm phalanx); there is no organism, so bio_scale_mm
  is a footprint proxy and must not be read as biology. Doubt: coaxial plates concentrate
  wear and stack tolerance error on one pin, and the source reports no load rating,
  motor size or cycle count for the printed pivots, so PLA joints are the unverified
  element and the likely wear point under repeated scraping.'
provenance:
  query: Hoeckens linkages scooping
  seed: f03
  source: arxiv
  worker: f03
  batch: 2
---

# Coaxial single-shaft linkage finger root

Organism: none surveyed (engineered coaxial link stack; the abstraction is one knuckle driving a whole digit, as a single flexor does).

Structure. A finger-root block on one shaft carrying the Hoeckens crank, the output rocker, both parallelogram loops and the four-bar push links as coaxial printed plates, with the chute limit and the spring anchors built into the same block. Two mirrored blocks make a whole hand from one linear actuator.

Function. Puts the entire multi-link finger on one axis and one input, so a single printed module bolts to a gripper base and gives pinch, scoop and envelop modes without routing tendons along the finger or adding wrist hardware. It also gives a tool or pad carried on the tip a fixed datum.

Mechanism. Sharing axes collapses the linkage set into one planar chain with a common ground, so input crank, orientation-preserving parallelogram and mode-switch four-bar all pivot on the same pin and their relative angles become the design variables. A vertical stopper with a tension spring and an end-chute limit replace position control with geometry, and the springs reset the stack between strokes. Two mirrored modules on one actuator let one finger block a sheet while the other scoops under it.

Scale: organism 40 to 122 mm; proposed brick 50 to 120 mm.

FDM evidence:
- Hockens-A Hand disassembled into individual parts and printed as PLA on a Bamboo Lab A1 or P1S filament printer, one hand of two symmetrical fingers driven by a single linear actuator, Guo Wang Zhang 2025

References:
- A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping and Self-Adaptive Grasping in Environmental Constraints (2025), arXiv:2510.13535

Notes. Integration brick, not new physics: it states which of the other linkage cards go on one shaft and how the pair mirrors, the part a template library must get right and which the paper states plainly (single actuator, coaxial configuration, two symmetrical fingers, parts printed individually in PLA). Overlap: competes with finger_root, dxl_joint, dxl_wrist and rq85_finger mounts for the same slot, and with blk_single_servo_linkage_coupled_finger (parked) and blk_single_dof_four_bar_finger_linkage for the one-input-per-finger role; it adds the coaxial-stack pattern plus printed evidence and the span, lift and sensitivity numbers those lack. It is also the cheapest mount for a tool-carrying finger, since the shared axis is the datum. print_scale_mm [50,120] and bio_scale_mm [40,122] both derive from the source's own printed hand (122 mm span, 87 mm lift, 55 mm phalanx); there is no organism, so bio_scale_mm is a footprint proxy and must not be read as biology. Doubt: coaxial plates concentrate wear and stack tolerance error on one pin, and the source reports no load rating, motor size or cycle count for the printed pivots, so PLA joints are the unverified element and the likely wear point under repeated scraping.
