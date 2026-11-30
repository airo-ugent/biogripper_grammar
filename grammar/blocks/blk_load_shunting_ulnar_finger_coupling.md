---
id: blk_load_shunting_ulnar_finger_coupling
name: Load-shunting ulnar finger coupling
organism: 'Homo sapiens (radial-ulnar finger asymmetry: dexterity in the index/middle
  ray, force in the ring/little ray)'
structure: A preloaded, linkage-based transmission at the base of two neighbouring
  fingers that compliantly couples them to one larger quasi-direct-drive motor, while
  the other fingers keep their own actuators.
function: The human hand recruits the strong ulnar fingers only when the grasp loads
  up, keeping the radial fingers free for fine work, and it stiffens the whole arch
  as closure force rises.
mechanism: Under light load the motor drives the middle finger directly and the ring
  finger mirrors it, so dexterity is preserved. Under larger load the middle finger's
  compliance gives way and the linkage redirects the remaining input into driving
  the ring finger further down and inward toward the centre of the grasp, raising
  closure force instead of fighting the object. The result is 11 DOF on 8 actuators
  across four fingers, 29 of 33 Feix taxonomy grasps, backdrive forces down to 50
  g for delicate contact, and up to a 96-fold cut in heat generation during sustained
  loading because the compliant shunt absorbs the stall instead of the motor.
bio_scale_mm:
- 60.0
- 110.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: fingers
  min: 4
  max: 4
  unit: count
  note: asymmetric anthropomorphic layout
- name: total DOF
  min: 11
  max: 11
  unit: count
  note: actuated plus coupled
- name: actuators
  min: 8
  max: 8
  unit: count
  note: underactuation concentrated in the ulnar pair
- name: coupled fingers per shunt
  min: 2
  max: 2
  unit: count
  note: middle and ring share one larger QDD motor
- name: preload compliance threshold
  min: null
  max: null
  unit: N
  note: load at which the middle finger gives and the ring finger takes over; not
    in the abstract
- name: backdrive force
  min: 0.49
  max: null
  unit: N
  note: reported as 50 g equivalent at the fingertip under light load
- name: sustained-load heat reduction
  min: 96
  max: 96
  unit: fold
  note: from the underactuated fourth finger giving instead of the motor stalling
- name: Feix grasps achieved
  min: 29
  max: 33
  unit: count
  note: coverage of the taxonomy
references:
- doi: null
  arxiv: '2609.27240'
  title: A Quasi-Direct-Drive Underactuated Asymmetric Hand for Dexterous and Efficient
    Grasping and Manipulation
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_gear_shifted_stepped_stiffness_spring and blk_load_switched_roller_and_pad_friction_fingertip
  for load-dependent mode switching, and blk_differential_two_joint_finger_drive for
  the shared-actuator pairing; what is new is a preloaded linkage that shunts stall
  load into extra finger travel, which is also a thermal-failure brick for a gripper
  that holds a scrubbing pad against a surface for minutes. bio_scale_mm is the coupled
  human finger pair as the functional unit, taken from the hand-scale envelope rather
  than a reported anatomical measurement; print_scale_mm is the same span because
  the brick is a two-finger base module. Abstract only, no full text available in
  this batch, so the preload geometry is unverified and the printed version is speculative:
  the brick would be PETG links with a TPU or leaf-spring preload element, and I rate
  confidence 0.5 until the transmission drawing is read.'
provenance:
  query: linkage-driven finger
  seed: k001
  source: arxiv
  worker: k001
  batch: 2
---

# Load-shunting ulnar finger coupling

Organism: Homo sapiens (radial-ulnar finger asymmetry: dexterity in the index/middle ray, force in the ring/little ray).

Structure. A preloaded, linkage-based transmission at the base of two neighbouring fingers that compliantly couples them to one larger quasi-direct-drive motor, while the other fingers keep their own actuators.

Function. The human hand recruits the strong ulnar fingers only when the grasp loads up, keeping the radial fingers free for fine work, and it stiffens the whole arch as closure force rises.

Mechanism. Under light load the motor drives the middle finger directly and the ring finger mirrors it, so dexterity is preserved. Under larger load the middle finger's compliance gives way and the linkage redirects the remaining input into driving the ring finger further down and inward toward the centre of the grasp, raising closure force instead of fighting the object. The result is 11 DOF on 8 actuators across four fingers, 29 of 33 Feix taxonomy grasps, backdrive forces down to 50 g for delicate contact, and up to a 96-fold cut in heat generation during sustained loading because the compliant shunt absorbs the stall instead of the motor.

Scale: organism 60 to 110 mm; proposed brick 60 to 110 mm.

References:
- A Quasi-Direct-Drive Underactuated Asymmetric Hand for Dexterous and Efficient Grasping and Manipulation (2026), arXiv:2609.27240

Notes. Overlaps blk_gear_shifted_stepped_stiffness_spring and blk_load_switched_roller_and_pad_friction_fingertip for load-dependent mode switching, and blk_differential_two_joint_finger_drive for the shared-actuator pairing; what is new is a preloaded linkage that shunts stall load into extra finger travel, which is also a thermal-failure brick for a gripper that holds a scrubbing pad against a surface for minutes. bio_scale_mm is the coupled human finger pair as the functional unit, taken from the hand-scale envelope rather than a reported anatomical measurement; print_scale_mm is the same span because the brick is a two-finger base module. Abstract only, no full text available in this batch, so the preload geometry is unverified and the printed version is speculative: the brick would be PETG links with a TPU or leaf-spring preload element, and I rate confidence 0.5 until the transmission drawing is read.
