---
id: blk_moving_frame_knuckle_abduction_axis
name: Moving-frame knuckle abduction axis
organism: None reported - two-motor knuckle of a direct-driven anthropomorphic robot
  hand; Shaw 2023 names the human MCP ball joint as the kinematic template it approximates
structure: 'The two rotations of the knuckle are produced by two separate servos packed
  close together inside the base of the finger, as in other direct-driven hands. What
  changes in LEAP Hand is the carrier of the adduction-abduction axis: instead of
  that axis being fixed in the palm frame, it is brought onto the frame of the first
  finger joint and arranged to stay perpendicular to the flexion axis. The printed
  finger links and the palm are the parts that hold those two axes in the right relative
  frames.'
function: It keeps both knuckle rotations usable whether the finger is straight or
  curled, so the fingertip can still spread sideways in the extended pose (laying
  the hand flat over a curved surface, inserting between objects) and still pronate/supinate
  in the flexed pose (wrapping around a volume). That universality is what the paper
  claims raises dexterity and grasping ability over its baselines.
mechanism: 'If the abduction axis is fixed to the palm, the finger''s own axis eventually
  runs parallel to it and that DoF becomes ineffective: perpendicular-to-palm (LEAP-C)
  loses it when the finger is flexed, in-the-palm-plane (Allegro) loses it when the
  finger is extended. Carrying the axis on the moving proximal link means it never
  aligns with the finger, so the two-DoF knuckle survives in every pose, giving both
  abduction in extension and pronation in flexion. The paper measures the gain as
  larger fingertip manipulability ellipsoids at the down, up and curled poses and
  as finger-to-thumb opposable volume, 1,125,556 mm3 at the LEAP index against 834,516
  for LEAP-C and 409,135 for Allegro.'
bio_scale_mm:
- 18.0
- 45.0
print_scale_mm:
- 35.0
- 70.0
fdm_evidence:
- LEAP Hand palm, finger parts and soft rubber fingertips printed on a commodity filament
  printer (extruders/hot-ends from the Reprap community; flexible Ninjaflex named
  for the soft parts) - Shaw 2023
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: abduction_axis_to_flexion_axis_angle
  min: 85
  max: 95
  unit: deg
  note: proposed tolerance on the perpendicularity rule, which Shaw 2023 states qualitatively
    ('always perpendicular to it'); the printed moulding must hold it through the
    flexion range
- name: dof_per_digit
  min: 2
  max: 4
  unit: count
  note: 'source: the human finger has four main DoF, two at the MCP ball joint plus
    one hinge each at PIP and DIP; a direct-driven digit needs roughly one actuator
    per DoF'
- name: proximal_link_length
  min: 30
  max: 55
  unit: mm
  note: proposed; the only size statement in the text read is Fig. 2, 'LEAP Hand is
    similar in size to Allegro and larger than a human hand'
- name: servo_pair_separation_at_knuckle
  min: null
  max: null
  unit: mm
  note: the two MCP motors are described as 'arranged close together' with no dimension;
    in a printed brick this is set by servo case width plus wall thickness
- name: finger_to_thumb_opposability_volume
  min: 204281
  max: 1125556
  unit: mm^3
  note: Table II, Allegro ring finger to LEAP index finger; sampled from 25,000 random
    joint configurations per hand - usable as the objective a layout sweep is scored
    against
- name: abduction_range_in_extended_pose
  min: null
  max: null
  unit: deg
  note: not quantified in the text read; Fig. 3 shows the retained range only qualitatively
references:
- doi: null
  arxiv: '2309.06440'
  title: 'LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning'
  year: 2023
  resolved: true
tags:
- grasp
- conform
- reach
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: sits on top of blk_primate_mcp_two_axis_differential_joint and blk_joint_level_direct_drive_servo_finger
  (both already in the library) and on the dxl_joint segment brick; what it adds is
  the geometry rule itself (abduction axis carried on the moving proximal link) plus
  a resolved FDM build. It is not the same as blk_human_mcp_joint_lateral_compliant_finger,
  which gets the second rotation from compliant deflection rather than from a second
  actuator. print_scale_mm is proposed, not measured: the supplied full text is the
  first 20,000 characters and stops at Table II, so no link dimension appears in what
  I read; the ranges follow Fig. 2''s statement that the hand is larger than a human
  hand. bio_scale_mm is my estimate for an adult MCP-plus-proximal-phalanx unit; the
  source gives no anatomy dimensions. DEVIATION from the batch-2 yield target: no
  servo model is named anywhere in the text I read, so this card does not count toward
  the 10 servo-naming cards.'
provenance:
  query: LEAP Hand
  seed: v003
  source: arxiv
  worker: v003
  batch: 2
---

# Moving-frame knuckle abduction axis

Organism: None reported - two-motor knuckle of a direct-driven anthropomorphic robot hand; Shaw 2023 names the human MCP ball joint as the kinematic template it approximates.

Structure. The two rotations of the knuckle are produced by two separate servos packed close together inside the base of the finger, as in other direct-driven hands. What changes in LEAP Hand is the carrier of the adduction-abduction axis: instead of that axis being fixed in the palm frame, it is brought onto the frame of the first finger joint and arranged to stay perpendicular to the flexion axis. The printed finger links and the palm are the parts that hold those two axes in the right relative frames.

Function. It keeps both knuckle rotations usable whether the finger is straight or curled, so the fingertip can still spread sideways in the extended pose (laying the hand flat over a curved surface, inserting between objects) and still pronate/supinate in the flexed pose (wrapping around a volume). That universality is what the paper claims raises dexterity and grasping ability over its baselines.

Mechanism. If the abduction axis is fixed to the palm, the finger's own axis eventually runs parallel to it and that DoF becomes ineffective: perpendicular-to-palm (LEAP-C) loses it when the finger is flexed, in-the-palm-plane (Allegro) loses it when the finger is extended. Carrying the axis on the moving proximal link means it never aligns with the finger, so the two-DoF knuckle survives in every pose, giving both abduction in extension and pronation in flexion. The paper measures the gain as larger fingertip manipulability ellipsoids at the down, up and curled poses and as finger-to-thumb opposable volume, 1,125,556 mm3 at the LEAP index against 834,516 for LEAP-C and 409,135 for Allegro.

Scale: organism 18 to 45 mm; proposed brick 35 to 70 mm.

FDM evidence:
- LEAP Hand palm, finger parts and soft rubber fingertips printed on a commodity filament printer (extruders/hot-ends from the Reprap community; flexible Ninjaflex named for the soft parts) - Shaw 2023

References:
- LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning (2023), arXiv:2309.06440

Notes. OVERLAP: sits on top of blk_primate_mcp_two_axis_differential_joint and blk_joint_level_direct_drive_servo_finger (both already in the library) and on the dxl_joint segment brick; what it adds is the geometry rule itself (abduction axis carried on the moving proximal link) plus a resolved FDM build. It is not the same as blk_human_mcp_joint_lateral_compliant_finger, which gets the second rotation from compliant deflection rather than from a second actuator. print_scale_mm is proposed, not measured: the supplied full text is the first 20,000 characters and stops at Table II, so no link dimension appears in what I read; the ranges follow Fig. 2's statement that the hand is larger than a human hand. bio_scale_mm is my estimate for an adult MCP-plus-proximal-phalanx unit; the source gives no anatomy dimensions. DEVIATION from the batch-2 yield target: no servo model is named anywhere in the text I read, so this card does not count toward the 10 servo-naming cards.
