---
id: blk_non_backdrivable_worm_gear_finger_joint
name: Non-backdrivable worm-gear finger joint
organism: None reported (servo worm-gear transmission in a dexterous hand; functional
  analogue of the avian digital flexor lock)
structure: A micro servo and its worm sit inside the joint shell so the output gear
  is the knuckle itself and the fingertip cannot turn the input back. Six actuated
  joints carry one passive flexion degree per finger, all inside an 11-degree, 680
  g hand module.
function: It holds a chosen finger posture without continuous torque demand and keeps
  each joint short enough to stack into a hand a person can wear. The biological counterpart
  is a perching bird, which holds a grip with a tendon lock rather than with muscle.
mechanism: The worm lead angle sits below the friction angle, so load on the output
  cannot drive the input and the joint is self-holding. Torsion springs plus mechanical
  range limits then define one repeatable open rest pose every time power is released.
  The price is force transparency at the fingertip, which is exactly why the finger-driven
  YUBI interface keeps any motor out of its drive path.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: actuated DoFs per hand
  min: 6
  max: 6
  unit: count
  note: 'sourced: RealDexUMI has 6 actuated DoFs among 11 total, the extra five being
    passive flexion plus coupled glove DoFs'
- name: passive flexion DoF per finger
  min: 1
  max: 1
  unit: count
  note: 'sourced: one actuated plus one passive flexion DoF for each finger'
- name: module mass
  min: 600
  max: 800
  unit: g
  note: 'sourced: RealDexUMI 680 g; UMI 780 g for comparison'
- name: joint shell outer size
  min: 12
  max: 30
  unit: mm
  note: proposal; RealDexUMI reports no gear or shell dimensions
- name: worm lead angle
  min: 3
  max: 8
  unit: deg
  note: proposal to stay below the friction angle so the joint self-holds; not a sourced
    value
- name: rest-pose return element
  min: null
  max: null
  unit: N mm per deg
  note: RealDexUMI uses torsion springs and mechanical range limits to return to an
    open posture; no rate is given
references:
- doi: null
  arxiv: '2606.06033'
  title: 'RealDexUMI: A Wearable Universal Manipulation Interface for Dexterous Robot
    Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2606.10244'
  title: 'YUBI: Yielding Universal Bidigital Interface for Bimanual Dexterous Manipulation
    at Scale'
  year: 2026
  resolved: true
tags:
- grasp
- lock
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: blk_self_locking_leadscrew_finger_joint already covers a self-holding
  screw joint and blk_joint_level_direct_drive_servo_finger (a source brick of the
  dxl_joint template) covers joint-level drive. The addition here is a 2026 servo-integrated
  hand that pairs worm-gear self-holding with one passive flexion DoF per finger and
  a spring-plus-hard-stop defined open rest pose, which is a concrete recipe for the
  dxl_joint brick. Both evidence lists are empty because the only structural part
  described is a machined polycarbonate shell, not a print. Confidence is the lowest
  of this batch: printed PLA or PETG worm teeth will wear and cold-flow under continuous
  load, and TPU gear flanks print poorly, so a printed version likely needs an embedded
  metal worm or a replaceable printed wheel. Sizes are robot proposals except the
  sourced DoF counts and masses.'
provenance:
  query: Universal Manipulation Interface
  seed: v008
  source: arxiv
  worker: v008
  batch: 2
---

# Non-backdrivable worm-gear finger joint

Organism: None reported (servo worm-gear transmission in a dexterous hand; functional analogue of the avian digital flexor lock).

Structure. A micro servo and its worm sit inside the joint shell so the output gear is the knuckle itself and the fingertip cannot turn the input back. Six actuated joints carry one passive flexion degree per finger, all inside an 11-degree, 680 g hand module.

Function. It holds a chosen finger posture without continuous torque demand and keeps each joint short enough to stack into a hand a person can wear. The biological counterpart is a perching bird, which holds a grip with a tendon lock rather than with muscle.

Mechanism. The worm lead angle sits below the friction angle, so load on the output cannot drive the input and the joint is self-holding. Torsion springs plus mechanical range limits then define one repeatable open rest pose every time power is released. The price is force transparency at the fingertip, which is exactly why the finger-driven YUBI interface keeps any motor out of its drive path.

Scale: organism 10 to 30 mm; proposed brick 15 to 45 mm.

References:
- RealDexUMI: A Wearable Universal Manipulation Interface for Dexterous Robot Learning (2026), arXiv:2606.06033
- YUBI: Yielding Universal Bidigital Interface for Bimanual Dexterous Manipulation at Scale (2026), arXiv:2606.10244

Notes. Overlap: blk_self_locking_leadscrew_finger_joint already covers a self-holding screw joint and blk_joint_level_direct_drive_servo_finger (a source brick of the dxl_joint template) covers joint-level drive. The addition here is a 2026 servo-integrated hand that pairs worm-gear self-holding with one passive flexion DoF per finger and a spring-plus-hard-stop defined open rest pose, which is a concrete recipe for the dxl_joint brick. Both evidence lists are empty because the only structural part described is a machined polycarbonate shell, not a print. Confidence is the lowest of this batch: printed PLA or PETG worm teeth will wear and cold-flow under continuous load, and TPU gear flanks print poorly, so a printed version likely needs an embedded metal worm or a replaceable printed wheel. Sizes are robot proposals except the sourced DoF counts and masses.
