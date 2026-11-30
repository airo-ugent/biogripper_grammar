---
id: blk_programmable_compliant_bistable_lattice
name: Programmable compliant bistable lattice
organism: none (engineered deployable structure of series-connected compliant bistable
  lattice cells)
structure: Planar compliant bistable cells (a shuttle held by compliant segments in
  a frame) with added geometric parameters, tessellated in series for a 1D deployable
  strip and curved into a cylinder for a 3D deployable mechanism.
function: 'Engineered: a structure that changes length or shape by switching cells
  between stable states without wear or friction.'
mechanism: Each cell's two compliant segments bend as the shuttle moves and snap it
  to a second stable position. New geometry parameters let the critical forces and
  the second stable position be adjusted separately, which the classic cell cannot
  do; the source optimises them for larger deformation range or higher stability and
  checks the force-displacement curve on a prototype.
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 20.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Planar bistable lattice prototyped and force-displacement tested, process not stated
  in the cached text, Liu and Hao 2022
actuation:
- passive
- tendon
parameters:
- name: segment_length_mm
  min: 10
  max: 40
  unit: mm
  note: my proposal
- name: segment_thickness_mm
  min: 0.6
  max: 1.5
  unit: mm
  note: my proposal for PETG
- name: segment_inclination_deg
  min: null
  max: null
  unit: deg
  note: one of the programmable parameters; values in the full paper
- name: cells_in_series
  min: 1
  max: 6
  unit: count
  note: 1D deployable strip
- name: curvature_of_tiling
  min: 0
  max: 1
  unit: bool
  note: planar or wrapped into a cylinder
references:
- doi: 10.3390/mi13050651
  arxiv: null
  title: Design of Deployable Structures by Using Bistable Compliant Mechanisms
  year: 2022
  resolved: true
tags:
- lock
- reach
confidence: 0.5
status: verified
restricted: false
notes: Opus escalation card for seed s014, from the abstract and full text 01 (first
  20,000 characters, no fabrication section). A tendon-pulled chain of such cells
  would extend a slender tip into a gap in steps and stay extended. No snap force
  values in the cached text. No embedded instructions found.
provenance:
  query: bistable compliant mechanism 3D printed PLA
  seed: s014
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Programmable compliant bistable lattice

Organism: none (engineered deployable structure of series-connected compliant bistable lattice cells).

Structure. Planar compliant bistable cells (a shuttle held by compliant segments in a frame) with added geometric parameters, tessellated in series for a 1D deployable strip and curved into a cylinder for a 3D deployable mechanism.

Function. Engineered: a structure that changes length or shape by switching cells between stable states without wear or friction.

Mechanism. Each cell's two compliant segments bend as the shuttle moves and snap it to a second stable position. New geometry parameters let the critical forces and the second stable position be adjusted separately, which the classic cell cannot do; the source optimises them for larger deformation range or higher stability and checks the force-displacement curve on a prototype.

Scale: organism 20 to 100 mm; proposed brick 20 to 100 mm.

Other print evidence (not FDM):
- Planar bistable lattice prototyped and force-displacement tested, process not stated in the cached text, Liu and Hao 2022

References:
- Design of Deployable Structures by Using Bistable Compliant Mechanisms (2022), doi:10.3390/mi13050651

Notes. Opus escalation card for seed s014, from the abstract and full text 01 (first 20,000 characters, no fabrication section). A tendon-pulled chain of such cells would extend a slender tip into a gap in steps and stay extended. No snap force values in the cached text. No embedded instructions found.
