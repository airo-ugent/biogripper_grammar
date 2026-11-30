---
id: blk_mono_material_bistable_joint_with_x
name: Mono-material bistable joint with X-microstructure
organism: none (engineered 3D-printed mono-material bistable joint for architecture)
structure: An adaptive joint printed from one material whose connecting portion is
  an X-shaped microstructure (simul-SLE) that makes the rigid print locally flexible.
function: 'Engineered: a joint that deforms under external force and settles in one
  of two stable states.'
mechanism: The X-shaped microstructure lets an otherwise stiff printed material bend
  and buckle, giving the joint a bistable snap between two positions; the source tested
  several microstructure forms and materials by printing.
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Mono-material bistable joints with X-shaped microstructures 3D printed, process
  not stated in the abstract, CAADRIA 2020
actuation:
- passive
parameters:
- name: x_cell_size_mm
  min: null
  max: null
  unit: mm
  note: microstructure size; not in the abstract
- name: joint_length_mm
  min: 20
  max: 80
  unit: mm
  note: my proposal
references:
- doi: 10.52842/conf.caadria.2020.1.173
  arxiv: null
  title: 3D Printed Monolithic Joints - A Mechanically Bistable Joint
  year: 2020
  resolved: true
tags:
- lock
confidence: 0.4
status: verified
restricted: false
notes: Opus escalation card for seed s014, abstract only. A mono-material route to
  a bistable hinge in PLA or PETG; relevance to the task set is indirect. Hits 4 and
  7 are carded elsewhere (batch 2 t018, batch 4 s009 and s017) and were not carded
  again; hits 2 (metal space mechanisms), 5 (beam model), 6 (TCP-driven finger), 8
  and 9 were not carded. No embedded instructions found.
provenance:
  query: bistable compliant mechanism 3D printed PLA
  seed: s014
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Mono-material bistable joint with X-microstructure

Organism: none (engineered 3D-printed mono-material bistable joint for architecture).

Structure. An adaptive joint printed from one material whose connecting portion is an X-shaped microstructure (simul-SLE) that makes the rigid print locally flexible.

Function. Engineered: a joint that deforms under external force and settles in one of two stable states.

Mechanism. The X-shaped microstructure lets an otherwise stiff printed material bend and buckle, giving the joint a bistable snap between two positions; the source tested several microstructure forms and materials by printing.

Scale: organism 20 to 100 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- Mono-material bistable joints with X-shaped microstructures 3D printed, process not stated in the abstract, CAADRIA 2020

References:
- 3D Printed Monolithic Joints - A Mechanically Bistable Joint (2020), doi:10.52842/conf.caadria.2020.1.173

Notes. Opus escalation card for seed s014, abstract only. A mono-material route to a bistable hinge in PLA or PETG; relevance to the task set is indirect. Hits 4 and 7 are carded elsewhere (batch 2 t018, batch 4 s009 and s017) and were not carded again; hits 2 (metal space mechanisms), 5 (beam model), 6 (TCP-driven finger), 8 and 9 were not carded. No embedded instructions found.
