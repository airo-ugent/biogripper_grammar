---
id: blk_self_locking_bistable_kresling
name: Self-locking bistable Kresling mechanical bit
organism: None (Kresling crease pattern is engineered origami, not biological)
structure: A short antiprismatic origami column whose folded facets give two stable
  heights; the printed version is multimaterial, with stiff facets and soft creases,
  and patterned conductive strips on the facets.
function: It discretises a continuous mechanical input into two robust geometric states
  that hold against environmental disturbance and actuation error, and it carries
  load in the locked state, here over 100 times the unit's own weight.
mechanism: A small axial push or a torque drives the cell over the ridge between its
  two equilibria and it settles into the other one; the energy barrier between the
  states is intrinsic to the geometry, so the state survives after the input is removed,
  which is what makes it a non-volatile mechanical bit. Two equilibria give a binary,
  and the stiff-soft material pairing controls how sharply the cell snaps between
  them.
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Kresling origami meta-atom arrays with metallic patterns, multimaterial 3D printed
  (process not stated in the abstract), Zhang et al. 2026
- Bistable Kresling origami unit cell printed with two materials of different mechanical
  properties in one pass (process not stated in the abstract), Le et al. 2024
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: number of stable states
  min: 2
  max: 2
  unit: count
  note: one bit per cell; both hits rely on exactly two equilibria
- name: unit mass
  min: 1.5
  max: 1.5
  unit: g
  note: printed origami unit reported by Zhang et al.
- name: payload to self-weight ratio
  min: 100
  max: 100
  unit: ratio
  note: over 100x own weight supported, i.e. about 150 g for that 1.5 g unit
- name: axial switching force
  min: null
  max: null
  unit: N
  note: described only as a small axial force F
- name: switching torque
  min: null
  max: null
  unit: N mm
  note: the alternative input, a small torque T
- name: energy barrier between states
  min: null
  max: null
  unit: mJ
  note: the disturbance-immunity knob, set by crease stiffness and facet geometry;
    not quantified in the abstracts
- name: cells per column
  min: null
  max: null
  unit: count
  note: array length sets total travel; not stated in the abstracts
- name: material modulus contrast, facet to crease
  min: null
  max: null
  unit: ratio
  note: achieved in one multimaterial print; the value that a TPU/PETG single-material
    template would have to fake with wall thickness
references:
- doi: null
  arxiv: '2601.19632'
  title: Self-locking non-volatile coding metasurfaces via origami-based mechanical
    bits
  year: 2026
  resolved: true
- doi: null
  arxiv: '2409.17522'
  title: Reconfigurable Manipulation of Sound with a Multi-material 3D-Printed Origami
    Metasurface
  year: 2024
  resolved: true
tags:
- lock
- stiffen
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps the library''s blk_kresling_contract_twist_telescoping and blk_conical_kresling_omnidirectional_bending
  on geometry; the new content is the state-locking argument and the numbers - intrinsic
  energy barrier protecting the state against disturbance and actuation error, and
  1.5 g carrying over 100x its weight - which is what would make a Kresling wrist
  or telescoping finger segment a hold-without-power brick rather than just a deformable
  column. bio_scale_mm mirrors print_scale_mm: no organism. Abstract-only evidence,
  neither full text in this batch, so the printing process is unstated (multi-material
  printing is usually photopolymer jetting, hence no fdm_evidence) and every FDM claim
  is my judgement about a TPU/PETG print of the same crease pattern; the missing piece
  is soft printed creases in a single-filament print, which the multimaterial route
  gets for free. The acoustic function (a pi phase difference between the two equilibria)
  is irrelevant to grippers and deliberately dropped. No embedded instructions.'
provenance:
  query: printed bistable mechanism
  seed: j007
  source: arxiv
  worker: j007
  batch: 3
---

# Self-locking bistable Kresling mechanical bit

Organism: None (Kresling crease pattern is engineered origami, not biological).

Structure. A short antiprismatic origami column whose folded facets give two stable heights; the printed version is multimaterial, with stiff facets and soft creases, and patterned conductive strips on the facets.

Function. It discretises a continuous mechanical input into two robust geometric states that hold against environmental disturbance and actuation error, and it carries load in the locked state, here over 100 times the unit's own weight.

Mechanism. A small axial push or a torque drives the cell over the ridge between its two equilibria and it settles into the other one; the energy barrier between the states is intrinsic to the geometry, so the state survives after the input is removed, which is what makes it a non-volatile mechanical bit. Two equilibria give a binary, and the stiff-soft material pairing controls how sharply the cell snaps between them.

Scale: organism 30 to 80 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Kresling origami meta-atom arrays with metallic patterns, multimaterial 3D printed (process not stated in the abstract), Zhang et al. 2026
- Bistable Kresling origami unit cell printed with two materials of different mechanical properties in one pass (process not stated in the abstract), Le et al. 2024

References:
- Self-locking non-volatile coding metasurfaces via origami-based mechanical bits (2026), arXiv:2601.19632
- Reconfigurable Manipulation of Sound with a Multi-material 3D-Printed Origami Metasurface (2024), arXiv:2409.17522

Notes. Overlaps the library's blk_kresling_contract_twist_telescoping and blk_conical_kresling_omnidirectional_bending on geometry; the new content is the state-locking argument and the numbers - intrinsic energy barrier protecting the state against disturbance and actuation error, and 1.5 g carrying over 100x its weight - which is what would make a Kresling wrist or telescoping finger segment a hold-without-power brick rather than just a deformable column. bio_scale_mm mirrors print_scale_mm: no organism. Abstract-only evidence, neither full text in this batch, so the printing process is unstated (multi-material printing is usually photopolymer jetting, hence no fdm_evidence) and every FDM claim is my judgement about a TPU/PETG print of the same crease pattern; the missing piece is soft printed creases in a single-filament print, which the multimaterial route gets for free. The acoustic function (a pi phase difference between the two equilibria) is irrelevant to grippers and deliberately dropped. No embedded instructions.
