---
id: blk_straight_line_pinch_switching_to_wrap
name: Straight-line pinch switching to wrap
organism: None surveyed (engineered straight-line linkage; the behaviour it reproduces
  is a digit going from precision pinch to power grasp)
structure: Two fingers, each a modified Hoecken straight-line linkage in which one
  member is replaced by a pair of differential links, arranged as a double parallelogram,
  with a differential spring mechanism at the input.
function: The fingertips approach each other on a straight path so thin and flat things
  are pinched parallel-jaw style; when a finger meets an obstacle it yields and curls
  inward, wrapping the same object instead of crushing it.
mechanism: 'The double parallelogram holds the two fingertip faces parallel during
  conventional pinching while the Hoecken geometry keeps the stroke linear. The differential
  links plus spring let contact force reconfigure the linkage mid-stroke: the blocked
  finger converts its remaining input stroke into inward travel, so an adaptive envelope
  appears without an extra actuator and without sensing. A single linear actuator
  can drive the whole thing (the prototype used one actuator per finger for convenience);
  kinematic and force models, including spring opening versus geometry, characterise
  both modes.'
bio_scale_mm:
- 100.0
- 200.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Prototype hand printed in PLA, 3D-printing process not stated by the authors, Guo
  & Zhang 2025
actuation:
- servo
- passive
- other
parameters:
- name: linear pinching span
  min: 150
  max: 200
  unit: mm
  note: reported as about 200 mm of linear pinch opening
- name: fingers
  min: 2
  max: 2
  unit: count
  note: mirrored pair
- name: parallelogram loops per finger
  min: 2
  max: 2
  unit: count
  note: holds fingertip parallelism
- name: linear actuators
  min: 1
  max: 2
  unit: count
  note: one suffices by design, prototype used one per finger
- name: grasp modes from one stroke
  min: 2
  max: 2
  unit: count
  note: parallel pinch, then contact-triggered envelope
- name: differential spring rate
  min: null
  max: null
  unit: N/mm
  note: sets the contact force at which the linkage switches; swept in their force
    analysis, values not in the abstract
- name: replaced-member length (Hoecken to Hoecken-D)
  min: null
  max: null
  unit: mm
  note: the one-member-to-differential-links change is the whole design; geometry
    table is in the full text
references:
- doi: null
  arxiv: '2510.13553'
  title: 'Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive
    Grasping'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps blk_peaucellier_straight_line_pinch_joint (straight-line pinch) and
  the parked blk_single_servo_linkage_coupled_finger (one actuator, adaptive finger),
  plus blk_differential_two_joint_finger_drive for the differential member. What it
  adds is a single stroke that changes mode under contact, which is exactly the wipe-then-grab
  transition the gripper needs, and it is a PLA print. I put the print in other_print_evidence
  and not fdm_evidence because the abstract says only ''PLA-based 3D printing'' without
  naming fused filament; PLA strongly suggests a filament machine but the rule is
  not to infer the process. bio_scale_mm has no organism behind it, so I used the
  printed gripper''s own linear pinching span as the functional-unit proxy; print_scale_mm
  is a single finger''s parallelogram and differential links at gripper scale, kept
  under 150 mm so it stays inside the brick size window. Abstract-only source: spring
  rates and link lengths still to be read from the full text.'
provenance:
  query: linkage-driven finger
  seed: k001
  source: arxiv
  worker: k001
  batch: 2
---

# Straight-line pinch switching to wrap

Organism: None surveyed (engineered straight-line linkage; the behaviour it reproduces is a digit going from precision pinch to power grasp).

Structure. Two fingers, each a modified Hoecken straight-line linkage in which one member is replaced by a pair of differential links, arranged as a double parallelogram, with a differential spring mechanism at the input.

Function. The fingertips approach each other on a straight path so thin and flat things are pinched parallel-jaw style; when a finger meets an obstacle it yields and curls inward, wrapping the same object instead of crushing it.

Mechanism. The double parallelogram holds the two fingertip faces parallel during conventional pinching while the Hoecken geometry keeps the stroke linear. The differential links plus spring let contact force reconfigure the linkage mid-stroke: the blocked finger converts its remaining input stroke into inward travel, so an adaptive envelope appears without an extra actuator and without sensing. A single linear actuator can drive the whole thing (the prototype used one actuator per finger for convenience); kinematic and force models, including spring opening versus geometry, characterise both modes.

Scale: organism 100 to 200 mm; proposed brick 80 to 150 mm.

Other print evidence (not FDM):
- Prototype hand printed in PLA, 3D-printing process not stated by the authors, Guo & Zhang 2025

References:
- Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive Grasping (2025), arXiv:2510.13553

Notes. Overlaps blk_peaucellier_straight_line_pinch_joint (straight-line pinch) and the parked blk_single_servo_linkage_coupled_finger (one actuator, adaptive finger), plus blk_differential_two_joint_finger_drive for the differential member. What it adds is a single stroke that changes mode under contact, which is exactly the wipe-then-grab transition the gripper needs, and it is a PLA print. I put the print in other_print_evidence and not fdm_evidence because the abstract says only 'PLA-based 3D printing' without naming fused filament; PLA strongly suggests a filament machine but the rule is not to infer the process. bio_scale_mm has no organism behind it, so I used the printed gripper's own linear pinching span as the functional-unit proxy; print_scale_mm is a single finger's parallelogram and differential links at gripper scale, kept under 150 mm so it stays inside the brick size window. Abstract-only source: spring rates and link lengths still to be read from the full text.
