---
id: blk_four_unit_adaptive_lock_peel_release
name: Four-unit adaptive-lock peel release
organism: Gekkonidae (gecko) toe pads working in parallel; engineered multi-legged
  adhesive gripper (Li, Meng and co-workers)
structure: Four symmetric adhesive units on a gripper body, each carried on two separate
  adaptive-locking mechanisms, one taking up surface height differences and one taking
  up curvature, plus a peeling mechanism at the trailing edge of each pad.
function: Brings every adhesive unit into intimate contact on objects whose height
  and curvature differ, then freezes that adapted pose so the load is shared equally
  and the assembly attaches strongly; the peel side lets go easily on smooth objects
  of many shapes.
mechanism: Translation and rotation compliance let each leg settle onto the surface
  under a common preload, and the lock then rigidifies that adapted configuration,
  which is what converts a wobbly four-point contact into equal load sharing instead
  of one tall leg carrying everything. Release propagates a peel from one edge so
  detachment force stays low whatever the conformal state. Object posture and leg
  geometry both change the sharing, and the authors give them as the design levers.
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- servo
parameters:
- name: adhesive units per gripper
  min: 4
  max: 4
  unit: count
  note: 'source: four symmetric units'
- name: adaptive locking stages per unit
  min: 2
  max: 2
  unit: count
  note: 'source: one for compression, one for rotation'
- name: per-unit rotation adaptation range
  min: 5
  max: 25
  unit: deg
  note: proposed; source states curvature adaptation but gives no angle
- name: per-unit normal adaptation
  min: 1
  max: 6
  unit: mm
  note: proposed; source states height adaptation but gives no stroke
- name: adhesive unit diameter
  min: 10
  max: 30
  unit: mm
  note: proposed for a printed fingertip
- name: peel stroke at trailing edge
  min: 2
  max: 8
  unit: mm
  note: proposed; peeling mechanism named but not dimensioned
references:
- doi: 10.1109/lra.2021.3107603
  arxiv: null
  title: Load Sharing Design of a Multi-legged Adaptable Gripper With Gecko-Inspired
    Controllable Adhesion
  year: 2021
  resolved: true
tags:
- adhere
- conform
- lock
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: conform-then-lock exists as blk_conform_then_lock_dual_layer_jamming_palm
  (granular/jamming route) and the peel release as blk_gecko_toe_pad_self_peeling_release
  and the tip_nail_scoop family (Nail-backed slanted peeling lip). The new content
  is a purely mechanical lock that freezes an adapted pose per unit to force EQUAL
  load sharing, which the library does not have. print_scale_mm proposed as the span
  of one leg plus its locking joints on a cobot fingertip; bio_scale_mm is the toe-pad
  level, not a source measurement. Abstract reports no materials, sizes or print process,
  so no FDM evidence.'
provenance:
  query: gecko adhesive tendon-driven gripper load sharing
  seed: g032
  source: s2
  worker: g032
  batch: 3
---

# Four-unit adaptive-lock peel release

Organism: Gekkonidae (gecko) toe pads working in parallel; engineered multi-legged adhesive gripper (Li, Meng and co-workers).

Structure. Four symmetric adhesive units on a gripper body, each carried on two separate adaptive-locking mechanisms, one taking up surface height differences and one taking up curvature, plus a peeling mechanism at the trailing edge of each pad.

Function. Brings every adhesive unit into intimate contact on objects whose height and curvature differ, then freezes that adapted pose so the load is shared equally and the assembly attaches strongly; the peel side lets go easily on smooth objects of many shapes.

Mechanism. Translation and rotation compliance let each leg settle onto the surface under a common preload, and the lock then rigidifies that adapted configuration, which is what converts a wobbly four-point contact into equal load sharing instead of one tall leg carrying everything. Release propagates a peel from one edge so detachment force stays low whatever the conformal state. Object posture and leg geometry both change the sharing, and the authors give them as the design levers.

Scale: organism 8 to 30 mm; proposed brick 30 to 80 mm.

References:
- Load Sharing Design of a Multi-legged Adaptable Gripper With Gecko-Inspired Controllable Adhesion (2021), doi:10.1109/lra.2021.3107603

Notes. Overlap: conform-then-lock exists as blk_conform_then_lock_dual_layer_jamming_palm (granular/jamming route) and the peel release as blk_gecko_toe_pad_self_peeling_release and the tip_nail_scoop family (Nail-backed slanted peeling lip). The new content is a purely mechanical lock that freezes an adapted pose per unit to force EQUAL load sharing, which the library does not have. print_scale_mm proposed as the span of one leg plus its locking joints on a cobot fingertip; bio_scale_mm is the toe-pad level, not a source measurement. Abstract reports no materials, sizes or print process, so no FDM evidence.
