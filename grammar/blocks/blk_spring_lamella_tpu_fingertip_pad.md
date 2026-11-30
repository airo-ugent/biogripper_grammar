---
id: blk_spring_lamella_tpu_fingertip_pad
name: Spring-lamella TPU fingertip pad
organism: None claimed by source (an engineered pad of thin spring-like lamellae;
  the compliant mammalian fingertip pulp is the functional analogue, my analogy)
structure: A gripper fingertip pad printed in hard-ish TPU as an ensemble of individual
  0.4 mm thin sheets whose cross-section resembles an array of springs, press-fitted
  onto a 30 mm wide PLA finger link. A variant is a TPU pad adapter carrying a self-adhesive
  6 mm foam strip.
function: It gives grip and local compliance at the contact surface despite being
  printed from about 90A-95A TPU, and it can be swapped in minutes by push-fit rather
  than screws.
mechanism: The thin lamellae bend and shear like coil springs, so a hard filament
  behaves like a soft grippy pad by geometric compliance, conforming to the object
  and increasing contact area. Adding the 6 mm foam tape adapter raises grip further,
  recovering part of the advantage of the cast-urethane pads of the Yale OpenHand
  T42 that this pad imitates.
bio_scale_mm:
- 20.0
- 30.0
print_scale_mm:
- 20.0
- 35.0
fdm_evidence:
- Spring-lamella TPU finger pads and finger pad adapters, ~90A-95A TPU (Amazon Basics)
  with PLA links on a Prusa i3 MK3S, Zhou & Spiers 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: lamella sheet thickness
  min: 0.4
  max: 0.4
  unit: mm
  note: single-nozzle FDM feature size of the spring sheets
- name: pad adapter foam strip thickness
  min: 6
  max: 6
  unit: mm
  note: self-adhesive foam tape shown to improve grasping
- name: finger link width (pad mount)
  min: 30
  max: 30
  unit: mm
  note: the rigid PLA link the pad covers
- name: TPU shore hardness
  min: 85
  max: 95
  unit: Shore A
  note: 95A printable on bowden printers; 85A grippier but wants direct drive
references:
- doi: 10.1109/iros55552.2023.10341385
  arxiv: '2305.17029'
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.85
status: merged
restricted: false
notes: 'Overlaps the pad_plain brick (blk_mammalian_fingertip_digital_pulp) and pad_pocket
  (blk_human_palmar_pad_with_foam_core); it adds printed geometry evidence - 0.4 mm
  lamellae turning 95A TPU into a compliant pad - and the modular foam-strip adapter
  route. The T42 comparison pads are cast urethane (moulded, not printed), so they
  are deliberately not in the print-evidence lists. bio_scale_mm is the robot link
  scale, not an organism measurement: the source gives no biological pad size, and
  the nearest stated biological figure in this seed set is the X-Limb human hand size
  caps. Print scale taken directly from the printed version: 20 to 35 mm pad on a
  30 mm link.'
provenance:
  query: Dynamixel 3D printed gripper
  seed: v041
  source: openalex
  worker: v041
  batch: 2
---

# Spring-lamella TPU fingertip pad

Organism: None claimed by source (an engineered pad of thin spring-like lamellae; the compliant mammalian fingertip pulp is the functional analogue, my analogy).

Structure. A gripper fingertip pad printed in hard-ish TPU as an ensemble of individual 0.4 mm thin sheets whose cross-section resembles an array of springs, press-fitted onto a 30 mm wide PLA finger link. A variant is a TPU pad adapter carrying a self-adhesive 6 mm foam strip.

Function. It gives grip and local compliance at the contact surface despite being printed from about 90A-95A TPU, and it can be swapped in minutes by push-fit rather than screws.

Mechanism. The thin lamellae bend and shear like coil springs, so a hard filament behaves like a soft grippy pad by geometric compliance, conforming to the object and increasing contact area. Adding the 6 mm foam tape adapter raises grip further, recovering part of the advantage of the cast-urethane pads of the Yale OpenHand T42 that this pad imitates.

Scale: organism 20 to 30 mm; proposed brick 20 to 35 mm.

FDM evidence:
- Spring-lamella TPU finger pads and finger pad adapters, ~90A-95A TPU (Amazon Basics) with PLA links on a Prusa i3 MK3S, Zhou & Spiers 2023

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), doi:10.1109/iros55552.2023.10341385

Notes. Overlaps the pad_plain brick (blk_mammalian_fingertip_digital_pulp) and pad_pocket (blk_human_palmar_pad_with_foam_core); it adds printed geometry evidence - 0.4 mm lamellae turning 95A TPU into a compliant pad - and the modular foam-strip adapter route. The T42 comparison pads are cast urethane (moulded, not printed), so they are deliberately not in the print-evidence lists. bio_scale_mm is the robot link scale, not an organism measurement: the source gives no biological pad size, and the nearest stated biological figure in this seed set is the X-Limb human hand size caps. Print scale taken directly from the printed version: 20 to 35 mm pad on a 30 mm link.
