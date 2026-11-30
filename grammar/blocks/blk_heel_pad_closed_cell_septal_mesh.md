---
id: blk_heel_pad_closed_cell_septal_mesh
name: Heel pad closed-cell septal mesh
organism: Homo sapiens (human heel), with Elephantidae and Bovidae digital cushions
  as large-animal versions
structure: 'A cushioning pad can be a compartmentalised solid rather than a homogeneous
  lump: in the human heel a meshwork of fibroelastic septae forms closed cells enclosing
  soft fat, in the elephant fibrous tissue bundles leave a small central space filled
  with adipose tissue behind the toes, and in cattle loose connective tissue and soft
  fat sit inside a collagen-fibre envelope.'
function: It carries a large share of body weight while absorbing and dispersing shock,
  and it holds localised peak pressure under the foot roughly constant as the animal
  grows. In humans the heel fat pad is reported to remove 50-90% of the heel-strike
  impact by the time the stress wave reaches the knee and as much as 98% by the time
  it reaches the head.
mechanism: Compression drives the soft core sideways into the septal walls, so the
  walls pick up tension and the pad stiffens progressively with strain instead of
  behaving like a block of rubber. The closed cells also stop the core flowing away
  under sustained load, which caps creep and keeps the contact patch where it formed.
  In series with the outside-to-inside stress decay of the layered stack above it
  (0.28 to 0.07 MPa in the ostrich pad), the envelope-plus-compartments arrangement
  is what lets a thin pad carry a very large load.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: cells across the pad
  min: 4
  max: 16
  unit: count
  note: printed proposal; the biological meshwork is far finer than FDM resolves
- name: septal wall thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: one to three extrusion widths, at the 0.8 mm floor in grammar/bricks/pad_plain.yaml
- name: core infill fraction inside cells
  min: 5
  max: 45
  unit: '%'
  note: printable stand-in for adipose tissue
- name: envelope thickness
  min: 1.2
  max: 4
  unit: mm
  note: the tension-carrying collagen analogue; dense skin or a PETG shell
- name: central space as fraction of footprint
  min: 0
  max: 0.25
  unit: fraction
  note: the elephant-style low central zone, printed as a recessed dome or a void
- name: impact attenuation target
  min: 50
  max: 98
  unit: '%'
  note: reported human heel-pad attenuation from knee to head; use as a drop-test
    benchmark
- name: secant stiffening ratio (30% over 5% strain)
  min: 1.5
  max: 6
  unit: ratio
  note: my proposal for the wall-tension effect; the sources give no number
references:
- doi: 10.1371/journal.pone.0216141
  arxiv: null
  title: FEM analysis in excellent cushion characteristic of ostrich (Struthio camelus)
    toe pads
  year: 2019
  resolved: true
- doi: 10.1038/s41598-020-60795-9
  arxiv: null
  title: Biomechanical insights into the role of foot pads during locomotion in camelid
    species
  year: 2020
  resolved: true
tags:
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Provenance warning: this card is a synthesis of statements I read inside the
  two full texts rather than a primary histology paper. The ostrich paper''s introduction
  summarises the human heel meshwork (their reference 4) and the elephant, horse and
  cattle pad compositions, and the camelid paper supplies the 50-98% attenuation figures
  (their references 22 and 32-34); none of those primaries were retrieved here, so
  the descriptions should be checked before promotion. bio_scale_mm is my assumption
  for a human heel pad, not a reported number. Overlap: it is the lattice version
  of the trilayer card (same pad, different internal structure) and it competes directly
  with any foam or lattice fingertip card from seeds s051 and s058 - the curator should
  keep one lattice pad. Printability: a single TPU95A print with wall perimeter loops
  plus sparse core infill, printed pad-down so internal walls are self-supporting;
  confidence 0.65 because thin internal walls in soft filament are the failure mode,
  and a PETG envelope with a cast or printed TPU core is the fallback.'
provenance:
  query: mammal foot pad structure cushioning
  seed: s053
  source: openalex
  worker: s053
  batch: 1
---

# Heel pad closed-cell septal mesh

Organism: Homo sapiens (human heel), with Elephantidae and Bovidae digital cushions as large-animal versions.

Structure. A cushioning pad can be a compartmentalised solid rather than a homogeneous lump: in the human heel a meshwork of fibroelastic septae forms closed cells enclosing soft fat, in the elephant fibrous tissue bundles leave a small central space filled with adipose tissue behind the toes, and in cattle loose connective tissue and soft fat sit inside a collagen-fibre envelope.

Function. It carries a large share of body weight while absorbing and dispersing shock, and it holds localised peak pressure under the foot roughly constant as the animal grows. In humans the heel fat pad is reported to remove 50-90% of the heel-strike impact by the time the stress wave reaches the knee and as much as 98% by the time it reaches the head.

Mechanism. Compression drives the soft core sideways into the septal walls, so the walls pick up tension and the pad stiffens progressively with strain instead of behaving like a block of rubber. The closed cells also stop the core flowing away under sustained load, which caps creep and keeps the contact patch where it formed. In series with the outside-to-inside stress decay of the layered stack above it (0.28 to 0.07 MPa in the ostrich pad), the envelope-plus-compartments arrangement is what lets a thin pad carry a very large load.

Scale: organism 20 to 60 mm; proposed brick 15 to 40 mm.

References:
- FEM analysis in excellent cushion characteristic of ostrich (Struthio camelus) toe pads (2019), doi:10.1371/journal.pone.0216141
- Biomechanical insights into the role of foot pads during locomotion in camelid species (2020), doi:10.1038/s41598-020-60795-9

Notes. Provenance warning: this card is a synthesis of statements I read inside the two full texts rather than a primary histology paper. The ostrich paper's introduction summarises the human heel meshwork (their reference 4) and the elephant, horse and cattle pad compositions, and the camelid paper supplies the 50-98% attenuation figures (their references 22 and 32-34); none of those primaries were retrieved here, so the descriptions should be checked before promotion. bio_scale_mm is my assumption for a human heel pad, not a reported number. Overlap: it is the lattice version of the trilayer card (same pad, different internal structure) and it competes directly with any foam or lattice fingertip card from seeds s051 and s058 - the curator should keep one lattice pad. Printability: a single TPU95A print with wall perimeter loops plus sparse core infill, printed pad-down so internal walls are self-supporting; confidence 0.65 because thin internal walls in soft filament are the failure mode, and a PETG envelope with a cast or printed TPU core is the fallback.
