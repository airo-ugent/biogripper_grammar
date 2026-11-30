---
id: blk_servo_slider_latches_fingertip_joint
name: Servo slider latches fingertip joint
organism: None named in the source (Wang 2023 rigid-flexible gripper); the library's
  closest biology is avian digital tendon locking, blk_bird_tendon_lock
structure: 'Three fingers on palm revolute joints, each carrying a prismatic slider
  that travels along the finger. Behind the fingertip joint are two parallel paths:
  a rigid link taken from the finger servo, and a torsion spring with two groups of
  cables run by a small embedded motor.'
function: One hand that is a precise, high-load rigid gripper when the slider is up
  and a safe, shape-adapting compliant gripper when it is down, with continuously
  adjustable stiffness in the compliant state.
mechanism: Stiffness is switched by changing the load path, not the material. Push
  the slider up and it bridges the fingertip joint, so servo motion passes straight
  through the rigid link; pull it down and the joint is released onto the spring while
  the two cable groups pretension the fingertip to any stiffness in between. The rigid
  and flexible states are discrete, the tuning inside the flexible state is analog.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: slider_states
  min: 2
  max: 2
  unit: '-'
  note: up = rigid, down = flexible
- name: slider_stroke
  min: null
  max: null
  unit: mm
  note: not stated in the abstract; a template could sweep 8-30 mm of travel on a
    finger of this size
- name: cable_groups_at_fingertip_motor
  min: 2
  max: 2
  unit: '-'
  note: two groups of cables tensioned by the embedded motor to tune stiffness
- name: finger_count
  min: 3
  max: 3
  unit: '-'
  note: three fingers on palm revolute joints
- name: fingertip_spring_rate
  min: null
  max: null
  unit: N/mm
  note: not stated; sets the soft end of the range
- name: palm_joint_type
  min: null
  max: null
  unit: '-'
  note: revolute, so a printed hinge or a print-in-place flexure can replace it
references:
- doi: 10.1089/soro.2022.0148
  arxiv: null
  title: A Variable Stiffness Gripper with Reconfigurable Finger Joint for Versatile
    Manipulations
  year: 2023
  resolved: true
tags:
- stiffen
- lock
- grasp
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: sits with the load-path lockers blk_bird_tendon_lock, blk_offset_dual_ratchet_pawl_joint_lock,
  blk_ratchet_pawl_prosthetic_finger_lock, blk_double_ratchet_pawl_one_way_lock and
  blk_self_locking_tendon_clutch_power_off_hold; its difference is a single prismatic
  slider that re-routes the whole finger between a rigid column and a spring-backed
  joint, with the cables only trimming stiffness inside the soft state. No print evidence
  at all - abstract only, no text file for this hit, materials and process not reported
  - so both evidence lists are empty rather than guessed. Print scale is my proposal
  from the mechanism: a slider, a hinge and a fingertip need roughly a 60-130 mm printed
  finger to be assemblable, and bio_scale_mm is likewise an estimate of the equivalent
  finger-joint unit, not a source measurement. Confidence reflects that the mechanism
  is pure rigid-body geometry that prints well in PETG or PLA, offset by the fact
  that nothing in the source was printed.'
provenance:
  query: servo-driven variable stiffness finger sliding layers
  seed: j016
  source: s2
  worker: j016
  batch: 3
---

# Servo slider latches fingertip joint

Organism: None named in the source (Wang 2023 rigid-flexible gripper); the library's closest biology is avian digital tendon locking, blk_bird_tendon_lock.

Structure. Three fingers on palm revolute joints, each carrying a prismatic slider that travels along the finger. Behind the fingertip joint are two parallel paths: a rigid link taken from the finger servo, and a torsion spring with two groups of cables run by a small embedded motor.

Function. One hand that is a precise, high-load rigid gripper when the slider is up and a safe, shape-adapting compliant gripper when it is down, with continuously adjustable stiffness in the compliant state.

Mechanism. Stiffness is switched by changing the load path, not the material. Push the slider up and it bridges the fingertip joint, so servo motion passes straight through the rigid link; pull it down and the joint is released onto the spring while the two cable groups pretension the fingertip to any stiffness in between. The rigid and flexible states are discrete, the tuning inside the flexible state is analog.

Scale: organism 40 to 90 mm; proposed brick 60 to 130 mm.

References:
- A Variable Stiffness Gripper with Reconfigurable Finger Joint for Versatile Manipulations (2023), doi:10.1089/soro.2022.0148

Notes. OVERLAP: sits with the load-path lockers blk_bird_tendon_lock, blk_offset_dual_ratchet_pawl_joint_lock, blk_ratchet_pawl_prosthetic_finger_lock, blk_double_ratchet_pawl_one_way_lock and blk_self_locking_tendon_clutch_power_off_hold; its difference is a single prismatic slider that re-routes the whole finger between a rigid column and a spring-backed joint, with the cables only trimming stiffness inside the soft state. No print evidence at all - abstract only, no text file for this hit, materials and process not reported - so both evidence lists are empty rather than guessed. Print scale is my proposal from the mechanism: a slider, a hinge and a fingertip need roughly a 60-130 mm printed finger to be assemblable, and bio_scale_mm is likewise an estimate of the equivalent finger-joint unit, not a source measurement. Confidence reflects that the mechanism is pure rigid-body geometry that prints well in PETG or PLA, offset by the fact that nothing in the source was printed.
