---
id: blk_pneumatic_finger_abduction_for_gaps
name: Pneumatic finger abduction for gaps
organism: Homo sapiens (metacarpophalangeal joint, finger adduction-abduction in the
  palm plane)
structure: An elastomeric actuator mounted across the back of the phalanges, spanning
  the knuckle, rather than squeezed between neighbouring fingers. Inflation rotates
  the digit about the abduction axis of its own knuckle and the neutral shape restores
  it.
function: Spreading the fingers sideways is what lets a hand line its digits up with
  unequally spaced objects and reach a gap the finger row does not face. The published
  use is rehabilitation of that same lost motion after nerve injury or tendon damage.
mechanism: Because the bladder sits dorsal and off the bending plane, pressure produces
  a lateral moment about the knuckle instead of a flexion moment, and deflation returns
  the finger passively to neutral with no second actuator. The device reported 36
  deg average angular displacement and 8 N peak lateral force at a stable 80 kPa,
  completing an inflate-hold-deflate cycle in under 5 s. One such brick per gripper
  finger lets each finger find its own gap without re-aiming the whole hand, which
  is the same adaptation the twisting knuckle buys out of plane.
bio_scale_mm:
- 70.0
- 110.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: Abduction angle reached
  min: 36
  max: 36
  unit: deg
  note: Average over ten participants; the usable splay of one finger
- name: Peak lateral force
  min: 8
  max: 8
  unit: N
  note: At 80 kPa, enough to move a finger without discomfort
- name: Operating pressure
  min: 80
  max: 80
  unit: kPa
  note: Low pressure, so a printed TPU bladder is adequate
- name: Inflate-hold-deflate cycle time
  min: 0
  max: 5
  unit: s
  note: Reliable cycle completion within 5 s
- name: Actuator span across phalanges
  min: null
  max: null
  unit: mm
  note: Not stated in abstract; sets which joint the moment acts on
references:
- doi: 10.1109/tiptekno68206.2025.11270121
  arxiv: null
  title: Wearable Soft Actuator for Restoring Finger Adduction-Abduction
  year: 2025
  resolved: true
tags:
- reach
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Class: corner and gap reach. Abstract only, and it is a wearable rehabilitation
  device, not a gripper, so the transfer to a splaying finger brick is my inference
  and is flagged as such; the mechanism, numbers and dorsal mounting are the source''s.
  No organism scale or fabrication stated: bio_scale_mm is a nominal adult finger,
  offered as a size anchor only, and both print-evidence lists are empty. Overlaps:
  blk_human_mcp_joint_lateral_compliant_finger_base, blk_coaxial_direct_driven_thumb_cmc,
  blk_thumb_abduction_palm_plane_scoop, blk_saddle_thumb_with_cable_crossed_abduction,
  blk_primate_mcp_two_axis_differential_joint. Its value next to those is that it
  quantifies an abduction brick that needs no room between the fingers to work, at
  only 80 kPa, and returns passively.'
provenance:
  query: tapered soft finger narrow gap grasping
  seed: c010
  source: s2
  worker: c010
  batch: 2
---

# Pneumatic finger abduction for gaps

Organism: Homo sapiens (metacarpophalangeal joint, finger adduction-abduction in the palm plane).

Structure. An elastomeric actuator mounted across the back of the phalanges, spanning the knuckle, rather than squeezed between neighbouring fingers. Inflation rotates the digit about the abduction axis of its own knuckle and the neutral shape restores it.

Function. Spreading the fingers sideways is what lets a hand line its digits up with unequally spaced objects and reach a gap the finger row does not face. The published use is rehabilitation of that same lost motion after nerve injury or tendon damage.

Mechanism. Because the bladder sits dorsal and off the bending plane, pressure produces a lateral moment about the knuckle instead of a flexion moment, and deflation returns the finger passively to neutral with no second actuator. The device reported 36 deg average angular displacement and 8 N peak lateral force at a stable 80 kPa, completing an inflate-hold-deflate cycle in under 5 s. One such brick per gripper finger lets each finger find its own gap without re-aiming the whole hand, which is the same adaptation the twisting knuckle buys out of plane.

Scale: organism 70 to 110 mm; proposed brick 40 to 80 mm.

References:
- Wearable Soft Actuator for Restoring Finger Adduction-Abduction (2025), doi:10.1109/tiptekno68206.2025.11270121

Notes. Class: corner and gap reach. Abstract only, and it is a wearable rehabilitation device, not a gripper, so the transfer to a splaying finger brick is my inference and is flagged as such; the mechanism, numbers and dorsal mounting are the source's. No organism scale or fabrication stated: bio_scale_mm is a nominal adult finger, offered as a size anchor only, and both print-evidence lists are empty. Overlaps: blk_human_mcp_joint_lateral_compliant_finger_base, blk_coaxial_direct_driven_thumb_cmc, blk_thumb_abduction_palm_plane_scoop, blk_saddle_thumb_with_cable_crossed_abduction, blk_primate_mcp_two_axis_differential_joint. Its value next to those is that it quantifies an abduction brick that needs no room between the fingers to work, at only 80 kPa, and returns passively.
