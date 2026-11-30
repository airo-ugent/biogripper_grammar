---
id: blk_cable_wraps_over_phalangeal_pulley
name: Cable wraps over phalangeal pulley bosses
organism: Homo sapiens (finger flexor sheath, annular pulleys over the proximal and
  middle phalanges)
structure: The actuation cable leaves an anchor site on the palm, wraps around three
  cylindrical bosses standing on the proximal link, and terminates on the distal phalanx;
  the bosses ride on steel bearings and pins in printed links. In simulation they
  are explicit wrapping geometries posed from the CAD model.
function: Holding the tendon against the volar face of each joint centre keeps flexion
  torque available through the whole curl instead of being lost to bowstringing, so
  one palm-mounted motor can drive three joints and still deliver usable fingertip
  force.
mechanism: 'Each wrap fixes a moment arm from which the cable leaves tangentially,
  so joint torque is cable tension times that arm, and the arms are set by printed
  geometry rather than by the joint''s own motion. The small winding radius trades
  force for range: cable tension exceeds fingertip force by the ratio of the two moment
  arms, so the cable, not the joint, is the highest-stressed element. Because the
  routing bodies are explicit geometry, the same set of numbers serves as the design
  and as the simulation model.'
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 25.0
- 50.0
fdm_evidence:
- Printed proximal phalanx carrying the wrapping bosses that the actuation cable crosses,
  PLA with steel bearings and pins, Wang 2026
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: Wrapping cylinders per finger link
  min: 3
  max: 3
  unit: count
  note: Three on the proximal link of each finger (paper, cable-transmission section).
- name: Boss / winding radius
  min: null
  max: null
  unit: mm
  note: The paper's radius sets the force-for-range trade and the tension numbers;
    the value is blanked in our extraction.
- name: Spatial tendons in the hand model
  min: 20
  max: 20
  unit: count
  note: Actuation, coupling and spring lines together, over 16 hinge joints and 7
    actuators (paper).
- name: Cable wrap arc per boss
  min: null
  max: null
  unit: rad
  note: Not reported; it is what decides whether the coupling stays monotonic through
    flexion.
- name: Moment-arm ratio, cable to fingertip
  min: null
  max: null
  unit: ratio
  note: Paper gives the relation (cable tension exceeds fingertip force by the ratio
    of moment arms) but blanked both forces and the radius.
- name: Pull-cable tensile margin
  min: 10
  max: 10
  unit: ratio
  note: Braided Kevlar/Vectran breaking strength is stated as roughly tenfold the
    worst-case actuator tension; the kg and N figures are blanked in our extraction.
- name: Boss outer diameter
  min: 4
  max: 10
  unit: mm
  note: Proposed printed range at human finger scale, not from the source.
references:
- doi: null
  arxiv: '2608.28578'
  title: 'Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation
    Learning'
  year: 2026
  resolved: true
tags:
- grasp
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: blk_annular_pulley_tendon_trochlea, blk_finger_flexor_sheath_annular_pulleys,
  blk_center_of_rotation_tendon_routing_guide, blk_tendon_routed_through_joint_centres
  and blk_spiral_variable_moment_arm_tendon_pulley cover the biology and the moment-arm
  idea. The increment is a printed segment with a stated boss count (three per proximal
  link) plus the design-method point that the same wrapping bodies serve CAD, simulation
  and the physical routing, which is exactly what a brick template needs; also the
  tension-side loading numbers that size a printed boss. bio_scale_mm is the flexor
  sheath over the proximal and middle phalanx of an adult finger, print_scale_mm a
  one-segment brick carrying the bosses; not given by the source. Highest confidence
  of the batch because bosses, bearings and cable channels are routine FDM in PLA
  or PETG. The ''roughly tenfold'' margin is the paper''s rounded statement; its underlying
  numbers were blanked.'
provenance:
  query: Aero Hand Open
  seed: f04
  source: arxiv
  worker: f04
  batch: 2
---

# Cable wraps over phalangeal pulley bosses

Organism: Homo sapiens (finger flexor sheath, annular pulleys over the proximal and middle phalanges).

Structure. The actuation cable leaves an anchor site on the palm, wraps around three cylindrical bosses standing on the proximal link, and terminates on the distal phalanx; the bosses ride on steel bearings and pins in printed links. In simulation they are explicit wrapping geometries posed from the CAD model.

Function. Holding the tendon against the volar face of each joint centre keeps flexion torque available through the whole curl instead of being lost to bowstringing, so one palm-mounted motor can drive three joints and still deliver usable fingertip force.

Mechanism. Each wrap fixes a moment arm from which the cable leaves tangentially, so joint torque is cable tension times that arm, and the arms are set by printed geometry rather than by the joint's own motion. The small winding radius trades force for range: cable tension exceeds fingertip force by the ratio of the two moment arms, so the cable, not the joint, is the highest-stressed element. Because the routing bodies are explicit geometry, the same set of numbers serves as the design and as the simulation model.

Scale: organism 30 to 60 mm; proposed brick 25 to 50 mm.

FDM evidence:
- Printed proximal phalanx carrying the wrapping bosses that the actuation cable crosses, PLA with steel bearings and pins, Wang 2026

References:
- Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning (2026), arXiv:2608.28578

Notes. Overlap: blk_annular_pulley_tendon_trochlea, blk_finger_flexor_sheath_annular_pulleys, blk_center_of_rotation_tendon_routing_guide, blk_tendon_routed_through_joint_centres and blk_spiral_variable_moment_arm_tendon_pulley cover the biology and the moment-arm idea. The increment is a printed segment with a stated boss count (three per proximal link) plus the design-method point that the same wrapping bodies serve CAD, simulation and the physical routing, which is exactly what a brick template needs; also the tension-side loading numbers that size a printed boss. bio_scale_mm is the flexor sheath over the proximal and middle phalanx of an adult finger, print_scale_mm a one-segment brick carrying the bosses; not given by the source. Highest confidence of the batch because bosses, bearings and cable channels are routine FDM in PLA or PETG. The 'roughly tenfold' margin is the paper's rounded statement; its underlying numbers were blanked.
