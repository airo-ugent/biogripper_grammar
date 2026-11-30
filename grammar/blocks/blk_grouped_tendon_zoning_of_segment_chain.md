---
id: blk_grouped_tendon_zoning_of_segment_chain
name: Grouped tendon zoning of segment chain
organism: None named by the source (serial chain of Programmable Locking Cells)
structure: 'A chain of identical locking cells threaded by a few tendons, wired so
  a block of neighbours shares one tendon group while the distal cells are tensioned
  individually: 16 cells in the pipe robot, 13 rear on unified stiffness control and
  3 front independent; three cells per gripper finger, driven together or apart.'
function: One actuator lets a whole proximal zone go soft and drape over a curved
  surface, then firm up to hold that shape, while the tip zone keeps fine, per-joint
  stiffness for precise contact.
mechanism: Sharing a tendon across cells sets their tooth engagement simultaneously,
  so stiffness becomes a regional property programmed by routing rather than by per-joint
  actuators. Discrete locking means the held configuration costs no power and does
  not rely on continuous force balancing. Overload pops a loaded cell out of engagement,
  shedding load instead of breaking the chain.
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 24.0
- 120.0
fdm_evidence: []
other_print_evidence:
- SLA-printed locking cells stacked into a 16-segment pipe robot and a two-finger
  gripper, Zhou 2025
actuation:
- tendon
- passive
parameters:
- name: cells in chain
  min: 3
  max: 16
  unit: count
  note: 3 per gripper finger, 16 in the pipe robot
- name: cells on one shared stiffness group
  min: 13
  max: 13
  unit: count
  note: rear zone of the pipe robot, unified control
- name: individually tuned cells
  min: 3
  max: 3
  unit: count
  note: front zone, precise distal configuration
- name: cell spine length
  min: 30
  max: 30
  unit: mm
  note: chain pitch
- name: cell outer diameter
  min: 8
  max: 8
  unit: mm
  note: spine OD; origami skin 22 mm OD
- name: per-cell stiffness variation
  min: null
  max: 950
  unit: '%'
  note: sets the zone contrast achievable with one tendon
- name: unit inclination angle
  min: 30
  max: 30
  unit: deg
  note: stacked inclined cells give spatial reach without extra actuators
references:
- doi: 10.1109/tro.2025.3626509
  arxiv: '2509.07916'
  title: Programmable Locking Cells (PLC) for Modular Robots With High Stiffness Tunability
    and Morphological Adaptability
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- grasp
- reach
- wrap
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: route-family bricks blk_coupling_cable_ties_two_distal_joints, blk_single_tendon_two_joint_underactuated,
  blk_spider_monkey_prehensile_tail_chain, blk_balanced_two_tendon_stiffness_control,
  plus blk_cross_layer_jamming_finger_body as the vacuum alternative. The brick here
  is a tendon-routing pattern (zone sharing plus per-cell take-off) that is independent
  of the tooth geometry, so it can be applied to the existing jamming_string, intervertebral
  or vertebra segments too, and it needs no vacuum pump. bio_scale_mm repeats the
  single cell envelope because no organism is involved; a 16-cell chain is about 480
  mm, well over the brick cap, so print_scale_mm proposes a 24-120 mm three- to four-cell
  zone. Same caveat as the tooth-lock card: prints are SLA, all stiffness claims trace
  to one 2025 prototype, and only abstract-level numbers were readable in the excerpt.
  No embedded instructions in the fetched text.'
provenance:
  query: 3D printed interlocking scales variable stiffness tendon tension
  seed: j012
  source: s2
  worker: j012
  batch: 3
---

# Grouped tendon zoning of segment chain

Organism: None named by the source (serial chain of Programmable Locking Cells).

Structure. A chain of identical locking cells threaded by a few tendons, wired so a block of neighbours shares one tendon group while the distal cells are tensioned individually: 16 cells in the pipe robot, 13 rear on unified stiffness control and 3 front independent; three cells per gripper finger, driven together or apart.

Function. One actuator lets a whole proximal zone go soft and drape over a curved surface, then firm up to hold that shape, while the tip zone keeps fine, per-joint stiffness for precise contact.

Mechanism. Sharing a tendon across cells sets their tooth engagement simultaneously, so stiffness becomes a regional property programmed by routing rather than by per-joint actuators. Discrete locking means the held configuration costs no power and does not rely on continuous force balancing. Overload pops a loaded cell out of engagement, shedding load instead of breaking the chain.

Scale: organism 8 to 30 mm; proposed brick 24 to 120 mm.

Other print evidence (not FDM):
- SLA-printed locking cells stacked into a 16-segment pipe robot and a two-finger gripper, Zhou 2025

References:
- Programmable Locking Cells (PLC) for Modular Robots With High Stiffness Tunability and Morphological Adaptability (2025), doi:10.1109/tro.2025.3626509

Notes. Overlap: route-family bricks blk_coupling_cable_ties_two_distal_joints, blk_single_tendon_two_joint_underactuated, blk_spider_monkey_prehensile_tail_chain, blk_balanced_two_tendon_stiffness_control, plus blk_cross_layer_jamming_finger_body as the vacuum alternative. The brick here is a tendon-routing pattern (zone sharing plus per-cell take-off) that is independent of the tooth geometry, so it can be applied to the existing jamming_string, intervertebral or vertebra segments too, and it needs no vacuum pump. bio_scale_mm repeats the single cell envelope because no organism is involved; a 16-cell chain is about 480 mm, well over the brick cap, so print_scale_mm proposes a 24-120 mm three- to four-cell zone. Same caveat as the tooth-lock card: prints are SLA, all stiffness claims trace to one 2025 prototype, and only abstract-level numbers were readable in the excerpt. No embedded instructions in the fetched text.
