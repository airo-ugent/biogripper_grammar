---
id: blk_snap_through_dome_finger_enveloper
name: Snap-through dome finger enveloper
organism: None in source (handled objects are delicate fruit such as peach, Prunus
  persica)
structure: A hemispherical thin shell whose rim carries several fingers set side by
  side with no gaps between them. The shell holds two stable shapes, one right-side
  out and one turned inside out.
function: Envelops soft fruit, and by extension a bundled cloth, over a large contact
  area without leaving uncontacted wedges between the fingers, and keeps the grasp
  closed with no power.
mechanism: A load at the rim drives a three-dimensional snap-through buckling transition
  in which the hemisphere turns over; because every finger is mounted on that rim,
  the large post-buckling motion is shared by all of them at once, so several fingers
  get a big simultaneous deformation from one instability. The inverted shell is the
  second stable state, so the grasped state costs no energy to hold and the object
  sitting on the rim edge is carried by the same motion.
bio_scale_mm:
- 70.0
- 130.0
print_scale_mm:
- 70.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- other
parameters:
- name: hemispherical shell diameter
  min: 70
  max: 130
  unit: mm
  note: not reported; my proposal to sit in a cobot palm and wrap a 60-90 mm object
- name: fingers carried on one rim
  min: 3
  max: 6
  unit: count
  note: source says 'several fingers arranged without gaps'; range is my proposal
    for an existing 3- or 4-finger host gripper
- name: inter-finger gap at the rim
  min: 0
  max: 0
  unit: mm
  note: the design goal - the fingers meet so nothing protrudes between them
- name: holding power in the closed state
  min: 0
  max: 0
  unit: W
  note: 'abstract: no energy required to maintain the grasping state'
- name: shell wall thickness
  min: null
  max: null
  unit: mm
  note: not reported in the abstract; it sets the snap-through force and must be found
    by test
- name: snap-through stroke at the rim
  min: null
  max: null
  unit: mm
  note: not reported; the design methodology in the paper is worked through on specific
    examples
references:
- doi: 10.1109/iecon51785.2023.10312018
  arxiv: null
  title: Soft Enveloping Gripper Driving Several Fingers by 3D Snap Through Buckling
    Mechanism
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Nothing in the library drives several fingers from one shell inversion: blk_bistable_snap_through_dome_foot
  is a locomotion foot and blk_bistable_snap_through_wrist_orientation_latch latches
  a wrist, while tip_bistable/blk_venus_flytrap and blk_push_on_push_off_bistable_gripper
  snap the jaws themselves rather than a shared palm shell, so the useful new idea
  here is one instability multiplied out to a gap-free finger set. Overlaps blk_palm
  (brittle-star central disc) in role - it is a palm-mounted driver - and would reuse
  its mount. Confidence is low because no full text was served for this hit and the
  abstract states no material, no process and no dimensions, so neither evidence list
  is populated: not ''not printed'', simply unstated. print_scale_mm and bio_scale_mm
  are the same proposal, sized from the peach-scale enveloping task and a cobot palm;
  both need an actual measurement pass before a template can be drawn.'
provenance:
  query: bistable compliant mechanism snap-through 3D printed gripper PLA
  seed: j014
  source: s2
  worker: j014
  batch: 3
---

# Snap-through dome finger enveloper

Organism: None in source (handled objects are delicate fruit such as peach, Prunus persica).

Structure. A hemispherical thin shell whose rim carries several fingers set side by side with no gaps between them. The shell holds two stable shapes, one right-side out and one turned inside out.

Function. Envelops soft fruit, and by extension a bundled cloth, over a large contact area without leaving uncontacted wedges between the fingers, and keeps the grasp closed with no power.

Mechanism. A load at the rim drives a three-dimensional snap-through buckling transition in which the hemisphere turns over; because every finger is mounted on that rim, the large post-buckling motion is shared by all of them at once, so several fingers get a big simultaneous deformation from one instability. The inverted shell is the second stable state, so the grasped state costs no energy to hold and the object sitting on the rim edge is carried by the same motion.

Scale: organism 70 to 130 mm; proposed brick 70 to 130 mm.

References:
- Soft Enveloping Gripper Driving Several Fingers by 3D Snap Through Buckling Mechanism (2023), doi:10.1109/iecon51785.2023.10312018

Notes. Nothing in the library drives several fingers from one shell inversion: blk_bistable_snap_through_dome_foot is a locomotion foot and blk_bistable_snap_through_wrist_orientation_latch latches a wrist, while tip_bistable/blk_venus_flytrap and blk_push_on_push_off_bistable_gripper snap the jaws themselves rather than a shared palm shell, so the useful new idea here is one instability multiplied out to a gap-free finger set. Overlaps blk_palm (brittle-star central disc) in role - it is a palm-mounted driver - and would reuse its mount. Confidence is low because no full text was served for this hit and the abstract states no material, no process and no dimensions, so neither evidence list is populated: not 'not printed', simply unstated. print_scale_mm and bio_scale_mm are the same proposal, sized from the peach-scale enveloping task and a cobot palm; both need an actual measurement pass before a template can be drawn.
