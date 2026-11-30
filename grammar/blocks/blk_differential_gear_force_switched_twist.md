---
id: blk_differential_gear_force_switched_twist
name: Differential-gear force-switched twist grasping
organism: None stated in the source (its twisting action is the engineered version
  of the wrap-by-twist family in this library, e.g. an octopus arm or a trunk coiling
  about its own axis)
structure: 'A differential gear sits in the single drive line between the motor and
  two outputs: finger flexion, and a wrist twist of the whole finger bundle about
  its own axis. The flexion branch is resisted by fingertip force and the twist branch
  has no end stop.'
function: It grasps normally while the tip force stays below a set value, then, once
  the tip force passes that value, keeps holding while the hand begins to rotate.
  This 'twist grasping' winds a flexible thin object such as a laminated packaging
  pouch around the fingers so it can be lifted where antipodal pinching fails.
mechanism: A differential feeds its input to whichever output meets less resistance,
  so the two branches compete for one motor's torque. Below the force threshold flexion
  is free and twisting is held; once the fingers are squeezed onto the object, flexion
  stalls and the input re-routes into rotation. Because that branch has no stop the
  rotation is unbounded, so the object keeps winding onto the fingers for as long
  as the motor runs, with no sensor and no control switching.
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 70.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: actuators in the gripper
  min: 1
  max: 1
  unit: count
  note: grasping and infinite wrist twisting share one actuator
- name: twist branch travel
  min: 0
  max: null
  unit: deg
  note: unbounded ('infinite self-twist'); the absence of a stop is the whole point,
    so a printed version must not add one
- name: finger-tip force threshold for mode switch
  min: null
  max: null
  unit: N
  note: set by the differential's internal resistance; the abstract states only that
    grasping runs below a set value and twisting above it - the value needs the full
    text
- name: fingers
  min: 2
  max: 2
  unit: count
  note: antipodal pair that the flexible object winds around
- name: wrapped object thickness class
  min: null
  max: null
  unit: mm
  note: flexible thin parts, exemplified by laminated packaging pouches; no size range
    in the abstract
references:
- doi: 10.1109/lra.2022.3187823
  arxiv: '2211.05303'
  title: 1-degree-of-freedom Robotic Gripper With Infinite Self-Twist Function
  year: 2022
  resolved: true
tags:
- wrap
- grasp
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: the biological wrap side is already covered by blk_twist_wrap_around_the_finger,
  blk_twist_to_wrap_inextensible_fabric_sleeve and blk_twist_stored_into_a_helical_wrap;
  this card overlaps blk_differential_two_joint_finger_drive, blk_whiffletree_tendon_differential
  and blk_lockable_differential_pose_hold on the differential idea. Its added value
  is an engineering route to the library''s twist-wrap behaviour from ONE servo with
  no extra actuator and no sensing, i.e. a printed differential plus friction preload
  as a force-threshold router for the servo-integrated-hands class. Same principle
  as card 3 (preload-selected second action), so merge them at triage if the library
  wants one ''threshold sequencer'' brick. No organism in the source and no printing
  statement, so both evidence lists are empty and bio_scale_mm 60-120 mm is my own
  estimate of a finger bundle that wraps a pouch, not a source figure; print_scale_mm
  70-140 mm follows from that. Confidence 0.5: printed spur/conical differentials
  in PETG exist but a repeatable force threshold depends on gear friction and preload
  that FDM layer anisotropy will scatter. Abstract only for this hit (no text_file),
  so the threshold value and the twist range are unverified - candidate for the full-text
  follow-up class. Note the author overlap with card 6 (T. Watanabe''s group), i.e.
  the same lineage of force-triggered mode switching.'
provenance:
  query: single actuator gripper
  seed: k004
  source: arxiv
  worker: k004
  batch: 2
---

# Differential-gear force-switched twist grasping

Organism: None stated in the source (its twisting action is the engineered version of the wrap-by-twist family in this library, e.g. an octopus arm or a trunk coiling about its own axis).

Structure. A differential gear sits in the single drive line between the motor and two outputs: finger flexion, and a wrist twist of the whole finger bundle about its own axis. The flexion branch is resisted by fingertip force and the twist branch has no end stop.

Function. It grasps normally while the tip force stays below a set value, then, once the tip force passes that value, keeps holding while the hand begins to rotate. This 'twist grasping' winds a flexible thin object such as a laminated packaging pouch around the fingers so it can be lifted where antipodal pinching fails.

Mechanism. A differential feeds its input to whichever output meets less resistance, so the two branches compete for one motor's torque. Below the force threshold flexion is free and twisting is held; once the fingers are squeezed onto the object, flexion stalls and the input re-routes into rotation. Because that branch has no stop the rotation is unbounded, so the object keeps winding onto the fingers for as long as the motor runs, with no sensor and no control switching.

Scale: organism 60 to 120 mm; proposed brick 70 to 140 mm.

References:
- 1-degree-of-freedom Robotic Gripper With Infinite Self-Twist Function (2022), doi:10.1109/lra.2022.3187823

Notes. OVERLAP: the biological wrap side is already covered by blk_twist_wrap_around_the_finger, blk_twist_to_wrap_inextensible_fabric_sleeve and blk_twist_stored_into_a_helical_wrap; this card overlaps blk_differential_two_joint_finger_drive, blk_whiffletree_tendon_differential and blk_lockable_differential_pose_hold on the differential idea. Its added value is an engineering route to the library's twist-wrap behaviour from ONE servo with no extra actuator and no sensing, i.e. a printed differential plus friction preload as a force-threshold router for the servo-integrated-hands class. Same principle as card 3 (preload-selected second action), so merge them at triage if the library wants one 'threshold sequencer' brick. No organism in the source and no printing statement, so both evidence lists are empty and bio_scale_mm 60-120 mm is my own estimate of a finger bundle that wraps a pouch, not a source figure; print_scale_mm 70-140 mm follows from that. Confidence 0.5: printed spur/conical differentials in PETG exist but a repeatable force threshold depends on gear friction and preload that FDM layer anisotropy will scatter. Abstract only for this hit (no text_file), so the threshold value and the twist range are unverified - candidate for the full-text follow-up class. Note the author overlap with card 6 (T. Watanabe's group), i.e. the same lineage of force-triggered mode switching.
