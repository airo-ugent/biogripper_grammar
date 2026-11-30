---
id: blk_printed_rack_and_pinion_jaw_stage
name: Printed rack-and-pinion jaw stage
organism: None in source (geared prismatic stage; no organism claimed)
structure: A single-link underwater arm whose gripper travels vertically on a custom
  3D-printed rack-and-pinion stage, with rotary encoders on the joints for motion
  feedback and sealing arranged to keep water out of the electro-mechanical package
  during actuation.
function: It converts a servo's rotation into a controlled linear travel of the gripper
  for submerged pick-and-place, and the challenge the authors name as governing is
  water-ingress prevention during actuation rather than grip force.
mechanism: The pinion rides on the actuator axis and the rack carries the gripper,
  so the stroke is set by the tooth geometry and the turn count; the abstract credits
  that printed stage together with encoder feedback for the precision of the vertical
  movement. Because the pair is printed and works wet, the moving stroke is also the
  seal line, which is why ingress during actuation is treated as the key problem.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Custom 3D-printed rack-and-pinion vertical gripper stage on a single-link servo-driven
  underwater manipulator (material and process not stated in the abstract), Gupta
  et al. 2025
actuation:
- servo
parameters:
- name: stroke length
  min: null
  max: null
  unit: mm
  note: the stage's whole purpose is a selectable linear travel; no value in the abstract
- name: pinion tooth module
  min: null
  max: null
  unit: mm
  note: not reported; printed teeth need roughly 0.4 mm features, so module is the
    first constraint a template must expose
- name: pinion turns per unit stroke
  min: null
  max: null
  unit: rev/mm
  note: not reported; this is the ratio that couples servo angle to jaw travel and
    a brick should carry it
- name: encoders per joint
  min: 1
  max: 1
  unit: count
  note: rotary encoders for motion feedback with a Simulink closed loop, so a printed
    stage should reserve a bore or boss for one
references:
- doi: 10.1145/3787370.3787430
  arxiv: null
  title: Design and Control of a Single-Link Underwater Manipulator with Servo-Driven
    Gripper for Precise Pick-and-Place Operations
  year: 2025
  resolved: true
tags:
- reach
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: shares the rotary-to-linear job with blk_self_locking_leadscrew_finger_joint
  and differs in being backdrivable where that leadscrew locks, so the two are alternative
  jaw drives rather than duplicates; its sealing problem maps onto blk_bristle_seal_with_sliding_membrane_wiper,
  the library''s existing answer to a wet sliding interface. Weakest card of the seed:
  abstract only, no dimension, material or force value, so both scales are my estimates
  and most parameters are null. Kept because a gripper that gets rinsed or works wet
  must seal its one moving stroke, which is a real constraint on a printed prismatic
  brick.'
provenance:
  query: robot gripper cleaning wiping servo 3D printed
  seed: v028
  source: s2
  worker: v028
  batch: 2
---

# Printed rack-and-pinion jaw stage

Organism: None in source (geared prismatic stage; no organism claimed).

Structure. A single-link underwater arm whose gripper travels vertically on a custom 3D-printed rack-and-pinion stage, with rotary encoders on the joints for motion feedback and sealing arranged to keep water out of the electro-mechanical package during actuation.

Function. It converts a servo's rotation into a controlled linear travel of the gripper for submerged pick-and-place, and the challenge the authors name as governing is water-ingress prevention during actuation rather than grip force.

Mechanism. The pinion rides on the actuator axis and the rack carries the gripper, so the stroke is set by the tooth geometry and the turn count; the abstract credits that printed stage together with encoder feedback for the precision of the vertical movement. Because the pair is printed and works wet, the moving stroke is also the seal line, which is why ingress during actuation is treated as the key problem.

Scale: organism 20 to 60 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Custom 3D-printed rack-and-pinion vertical gripper stage on a single-link servo-driven underwater manipulator (material and process not stated in the abstract), Gupta et al. 2025

References:
- Design and Control of a Single-Link Underwater Manipulator with Servo-Driven Gripper for Precise Pick-and-Place Operations (2025), doi:10.1145/3787370.3787430

Notes. OVERLAP: shares the rotary-to-linear job with blk_self_locking_leadscrew_finger_joint and differs in being backdrivable where that leadscrew locks, so the two are alternative jaw drives rather than duplicates; its sealing problem maps onto blk_bristle_seal_with_sliding_membrane_wiper, the library's existing answer to a wet sliding interface. Weakest card of the seed: abstract only, no dimension, material or force value, so both scales are my estimates and most parameters are null. Kept because a gripper that gets rinsed or works wet must seal its one moving stroke, which is a real constraint on a printed prismatic brick.
