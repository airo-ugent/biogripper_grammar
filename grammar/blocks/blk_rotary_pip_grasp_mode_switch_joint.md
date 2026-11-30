---
id: blk_rotary_pip_grasp_mode_switch_joint
name: Rotary PIP grasp-mode switch joint
organism: none (engineered joint; the paper names no organism, it only borrows the
  human proximal interphalangeal label for the joint location)
structure: A rotary mechanism installed at the joint one level below the knuckle of
  an underactuated linkage finger, between the straight-line pinch loop and the enveloping
  loop.
function: Switches the same single-servo finger between a precision pinch pose and
  a powerful enveloping grasp, so one gripper handles thin flat items and large objects
  without a second actuator per finger.
mechanism: 'Rotating that joint changes which of the two optimized loops presents
  the fingertip to the object: in one pose the straight-line loop governs and the
  tips close on a vertical path, in the other the envelope loop governs and the phalanges
  wrap with uniform contact force. The abstract states the switching function and
  the joint''s position but not the selection or locking detail, so the exact detent
  is unresolved.'
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 18.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: grasping modes selectable
  min: 2
  max: 2
  unit: count
  note: 'stated implicitly: precise pinching and powerful grasping, switched at the
    rotary joint'
- name: joint rotation between modes
  min: null
  max: null
  unit: deg
  note: not reported in the abstract
- name: rotary joint diameter
  min: 18
  max: 35
  unit: mm
  note: not reported; proposed so it can carry a printed detent and pin at a finger-joint
    scale
- name: detent or holding torque
  min: null
  max: null
  unit: N m
  note: not reported; a mode switch must resist the grasp load or it drifts
- name: envelope-loop force uniformity
  min: null
  max: null
  unit: ratio
  note: the paper's optimization indicator is uniformity of force distribution; the
    value is not in the abstract
references:
- doi: 10.1109/lra.2024.3369941
  arxiv: null
  title: Optimal Design of Linkage-Driven Underactuated Hand for Precise Pinching
    and Powerful Grasping
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Behaviour batch 02 gap 2 asks for verbatim: ''linkage fingers that keep a
  parallel pinch and switch to an enveloping grasp''. Relevance to our task set: one
  servo moving a finger between a flat-cloth pinch and a bottle wrap is the cheapest
  route to the eight object targets. Overlap: extends blk_single_servo_linkage_coupled_finger
  (bricks.json:3753, parked) and blk_single_dof_four_bar_finger_linkage (bricks.json:3741);
  the lockable-pose half also touches blk_beetle_wing_over_centre_self_locking_joint
  (bricks.json:718) if the detent turns out to be a passive over-centre. Weak card:
  from the abstract alone there is no dimension, no material, no print statement and
  no angle, so the curator should either merge it into the straight-line card above
  (same paper, same finger) or fetch the RA-L full text before promoting. bio_scale_mm
  [15,25] mm is the human proximal interphalangeal joint used as the label''s scale
  anchor (general anatomy, not source-reported).'
provenance:
  query: linkage-driven underactuated finger printed servo
  seed: k007
  source: s2
  worker: k007
  batch: 2
---

# Rotary PIP grasp-mode switch joint

Organism: none (engineered joint; the paper names no organism, it only borrows the human proximal interphalangeal label for the joint location).

Structure. A rotary mechanism installed at the joint one level below the knuckle of an underactuated linkage finger, between the straight-line pinch loop and the enveloping loop.

Function. Switches the same single-servo finger between a precision pinch pose and a powerful enveloping grasp, so one gripper handles thin flat items and large objects without a second actuator per finger.

Mechanism. Rotating that joint changes which of the two optimized loops presents the fingertip to the object: in one pose the straight-line loop governs and the tips close on a vertical path, in the other the envelope loop governs and the phalanges wrap with uniform contact force. The abstract states the switching function and the joint's position but not the selection or locking detail, so the exact detent is unresolved.

Scale: organism 15 to 25 mm; proposed brick 18 to 35 mm.

References:
- Optimal Design of Linkage-Driven Underactuated Hand for Precise Pinching and Powerful Grasping (2024), doi:10.1109/lra.2024.3369941

Notes. Behaviour batch 02 gap 2 asks for verbatim: 'linkage fingers that keep a parallel pinch and switch to an enveloping grasp'. Relevance to our task set: one servo moving a finger between a flat-cloth pinch and a bottle wrap is the cheapest route to the eight object targets. Overlap: extends blk_single_servo_linkage_coupled_finger (bricks.json:3753, parked) and blk_single_dof_four_bar_finger_linkage (bricks.json:3741); the lockable-pose half also touches blk_beetle_wing_over_centre_self_locking_joint (bricks.json:718) if the detent turns out to be a passive over-centre. Weak card: from the abstract alone there is no dimension, no material, no print statement and no angle, so the curator should either merge it into the straight-line card above (same paper, same finger) or fetch the RA-L full text before promoting. bio_scale_mm [15,25] mm is the human proximal interphalangeal joint used as the label's scale anchor (general anatomy, not source-reported).
