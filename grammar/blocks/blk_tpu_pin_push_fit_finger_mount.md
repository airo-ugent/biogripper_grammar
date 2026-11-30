---
id: blk_tpu_pin_push_fit_finger_mount
name: TPU pin push-fit finger mount
organism: none (purely engineered interference fit; the source names no organism)
structure: Every flexible finger element - tendon, flexure joint, fingertip pad -
  carries its own short TPU pin that slides into a slot in the rigid PLA link, with
  3 mm of pin left standing proud as a grab tab. The two Dynamixel servos sit in the
  printed base fixed by the screws packaged with them, and a printed PLA pulley on
  each horn drives the tendon; an XM430 drops into the same housing as the XL430 it
  was built with.
function: It replaces screws, heat-set inserts and dowel pins in a printed finger
  and lets any single element be pulled out and exchanged in a few minutes, so pads,
  joints and tendons become interchangeable bricks on the same finger.
mechanism: 'The pin is an interference fit: squeezed by the slot walls it compresses
  and springs back, and friction alone holds the part. A light hammer seats it and
  flat-nose pliers on the protruding stub withdraw it, so the connection is serviceable
  many times without tools. Because the hold comes from TPU compression, the same
  slot family also takes a pad adapter carrying other media.'
bio_scale_mm:
- 3.0
- 30.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence:
- TPU tendons, flexure joints and finger pads with integral push-fit pins fitted into
  PLA links, TPU ~90A-95A plus PLA, Zhou & Spiers 2023
- TPU finger-pad adapter carrying a self-adhesive 6 mm foam-tape strip in the same
  PLA slots, TPU plus PLA, Zhou & Spiers 2023
other_print_evidence: []
actuation:
- passive
- tendon
- servo
parameters:
- name: pin protrusion beyond rigid part
  min: 3
  max: 3
  unit: mm
  note: design value, left proud so pliers can grip it for release
- name: pinned element shore hardness
  min: 90
  max: 95
  unit: Shore A
  note: author estimate for the Amazon Basics TPU used
- name: rigid link width carrying the slots
  min: 30
  max: 30
  unit: mm
  note: PLA finger link width, direction into the page
- name: finger base spacing
  min: 70
  max: 70
  unit: mm
  note: bases of the two fingers, 18 mm wider than the T42 to keep tendons clear
- name: flexure joint envelope
  min: 16
  max: 20
  unit: mm
  note: 16 mm long by 20 mm wide, 1.5 mm thick, pinned as one printed piece
- name: servo stall torque at the horn
  min: 1.4
  max: 4.1
  unit: N·m
  note: Dynamixel XL430-W250-T as built versus XM430-W350 in the same housing
- name: optional media strip thickness
  min: 6
  max: 6
  unit: mm
  note: self-adhesive foam tape on the push-fit pad adapter
references:
- doi: 10.1109/iros55552.2023.10341385
  arxiv: '2305.17029'
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
tags:
- grasp
- lock
- clean
confidence: 0.9
status: merged
restricted: false
notes: 'Overlap: the nearest existing cards are blk_t_slot_extender_with_keyed_lock
  (printed keyed attach hardware, organism also ''None''), blk_leaf_spring_passive_finger_base_mount
  and the biological fastener cards blk_bug_druckknopf_snap_knob_fastener and blk_bug_frenum_ridge_in_groove_fastener;
  none of them is a tool-free replaceable finger element, and this source makes no
  biological analogy, so organism stays ''none'' per the brief. print_scale_mm 15-60
  mm chosen from the printed parts themselves (3 mm pin stub up to the 30 mm wide
  PLA link). bio_scale_mm is likewise the printed element, there being no organism.
  Servo models named per the brief. Gap in the evidence: no pin diameter, slot tolerance,
  insertion force or pull-out force is reported anywhere in the text supplied, so
  a template must sweep fit clearance itself rather than inherit a number.'
provenance:
  query: interchangeable printed fingers servo gripper modular
  seed: v029
  source: s2
  worker: v029
  batch: 2
---

# TPU pin push-fit finger mount

Organism: none (purely engineered interference fit; the source names no organism).

Structure. Every flexible finger element - tendon, flexure joint, fingertip pad - carries its own short TPU pin that slides into a slot in the rigid PLA link, with 3 mm of pin left standing proud as a grab tab. The two Dynamixel servos sit in the printed base fixed by the screws packaged with them, and a printed PLA pulley on each horn drives the tendon; an XM430 drops into the same housing as the XL430 it was built with.

Function. It replaces screws, heat-set inserts and dowel pins in a printed finger and lets any single element be pulled out and exchanged in a few minutes, so pads, joints and tendons become interchangeable bricks on the same finger.

Mechanism. The pin is an interference fit: squeezed by the slot walls it compresses and springs back, and friction alone holds the part. A light hammer seats it and flat-nose pliers on the protruding stub withdraw it, so the connection is serviceable many times without tools. Because the hold comes from TPU compression, the same slot family also takes a pad adapter carrying other media.

Scale: organism 3 to 30 mm; proposed brick 15 to 60 mm.

FDM evidence:
- TPU tendons, flexure joints and finger pads with integral push-fit pins fitted into PLA links, TPU ~90A-95A plus PLA, Zhou & Spiers 2023
- TPU finger-pad adapter carrying a self-adhesive 6 mm foam-tape strip in the same PLA slots, TPU plus PLA, Zhou & Spiers 2023

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), doi:10.1109/iros55552.2023.10341385

Notes. Overlap: the nearest existing cards are blk_t_slot_extender_with_keyed_lock (printed keyed attach hardware, organism also 'None'), blk_leaf_spring_passive_finger_base_mount and the biological fastener cards blk_bug_druckknopf_snap_knob_fastener and blk_bug_frenum_ridge_in_groove_fastener; none of them is a tool-free replaceable finger element, and this source makes no biological analogy, so organism stays 'none' per the brief. print_scale_mm 15-60 mm chosen from the printed parts themselves (3 mm pin stub up to the 30 mm wide PLA link). bio_scale_mm is likewise the printed element, there being no organism. Servo models named per the brief. Gap in the evidence: no pin diameter, slot tolerance, insertion force or pull-out force is reported anywhere in the text supplied, so a template must sweep fit clearance itself rather than inherit a number.
