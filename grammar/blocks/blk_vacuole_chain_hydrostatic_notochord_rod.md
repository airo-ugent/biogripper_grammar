---
id: blk_vacuole_chain_hydrostatic_notochord_rod
name: Vacuole-chain hydrostatic notochord rod
organism: Chordata (vertebrate notochord; embryonic notochordal cells studied in zebrafish)
structure: A rod whose core is a stack of large vacuolated cells, each essentially
  a single fluid-filled vacuole occupying the whole cell volume, wrapped in a thick
  basement-membrane sheath of collagen, laminins and proteoglycans. The condensing
  vertebrae later pinch the rod into the regions that become the intervertebral discs.
function: Retaining hydrated material inside each vacuole while the sheath confines
  it gives the notochord its structural properties and lets the rod expand along its
  own axis, acting as the embryo's axial skeleton before vertebrae exist.
mechanism: 'Every cell is its own incompressible pocket and the sheath stops each
  pocket bulging outward, so axial load is carried as pressure along the rod instead
  of by buckling of a solid column. A brick copy is a chain of sealed capsules inside
  a near-inextensible printed or woven sleeve: the hoop constraint lets the chain
  carry compression, and tensioning the sleeve tightens that constraint and raises
  bending stiffness. Because the pockets are separate units, one squashed or punctured
  capsule does not depressurize the whole joint.'
bio_scale_mm:
- 0.5
- 25.0
print_scale_mm:
- 8.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- hydraulic
parameters:
- name: capsule_dia_mm
  min: 4
  max: 15
  unit: mm
  note: one vacuole analogue; proposed
- name: capsule_gap_mm
  min: 0.5
  max: 5
  unit: mm
  note: compliant gap between capsules, the sheath material between cells
- name: capsule_count
  min: 3
  max: 10
  unit: null
  note: pockets in the chain
- name: sleeve_circumference_mm
  min: 14
  max: 50
  unit: mm
  note: hoop constraint; sleeve must be near-inextensible to work
- name: sleeve_tension_N
  min: 0
  max: 30
  unit: N
  note: axial tension applied to the sleeve, which is the stiffness switch; upper
    bound is my guess for a finger-sized brick
- name: pocket_fill_pct
  min: 70
  max: 110
  unit: '%'
  note: fill per pocket; over-filling pre-pressurizes the chain
references:
- doi: 10.3389/fcell.2021.780749
  arxiv: null
  title: Notochordal Cell-Based Treatment Strategies and Their Potential in Intervertebral
    Disc Regeneration
  year: 2022
  resolved: true
tags:
- stiffen
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Single source, and it is a developmental-biology review that states the structural
  claim qualitatively (one fluid-filled vacuole per cell, retention of hydrated material
  confined by the sheath gives the notochord its structural properties, anteroposterior
  expansion) with no sizes and no mechanics measurement - so bio_scale_mm is my estimate
  for a vertebrate notochord rod and print_scale_mm a finger segment chosen to sit
  under the 4-12 mm beaded-string brick. The tendon-loaded sleeve is the route that
  satisfies promotion criterion 2, so hydraulic is listed only as the fill step. Overlap:
  mechanically nearest to jamming_string (blk_beaded_string, segmented chain plus
  tension switch) and to log_spiral (hydrostatic appendage); the two things this adds
  are the redundant separate pockets and the hoop-tension rather than end-pull actuation.
  Honest caveat for the verifier: the puncture-redundancy benefit is my inference
  from the described structure, not a source statement, and no source in this seed
  tested a printed capsule chain. Recommend promoting only after a coupon shows the
  chain carries compression without buckling.'
provenance:
  query: vertebrate intervertebral disc stiffness bending
  seed: s048
  source: openalex
  worker: s048
  batch: 1
---

# Vacuole-chain hydrostatic notochord rod

Organism: Chordata (vertebrate notochord; embryonic notochordal cells studied in zebrafish).

Structure. A rod whose core is a stack of large vacuolated cells, each essentially a single fluid-filled vacuole occupying the whole cell volume, wrapped in a thick basement-membrane sheath of collagen, laminins and proteoglycans. The condensing vertebrae later pinch the rod into the regions that become the intervertebral discs.

Function. Retaining hydrated material inside each vacuole while the sheath confines it gives the notochord its structural properties and lets the rod expand along its own axis, acting as the embryo's axial skeleton before vertebrae exist.

Mechanism. Every cell is its own incompressible pocket and the sheath stops each pocket bulging outward, so axial load is carried as pressure along the rod instead of by buckling of a solid column. A brick copy is a chain of sealed capsules inside a near-inextensible printed or woven sleeve: the hoop constraint lets the chain carry compression, and tensioning the sleeve tightens that constraint and raises bending stiffness. Because the pockets are separate units, one squashed or punctured capsule does not depressurize the whole joint.

Scale: organism 0.5 to 25 mm; proposed brick 8 to 35 mm.

References:
- Notochordal Cell-Based Treatment Strategies and Their Potential in Intervertebral Disc Regeneration (2022), doi:10.3389/fcell.2021.780749

Notes. Single source, and it is a developmental-biology review that states the structural claim qualitatively (one fluid-filled vacuole per cell, retention of hydrated material confined by the sheath gives the notochord its structural properties, anteroposterior expansion) with no sizes and no mechanics measurement - so bio_scale_mm is my estimate for a vertebrate notochord rod and print_scale_mm a finger segment chosen to sit under the 4-12 mm beaded-string brick. The tendon-loaded sleeve is the route that satisfies promotion criterion 2, so hydraulic is listed only as the fill step. Overlap: mechanically nearest to jamming_string (blk_beaded_string, segmented chain plus tension switch) and to log_spiral (hydrostatic appendage); the two things this adds are the redundant separate pockets and the hoop-tension rather than end-pull actuation. Honest caveat for the verifier: the puncture-redundancy benefit is my inference from the described structure, not a source statement, and no source in this seed tested a printed capsule chain. Recommend promoting only after a coupon shows the chain carries compression without buckling.
