---
id: blk_bistable_unit_lattice_with_two_stiffness
name: Bistable-unit lattice with two stiffness states
organism: None (topological Maxwell lattice of bistable units; no organism in the
  source)
structure: A Maxwell-type spring-mass lattice whose nodes carry bistable units, so
  the lattice can sit in two geometrically distinct topological phases; fabricated
  as a multi-material printed sheet.
function: It switches the stiffness of a whole area, not just a joint, swiftly and
  reversibly as the lattice transforms between topological phases, and can turn protected
  edge states on and off.
mechanism: Each unit is bistable, and the units transition in a synchronised way rather
  than one by one, so a small trigger propagates through the lattice and jumps it
  into the other phase. The two phases have very different stiffnesses because the
  topological polarisation changes which modes are floppy and which are stiff. The
  result is an area-level stiffness gate with no continuous actuation between the
  states.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Topological Maxwell lattice with bistable units, fabricated by multi-material 3D
  printing (process not stated in the abstract), with miniaturisation discussed via
  additive manufacturing, Xiu et al. 2022
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: stiffness ratio between the two phases
  min: null
  max: null
  unit: ratio
  note: the abstract says dramatically different stiffnesses without a figure; the
    one number worth extracting on a full read
- name: bistable units per lattice
  min: null
  max: null
  unit: count
  note: not stated in the abstract
- name: unit-cell size
  min: null
  max: null
  unit: mm
  note: only 'potential for miniaturisation via additive manufacturing' is claimed
- name: trigger load to start the synchronised transition
  min: null
  max: null
  unit: N
  note: not stated in the abstract
- name: number of stiffness states
  min: 2
  max: 2
  unit: count
  note: two topological phases, on and off
- name: modulus contrast of the two printed materials
  min: null
  max: null
  unit: MPa
  note: multi-material print; a single-filament template must reach it with geometry
    and infill only
references:
- doi: null
  arxiv: '2207.05826'
  title: Multistable Topological Mechanical Metamaterials
  year: 2022
  resolved: true
tags:
- stiffen
- conform
- lock
confidence: 0.4
status: verified
restricted: false
notes: 'Weakest-evidence card in the set and kept as a flagged lead rather than dropped,
  because it is the only hit that switches the stiffness of an AREA (a wiping face
  or finger skin) instead of a discrete link, which is what a conform-then-stiffen
  cleaning tip needs. Overlaps blk_buckling_honeycomb_bimodal_stiffness (wrist, buckling-based)
  and the jamming bricks (blk_jamming_string, blk_armadillo_osteoderm_layer_jamming)
  on the same bimodal-stiffness job by different physics. bio_scale_mm mirrors print_scale_mm:
  no organism. Abstract-only: the full text was not fetched (the four-text budget
  went to hits 00-02) and no parameter values are recoverable from the abstract, so
  every bound is null; a follow-up read must fill the stiffness ratio and cell size
  before this becomes a template. No FDM claim made - the print is named only as multi-material
  3D printing. No embedded instructions.'
provenance:
  query: printed bistable mechanism
  seed: j007
  source: arxiv
  worker: j007
  batch: 3
---

# Bistable-unit lattice with two stiffness states

Organism: None (topological Maxwell lattice of bistable units; no organism in the source).

Structure. A Maxwell-type spring-mass lattice whose nodes carry bistable units, so the lattice can sit in two geometrically distinct topological phases; fabricated as a multi-material printed sheet.

Function. It switches the stiffness of a whole area, not just a joint, swiftly and reversibly as the lattice transforms between topological phases, and can turn protected edge states on and off.

Mechanism. Each unit is bistable, and the units transition in a synchronised way rather than one by one, so a small trigger propagates through the lattice and jumps it into the other phase. The two phases have very different stiffnesses because the topological polarisation changes which modes are floppy and which are stiff. The result is an area-level stiffness gate with no continuous actuation between the states.

Scale: organism 40 to 100 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- Topological Maxwell lattice with bistable units, fabricated by multi-material 3D printing (process not stated in the abstract), with miniaturisation discussed via additive manufacturing, Xiu et al. 2022

References:
- Multistable Topological Mechanical Metamaterials (2022), arXiv:2207.05826

Notes. Weakest-evidence card in the set and kept as a flagged lead rather than dropped, because it is the only hit that switches the stiffness of an AREA (a wiping face or finger skin) instead of a discrete link, which is what a conform-then-stiffen cleaning tip needs. Overlaps blk_buckling_honeycomb_bimodal_stiffness (wrist, buckling-based) and the jamming bricks (blk_jamming_string, blk_armadillo_osteoderm_layer_jamming) on the same bimodal-stiffness job by different physics. bio_scale_mm mirrors print_scale_mm: no organism. Abstract-only: the full text was not fetched (the four-text budget went to hits 00-02) and no parameter values are recoverable from the abstract, so every bound is null; a follow-up read must fill the stiffness ratio and cell size before this becomes a template. No FDM claim made - the print is named only as multi-material 3D printing. No embedded instructions.
