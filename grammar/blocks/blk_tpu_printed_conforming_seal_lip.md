---
id: blk_tpu_printed_conforming_seal_lip
name: TPU printed conforming seal lip
organism: None reported - engineered elastomeric gasket and O-ring printed in TPU;
  nearest library biology is a sucker rim seal
structure: A closed-loop elastomeric lip - three ball-valve O-ring sizes and one flat
  oil-resistant gasket ring - printed as one part in 85 Shore A TPU at 250 to 325
  micron layer height, sized to press against a mating surface.
function: Not applicable to an organism; it seals an interface between two or more
  parts against fluid leakage, and I propose the same printed lip as a conforming
  wiper or squeegee edge for curved and concave surfaces.
mechanism: 'Sealing comes from large elastic deformation at the contact line: the
  soft polymer conforms to surface roughness and the printed ring''s own compliance
  supplies contact pressure with no metal spring. In the FFF version that compliance
  comes from a thin shell (2 perimeters) over 20 percent infill printed slowly at
  14 mm/s, which is also why the contact face is layer-stepped rather than smooth.
  The study inspected and, where needed, functionally tested the printed seals in
  their target application.'
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 15.0
- 80.0
fdm_evidence:
- Ball-valve O-rings in three sizes and one oil-resistant gasket, NinjaFlex TPU 85
  Shore A at 250-325 micron layer height, Woern & Pearce 2017
- Machine vibration-dampening feet and an ergonomic hammer grip, NinjaFlex TPU, Woern
  & Pearce 2017
other_print_evidence: []
actuation:
- passive
parameters:
- name: seal ring outer size
  min: 12.7
  max: 63.5
  unit: mm
  note: three O-rings read as 1/2, 7/8 and 1-1/2 in plus a 2-1/2 in gasket; the inch
    marks are OCR'd as '00' in the extracted text, so this mapping is my reading
- name: layer height
  min: 0.25
  max: 0.325
  unit: mm
  note: 250 micron O-rings, 325 micron gasket
- name: material durometer
  min: 85
  max: 85
  unit: Shore A
  note: chosen to match the commercial rubber parts substituted
- name: infill density
  min: 20
  max: 20
  unit: '%'
  note: shared setting for all twenty prints
- name: perimeter (shell) count
  min: 2
  max: 2
  unit: walls
  note: shell thickness set by 2 perimeters; a leak-tight or wear face probably needs
    more
- name: print speed
  min: 14
  max: 14
  unit: mm/s
  note: slow setting for flexible filament
- name: minimum reproducible surface feature
  min: null
  max: null
  unit: mm
  note: 'source''s rule: features smaller than the nozzle diameter are not reproduced,
    which caps lip edge detail'
references:
- doi: 10.3390/technologies5040071
  arxiv: null
  title: 'Distributed Manufacturing of Flexible Products: Technical Feasibility and
    Economic Viability'
  year: 2017
  resolved: true
tags:
- wipe
- conform
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: same sealing function as blk_cephalopod_sucker_rim_seal and the wipe
  edge of blk_bristle_seal_with_sliding_membrane_wiper; relates to brick pad_plain
  for a compliant tip. Added value: direct FFF evidence that printed TPU achieves
  sealing contact on a curved interface across 12.7-63.5 mm, plus the process limits.
  Doubts: the transfer to a gripper wiper lip is mine, the source''s verification
  is inspection or functional test with no leak rate, no abrasion or wear number,
  and no cyclic life; and 20 percent infill under 2 perimeters gives a porous shell,
  so a wipe edge may need a denser skin. bio_scale_mm 5-40 mm is my estimate for a
  sucker rim seal; print_scale_mm 15-80 mm brackets the printed seal sizes the source
  reports.'
provenance:
  query: TPU living hinge fatigue fused filament fabrication
  seed: t015
  source: openalex
  worker: t015
  batch: 2
---

# TPU printed conforming seal lip

Organism: None reported - engineered elastomeric gasket and O-ring printed in TPU; nearest library biology is a sucker rim seal.

Structure. A closed-loop elastomeric lip - three ball-valve O-ring sizes and one flat oil-resistant gasket ring - printed as one part in 85 Shore A TPU at 250 to 325 micron layer height, sized to press against a mating surface.

Function. Not applicable to an organism; it seals an interface between two or more parts against fluid leakage, and I propose the same printed lip as a conforming wiper or squeegee edge for curved and concave surfaces.

Mechanism. Sealing comes from large elastic deformation at the contact line: the soft polymer conforms to surface roughness and the printed ring's own compliance supplies contact pressure with no metal spring. In the FFF version that compliance comes from a thin shell (2 perimeters) over 20 percent infill printed slowly at 14 mm/s, which is also why the contact face is layer-stepped rather than smooth. The study inspected and, where needed, functionally tested the printed seals in their target application.

Scale: organism 5 to 40 mm; proposed brick 15 to 80 mm.

FDM evidence:
- Ball-valve O-rings in three sizes and one oil-resistant gasket, NinjaFlex TPU 85 Shore A at 250-325 micron layer height, Woern & Pearce 2017
- Machine vibration-dampening feet and an ergonomic hammer grip, NinjaFlex TPU, Woern & Pearce 2017

References:
- Distributed Manufacturing of Flexible Products: Technical Feasibility and Economic Viability (2017), doi:10.3390/technologies5040071

Notes. Overlap: same sealing function as blk_cephalopod_sucker_rim_seal and the wipe edge of blk_bristle_seal_with_sliding_membrane_wiper; relates to brick pad_plain for a compliant tip. Added value: direct FFF evidence that printed TPU achieves sealing contact on a curved interface across 12.7-63.5 mm, plus the process limits. Doubts: the transfer to a gripper wiper lip is mine, the source's verification is inspection or functional test with no leak rate, no abrasion or wear number, and no cyclic life; and 20 percent infill under 2 perimeters gives a porous shell, so a wipe edge may need a denser skin. bio_scale_mm 5-40 mm is my estimate for a sucker rim seal; print_scale_mm 15-80 mm brackets the printed seal sizes the source reports.
