---
id: blk_flat_printed_tpu_strap_tendon
name: Flat printed TPU strap tendon
organism: Vertebrata muscle-tendon unit (no organism named in the sources; my analogue
  is a finger flexor tendon)
structure: A gripper tendon printed as a flat elastomer strap about 6 mm wide and
  1.5 mm thick, running from a servo pulley along the rigid links with a joint moment
  arm of about 15 mm. It is anchored by its own printed pins instead of by knots,
  clamps or crimps.
function: In an animal the tendon carries muscle force to bone and stretches in series
  to buffer sudden overload. In the printed finger the same strap drives the curl
  and absorbs shock, and its elasticity replaces a separate series spring.
mechanism: Because the strap is wide and soft, contact pressure on the hard links
  is low, so the tendon can rub directly on printed plastic and the usual metal routing
  pins are dropped. Under an unplanned collision it stretches elastically rather than
  snapping like a string, and a servo run in extended-position mode takes up the extra
  elongation. Zhou and Spiers logged 86,575 full curl cycles with no noticeable tendon
  stretch; the servo gears failed first.
bio_scale_mm:
- 6.0
- 70.0
print_scale_mm:
- 6.0
- 70.0
fdm_evidence:
- Finger tendons, flexure joints and finger pads, TPU (Amazon Basics, ~90A-95A) with
  PLA rigid links, Zhou & Spiers 2023
- Monolithic TPU finger pulled by fishing-line tendons from one servo, TPU body by
  FDM, Lee et al. 2026 (string tendon, for contrast)
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: Tendon strap width
  min: 6
  max: 6
  unit: mm
  note: Zhou & Spiers 2023
- name: Tendon strap thickness
  min: 1.5
  max: 1.5
  unit: mm
  note: Zhou & Spiers 2023
- name: Servo pulley and joint moment arm
  min: 15
  max: 15
  unit: mm
  note: made roughly equal so servo degrees map to link angles
- name: Finger link width
  min: 30
  max: 30
  unit: mm
  note: dimension into the page
- name: Finger base spacing
  min: 70
  max: 70
  unit: mm
  note: about 18 mm wider than the T42 to stop the two tendons clashing
- name: Strap durometer
  min: 85
  max: 95
  unit: Shore A
  note: 90A-95A estimated by the authors for their filament; 85A is grippier but needs
    a direct-drive extruder
- name: Print constraint
  min: null
  max: null
  unit: null
  note: single-nozzle hobby printer, default settings, no support structures
- name: Curl cycle life
  min: 86575
  max: 86575
  unit: cycles
  note: about 2.3 s per cycle, ~55 h continuous; actuator gave out before the tendon
references:
- doi: 10.1109/iros55552.2023.10341385
  arxiv: null
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
- doi: 10.1109/icmre69538.2026.11533947
  arxiv: null
  title: Design and Characterization of a Tendon-Driven Soft Robotic Gripper for Lightweight
    Manipulation
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: merged
restricted: false
notes: 'Overlaps blk_muscle_tendon_series_elastic_joint (merged, feeds dxl_joint)
  and blk_strain_stiffening_series_elastic_tendon; what this seed adds is the printed-strap
  cross-section and the 86,575-cycle durability figure, plus the claim that a printed
  strap needs no tensioning and no routing hardware. The sources report no organism
  dimension, so bio_scale_mm is a proxy: printed strap width (6 mm) to the span it
  drives (~70 mm). print_scale_mm keeps the printed values because they already sit
  in the cobot-finger size band.'
provenance:
  query: servo-actuated soft robotic gripper TPU printed
  seed: v045
  source: openalex
  worker: v045
  batch: 2
---

# Flat printed TPU strap tendon

Organism: Vertebrata muscle-tendon unit (no organism named in the sources; my analogue is a finger flexor tendon).

Structure. A gripper tendon printed as a flat elastomer strap about 6 mm wide and 1.5 mm thick, running from a servo pulley along the rigid links with a joint moment arm of about 15 mm. It is anchored by its own printed pins instead of by knots, clamps or crimps.

Function. In an animal the tendon carries muscle force to bone and stretches in series to buffer sudden overload. In the printed finger the same strap drives the curl and absorbs shock, and its elasticity replaces a separate series spring.

Mechanism. Because the strap is wide and soft, contact pressure on the hard links is low, so the tendon can rub directly on printed plastic and the usual metal routing pins are dropped. Under an unplanned collision it stretches elastically rather than snapping like a string, and a servo run in extended-position mode takes up the extra elongation. Zhou and Spiers logged 86,575 full curl cycles with no noticeable tendon stretch; the servo gears failed first.

Scale: organism 6 to 70 mm; proposed brick 6 to 70 mm.

FDM evidence:
- Finger tendons, flexure joints and finger pads, TPU (Amazon Basics, ~90A-95A) with PLA rigid links, Zhou & Spiers 2023
- Monolithic TPU finger pulled by fishing-line tendons from one servo, TPU body by FDM, Lee et al. 2026 (string tendon, for contrast)

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), doi:10.1109/iros55552.2023.10341385
- Design and Characterization of a Tendon-Driven Soft Robotic Gripper for Lightweight Manipulation (2026), doi:10.1109/icmre69538.2026.11533947

Notes. Overlaps blk_muscle_tendon_series_elastic_joint (merged, feeds dxl_joint) and blk_strain_stiffening_series_elastic_tendon; what this seed adds is the printed-strap cross-section and the 86,575-cycle durability figure, plus the claim that a printed strap needs no tensioning and no routing hardware. The sources report no organism dimension, so bio_scale_mm is a proxy: printed strap width (6 mm) to the span it drives (~70 mm). print_scale_mm keeps the printed values because they already sit in the cobot-finger size band.
