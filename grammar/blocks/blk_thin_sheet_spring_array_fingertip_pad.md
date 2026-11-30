---
id: blk_thin_sheet_spring_array_fingertip_pad
name: Thin-sheet spring-array fingertip pad
organism: None reported in the sources (a geometry-made-compliant pad; nearest library
  analogue is the mammalian fingertip pulp pad)
structure: The contact pad is not a thick block of soft rubber but an ensemble of
  separate 0.4 mm thin TPU sheets whose cross-section reads as a row of springs, printed
  in the same hard ~95A TPU as the tendons and joints.
function: It gives a grippy, locally compliant contact face, so a hard and cheap filament
  performs like a soft pad when the finger closes on an object.
mechanism: Each thin sheet deflects in bending and out-of-plane, so contact compliance
  and conformity come from the geometry rather than from a soft durometer, while the
  printed web stays strong enough to survive cycling. Where more grip is wanted, a
  printed TPU pad adapter carries a 6 mm self-adhesive foam strip, and the authors
  note urethane could be cast onto the same adapter; their own comparison gripper
  gets higher friction from cast urethane pads at the cost of a moulding step.
bio_scale_mm:
- 0.4
- 30.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence:
- Finger pads of 0.4 mm thin-sheet spring arrays plus pad adapters, TPU (Amazon Basics,
  est. 90A-95A) on a Prusa i3 MK3S, Zhou & Spiers 2023
other_print_evidence:
- Cast urethane finger pads and flexures on the comparison Yale OpenHand Model T42
  (printing plus moulding/casting), described by Zhou & Spiers 2023
actuation:
- passive
- host_jaw
parameters:
- name: Sheet (lamella) thickness
  min: 0.4
  max: 0.4
  unit: mm
  note: the lever that softens a hard TPU
- name: Pad mount pin protrusion
  min: 3
  max: 3
  unit: mm
  note: same push-fit system as the joints and tendons
- name: Pad backing durometer
  min: 85
  max: 95
  unit: Shore A
  note: 85A gives a grippier pad, needs direct-drive extrusion
- name: Foam strip on pad adapter
  min: 6
  max: 6
  unit: mm
  note: self-adhesive sponge tape, improves grasp
- name: Internal cavity pattern
  min: null
  max: null
  unit: null
  note: 'circular / linear / zigzag alternatives: linear best grip force and slip
    resistance, circular best deformation and adaptability, zigzag best durability
    (Singh & Vaishnav 2025, abstract only)'
- name: Printed flexure for comparison
  min: 1.5
  max: 1.5
  unit: mm
  note: 'same thickness class element: 16 x 20 x 1.5 mm printed TPU joint'
references:
- doi: 10.1109/iros55552.2023.10341385
  arxiv: null
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
- doi: 10.5281/zenodo.17941569
  arxiv: null
  title: Comparative Study of Internal Structural Geometry and Material Properties
    on Soft Gripper Performance
  year: 2025
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.75
status: verified
restricted: false
notes: 'Overlaps the pad_plain family (blk_mammalian_fingertip_digital_pulp, blk_heel_pad_compartmented_lattice)
  and blk_monolithic_thickness_tiered_origami_fold on the ''stiffness from geometry,
  not material'' principle. No organism is reported, so bio_scale_mm is a proxy: thin-sheet
  thickness to the 30 mm link the pad sits on. Doubt: the pad''s own wear was not
  tested (the stress test deliberately used earlier pad iterations), and 0.4 mm features
  are at the edge of a 0.4 mm nozzle, so a template should span 0.4-1.0 mm. The Zenodo
  source is a non-indexed preprint and I only saw its abstract.'
provenance:
  query: servo-actuated soft robotic gripper TPU printed
  seed: v045
  source: openalex
  worker: v045
  batch: 2
---

# Thin-sheet spring-array fingertip pad

Organism: None reported in the sources (a geometry-made-compliant pad; nearest library analogue is the mammalian fingertip pulp pad).

Structure. The contact pad is not a thick block of soft rubber but an ensemble of separate 0.4 mm thin TPU sheets whose cross-section reads as a row of springs, printed in the same hard ~95A TPU as the tendons and joints.

Function. It gives a grippy, locally compliant contact face, so a hard and cheap filament performs like a soft pad when the finger closes on an object.

Mechanism. Each thin sheet deflects in bending and out-of-plane, so contact compliance and conformity come from the geometry rather than from a soft durometer, while the printed web stays strong enough to survive cycling. Where more grip is wanted, a printed TPU pad adapter carries a 6 mm self-adhesive foam strip, and the authors note urethane could be cast onto the same adapter; their own comparison gripper gets higher friction from cast urethane pads at the cost of a moulding step.

Scale: organism 0.4 to 30 mm; proposed brick 10 to 40 mm.

FDM evidence:
- Finger pads of 0.4 mm thin-sheet spring arrays plus pad adapters, TPU (Amazon Basics, est. 90A-95A) on a Prusa i3 MK3S, Zhou & Spiers 2023

Other print evidence (not FDM):
- Cast urethane finger pads and flexures on the comparison Yale OpenHand Model T42 (printing plus moulding/casting), described by Zhou & Spiers 2023

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), doi:10.1109/iros55552.2023.10341385
- Comparative Study of Internal Structural Geometry and Material Properties on Soft Gripper Performance (2025), doi:10.5281/zenodo.17941569

Notes. Overlaps the pad_plain family (blk_mammalian_fingertip_digital_pulp, blk_heel_pad_compartmented_lattice) and blk_monolithic_thickness_tiered_origami_fold on the 'stiffness from geometry, not material' principle. No organism is reported, so bio_scale_mm is a proxy: thin-sheet thickness to the 30 mm link the pad sits on. Doubt: the pad's own wear was not tested (the stress test deliberately used earlier pad iterations), and 0.4 mm features are at the edge of a 0.4 mm nozzle, so a template should span 0.4-1.0 mm. The Zenodo source is a non-indexed preprint and I only saw its abstract.
