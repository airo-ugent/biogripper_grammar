---
id: blk_watt_straight_line_finger_segment
name: Watt straight-line finger segment
organism: None surveyed (engineered linkage finger; the sources claim no biological
  analogue)
structure: A finger whose end segment is carried by a Watt linkage, with parallel
  four-bars that hold that segment's attitude through the initial stage and a triangular
  differential mechanism that provides the self-adaptive motion; demonstrated as a
  two-finger hand on a palm. The authors analyse it kinematically to get the end-segment
  locus, a stable grasping space and a relatively optimized set of link parameters.
function: The straight-line trajectory lets the hand close on objects of different
  sizes sitting on a table without the assist-lift an arc-trajectory jaw needs, which
  the paper frames as removing a grasping blind zone at the base of the fingers. Once
  the first or second finger segment is blocked by an object the device enters the
  adaptive state and covers a wider size range.
mechanism: The Watt chain (a floating coupler between two rockers) carries the end
  joint over the near-straight portion of its coupler curve while the parallel linkages
  keep the segment's orientation fixed during that initial parallel stage. When a
  segment stalls on an object, the triangular differential decouples the two segments
  so the continuing input goes into rotating the blocked one inward. Because the fingertip
  does not rise and fall with the stroke, the usable grasp volume is larger than an
  arc-jaw hand of the same link lengths.
bio_scale_mm:
- 80.0
- 150.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: finger segments
  min: 2
  max: 2
  unit: count
  note: first and second segment, each independently blockable
- name: fingers per hand
  min: 2
  max: 2
  unit: count
  note: '''a new robot hand with two Watt fingers'''
- name: degrees of freedom per finger
  min: null
  max: null
  unit: count
  note: stated only as 'underactuated'; the abstract does not name the actuator count
- name: Watt and parallelogram link ratios
  min: null
  max: null
  unit: '-'
  note: the paper derives a 'relatively optimized set of parameters' from the stable
    grasping space; values are not in the fetched abstract
- name: grasped object size range
  min: null
  max: null
  unit: mm
  note: '''things of different sizes'' on a table, no numbers reported'
references:
- doi: 10.1109/icarm58088.2023.10218851
  arxiv: null
  title: A Straight Parallel Grasping and Self-Adaptive Gripper with Differential
    and Watt Linkages
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Abstract-only card; the Watt coupler-curve statement is textbook mechanism
  description, not source wording. OVERLAP: same ''straight-line fingertip'' family
  as cards 1 and 2 and as blk_peaucellier_straight_line_pinch_joint and blk_single_dof_four_bar_finger_linkage
  - merge into one straight-line finger template with linkage family as a parameter
  (Watt / Hoecken / Scott / Peaucellier). Its one genuinely new claim for the brick
  library is the ''grasping blind zone'' framing: the arc-trajectory jaw cannot reach
  a flat object resting on the surface it approaches, which is exactly the failure
  mode for picking a flat cloth off a tile - a parameter argument the curator can
  attach to the merged brick. The triangular differential overlaps blk_differential_two_joint_finger_drive.
  PRINT: the 2023 ICARM paper almost certainly printed its hand but the abstract says
  nothing, so both evidence lists are deliberately empty - do not credit FDM evidence
  to this card. ACTUATION: unrecorded in the abstract, kept as ''other'' plus ''passive''.
  SCALES: no organism and no reported dimension, so bio_scale_mm mirrors the derived
  80-150 mm brick bracket.'
provenance:
  query: self-adaptive linkage finger parallel grasp servo
  seed: k009
  source: s2
  worker: k009
  batch: 2
---

# Watt straight-line finger segment

Organism: None surveyed (engineered linkage finger; the sources claim no biological analogue).

Structure. A finger whose end segment is carried by a Watt linkage, with parallel four-bars that hold that segment's attitude through the initial stage and a triangular differential mechanism that provides the self-adaptive motion; demonstrated as a two-finger hand on a palm. The authors analyse it kinematically to get the end-segment locus, a stable grasping space and a relatively optimized set of link parameters.

Function. The straight-line trajectory lets the hand close on objects of different sizes sitting on a table without the assist-lift an arc-trajectory jaw needs, which the paper frames as removing a grasping blind zone at the base of the fingers. Once the first or second finger segment is blocked by an object the device enters the adaptive state and covers a wider size range.

Mechanism. The Watt chain (a floating coupler between two rockers) carries the end joint over the near-straight portion of its coupler curve while the parallel linkages keep the segment's orientation fixed during that initial parallel stage. When a segment stalls on an object, the triangular differential decouples the two segments so the continuing input goes into rotating the blocked one inward. Because the fingertip does not rise and fall with the stroke, the usable grasp volume is larger than an arc-jaw hand of the same link lengths.

Scale: organism 80 to 150 mm; proposed brick 80 to 150 mm.

References:
- A Straight Parallel Grasping and Self-Adaptive Gripper with Differential and Watt Linkages (2023), doi:10.1109/icarm58088.2023.10218851

Notes. Abstract-only card; the Watt coupler-curve statement is textbook mechanism description, not source wording. OVERLAP: same 'straight-line fingertip' family as cards 1 and 2 and as blk_peaucellier_straight_line_pinch_joint and blk_single_dof_four_bar_finger_linkage - merge into one straight-line finger template with linkage family as a parameter (Watt / Hoecken / Scott / Peaucellier). Its one genuinely new claim for the brick library is the 'grasping blind zone' framing: the arc-trajectory jaw cannot reach a flat object resting on the surface it approaches, which is exactly the failure mode for picking a flat cloth off a tile - a parameter argument the curator can attach to the merged brick. The triangular differential overlaps blk_differential_two_joint_finger_drive. PRINT: the 2023 ICARM paper almost certainly printed its hand but the abstract says nothing, so both evidence lists are deliberately empty - do not credit FDM evidence to this card. ACTUATION: unrecorded in the abstract, kept as 'other' plus 'passive'. SCALES: no organism and no reported dimension, so bio_scale_mm mirrors the derived 80-150 mm brick bracket.
