---
id: blk_crab_cheliped_single_finger_grasp
name: Crab cheliped single-finger grasp
organism: Brachyura (crabs), cheliped; Decapoda generally
structure: 'A chela is a single limb that carries its own opposing jaw: a shaft ending
  in a fixed process with a movable finger that curls back along it. The complete
  closing pair therefore fits inside the outline of one appendage and needs nothing
  opposite it.'
function: The animal pinches, crushes, holds and threatens with one limb, so the grasp
  works against a wall, in a burrow mouth or in a slot where no second limb could
  open a gape. Slender items are held along the length of the finger rather than between
  two fingertips.
mechanism: The movable finger rotates on its own axis and its inner edge sweeps down
  against the fixed opposing surface, so closing force develops along the appendage
  axis instead of across an opening. The robotic version of this does the same with
  one soft finger that curls back against its own shaft, letting a gripper pick slender
  or irregular items in a narrow space where two-finger opening is impossible; the
  source derives an analytical bending model for that curl and validates it, then
  demonstrates single-finger grasping.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
parameters:
- name: Single-finger curl angle against own shaft
  min: null
  max: null
  unit: deg
  note: Set by the bending model; the abstract gives no value
- name: Finger length
  min: null
  max: null
  unit: mm
  note: Governs how deep into a slot the closed claw can reach
- name: Closing gap between fingertip and own shaft
  min: null
  max: null
  unit: mm
  note: The effective gape of a one-finger gripper; sets the thickest slender object
    it can hold
- name: Bend-plane wall thickness ratio
  min: null
  max: null
  unit: ratio
  note: Sets the bending stiffness in the analytical model
references:
- doi: 10.1109/iros60139.2025.11247534
  arxiv: null
  title: A Crab-Inspired Soft Gripper with Single-Finger Dexterous Grasping Capabilities
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Class: corner and gap reach. Abstract only, no full text in this batch. The
  chela anatomy in structure/function is general zoology, not reported by the source,
  which only states that the design is inspired by crab claw structure. Both scale
  lines are proposals: the abstract gives no dimensions for animal or robot, and no
  material, process or actuation, so both evidence lists are empty and the actuation
  list is inferred from it being a conforming soft bending gripper. Overlaps: the
  curl-against-itself idea with brick log_spiral and blk_tapered_backbone_curling_to_log_spiral,
  and the one-sided closure with blk_opposed_flexible_claw_spine_foot_element and
  blk_multi_toe_flexible_climbing_claw; the distinct content is a grasp that needs
  no opposing finger, i.e. no lateral room, which is exactly what a narrow gap denies.'
provenance:
  query: tapered soft finger narrow gap grasping
  seed: c010
  source: s2
  worker: c010
  batch: 2
---

# Crab cheliped single-finger grasp

Organism: Brachyura (crabs), cheliped; Decapoda generally.

Structure. A chela is a single limb that carries its own opposing jaw: a shaft ending in a fixed process with a movable finger that curls back along it. The complete closing pair therefore fits inside the outline of one appendage and needs nothing opposite it.

Function. The animal pinches, crushes, holds and threatens with one limb, so the grasp works against a wall, in a burrow mouth or in a slot where no second limb could open a gape. Slender items are held along the length of the finger rather than between two fingertips.

Mechanism. The movable finger rotates on its own axis and its inner edge sweeps down against the fixed opposing surface, so closing force develops along the appendage axis instead of across an opening. The robotic version of this does the same with one soft finger that curls back against its own shaft, letting a gripper pick slender or irregular items in a narrow space where two-finger opening is impossible; the source derives an analytical bending model for that curl and validates it, then demonstrates single-finger grasping.

Scale: organism 20 to 80 mm; proposed brick 60 to 140 mm.

References:
- A Crab-Inspired Soft Gripper with Single-Finger Dexterous Grasping Capabilities (2025), doi:10.1109/iros60139.2025.11247534

Notes. Class: corner and gap reach. Abstract only, no full text in this batch. The chela anatomy in structure/function is general zoology, not reported by the source, which only states that the design is inspired by crab claw structure. Both scale lines are proposals: the abstract gives no dimensions for animal or robot, and no material, process or actuation, so both evidence lists are empty and the actuation list is inferred from it being a conforming soft bending gripper. Overlaps: the curl-against-itself idea with brick log_spiral and blk_tapered_backbone_curling_to_log_spiral, and the one-sided closure with blk_opposed_flexible_claw_spine_foot_element and blk_multi_toe_flexible_climbing_claw; the distinct content is a grasp that needs no opposing finger, i.e. no lateral room, which is exactly what a narrow gap denies.
