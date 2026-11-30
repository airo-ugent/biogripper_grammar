---
id: blk_mammalian_fingertip_digital_pulp
name: Mammalian fingertip digital pulp
organism: Mammalia digital pulp (human/primate fingertip pad)
structure: A rounded capsule of soft, lobulated subcutaneous tissue wrapped around
  the distal phalanx, with a stiff nail plate and nail bed on the dorsal side and
  thin glabrous skin over the contact side. The tissue envelope is nearly incompressible
  but very compliant, so it spreads sideways instead of thickening under load.
function: It increases real contact area on rough and curved objects, damps normal
  and shear loads during manipulative contact, and shifts the tissue relative to the
  bone so that mechanoreceptors and the user sense force direction and incipient slip.
mechanism: A normal load bulges the pulp symmetrically on both flanks, while a tangential
  load makes one flank compress and the opposite flank stretch, so the two deformation
  patterns separate force components. The stiff internal bone and the dorsal plate
  give a fixed reference frame that the soft envelope moves against. A printed analogue
  reproduces this with a low-density compliant tissue around a rigid core plus a stretchable
  strain-sensing strap over the dorsal side.
bio_scale_mm:
- 8.0
- 18.0
print_scale_mm:
- 14.0
- 30.0
fdm_evidence:
- 'Fully printed soft fingertip force-sensor structure: non-conductive TPU strap (NinjaFlex)
  with embedded conductive carbon-doped TPU strain gauges (ETPU 85-700+) plus rigid
  PETG top part and mounting plate, printed in one run on a multi-material FDM printer
  at 0.2 mm layer height then annealed 15 h at 80 C, Wolterink 2021'
- 'Fingertip phantom of the same mechanism: TPU body with 30% honeycomb infill standing
  in for soft tissue, printed together with a 1 mm PETG nail plate around a 5 mm steel
  bolt bone, Wolterink 2021'
other_print_evidence:
- Soft robots with embedded conformal 3D electronics (tactile sensing under large
  deformation) made by integrated digital light processing plus direct ink writing,
  using lattice metamaterials, wavy interconnects and discretised circuit boards,
  Zhu 2025 (non-filament route for the same skin-with-embedded-sensing idea)
actuation:
- passive
- host_jaw
parameters:
- name: tissue infill density
  min: 30
  max: 30
  unit: '%'
  note: honeycomb infill chosen to imitate the low Poisson ratio of finger soft tissue
    (Wolterink 2021 FEM)
- name: strap width
  min: 0.8
  max: 0.8
  unit: mm
  note: two traxels of non-conductive TPU in the printed fingertip strap
- name: strap thickness
  min: 2
  max: 2
  unit: traxels
  note: ~0.4 mm at 0.2 mm layers; inside-vs-outside gauge placement changes output,
    so keep the gauge layer count explicit in the template
- name: dorsal plate thickness
  min: 1.0
  max: 1.0
  unit: mm
  note: PETG nail analogue in the phantom
- name: core diameter
  min: 5
  max: 5
  unit: mm
  note: stainless bolt used as the distal-phalanx analogue
- name: layer height
  min: 0.2
  max: 0.2
  unit: mm
  note: print setting of the sensor body
- name: gauge factor of conductive ply
  min: -15
  max: -15
  unit: dimensionless
  note: 'negative: ETPU resistance falls with strain up to about 0.2 then rises; source
    resistance 2.2-5 kohm'
- name: contact force range
  min: 10
  max: 50
  unit: N
  note: shear up to 10 N and normal up to 50 N are the fingertip interaction range
    the design targets
references:
- doi: 10.3390/s21134271
  arxiv: null
  title: A 3D-Printed Soft Fingertip Sensor for Providing Information about Normal
    and Shear Components of Interaction Forces
  year: 2021
  resolved: true
- doi: 10.1126/sciadv.adz2928
  arxiv: null
  title: Multimaterial 3D printed soft robots with embedded actuation and sensing
  year: 2025
  resolved: true
tags:
- conform
- grasp
- wipe
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: this is the biology behind pad_plain (tip family) made measurable
  - a compliant pulp over a stiff core, so it competes with and extends pad_plain
  rather than adding a new tip; it is also an alternative to pad_pocket for tip sensing
  (printed piezoresistive ETPU strap instead of a Hall taxel). Wolterink 2021 is a
  robotics/wearables sensor paper: the design rationale (tissue deforming around the
  distal phalanx and nail bed, symmetric vs antisymmetric flank deformation) is stated
  there, but the anatomy and its size are not measured, so bio_scale_mm is my estimate
  for a fingertip soft-tissue envelope. print_scale_mm takes 14 mm from the printed
  structure itself (15 mm top part, 12 mm strap region, 5 mm core) and 30 mm as the
  upper limit for a cobot tip pad. Caveat from the source: the conductive TPU has
  a negative gauge factor and drifts after cycling, so a sensing pad of this type
  needs calibration and is not a force-standard element. No embedded instructions
  in the fetched text (it carries only the pipeline''s own DATA-not-instructions header).'
provenance:
  query: soft fingertip lattice 3D printed TPU
  seed: s051
  source: s2
  worker: s051
  batch: 1
---

# Mammalian fingertip digital pulp

Organism: Mammalia digital pulp (human/primate fingertip pad).

Structure. A rounded capsule of soft, lobulated subcutaneous tissue wrapped around the distal phalanx, with a stiff nail plate and nail bed on the dorsal side and thin glabrous skin over the contact side. The tissue envelope is nearly incompressible but very compliant, so it spreads sideways instead of thickening under load.

Function. It increases real contact area on rough and curved objects, damps normal and shear loads during manipulative contact, and shifts the tissue relative to the bone so that mechanoreceptors and the user sense force direction and incipient slip.

Mechanism. A normal load bulges the pulp symmetrically on both flanks, while a tangential load makes one flank compress and the opposite flank stretch, so the two deformation patterns separate force components. The stiff internal bone and the dorsal plate give a fixed reference frame that the soft envelope moves against. A printed analogue reproduces this with a low-density compliant tissue around a rigid core plus a stretchable strain-sensing strap over the dorsal side.

Scale: organism 8 to 18 mm; proposed brick 14 to 30 mm.

FDM evidence:
- Fully printed soft fingertip force-sensor structure: non-conductive TPU strap (NinjaFlex) with embedded conductive carbon-doped TPU strain gauges (ETPU 85-700+) plus rigid PETG top part and mounting plate, printed in one run on a multi-material FDM printer at 0.2 mm layer height then annealed 15 h at 80 C, Wolterink 2021
- Fingertip phantom of the same mechanism: TPU body with 30% honeycomb infill standing in for soft tissue, printed together with a 1 mm PETG nail plate around a 5 mm steel bolt bone, Wolterink 2021

Other print evidence (not FDM):
- Soft robots with embedded conformal 3D electronics (tactile sensing under large deformation) made by integrated digital light processing plus direct ink writing, using lattice metamaterials, wavy interconnects and discretised circuit boards, Zhu 2025 (non-filament route for the same skin-with-embedded-sensing idea)

References:
- A 3D-Printed Soft Fingertip Sensor for Providing Information about Normal and Shear Components of Interaction Forces (2021), doi:10.3390/s21134271
- Multimaterial 3D printed soft robots with embedded actuation and sensing (2025), doi:10.1126/sciadv.adz2928

Notes. Overlap: this is the biology behind pad_plain (tip family) made measurable - a compliant pulp over a stiff core, so it competes with and extends pad_plain rather than adding a new tip; it is also an alternative to pad_pocket for tip sensing (printed piezoresistive ETPU strap instead of a Hall taxel). Wolterink 2021 is a robotics/wearables sensor paper: the design rationale (tissue deforming around the distal phalanx and nail bed, symmetric vs antisymmetric flank deformation) is stated there, but the anatomy and its size are not measured, so bio_scale_mm is my estimate for a fingertip soft-tissue envelope. print_scale_mm takes 14 mm from the printed structure itself (15 mm top part, 12 mm strap region, 5 mm core) and 30 mm as the upper limit for a cobot tip pad. Caveat from the source: the conductive TPU has a negative gauge factor and drifts after cycling, so a sensing pad of this type needs calibration and is not a force-standard element. No embedded instructions in the fetched text (it carries only the pipeline's own DATA-not-instructions header).
