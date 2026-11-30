---
id: blk_xylem_vessel_manifold_feeding_many
name: Xylem vessel manifold feeding many chambers
organism: Mimosa pudica L. pulvinus vascular bundle (Fabaceae)
structure: A network of xylem vessels runs through the bendable core of the pulvinus
  and branches out into the surrounding motor-cell tissue, so the same structure is
  both the water supply and drain for the joint and its load-carrying spine.
function: 'Song et al. list it as one of the key factors of pulvinus movement: it
  moves water quickly enough, and to the correct flank, for a bend that finishes in
  seconds, while still letting the core flex.'
mechanism: Low-resistance axial channels with side access into the tissue mean one
  pressure change at the base is distributed along the organ, and the vessels are
  stiff enough to carry compression yet fine enough to flex with the joint. A printed
  brick is a manifold rail with branch ports inside a soft segment, printed in one
  TPU job with unused branches left closed. It is the plumbing that lets a single
  pump drive a chain of turgor-style chambers fast enough to be useful on a gripper.
bio_scale_mm:
- 0.5
- 4.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
parameters:
- name: manifold bore
  min: 0.6
  max: 3.0
  unit: mm
  note: proposed; no vessel dimensions in the abstract
- name: branch bore
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; smallest printable branch is the practical limit
- name: branches per segment
  min: 2
  max: 12
  unit: count
  note: proposed
- name: manifold length
  min: 20
  max: 80
  unit: mm
  note: proposed for a finger or wrist segment chain
- name: channel wall thickness
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed
- name: supply pressure
  min: 10
  max: 200
  unit: kPa
  note: proposed
- name: fill and empty time
  min: 1
  max: 20
  unit: s
  note: proposed; plant is seconds-scale per the abstract
references:
- doi: 10.1038/srep06466
  arxiv: null
  title: Real-time imaging of pulvinus bending in Mimosa pudica
  year: 2014
  resolved: true
tags:
- reach
- conform
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'Kept separate because this distribution element is shared by the other pulvinus
  cards and solves how fluid reaches a distal chamber without an external hose during
  a wipe stroke. Functionally adjacent to the blk_route tendon-routing family (same
  packaging problem, different physics). No printing evidence and no source dimensions
  in this seed: every value is a proposal and needs a test print to find the minimum
  branch bore; bio_scale_mm estimated.'
provenance:
  query: Mimosa pudica pulvinus
  seed: b019
  source: crossref
  worker: b019
  batch: 3
---

# Xylem vessel manifold feeding many chambers

Organism: Mimosa pudica L. pulvinus vascular bundle (Fabaceae).

Structure. A network of xylem vessels runs through the bendable core of the pulvinus and branches out into the surrounding motor-cell tissue, so the same structure is both the water supply and drain for the joint and its load-carrying spine.

Function. Song et al. list it as one of the key factors of pulvinus movement: it moves water quickly enough, and to the correct flank, for a bend that finishes in seconds, while still letting the core flex.

Mechanism. Low-resistance axial channels with side access into the tissue mean one pressure change at the base is distributed along the organ, and the vessels are stiff enough to carry compression yet fine enough to flex with the joint. A printed brick is a manifold rail with branch ports inside a soft segment, printed in one TPU job with unused branches left closed. It is the plumbing that lets a single pump drive a chain of turgor-style chambers fast enough to be useful on a gripper.

Scale: organism 0.5 to 4 mm; proposed brick 30 to 90 mm.

References:
- Real-time imaging of pulvinus bending in Mimosa pudica (2014), doi:10.1038/srep06466

Notes. Kept separate because this distribution element is shared by the other pulvinus cards and solves how fluid reaches a distal chamber without an external hose during a wipe stroke. Functionally adjacent to the blk_route tendon-routing family (same packaging problem, different physics). No printing evidence and no source dimensions in this seed: every value is a proposal and needs a test print to find the minimum branch bore; bio_scale_mm estimated.
