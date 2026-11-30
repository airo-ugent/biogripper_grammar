---
id: blk_interlocking_metasurface_arrow_hook
name: Interlocking metasurface arrow hook array
organism: 'none (engineered mating-feature joint; device part: interlocking metasurface
  array inscribed on both faces of a joint - Velcro is cited in the source as its
  commercial ancestor)'
structure: 'A quasi-continuous field of small mating features across a joint face:
  T-slots, T-slots with a hemisphere dome meeting a complementary dimple, split arrows,
  3D circular split arrows that snap into pin holes, dovetails, and conformal pyramids
  keyed by a helicoidal third body. Male and female halves differ in most designs;
  four of the fifteen designs are self-mating with identical faces.'
function: 'Transmits force and constrains motion between two bodies across their whole
  interface while staying openable and reusable, unlike a weld, adhesive or bolt.
  For this library it is a mounting face: a microfibre, terry or open-cell-foam sleeve
  carrying the counter-field clicks onto the printed fingertip and comes off for laundering
  or swap.'
mechanism: Features bend elastically during engagement and the joint is then held
  by mechanical interference; engagement and removal forces are governed by dimensional
  tolerances, surface roughness, interference fits and snap fits, while tensile capacity
  comes from many cells sharing load. Unit-cell topology prescribes the single entry
  trajectory - sliding for T-slots, vertical snap for dome-and-dimple, 45-degree slide
  for dovetails, one direction only for the deliberately non-isometric pin-and-hook
  design, curved or rotary paths for others. Adding the dome raises an interference
  energy barrier and also stiffens the joint out of plane; both T-slot variants failed
  quasi-brittle at the stress concentrations predicted by elastic FEA.
bio_scale_mm:
- 1.0
- 50.0
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Fifteen ILM demonstrator designs printed by polymer/material jetting (polyjet),
  mating faces in distinct colours, Bolmin 2023
- ILM features at other scales by projection micro-stereolithography, multiphoton
  lithography, and laser powder-bed fusion in 316 stainless steel, Bolmin 2023
actuation:
- passive
- other
parameters:
- name: dovetail_engagement_angle
  min: 45
  max: 45
  unit: deg
  note: designs g and h engage when the surfaces slide past each other at 45 degrees
    to the vertical
- name: unit_cell_topology
  min: null
  max: null
  unit: '-'
  note: sliding T-slot / snapping T-slot with dome and dimple / split arrow / circular
    arrow into pin hole / dovetail / conformal pyramid plus helicoidal third body
- name: self_mating_faces
  min: null
  max: null
  unit: boolean
  note: designs a, b, d, k are androgynous (identical top and bottom); the rest are
    male/female
- name: constrained_relative_motion
  min: null
  max: null
  unit: '-'
  note: designs d-l and n fully lock all relative motion; others restrain only some
    directions
- name: unit_cell_size
  min: 1
  max: 50
  unit: mm
  note: source spans micrometres to metres; this 1-50 mm band is my FDM-feasible proposal,
    not a reported value
- name: tolerance_interference
  min: null
  max: null
  unit: mm
  note: main lever on engagement/removal force; absolute values are in Supplemental
    S1, which I did not have
- name: surface_preconditioning
  min: null
  max: null
  unit: '-'
  note: repeated engagement and removal changes the forces by wear; source suggests
    pre-conditioning or solid-lubricant coatings
references:
- doi: 10.1007/s10853-022-08015-9
  arxiv: null
  title: Interlocking metasurfaces
  year: 2023
  resolved: true
- doi: 10.1177/14644207251389133
  arxiv: null
  title: 'Mechanical interlocking in materials joining by additive manufacturing:
    A short review'
  year: 2025
  resolved: true
tags:
- lock
- capture
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'No absolute forces in the main text: engagement/removal stress and tensile
  strength are plotted in Fig. 3 and detailed in Supplemental S1 (unavailable to me),
  so only the ranking is safe to carry - the sliding T-slot''s force grows with contact
  area from interference plus sliding friction, while the snapping T-slot adds a dome
  energy barrier and is stiffer in out-of-plane tension. Abreu 2025 is abstract-only
  for me and supplies the taxonomy this card sits in (geometric, frictional, hybrid,
  material-based interlocking); it names no filament process. bio_scale_mm has no
  organism: the range is my proposal for the mating-feature field, printed as 20-70
  mm to cover a fingertip face. Overlap: an alternative to the bolted mount bricks
  (iso50, rm49, dg2f_tip) as a glue-free swappable tip interface; it touches tip_bistable
  only in the loose sense of a snap energy barrier and adds no measured snap force,
  so none of the four excluded snap mechanisms is re-carded here. Doubt: the finest
  ILM cells are sub-millimetre and were made by jetting, resin or metal powder bed
  - no filament build is reported, so an FDM version is limited to the coarser topologies.'
provenance:
  query: mechanical interlocking 3D printed hooks
  seed: h017
  source: openalex
  worker: h017
  batch: 4
---

# Interlocking metasurface arrow hook array

Organism: none (engineered mating-feature joint; device part: interlocking metasurface array inscribed on both faces of a joint - Velcro is cited in the source as its commercial ancestor).

Structure. A quasi-continuous field of small mating features across a joint face: T-slots, T-slots with a hemisphere dome meeting a complementary dimple, split arrows, 3D circular split arrows that snap into pin holes, dovetails, and conformal pyramids keyed by a helicoidal third body. Male and female halves differ in most designs; four of the fifteen designs are self-mating with identical faces.

Function. Transmits force and constrains motion between two bodies across their whole interface while staying openable and reusable, unlike a weld, adhesive or bolt. For this library it is a mounting face: a microfibre, terry or open-cell-foam sleeve carrying the counter-field clicks onto the printed fingertip and comes off for laundering or swap.

Mechanism. Features bend elastically during engagement and the joint is then held by mechanical interference; engagement and removal forces are governed by dimensional tolerances, surface roughness, interference fits and snap fits, while tensile capacity comes from many cells sharing load. Unit-cell topology prescribes the single entry trajectory - sliding for T-slots, vertical snap for dome-and-dimple, 45-degree slide for dovetails, one direction only for the deliberately non-isometric pin-and-hook design, curved or rotary paths for others. Adding the dome raises an interference energy barrier and also stiffens the joint out of plane; both T-slot variants failed quasi-brittle at the stress concentrations predicted by elastic FEA.

Scale: organism 1 to 50 mm; proposed brick 20 to 70 mm.

Other print evidence (not FDM):
- Fifteen ILM demonstrator designs printed by polymer/material jetting (polyjet), mating faces in distinct colours, Bolmin 2023
- ILM features at other scales by projection micro-stereolithography, multiphoton lithography, and laser powder-bed fusion in 316 stainless steel, Bolmin 2023

References:
- Interlocking metasurfaces (2023), doi:10.1007/s10853-022-08015-9
- Mechanical interlocking in materials joining by additive manufacturing: A short review (2025), doi:10.1177/14644207251389133

Notes. No absolute forces in the main text: engagement/removal stress and tensile strength are plotted in Fig. 3 and detailed in Supplemental S1 (unavailable to me), so only the ranking is safe to carry - the sliding T-slot's force grows with contact area from interference plus sliding friction, while the snapping T-slot adds a dome energy barrier and is stiffer in out-of-plane tension. Abreu 2025 is abstract-only for me and supplies the taxonomy this card sits in (geometric, frictional, hybrid, material-based interlocking); it names no filament process. bio_scale_mm has no organism: the range is my proposal for the mating-feature field, printed as 20-70 mm to cover a fingertip face. Overlap: an alternative to the bolted mount bricks (iso50, rm49, dg2f_tip) as a glue-free swappable tip interface; it touches tip_bistable only in the loose sense of a snap energy barrier and adds no measured snap force, so none of the four excluded snap mechanisms is re-carded here. Doubt: the finest ILM cells are sub-millimetre and were made by jetting, resin or metal powder bed - no filament build is reported, so an FDM version is limited to the coarser topologies.
