---
id: blk_venus_flytrap
name: Venus flytrap bistable leaf
organism: Dionaea muscipula
structure: Two curved lobes on a midrib; each lobe is a doubly curved shell that is
  convex outward when open.
function: 'Fast closure on contact: the trap shuts in about a tenth of a second after
  its trigger hairs are touched.'
mechanism: Each lobe is a bistable shell; a small change of curvature passes it over
  an energy barrier and it snaps from convex to concave, releasing stored elastic
  energy.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence:
- 'Model to Model (2025): two lobe models printed on a Prusa MK4 FDM printer in Fiberology
  Fiberflex 40D TPE, printed in the snapped state; the demonstrators were not bistable
  with that filament'
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: snap_n
  min: 1
  max: 10
  unit: N
  note: snap force; reading of the tip_bistable brick parameter, template not written
references:
- doi: 10.1038/nature03185
  arxiv: null
  title: How the Venus flytrap snaps
  year: 2005
  resolved: true
- doi: null
  arxiv: '2511.01350'
  title: 'Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring
    it to a 3D-printed Bistable Soft Robotic Demonstrator'
  year: 2025
  resolved: true
tags:
- grasp
- capture
confidence: 0.5
status: promoted
restricted: false
notes: Cited by brick tip_bistable. The FDM evidence is negative on bistability in
  a soft TPE; a stiffer material (PETG, TPU 95A) or a pre-stressed shell is the open
  question. Reset needs the host jaw or a tendon.
provenance:
  query: Venus flytrap snap bistable shell printed
  seed: s000
  source: curator
  worker: curator
  batch: 0
---

# Venus flytrap bistable leaf

Organism: Dionaea muscipula.

Structure. Two curved lobes on a midrib; each lobe is a doubly curved shell that is convex outward when open.

Function. Fast closure on contact: the trap shuts in about a tenth of a second after its trigger hairs are touched.

Mechanism. Each lobe is a bistable shell; a small change of curvature passes it over an energy barrier and it snaps from convex to concave, releasing stored elastic energy.

Scale: organism 10 to 40 mm; proposed brick 10 to 40 mm.

FDM evidence:
- Model to Model (2025): two lobe models printed on a Prusa MK4 FDM printer in Fiberology Fiberflex 40D TPE, printed in the snapped state; the demonstrators were not bistable with that filament

References:
- How the Venus flytrap snaps (2005), doi:10.1038/nature03185
- Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring it to a 3D-printed Bistable Soft Robotic Demonstrator (2025), arXiv:2511.01350

Notes. Cited by brick tip_bistable. The FDM evidence is negative on bistability in a soft TPE; a stiffer material (PETG, TPU 95A) or a pre-stressed shell is the open question. Reset needs the host jaw or a tendon.
