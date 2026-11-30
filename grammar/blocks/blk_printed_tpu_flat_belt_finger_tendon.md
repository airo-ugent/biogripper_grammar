---
id: blk_printed_tpu_flat_belt_finger_tendon
name: Printed TPU flat-belt finger tendon
organism: None claimed by source (flat printed TPU webbing replaces a string tendon;
  vertebrate muscle-tendon unit is the nearest analogue, my analogy not the paper's)
structure: A flat loop of TPU 6 mm wide and 1.5 mm thick, printed on a hobby FDM printer,
  connects a servo pulley to a two-link underactuated finger. It routes over curved
  features moulded into the rigid PLA links instead of metal dowel pins, and its push-fit
  pins lock into PLA slots with 3 mm protruding for removal.
function: It pulls both finger joints in sequence so the digit adaptively curls and
  wraps an object, and its elastic stretch absorbs collision loads that would snap
  a string tendon, with no tensioning step at assembly.
mechanism: The Dynamixel XL430 or XM430 servo winds a pulley of about 15 mm moment
  arm, matched by the flexure joints' moment arm, so tendon pull curls the finger
  in roughly 0.8 s. The webbing is wide and soft like a rubber belt, so it can bear
  directly on PLA surfaces without cutting them, and stretches elastically under sudden
  overload instead of failing catastrophically.
bio_scale_mm:
- 60.0
- 70.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence:
- TPU flat-belt tendons for an underactuated two-finger gripper, ~90A-95A TPU on a
  Prusa i3 MK3S, Zhou & Spiers 2023
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: tendon width
  min: 6
  max: 6
  unit: mm
  note: as built in InstaGrasp
- name: tendon thickness
  min: 1.5
  max: 1.5
  unit: mm
  note: as built in InstaGrasp
- name: joint and pulley moment arm
  min: 15
  max: 15
  unit: mm
  note: matched between servo pulley and flexure joints
- name: push-fit pin protrusion
  min: 3
  max: 3
  unit: mm
  note: protrusion allowing plier removal
- name: finger link width
  min: 30
  max: 30
  unit: mm
  note: rigid PLA link, out-of-plane dimension
- name: finger base spacing
  min: 70
  max: 70
  unit: mm
  note: about 18 mm wider than the T42 to avoid tendon clashing
- name: TPU shore hardness
  min: 85
  max: 95
  unit: Shore A
  note: author estimate ~90A-95A for the tested filament; 85A noted as a grippier
    alternative needing direct drive
- name: servo stall torque
  min: 1.4
  max: 4.1
  unit: N m
  note: Dynamixel XL430-W250 versus XM430-W350 in the same housing
references:
- doi: 10.1109/iros55552.2023.10341385
  arxiv: '2305.17029'
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.9
status: merged
restricted: false
notes: 'Overlaps blk_human_finger_underactuated_tendon, the route tendon brick and
  the dxl_joint brick (series-elastic tendon, decision D7), but adds printed-evidence
  this library lacks: the tendon itself FDM-printed in ~95A TPU, running directly
  on PLA without routing pins, with an 86,575 full-curl stress test in which only
  the servo gears failed. The stress data also show slow distal-joint weakening (settle
  in switch-2 position) while tendon length stayed stable, so joint flexures are the
  wear part. Print scale chosen from the built gripper: a tendon brick is one to two
  finger spans (about 50 to 120 mm) because the reported finger height and base spacing
  are about 70 mm.'
provenance:
  query: Dynamixel 3D printed gripper
  seed: v041
  source: openalex
  worker: v041
  batch: 2
---

# Printed TPU flat-belt finger tendon

Organism: None claimed by source (flat printed TPU webbing replaces a string tendon; vertebrate muscle-tendon unit is the nearest analogue, my analogy not the paper's).

Structure. A flat loop of TPU 6 mm wide and 1.5 mm thick, printed on a hobby FDM printer, connects a servo pulley to a two-link underactuated finger. It routes over curved features moulded into the rigid PLA links instead of metal dowel pins, and its push-fit pins lock into PLA slots with 3 mm protruding for removal.

Function. It pulls both finger joints in sequence so the digit adaptively curls and wraps an object, and its elastic stretch absorbs collision loads that would snap a string tendon, with no tensioning step at assembly.

Mechanism. The Dynamixel XL430 or XM430 servo winds a pulley of about 15 mm moment arm, matched by the flexure joints' moment arm, so tendon pull curls the finger in roughly 0.8 s. The webbing is wide and soft like a rubber belt, so it can bear directly on PLA surfaces without cutting them, and stretches elastically under sudden overload instead of failing catastrophically.

Scale: organism 60 to 70 mm; proposed brick 50 to 120 mm.

FDM evidence:
- TPU flat-belt tendons for an underactuated two-finger gripper, ~90A-95A TPU on a Prusa i3 MK3S, Zhou & Spiers 2023

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), doi:10.1109/iros55552.2023.10341385

Notes. Overlaps blk_human_finger_underactuated_tendon, the route tendon brick and the dxl_joint brick (series-elastic tendon, decision D7), but adds printed-evidence this library lacks: the tendon itself FDM-printed in ~95A TPU, running directly on PLA without routing pins, with an 86,575 full-curl stress test in which only the servo gears failed. The stress data also show slow distal-joint weakening (settle in switch-2 position) while tendon length stayed stable, so joint flexures are the wear part. Print scale chosen from the built gripper: a tendon brick is one to two finger spans (about 50 to 120 mm) because the reported finger height and base spacing are about 70 mm.
