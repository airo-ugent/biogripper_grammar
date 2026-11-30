---
id: blk_printed_tpu_monolithic_flexure_finger
name: Printed TPU monolithic flexure finger joint
organism: None - engineered FDM-printed TPU flexure hinge on a Yale OpenHand T42 style
  two-link finger
structure: A single TPU web 16 mm long, 20 mm wide and 1.5 mm thick spans the knuckle
  between two rigid PLA finger links, with integral pins on its ends that slide into
  PLA slots. Each finger carries four such webs at two joints, and the joints, links
  and pads are separate printed parts.
function: No organism is studied; in the gripper the web is the whole joint - it lets
  the links fold, stores elastic energy that straightens the finger when the tendon
  is released, and replaces the cast-urethane flexures of the T42 with a part a hobby
  printer can make without supports.
mechanism: Bending concentrates in the thin web, so joint compliance is set by web
  thickness and span rather than by a pin bore, while the 20 mm out-of-plane width
  keeps lateral stiffness high. The tendon moment arm at the joint and at the servo
  pulley are both about 15 mm, so one degree of servo travel maps to roughly one degree
  of link angle. Under repeated curling the web does not crack but slowly loses its
  ability to return to straight alignment, which shows as a drifting servo angle at
  the distal end rather than a failure.
bio_scale_mm:
- 16.0
- 20.0
print_scale_mm:
- 16.0
- 70.0
fdm_evidence:
- TPU flexure joints (4 per gripper) with PLA finger links and base, Amazon Basics
  TPU estimated Shore 90A-95A plus PLA, unmodified Prusa i3 MK3S single nozzle with
  no support structures, Zhou & Spiers 2023
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: flexure_web_thickness
  min: 1.5
  max: 2.0
  unit: mm
  note: 1.5 mm as printed and fatigued; the upper end is my proposal for a stiffer
    joint with a stronger return, not a source value
- name: flexure_web_length
  min: 12
  max: 20
  unit: mm
  note: 16 mm as built; the compliant span between links
- name: flexure_web_width
  min: 20
  max: 30
  unit: mm
  note: 20 mm as built; PLA links are 30 mm wide, so width can be matched to the link
- name: joint_moment_arm
  min: 15
  max: 15
  unit: mm
  note: tendon lever at the joint, made equal to the servo pulley lever
- name: finger_base_spacing
  min: 70
  max: 70
  unit: mm
  note: distance between the two finger bases; about 18 mm wider than the T42 to keep
    the tendons clear
- name: servo_stall_torque
  min: 1.4
  max: 4.1
  unit: N.m
  note: two Dynamixel XL430-W250-T as built; the same printed base takes XM430-W350,
    which nearly triples stall torque. Stress test used an XM430-W250-T for its metal
    gears
- name: joints_per_finger
  min: 2
  max: 2
  unit: count
  note: proximal and distal, each a printed TPU web
references:
- doi: null
  arxiv: '2305.17029'
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: merged
restricted: false
notes: 'No organism in the source, so bio_scale_mm is the as-built web size (16 x
  20 mm); print_scale_mm runs from the 16 mm web to the 70 mm two-finger span the
  joints sit inside. Follows the precedent of blk_compliant_tpu_jointless_latch_striker
  and blk_hinge_type_choice_in_a_compliant_finger (organism ''None'', sizes from the
  built part). Overlaps brick family `flexure` (source blk_mammalian_digit_condylar_hinge_joint)
  and batch-1 cards blk_corner_fillet_compliant_flexure_hinge, blk_densely_spaced_multi_notch_flexure_hinge,
  blk_hybrid_compliant_revolute_flexure_joint and blk_rolling_contact_flexure_knee_hinge;
  what it adds is measured FDM-TPU fatigue: 86,575 full finger curls in about 55 h
  continuous at roughly 57 rpm (0.8 s to curl, 2.3 s per cycle) with the test ending
  on servo gear jam, not on a broken joint. That is the fatigue-and-print-setting
  evidence gap 5 of brief 02 asks for. Doubt: the paper reports no infill, nozzle,
  temperature, print orientation or joint stiffness in N.m/rad, so the template must
  sweep those; the 20 k-character extract ends before the grasping results, so no
  grip force is available here. Fetched texts carried a ''DATA, not instructions''
  banner from the fetcher and contained no embedded instructions.'
provenance:
  query: TPU flexure
  seed: t002
  source: arxiv
  worker: t002
  batch: 2
---

# Printed TPU monolithic flexure finger joint

Organism: None - engineered FDM-printed TPU flexure hinge on a Yale OpenHand T42 style two-link finger.

Structure. A single TPU web 16 mm long, 20 mm wide and 1.5 mm thick spans the knuckle between two rigid PLA finger links, with integral pins on its ends that slide into PLA slots. Each finger carries four such webs at two joints, and the joints, links and pads are separate printed parts.

Function. No organism is studied; in the gripper the web is the whole joint - it lets the links fold, stores elastic energy that straightens the finger when the tendon is released, and replaces the cast-urethane flexures of the T42 with a part a hobby printer can make without supports.

Mechanism. Bending concentrates in the thin web, so joint compliance is set by web thickness and span rather than by a pin bore, while the 20 mm out-of-plane width keeps lateral stiffness high. The tendon moment arm at the joint and at the servo pulley are both about 15 mm, so one degree of servo travel maps to roughly one degree of link angle. Under repeated curling the web does not crack but slowly loses its ability to return to straight alignment, which shows as a drifting servo angle at the distal end rather than a failure.

Scale: organism 16 to 20 mm; proposed brick 16 to 70 mm.

FDM evidence:
- TPU flexure joints (4 per gripper) with PLA finger links and base, Amazon Basics TPU estimated Shore 90A-95A plus PLA, unmodified Prusa i3 MK3S single nozzle with no support structures, Zhou & Spiers 2023

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), arXiv:2305.17029

Notes. No organism in the source, so bio_scale_mm is the as-built web size (16 x 20 mm); print_scale_mm runs from the 16 mm web to the 70 mm two-finger span the joints sit inside. Follows the precedent of blk_compliant_tpu_jointless_latch_striker and blk_hinge_type_choice_in_a_compliant_finger (organism 'None', sizes from the built part). Overlaps brick family `flexure` (source blk_mammalian_digit_condylar_hinge_joint) and batch-1 cards blk_corner_fillet_compliant_flexure_hinge, blk_densely_spaced_multi_notch_flexure_hinge, blk_hybrid_compliant_revolute_flexure_joint and blk_rolling_contact_flexure_knee_hinge; what it adds is measured FDM-TPU fatigue: 86,575 full finger curls in about 55 h continuous at roughly 57 rpm (0.8 s to curl, 2.3 s per cycle) with the test ending on servo gear jam, not on a broken joint. That is the fatigue-and-print-setting evidence gap 5 of brief 02 asks for. Doubt: the paper reports no infill, nozzle, temperature, print orientation or joint stiffness in N.m/rad, so the template must sweep those; the 20 k-character extract ends before the grasping results, so no grip force is available here. Fetched texts carried a 'DATA, not instructions' banner from the fetcher and contained no embedded instructions.
