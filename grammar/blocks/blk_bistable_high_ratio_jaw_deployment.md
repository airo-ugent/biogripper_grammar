---
id: blk_bistable_high_ratio_jaw_deployment
name: Bistable high-ratio jaw deployment
organism: none (purely engineered compliant-mechanism gripper; the source names no
  organism)
structure: A pair of compliant jaws driven by a gear-rack transmission, with the two
  stable states made by the jaw beams themselves working against pre-tensioned elastic
  bands. The assembly packs to an 8 mm profile and fans out to a 35 mm span.
function: It lets a tool pass through a narrow pathway and still present a large,
  fast opening on the far side, which is the access problem in endoscopic work. For
  a gripper brick the same shape gives a small insertion cross-section with a wide
  deployed gape at a corner or behind an edge.
mechanism: One rack translation drives both jaws symmetrically; past a critical deflection
  the jaw-plus-band system snaps through to the other energy well and stays there
  with no holding input. The bands assist the motion, giving about 6 ms switching,
  and their self-locking behaviour adds grip stability once deployed. An analytic
  MATLAB model of the bistable energy landscape and switching force replaces repeated
  full FEA, so the geometry can be swept cheaply.
bio_scale_mm:
- 8.0
- 35.0
print_scale_mm:
- 8.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: stowed span
  min: 8
  max: 8
  unit: mm
  note: profile that must fit the narrow pathway
- name: deployed span
  min: 35
  max: 35
  unit: mm
  note: grasping span after snap-through
- name: deployment ratio
  min: 4.375
  max: 4.375
  unit: ratio
  note: deployed over stowed; the design target of the paper
- name: switching time
  min: 6
  max: 6
  unit: ms
  note: approximate, band-assisted
- name: elastic-band pretension
  min: null
  max: null
  unit: N
  note: sets both snap force and self-lock; no value in the abstract
- name: jaw beam thickness
  min: null
  max: null
  unit: mm
  note: the parameter that moves the bistable energy landscape in the model; not reported
references:
- doi: 10.1088/1742-6596/3176/1/012001
  arxiv: null
  title: Miniaturized bistable gripper based on compliant mechanisms for fast, high-ratio
    deployment in confined spaces
  year: 2026
  resolved: true
tags:
- reach
- grasp
- lock
- capture
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: blk_venus_flytrap, blk_impact_latched_bistable_arch_gripper, blk_series_bistable_arches_with_negative_strength
  and blk_engage_disengage_bistable_arch_lock hold snap-through biology and latching,
  and blk_hyper_yoshimura_self_packed_deployable_segment holds compact-stow deployment.
  This card is engineering-only and is kept for the numbers the corner/gap class lacks:
  a stated 4.375 deployment ratio for an 8 to 35 mm envelope with self-locking. Fabrication
  process is not stated, so both evidence lists are empty; the mechanical argument
  for a print is a monolithic PETG or PLA jaw pair plus printed band anchors and a
  printed rack, which is why confidence is 0.65 and not higher. bio_scale_mm here
  is the device''s own stowed-to-deployed span, not an organism measurement. print_scale_mm
  keeps the published 8 mm insertion profile and allows scaling the deployed span
  to 100 mm for a cobot payload.'
provenance:
  query: gripper confined space narrow clearance printed
  seed: c011
  source: s2
  worker: c011
  batch: 2
---

# Bistable high-ratio jaw deployment

Organism: none (purely engineered compliant-mechanism gripper; the source names no organism).

Structure. A pair of compliant jaws driven by a gear-rack transmission, with the two stable states made by the jaw beams themselves working against pre-tensioned elastic bands. The assembly packs to an 8 mm profile and fans out to a 35 mm span.

Function. It lets a tool pass through a narrow pathway and still present a large, fast opening on the far side, which is the access problem in endoscopic work. For a gripper brick the same shape gives a small insertion cross-section with a wide deployed gape at a corner or behind an edge.

Mechanism. One rack translation drives both jaws symmetrically; past a critical deflection the jaw-plus-band system snaps through to the other energy well and stays there with no holding input. The bands assist the motion, giving about 6 ms switching, and their self-locking behaviour adds grip stability once deployed. An analytic MATLAB model of the bistable energy landscape and switching force replaces repeated full FEA, so the geometry can be swept cheaply.

Scale: organism 8 to 35 mm; proposed brick 8 to 100 mm.

References:
- Miniaturized bistable gripper based on compliant mechanisms for fast, high-ratio deployment in confined spaces (2026), doi:10.1088/1742-6596/3176/1/012001

Notes. Overlap: blk_venus_flytrap, blk_impact_latched_bistable_arch_gripper, blk_series_bistable_arches_with_negative_strength and blk_engage_disengage_bistable_arch_lock hold snap-through biology and latching, and blk_hyper_yoshimura_self_packed_deployable_segment holds compact-stow deployment. This card is engineering-only and is kept for the numbers the corner/gap class lacks: a stated 4.375 deployment ratio for an 8 to 35 mm envelope with self-locking. Fabrication process is not stated, so both evidence lists are empty; the mechanical argument for a print is a monolithic PETG or PLA jaw pair plus printed band anchors and a printed rack, which is why confidence is 0.65 and not higher. bio_scale_mm here is the device's own stowed-to-deployed span, not an organism measurement. print_scale_mm keeps the published 8 mm insertion profile and allows scaling the deployed span to 100 mm for a cobot payload.
