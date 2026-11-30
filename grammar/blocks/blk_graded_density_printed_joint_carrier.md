---
id: blk_graded_density_printed_joint_carrier
name: Graded-density printed joint carrier
organism: Mammalia long bone (trabecular bone of an epiphysis, e.g. Homo sapiens femur
  head)
structure: 'The spongy trabeculae inside a vertebrate long bone are not uniform: struts
  thicken along the principal stress trajectories and open up where load is low, so
  one bone carries its loads with a built-in density map rather than one wall thickness.
  The printed counterpart is a Dynamixel joint carrier or wrist link whose infill
  fraction, wall count and rib spacing are stepped across the part instead of set
  once globally.'
function: It transmits joint and contact loads with the least mass the local stress
  allows, which is what lets a limb swing fast and cheaply and keeps metabolic cost
  down. In a gripper it trims the inertia a small servo must reverse at the wrist,
  buying faster stroke reversal for wiping and brushing without a larger motor.
mechanism: 'Stress-matched material placement: solid where the stress concentrates,
  hollow where it does not. Bruce used exactly this freedom, controlling the internal
  density of its printed components to cut mass while keeping strength in the high-stress
  regions (its femur cross-section is drawn as variable-density zones), and reports
  that about 80% of the joint and link structure was printed, with the 47.18 kg body
  mass carried by a carbon-fibre/aluminium composite core for torsional rigidity.'
bio_scale_mm:
- 5.0
- 50.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Joint and link parts with graded internal density, roughly 80% of the structural
  parts of the robot, 3D printed with process and material unstated, Steindl et al.
  2020
- 'Single-density FDM control point for the same part class: TPU spring printed at
  50% grid infill, 3 walls, 0.2 mm layers, with stiffness deviating 3% from FEA because
  of FDM anisotropy, Hidalgo Pisco et al. 2026'
actuation:
- passive
parameters:
- name: printed_structural_fraction
  min: 80
  max: 100
  unit: '%'
  note: share of joints and links printed in the source robot; upper bound is my own
    extrapolation to a full brick
- name: infill_density
  min: 50
  max: 50
  unit: '%'
  note: the only numeric density the sources give, and it is a single global value
    (FDM TPU spring); no graded value is reported
- name: layer_height
  min: 0.2
  max: 0.2
  unit: mm
  note: FDM print setting from the companion paper, relevant because wall orientation
    drives the anisotropy
- name: wall_line_count
  min: 3
  max: 3
  unit: count
  note: outer shell thickness control, the cheapest way to grade a printed link
- name: link_length
  min: 65
  max: 365
  unit: mm
  note: source link scale, animal-sized; gripper links sit at the low end or below
- name: stiffness_vs_fea_deviation
  min: 3
  max: 3
  unit: '%'
  note: measured error to expect when a graded FDM part replaces an isotropic FEA
    model
references:
- doi: null
  arxiv: '2011.00523'
  title: Bruce -- Design and Development of a Dynamic Hexapod Robot
  year: 2020
  resolved: true
- doi: null
  arxiv: '2609.19367'
  title: Design and Experimental Validation of a 3D Printed Torsional Series Elastic
    Actuator for Safe Human Robot Interaction
  year: 2026
  resolved: true
tags:
- wipe
- brush
confidence: 0.55
status: verified
restricted: false
notes: 'Weakest card of the seed and deliberately flagged: no source here printed
  a graded-density gripper part, so fdm_evidence is empty and the numbers are either
  global print settings or the source''s single 50% infill value. Value is for dxl_wrist
  and dxl_joint (both pending_drawing, no sources): it argues that a Dynamixel carrier/housing
  can be one printed part whose density is stepped to cut reflected inertia, and that
  the companion paper''s 3% FEA-to-FDM gap is the tolerance to design against. Overlaps
  flexure only in being monolithic, and does not duplicate conforming-pad bricks.
  Tags are indirect by my own reasoning (lower inertia enables faster reversal of
  a wiping/brushing stroke), not stated by either source. bio_scale_mm is my estimate
  for a mammalian epiphyseal trabecular region; the papers report no biological dimension.'
provenance:
  query: series elastic actuator printed
  seed: s167
  source: arxiv
  worker: s167
  batch: 1
---

# Graded-density printed joint carrier

Organism: Mammalia long bone (trabecular bone of an epiphysis, e.g. Homo sapiens femur head).

Structure. The spongy trabeculae inside a vertebrate long bone are not uniform: struts thicken along the principal stress trajectories and open up where load is low, so one bone carries its loads with a built-in density map rather than one wall thickness. The printed counterpart is a Dynamixel joint carrier or wrist link whose infill fraction, wall count and rib spacing are stepped across the part instead of set once globally.

Function. It transmits joint and contact loads with the least mass the local stress allows, which is what lets a limb swing fast and cheaply and keeps metabolic cost down. In a gripper it trims the inertia a small servo must reverse at the wrist, buying faster stroke reversal for wiping and brushing without a larger motor.

Mechanism. Stress-matched material placement: solid where the stress concentrates, hollow where it does not. Bruce used exactly this freedom, controlling the internal density of its printed components to cut mass while keeping strength in the high-stress regions (its femur cross-section is drawn as variable-density zones), and reports that about 80% of the joint and link structure was printed, with the 47.18 kg body mass carried by a carbon-fibre/aluminium composite core for torsional rigidity.

Scale: organism 5 to 50 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Joint and link parts with graded internal density, roughly 80% of the structural parts of the robot, 3D printed with process and material unstated, Steindl et al. 2020
- Single-density FDM control point for the same part class: TPU spring printed at 50% grid infill, 3 walls, 0.2 mm layers, with stiffness deviating 3% from FEA because of FDM anisotropy, Hidalgo Pisco et al. 2026

References:
- Bruce -- Design and Development of a Dynamic Hexapod Robot (2020), arXiv:2011.00523
- Design and Experimental Validation of a 3D Printed Torsional Series Elastic Actuator for Safe Human Robot Interaction (2026), arXiv:2609.19367

Notes. Weakest card of the seed and deliberately flagged: no source here printed a graded-density gripper part, so fdm_evidence is empty and the numbers are either global print settings or the source's single 50% infill value. Value is for dxl_wrist and dxl_joint (both pending_drawing, no sources): it argues that a Dynamixel carrier/housing can be one printed part whose density is stepped to cut reflected inertia, and that the companion paper's 3% FEA-to-FDM gap is the tolerance to design against. Overlaps flexure only in being monolithic, and does not duplicate conforming-pad bricks. Tags are indirect by my own reasoning (lower inertia enables faster reversal of a wiping/brushing stroke), not stated by either source. bio_scale_mm is my estimate for a mammalian epiphyseal trabecular region; the papers report no biological dimension.
