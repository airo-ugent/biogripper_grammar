---
id: blk_spring_array_thin_sheet_tpu_pad
name: Spring-array thin-sheet TPU pad
organism: None claimed by source (an engineered pad of thin spring-like lamellae;
  the compliant mammalian digital pulp is a loose analogue)
structure: The pad is not a solid elastomer block but an ensemble of separate 0.4
  mm sheet walls printed in one piece, standing like a row of springs whose free ends
  make the contact face. Three-millimetre pins on its back push-fit into slots in
  the rigid PLA finger link, no screws or adhesive.
function: It turns a hard, easy-to-print TPU into a soft and grippy fingertip face,
  so the pad conforms to curved YCB objects and holds them without any suction or
  cast rubber part.
mechanism: 'Load is carried by bending of thin cantilevered walls instead of compression
  of a thick block, so the pad''s effective stiffness drops sharply with wall thickness
  while the wall itself stays printable. Each sheet edge deflects on its own, letting
  the face adopt the object''s curvature and enlarging real contact area at modest
  grip force, which is where the friction comes from. The same compliance is what
  survives repeated use: the tendon, joints and pads of this gripper ran 86,575 full
  finger curls over about 55 hours and only the servo gears failed, with no noticeable
  tendon stretch.'
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence:
- finger pads printed as an array of 0.4 mm sheets in TPU (Amazon Basics, authors
  estimate 90A-95A) on an unmodified Prusa i3 MK3S, single nozzle, no supports, Zhou
  & Spiers 2023
- TPU finger-pad adapters carrying a self-adhesive 6 mm foam tape strip, which measurably
  improved grasping, Zhou & Spiers 2023
- TPU tendons (6 mm wide, 1.5 mm thick) and flexure joints (16 x 20 x 1.5 mm) printed
  in the same filament, Zhou & Spiers 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: lamella sheet thickness
  min: 0.4
  max: 0.4
  unit: mm
  note: the main softness knob; 0.4 mm equals one extrusion width on a 0.4 mm nozzle,
    so it is a print-resolution limit, not a free variable
- name: pad face width
  min: 30
  max: 30
  unit: mm
  note: the finger link is 30 mm wide, so the pad brick is sized to it
- name: push-fit pin protrusion
  min: 3
  max: 3
  unit: mm
  note: the protruding stub is the grip for pliers when a worn pad is pulled out
- name: finger base spacing
  min: 70
  max: 70
  unit: mm
  note: set to keep the two printed tendons from clashing
- name: joint and pulley moment arm
  min: 15
  max: 15
  unit: mm
  note: equal arms let servo degrees be read as finger degrees
- name: filament Shore hardness
  min: 85
  max: 95
  unit: Shore A
  note: authors estimate 90A-95A for their bowden-printable TPU and say 85A gives
    grippier pads but needs a direct-drive extruder
- name: add-on foam layer thickness
  min: 6
  max: 6
  unit: mm
  note: taped self-adhesive foam on the printed pad adapter, about GBP 1 per metre
- name: flexure wall thickness
  min: 1.5
  max: 1.5
  unit: mm
  note: same wall as the tendon, so one profile sweeps pad, joint and tendon stiffness
references:
- doi: 10.1109/iros55552.2023.10341385
  arxiv: '2305.17029'
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
- doi: 10.1109/access.2025.3642169
  arxiv: null
  title: Materials and Methods for Designing 3D-Printed Soft Robot Grippers in Low-Hardness
    (60A–70A)
  year: 2025
  resolved: true
tags:
- grasp
- conform
- adhere
- wrap
- wipe
confidence: 0.75
status: merged
restricted: false
notes: 'Overlap: direct duplicate risk with blk_spring_array_tpu_fingertip_pad and
  blk_spring_lamella_tpu_fingertip_pad (both status merged) and partial with blk_printed_foam_tpu_pad_with_taped_friction;
  what it adds is a named printed geometry (0.4 mm sheets, one nozzle width), the
  90A-95A vs 85A printability trade, and a durability number (86,575 curls, failure
  only at the actuator) that no other pad brick carries. The authors'' own caveat
  is important for a wiping pad: they state the T42''s cast urethane pads must grip
  far better because urethane is much softer than their TPU, and their spring array
  is a compensation for a hard filament, not a superior friction face. Meitani and
  Nisar is cited here only for that hardness claim (they printed 60A and 70A TPU fingers
  and compared bending against 85A fingers). bio_scale_mm 10-25 mm is my stand-in
  for a mammalian digital pulp, unsourced in these two papers; print_scale_mm comes
  from the printed finger''s 30 mm link width and 15 mm moment arm. Full text was
  truncated at 20k characters, so section IV grasp-force and pad-friction numbers
  were not readable.'
provenance:
  query: soft TPU 85A printed gripper pad friction
  seed: g016
  source: s2
  worker: g016
  batch: 3
---

# Spring-array thin-sheet TPU pad

Organism: None claimed by source (an engineered pad of thin spring-like lamellae; the compliant mammalian digital pulp is a loose analogue).

Structure. The pad is not a solid elastomer block but an ensemble of separate 0.4 mm sheet walls printed in one piece, standing like a row of springs whose free ends make the contact face. Three-millimetre pins on its back push-fit into slots in the rigid PLA finger link, no screws or adhesive.

Function. It turns a hard, easy-to-print TPU into a soft and grippy fingertip face, so the pad conforms to curved YCB objects and holds them without any suction or cast rubber part.

Mechanism. Load is carried by bending of thin cantilevered walls instead of compression of a thick block, so the pad's effective stiffness drops sharply with wall thickness while the wall itself stays printable. Each sheet edge deflects on its own, letting the face adopt the object's curvature and enlarging real contact area at modest grip force, which is where the friction comes from. The same compliance is what survives repeated use: the tendon, joints and pads of this gripper ran 86,575 full finger curls over about 55 hours and only the servo gears failed, with no noticeable tendon stretch.

Scale: organism 10 to 25 mm; proposed brick 15 to 40 mm.

FDM evidence:
- finger pads printed as an array of 0.4 mm sheets in TPU (Amazon Basics, authors estimate 90A-95A) on an unmodified Prusa i3 MK3S, single nozzle, no supports, Zhou & Spiers 2023
- TPU finger-pad adapters carrying a self-adhesive 6 mm foam tape strip, which measurably improved grasping, Zhou & Spiers 2023
- TPU tendons (6 mm wide, 1.5 mm thick) and flexure joints (16 x 20 x 1.5 mm) printed in the same filament, Zhou & Spiers 2023

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), doi:10.1109/iros55552.2023.10341385
- Materials and Methods for Designing 3D-Printed Soft Robot Grippers in Low-Hardness (60A–70A) (2025), doi:10.1109/access.2025.3642169

Notes. Overlap: direct duplicate risk with blk_spring_array_tpu_fingertip_pad and blk_spring_lamella_tpu_fingertip_pad (both status merged) and partial with blk_printed_foam_tpu_pad_with_taped_friction; what it adds is a named printed geometry (0.4 mm sheets, one nozzle width), the 90A-95A vs 85A printability trade, and a durability number (86,575 curls, failure only at the actuator) that no other pad brick carries. The authors' own caveat is important for a wiping pad: they state the T42's cast urethane pads must grip far better because urethane is much softer than their TPU, and their spring array is a compensation for a hard filament, not a superior friction face. Meitani and Nisar is cited here only for that hardness claim (they printed 60A and 70A TPU fingers and compared bending against 85A fingers). bio_scale_mm 10-25 mm is my stand-in for a mammalian digital pulp, unsourced in these two papers; print_scale_mm comes from the printed finger's 30 mm link width and 15 mm moment arm. Full text was truncated at 20k characters, so section IV grasp-force and pad-friction numbers were not readable.
