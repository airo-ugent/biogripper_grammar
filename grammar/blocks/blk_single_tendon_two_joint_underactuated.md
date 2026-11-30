---
id: blk_single_tendon_two_joint_underactuated
name: Single-tendon two-joint underactuated finger
organism: Homo sapiens digit (one flexor tendon acting across two joints with elastic
  return); abstracted
structure: A printed two-phalanx finger hinged at both joints, a return spring in
  each joint, and one braided polyethylene wire tendon running the full length of
  the finger down its centreline, anchored at the base of the distal phalanx and led
  back to a Dynamixel MX-28T servo in the palm base.
function: One pull closes both joints in sequence so the finger wraps an object whose
  shape the controller never has to know, and the finger opens again with no second
  actuator. In the T-MO this drive scheme was deliberately left untouched so that
  grasp performance survived replacing the fingertip with a sensor.
mechanism: 'Underactuation: the tendon tensions both hinges and contact with the object
  decides where each one stops, so the morphology does the conforming that a planner
  would otherwise have to compute. Springs at both joints store the closing work and
  give a passive release the moment motor force is removed. Anchoring the tendon at
  the base of the distal link, rather than through it, leaves everything beyond the
  anchor free to be swapped.'
bio_scale_mm:
- 60.0
- 110.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- OpenHand Model O finger links 'mostly 3D-printed (using ABS plastic)', print process
  not stated in the source - James et al. 2019 (arXiv 1907.07535), design lineage
  i-HY / OpenHand (Yale)
actuation:
- tendon
- servo
- passive
parameters:
- name: joints per finger
  min: 2
  max: 2
  unit: count
  note: two hinges, two phalanges
- name: degrees of freedom per finger
  min: 1
  max: 1
  unit: count
  note: 'underactuated: two joints, one input'
- name: passive return springs per finger
  min: 2
  max: 2
  unit: count
  note: one in each joint, for release without an actuator
- name: tendons per finger
  min: 1
  max: 1
  unit: count
  note: braided polyethylene wire, central routing
- name: fingers per hand
  min: 3
  max: 3
  unit: count
  note: one fixed thumb plus two rotatable fingers
- name: hand degrees of freedom
  min: 4
  max: 4
  unit: count
  note: three finger DoF plus one coupled rotation DoF
- name: base servos
  min: 4
  max: 4
  unit: count
  note: Dynamixel MX-28T, one per DoF, all in the palm base
- name: finger length
  min: null
  max: null
  unit: mm
  note: not reported in this source; my print scale 60-120 mm follows a cobot gripper
    finger instead
references:
- doi: null
  arxiv: '1907.07535'
  title: 'Tactile Model O: Fabrication and testing of a 3D-printed, three-fingered
    tactile robot hand'
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: this is the printed, benchmarked instance of blk_human_finger_underactuated_tendon
  and sits next to blk_cable_spring_passive_finger_extension, blk_interphalangeal_tendon_coupled_hinge_chain
  and the parked blk_single_servo_linkage_coupled_finger / blk_single_dof_four_bar_finger_linkage.
  What it adds over those is a named printed hand (ABS Model O, i-HY lineage, 4 DoF
  / 4 servos) and the interface rule that the tendon is tied off at the BASE of the
  distal phalanx so the terminal brick is swappable - that rule is why this seed produced
  a separate tip card. bio_scale_mm is a human finger span I supplied, not source-reported.
  fdm_evidence empty: ABS reads as filament to a person, but the source never says
  FDM or filament, so per the rule it is filed as an unstated process.'
provenance:
  query: OpenHand underactuated
  seed: v017
  source: arxiv
  worker: v017
  batch: 2
---

# Single-tendon two-joint underactuated finger

Organism: Homo sapiens digit (one flexor tendon acting across two joints with elastic return); abstracted.

Structure. A printed two-phalanx finger hinged at both joints, a return spring in each joint, and one braided polyethylene wire tendon running the full length of the finger down its centreline, anchored at the base of the distal phalanx and led back to a Dynamixel MX-28T servo in the palm base.

Function. One pull closes both joints in sequence so the finger wraps an object whose shape the controller never has to know, and the finger opens again with no second actuator. In the T-MO this drive scheme was deliberately left untouched so that grasp performance survived replacing the fingertip with a sensor.

Mechanism. Underactuation: the tendon tensions both hinges and contact with the object decides where each one stops, so the morphology does the conforming that a planner would otherwise have to compute. Springs at both joints store the closing work and give a passive release the moment motor force is removed. Anchoring the tendon at the base of the distal link, rather than through it, leaves everything beyond the anchor free to be swapped.

Scale: organism 60 to 110 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- OpenHand Model O finger links 'mostly 3D-printed (using ABS plastic)', print process not stated in the source - James et al. 2019 (arXiv 1907.07535), design lineage i-HY / OpenHand (Yale)

References:
- Tactile Model O: Fabrication and testing of a 3D-printed, three-fingered tactile robot hand (2019), arXiv:1907.07535

Notes. Overlap: this is the printed, benchmarked instance of blk_human_finger_underactuated_tendon and sits next to blk_cable_spring_passive_finger_extension, blk_interphalangeal_tendon_coupled_hinge_chain and the parked blk_single_servo_linkage_coupled_finger / blk_single_dof_four_bar_finger_linkage. What it adds over those is a named printed hand (ABS Model O, i-HY lineage, 4 DoF / 4 servos) and the interface rule that the tendon is tied off at the BASE of the distal phalanx so the terminal brick is swappable - that rule is why this seed produced a separate tip card. bio_scale_mm is a human finger span I supplied, not source-reported. fdm_evidence empty: ABS reads as filament to a person, but the source never says FDM or filament, so per the rule it is filed as an unstated process.
