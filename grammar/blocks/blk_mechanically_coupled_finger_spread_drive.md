---
id: blk_mechanically_coupled_finger_spread_drive
name: Mechanically coupled finger spread drive
organism: None reported (Yale Model O palm; repositioning of a primate digit ray is
  the nearest analogy, not claimed by the source)
structure: Two of the three fingers are mounted in rotatable root bearings in the
  palm and their rotations are mechanically coupled to a single drive, so one servo
  turns both roots together; the third finger is bolted to the palm as a fixed thumb.
function: Swings the two coupled fingers through 90 degrees, from facing the thumb
  to facing each other, so one motor retracts the hand between an opposing-thumb pinch
  posture and a two-finger wrap posture; the fixed thumb then serves as the opposing
  surface for pinch.
mechanism: Coupling two rotational joints into one actuated DOF forces the roots to
  move as a single closed kinematic chain, so the posture is set by one servo angle
  and the hand stays at four DOF while still offering two distinct grasp geometries.
  Torque is shared by both roots, which is what lets a base-mounted servo of the same
  class turn two fingers at once.
bio_scale_mm:
- 40.0
- 40.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Model O palm and finger roots mostly 3D-printed in ABS plastic, printing process
  not named - James & Church 2019 (arXiv:1907.07535)
actuation:
- servo
- other
parameters:
- name: finger root rotation range
  min: 0
  max: 90
  unit: deg
  note: from facing the thumb to facing each other
- name: coupled rotating roots
  min: 2
  max: 2
  unit: count
  note: one fixed thumb completes the hand
- name: DOF consumed by the spread
  min: 1
  max: 1
  unit: count
  note: the two rotations make a single DOF
- name: servos available in base
  min: 4
  max: 4
  unit: count
  note: Dynamixel class, hand total four DOF
- name: coupling method
  min: null
  max: null
  unit: null
  note: not stated in the text (gears, belt or shared shaft are all open choices for
    a template)
references:
- doi: 10.1089/soro.2020.0019
  arxiv: '1907.07535'
  title: 'Tactile Model O: Fabrication and Testing of a 3D-Printed, Three-Fingered
    Tactile Robot Hand'
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- reach
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: blk_coaxial_direct_driven_thumb_cmc (source of the library''s dxl_wrist
  brick), blk_belt_driven_transverse_wrist_joint, blk_differential_two_joint_finger_drive,
  blk_whiffletree_tendon_differential and blk_lockable_differential_pose_hold, plus
  the finger_root brick. New contribution: a printed root bracket that changes the
  whole grasp posture family of a hand for one DOF, which is exactly what a cleaning
  gripper needs when it must alternate pinch (carrying an instrument) and wrap (carrying
  a cloth). The main doubt is that the source never says how the coupling is built,
  so the brick is a functional envelope (two coaxial roots, 90 deg, one input) and
  the transmission must be chosen; confidence refers to printing that envelope, not
  to a demonstrated geometry. bio_scale_mm: no size at all is reported for the root;
  40 mm is the paper''s only length, used as a scale anchor. print_scale_mm [25-60]
  is my proposal for a root bearing plus coupling bracket that fits a palm brick.'
provenance:
  query: Yale OpenHand Model T42 Dynamixel underactuated
  seed: v020
  source: s2
  worker: v020
  batch: 2
---

# Mechanically coupled finger spread drive

Organism: None reported (Yale Model O palm; repositioning of a primate digit ray is the nearest analogy, not claimed by the source).

Structure. Two of the three fingers are mounted in rotatable root bearings in the palm and their rotations are mechanically coupled to a single drive, so one servo turns both roots together; the third finger is bolted to the palm as a fixed thumb.

Function. Swings the two coupled fingers through 90 degrees, from facing the thumb to facing each other, so one motor retracts the hand between an opposing-thumb pinch posture and a two-finger wrap posture; the fixed thumb then serves as the opposing surface for pinch.

Mechanism. Coupling two rotational joints into one actuated DOF forces the roots to move as a single closed kinematic chain, so the posture is set by one servo angle and the hand stays at four DOF while still offering two distinct grasp geometries. Torque is shared by both roots, which is what lets a base-mounted servo of the same class turn two fingers at once.

Scale: organism 40 to 40 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Model O palm and finger roots mostly 3D-printed in ABS plastic, printing process not named - James & Church 2019 (arXiv:1907.07535)

References:
- Tactile Model O: Fabrication and Testing of a 3D-Printed, Three-Fingered Tactile Robot Hand (2019), doi:10.1089/soro.2020.0019

Notes. Overlap: blk_coaxial_direct_driven_thumb_cmc (source of the library's dxl_wrist brick), blk_belt_driven_transverse_wrist_joint, blk_differential_two_joint_finger_drive, blk_whiffletree_tendon_differential and blk_lockable_differential_pose_hold, plus the finger_root brick. New contribution: a printed root bracket that changes the whole grasp posture family of a hand for one DOF, which is exactly what a cleaning gripper needs when it must alternate pinch (carrying an instrument) and wrap (carrying a cloth). The main doubt is that the source never says how the coupling is built, so the brick is a functional envelope (two coaxial roots, 90 deg, one input) and the transmission must be chosen; confidence refers to printing that envelope, not to a demonstrated geometry. bio_scale_mm: no size at all is reported for the root; 40 mm is the paper's only length, used as a scale anchor. print_scale_mm [25-60] is my proposal for a root bearing plus coupling bracket that fits a palm brick.
