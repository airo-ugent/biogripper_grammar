---
id: blk_spring_compressible_phalanx_link
name: Spring-compressible phalanx link
organism: Homo sapiens (three-phalanx finger; the source's stated inspiration is the
  change of contact surface as a finger flexes)
structure: Every phalanx is a four-bar whose driving bar is cut into two halves riding
  a miniature linear rail and slider block, pulled back to full length by springs
  mounted symmetrically on both sides of the rail. Three such segments are chained,
  and a five-bar holds the middle and distal phalanges square to the proximal one
  until a link gives way.
function: One motor closes the finger in a parallel pinch and then wraps whatever
  the pinch touches, so the same finger envelops large objects and still keeps its
  tip against the surface for thin ones; in the hand this is the change of contact
  area as a finger presses into an object.
mechanism: With no contact the springs hold each driving bar at nominal length, so
  the closed chains trace one fixed parallel-pinch path. When a phalanx presses, that
  joint stalls and the input stroke shortens its bar against the spring - by 24, 18
  and 15 mm on the 70, 55 and 51 mm bars - so the segment collapses by up to about
  a third of its length while the free joints behind it keep flexing over the object.
  Staging the rates per joint (1.0 N/mm proximal, 0.8 N/mm middle, 0.55 N/mm compression
  at the tip) is what orders the retraction from proximal to distal and switches the
  grasp from parallel to enveloping with no sensing.
bio_scale_mm:
- 51.0
- 176.0
print_scale_mm:
- 45.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: link_length_mm
  min: 29
  max: 85
  unit: mm
  note: the ten driving- and coupler-bar lengths reported for one finger; the extraction
    lost the symbol-to-value mapping, so treat them as a set to scale, not per-link
    values
- name: retractable_link_original_mm
  min: 51
  max: 70
  unit: mm
  note: per-joint driving bar at rest
- name: retractable_link_shortened_mm
  min: 36
  max: 46
  unit: mm
  note: shortest bar under contact load
- name: link_shortening_fraction
  min: 0.29
  max: 0.34
  unit: null
  note: reported per joint as 34.29, 32.73 and 29.41 per cent, 32.39 per cent for
    the finger
- name: contact_length_fraction
  min: 0.58
  max: 1.0
  unit: null
  note: wrap contact length falls from 176 to 102 mm, i.e. the shortest contact is
    57.95 per cent of the extended one, 42.05 per cent loss
- name: spring_rate
  min: 0.55
  max: 1.0
  unit: N/mm
  note: tension, tension and compression springs at the three joints in that order
- name: rail_section_mm
  min: 4.8
  max: 7
  unit: mm
  note: MGN7 slide rail 7 by 4.8 mm with an MGN7C slider block 17 by 22.5 by 6.5 mm;
    springs sit on both sides so the resultant is axial and the moment zero
- name: motor_nominal_torque
  min: 6.6
  max: 6.6
  unit: N m
  note: proServo-planet PP08D, 120 rpm, through a 15:1 worm and 15/30-tooth module-1
    gears, which the authors state as 198 N m available
references:
- doi: 10.1109/iros58592.2024.10802532
  arxiv: '2403.12502'
  title: Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human
    Finger
  year: 2024
  resolved: true
- doi: 10.1109/iros51168.2021.9636792
  arxiv: null
  title: Computational Design of Reconfigurable Underactuated Linkages for Adaptive
    Grippers
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'bio_scale_mm is not a measured human size: the source reports no human dimensions,
  so I use its own three-segment lengths (70, 55 and 51 mm, 176 mm total), which it
  builds to humanoid proportions; print_scale_mm keeps one printed finger at 45 to
  150 mm and lets the segment ratio 70:55:51 be the template variable. Borisov 2021
  is cited at abstract level for the general form - a variable-length link in a closed
  chain keeps the trajectory constraint while allowing adaptivity, and keeps payload
  that tendon drives cannot - and it is the design method a build123d template would
  sweep. Overlap: this is the number card for the parked brick dxl_joint and for blk_single_servo_linkage_coupled_finger
  and blk_single_dof_four_bar_finger_linkage, both of which give link ratios qualitatively;
  the staged per-joint spring rates and the retraction fractions are new here, as
  is the passive parallel-to-enveloping switch. Its series spring is also close to
  blk_muscle_tendon_series_elastic_joint, but there the elasticity is along the tendon,
  here it is inside a rigid bar. Doubts: no print or material statement in the extract
  (it stops at the gear set), and a printed brick must replace the MGN7 rail with
  a printed plunger and keyway, where PLA linear ways bind and wear, so PETG bushings
  or a steel rod through a printed sleeve is the safer template; also the retractable-link
  table is internally inconsistent in its middle row (55 to 36 mm is a 19 mm change,
  not the 18 mm printed), so I quote the reported percentages rather than the endpoints.'
provenance:
  query: single motor multi-finger gripper linkage
  seed: k014
  source: openalex
  worker: k014
  batch: 2
---

# Spring-compressible phalanx link

Organism: Homo sapiens (three-phalanx finger; the source's stated inspiration is the change of contact surface as a finger flexes).

Structure. Every phalanx is a four-bar whose driving bar is cut into two halves riding a miniature linear rail and slider block, pulled back to full length by springs mounted symmetrically on both sides of the rail. Three such segments are chained, and a five-bar holds the middle and distal phalanges square to the proximal one until a link gives way.

Function. One motor closes the finger in a parallel pinch and then wraps whatever the pinch touches, so the same finger envelops large objects and still keeps its tip against the surface for thin ones; in the hand this is the change of contact area as a finger presses into an object.

Mechanism. With no contact the springs hold each driving bar at nominal length, so the closed chains trace one fixed parallel-pinch path. When a phalanx presses, that joint stalls and the input stroke shortens its bar against the spring - by 24, 18 and 15 mm on the 70, 55 and 51 mm bars - so the segment collapses by up to about a third of its length while the free joints behind it keep flexing over the object. Staging the rates per joint (1.0 N/mm proximal, 0.8 N/mm middle, 0.55 N/mm compression at the tip) is what orders the retraction from proximal to distal and switches the grasp from parallel to enveloping with no sensing.

Scale: organism 51 to 176 mm; proposed brick 45 to 150 mm.

References:
- Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human Finger (2024), doi:10.1109/iros58592.2024.10802532
- Computational Design of Reconfigurable Underactuated Linkages for Adaptive Grippers (2021), doi:10.1109/iros51168.2021.9636792

Notes. bio_scale_mm is not a measured human size: the source reports no human dimensions, so I use its own three-segment lengths (70, 55 and 51 mm, 176 mm total), which it builds to humanoid proportions; print_scale_mm keeps one printed finger at 45 to 150 mm and lets the segment ratio 70:55:51 be the template variable. Borisov 2021 is cited at abstract level for the general form - a variable-length link in a closed chain keeps the trajectory constraint while allowing adaptivity, and keeps payload that tendon drives cannot - and it is the design method a build123d template would sweep. Overlap: this is the number card for the parked brick dxl_joint and for blk_single_servo_linkage_coupled_finger and blk_single_dof_four_bar_finger_linkage, both of which give link ratios qualitatively; the staged per-joint spring rates and the retraction fractions are new here, as is the passive parallel-to-enveloping switch. Its series spring is also close to blk_muscle_tendon_series_elastic_joint, but there the elasticity is along the tendon, here it is inside a rigid bar. Doubts: no print or material statement in the extract (it stops at the gear set), and a printed brick must replace the MGN7 rail with a printed plunger and keyway, where PLA linear ways bind and wear, so PETG bushings or a steel rod through a printed sleeve is the safer template; also the retractable-link table is internally inconsistent in its middle row (55 to 36 mm is a 19 mm change, not the 18 mm printed), so I quote the reported percentages rather than the endpoints.
