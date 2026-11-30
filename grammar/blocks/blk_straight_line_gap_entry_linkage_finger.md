---
id: blk_straight_line_gap_entry_linkage_finger
name: Straight-line gap-entry linkage finger
organism: None reported (two linkage designs, a gear-multi-link gripper and a dual-parallelogram
  slot-guided hand; neither claims a biological model)
structure: A finger carried on a two-stage parallelogram (DPS hand) or on a symmetric
  five-bar chained with a two-stage parallelogram (GML gripper), so the tip keeps
  a fixed attitude and its land stays a straight line contact rather than a point.
  A slot guide or passive elastic element adds a second, unloaded degree of freedom
  perpendicular to that path.
function: It lets a single motor push the tip into a narrow gap or along a table and
  pinch a thin, flat or irregular object without the curved fingertip arc sweeping
  that object away first; the sources report linear-parallel pinching, asymmetrical
  scooping of thin objects, symmetrical scooping of large irregular volumes and posture-preserving
  contact with the environment.
mechanism: Parallelogram coupling cancels the tip rotation a simple pivot produces,
  so the leading edge enters a slit level with the surface and closes straight back
  onto it. The passive elastic element lets the tip lift over an obstruction or hold
  line contact on an uneven surface with no sensing, while the gear/link coupling
  mirrors the two jaws from one actuator. Line contact concentrates the closing force
  along one land, which is what keeps a thin sheet stable between the tips.
bio_scale_mm:
- 50.0
- 120.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Single-actuator gear-multi-link adaptive finger prototype, 3D printed, material
  and process not stated, Sheng and Zhang 2025
- Dual-parallelogram slot-guided hand prototype, 3D printed, material and process
  not stated, Luan et al. 2026
actuation:
- servo
- passive
parameters:
- name: actuators for all finger motion
  min: 1
  max: 1
  unit: count
  note: both designs drive every degree of freedom from one motor
- name: parallelogram stage count
  min: 2
  max: 2
  unit: count
  note: two-stage parallelogram in both; GML adds a symmetric five-bar in series for
    vertical compliance
- name: fingertip trajectory deviation from a line
  min: null
  max: null
  unit: mm
  note: the performance number that matters for gap entry; both papers model it kinematically
    but no value reaches the abstract
- name: passive vertical compliance travel
  min: null
  max: null
  unit: mm
  note: not reported; this decides whether a tip can ride over a rim instead of stopping
    at it
- name: slot-guide stroke
  min: null
  max: null
  unit: mm
  note: DPS guides its second stage in a slot; length not in the abstract
- name: contact land width
  min: 10
  max: 40
  unit: mm
  note: proposed template range; the sources claim line contact but give no width
references:
- doi: 10.1109/raai67517.2025.11423027
  arxiv: null
  title: Adaptive Underactuated Robotic Gripper with Gear-Multi-Link Mechanism for
    Composite Grasping
  year: 2025
  resolved: true
- doi: 10.1109/case69030.2026.11704360
  arxiv: null
  title: 'DPS Hand: A Dual-Parallelogram and Slot-Guided Gripper for Adaptive Grasping
    and Environmental Scooping'
  year: 2026
  resolved: true
tags:
- reach
- grasp
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: linkage side duplicates blk_single_dof_four_bar_finger_linkage and
  blk_single_servo_linkage_coupled_finger (batch class ''single-servo linkage fingers'');
  the gap-entry side is the mechanism behind blk_follow_the_leader_telescoping_gap_entry
  and the scooping bricks (blk_hand_scoop_under_and_palm_cage, blk_teleost_jaws_scoop_pinch_from_substrate).
  The genuinely new parameter for the library is the DECOUPLING requirement: a wedge
  tip is useless if its path is an arc that pushes the object away, so a straight-line
  path plus an unloaded vertical compliance is what makes the corner/gap brick work
  off one servo. Abstracts only for both (no text_file, IEEE paywalled), so every
  geometry value is null or flagged as proposed; neither names a print process, hence
  other_print_evidence. GML and DPS share an author (Yi-Wei Sheng) and are near-duplicates
  of each other, so they are carded once rather than as two bricks.'
provenance:
  query: fingertip wedge insertion under object gripper printed
  seed: c020
  source: s2
  worker: c020
  batch: 2
---

# Straight-line gap-entry linkage finger

Organism: None reported (two linkage designs, a gear-multi-link gripper and a dual-parallelogram slot-guided hand; neither claims a biological model).

Structure. A finger carried on a two-stage parallelogram (DPS hand) or on a symmetric five-bar chained with a two-stage parallelogram (GML gripper), so the tip keeps a fixed attitude and its land stays a straight line contact rather than a point. A slot guide or passive elastic element adds a second, unloaded degree of freedom perpendicular to that path.

Function. It lets a single motor push the tip into a narrow gap or along a table and pinch a thin, flat or irregular object without the curved fingertip arc sweeping that object away first; the sources report linear-parallel pinching, asymmetrical scooping of thin objects, symmetrical scooping of large irregular volumes and posture-preserving contact with the environment.

Mechanism. Parallelogram coupling cancels the tip rotation a simple pivot produces, so the leading edge enters a slit level with the surface and closes straight back onto it. The passive elastic element lets the tip lift over an obstruction or hold line contact on an uneven surface with no sensing, while the gear/link coupling mirrors the two jaws from one actuator. Line contact concentrates the closing force along one land, which is what keeps a thin sheet stable between the tips.

Scale: organism 50 to 120 mm; proposed brick 50 to 120 mm.

Other print evidence (not FDM):
- Single-actuator gear-multi-link adaptive finger prototype, 3D printed, material and process not stated, Sheng and Zhang 2025
- Dual-parallelogram slot-guided hand prototype, 3D printed, material and process not stated, Luan et al. 2026

References:
- Adaptive Underactuated Robotic Gripper with Gear-Multi-Link Mechanism for Composite Grasping (2025), doi:10.1109/raai67517.2025.11423027
- DPS Hand: A Dual-Parallelogram and Slot-Guided Gripper for Adaptive Grasping and Environmental Scooping (2026), doi:10.1109/case69030.2026.11704360

Notes. OVERLAP: linkage side duplicates blk_single_dof_four_bar_finger_linkage and blk_single_servo_linkage_coupled_finger (batch class 'single-servo linkage fingers'); the gap-entry side is the mechanism behind blk_follow_the_leader_telescoping_gap_entry and the scooping bricks (blk_hand_scoop_under_and_palm_cage, blk_teleost_jaws_scoop_pinch_from_substrate). The genuinely new parameter for the library is the DECOUPLING requirement: a wedge tip is useless if its path is an arc that pushes the object away, so a straight-line path plus an unloaded vertical compliance is what makes the corner/gap brick work off one servo. Abstracts only for both (no text_file, IEEE paywalled), so every geometry value is null or flagged as proposed; neither names a print process, hence other_print_evidence. GML and DPS share an author (Yi-Wei Sheng) and are near-duplicates of each other, so they are carded once rather than as two bricks.
