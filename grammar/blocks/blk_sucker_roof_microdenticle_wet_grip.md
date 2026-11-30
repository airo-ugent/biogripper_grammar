---
id: blk_sucker_roof_microdenticle_wet_grip
name: Sucker roof microdenticle wet grip
organism: Octopus (Octopoda), sucker - the tiny denticles on the inner contact surface
  of the sucker cup
structure: The contact face inside the sucker carries a field of soft microscale tooth-like
  projections (denticles); in the artificial version they are moulded into the elastomeric
  interface of an octopus sucker replica, so the sealing surface is a dense compliant
  bump field rather than a smooth rim.
function: Gives the sucker its reported adaptability and wet adhesion on diverse nonflat
  surfaces - curved, highly rough, soft and slippery targets, in air and under water
  - and the attachment is switchable rather than permanent.
mechanism: Each compliant denticle deforms on its own, so the array makes many small
  independent contacts that bridge surface asperities and curvature instead of relying
  on one continuous seal line; the abstract reports conformal attachment on curved
  and soft objects with high roughness, i.e. the denticles keep the perimeter engaged
  where a flat cup admits air. Release is by peeling the array back, which is why
  attachment is described as controllable and switchable. Reported as combined with
  an octopus-arm-inspired soft actuator to transport complex polyhedra, rough objects
  and soft delicate slippery biological samples.
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Artificial octopus sucker (AOS-sm) contact interface imprinted/moulded with soft
  microscale denticles in elastomer; master and imprint processes not stated in the
  abstract, Hwang 2022
actuation:
- vacuum
- pneumatic
- passive
parameters:
- name: denticle_pitch_mm
  min: 0.3
  max: 2.5
  unit: mm
  note: abstract says only 'microscale'; coarse FDM analogue proposed at 3-6x a 0.4
    mm nozzle
- name: denticle_height_mm
  min: 0.2
  max: 1.5
  unit: mm
  note: proposed; not reported in the abstract
- name: denticle_base_d_mm
  min: 0.2
  max: 1.2
  unit: mm
  note: proposed
- name: denticle_field_cover_frac
  min: 0.2
  max: 0.8
  unit: '-'
  note: fraction of the sucker face carrying the field; proposed, source silent
- name: sucker_rim_d_mm
  min: 10
  max: 30
  unit: mm
  note: proposed fingertip cup
- name: adhesion_pressure_kPa
  min: null
  max: null
  unit: kPa
  note: NOT REPORTED in the abstract I had; must be measured on the print before this
    brick is trusted
references:
- doi: 10.1002/advs.202202978
  arxiv: null
  title: Soft Microdenticles on Artificial Octopus Sucker Enable Extraordinary Adaptability
    and Wet Adhesion on Diverse Nonflat Surfaces
  year: 2022
  resolved: true
tags:
- adhere
- conform
- grasp
- capture
confidence: 0.3
status: verified
restricted: false
notes: 'OVERLAP: restates pad_microspine (hinged microspine array in a soft pad, protrusion
  1.5-6 mm, pitch 4-10 mm) but from a mollusc sucker and for wet/curved conformal
  adhesion rather than dry mechanical interlock - the new content is the organism
  and the switchable wet-attachment claim, not a new measurement. ABSTRACT-ONLY CARD:
  no text_file was supplied for this hit, so every geometric number is my proposal
  and is flagged as such; do not promote to a template without fetching the full text.
  bio_scale_mm 5-30 mm is a proposal for the sucker cup as the functional unit (the
  abstract reports no dimension); the real denticles are microscale and are NOT reproducible
  by FDM at any nozzle, which is what caps confidence at 0.3 - a printed brick can
  only carry a coarse denticle/spine ring. No FDM evidence: the artificial sucker''s
  interface is imprinted, which the brief routes to other_print_evidence.'
provenance:
  query: octopus sucker 3D printed
  seed: c015
  source: openalex
  worker: c015
  batch: 4
---

# Sucker roof microdenticle wet grip

Organism: Octopus (Octopoda), sucker - the tiny denticles on the inner contact surface of the sucker cup.

Structure. The contact face inside the sucker carries a field of soft microscale tooth-like projections (denticles); in the artificial version they are moulded into the elastomeric interface of an octopus sucker replica, so the sealing surface is a dense compliant bump field rather than a smooth rim.

Function. Gives the sucker its reported adaptability and wet adhesion on diverse nonflat surfaces - curved, highly rough, soft and slippery targets, in air and under water - and the attachment is switchable rather than permanent.

Mechanism. Each compliant denticle deforms on its own, so the array makes many small independent contacts that bridge surface asperities and curvature instead of relying on one continuous seal line; the abstract reports conformal attachment on curved and soft objects with high roughness, i.e. the denticles keep the perimeter engaged where a flat cup admits air. Release is by peeling the array back, which is why attachment is described as controllable and switchable. Reported as combined with an octopus-arm-inspired soft actuator to transport complex polyhedra, rough objects and soft delicate slippery biological samples.

Scale: organism 5 to 30 mm; proposed brick 15 to 30 mm.

Other print evidence (not FDM):
- Artificial octopus sucker (AOS-sm) contact interface imprinted/moulded with soft microscale denticles in elastomer; master and imprint processes not stated in the abstract, Hwang 2022

References:
- Soft Microdenticles on Artificial Octopus Sucker Enable Extraordinary Adaptability and Wet Adhesion on Diverse Nonflat Surfaces (2022), doi:10.1002/advs.202202978

Notes. OVERLAP: restates pad_microspine (hinged microspine array in a soft pad, protrusion 1.5-6 mm, pitch 4-10 mm) but from a mollusc sucker and for wet/curved conformal adhesion rather than dry mechanical interlock - the new content is the organism and the switchable wet-attachment claim, not a new measurement. ABSTRACT-ONLY CARD: no text_file was supplied for this hit, so every geometric number is my proposal and is flagged as such; do not promote to a template without fetching the full text. bio_scale_mm 5-30 mm is a proposal for the sucker cup as the functional unit (the abstract reports no dimension); the real denticles are microscale and are NOT reproducible by FDM at any nozzle, which is what caps confidence at 0.3 - a printed brick can only carry a coarse denticle/spine ring. No FDM evidence: the artificial sucker's interface is imprinted, which the brief routes to other_print_evidence.
