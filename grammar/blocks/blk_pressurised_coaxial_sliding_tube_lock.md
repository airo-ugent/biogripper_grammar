---
id: blk_pressurised_coaxial_sliding_tube_lock
name: Pressurised coaxial sliding-tube lock
organism: Serpentes (snake) only in the source's own framing as a snake-like robot;
  no organism named for the stiffness mechanism
structure: Two coaxial tubes, each built as a two-radial-layer wall, one telescoped
  inside the other with a clear hollow bore down the middle; either tube can be driven
  axially past its neighbour.
function: The arm advances into confined debris without touching the walls of the
  space, because a stiff tube pushes or pulls the soft one and then the roles swap,
  so a search arm can reach a gap that a bending finger could not enter.
mechanism: 'Positive internal pressure turns one tube into a beam while leaving the
  other free to slide and bend, so the stiffness switch needs no vacuum and no seal-critical
  evacuation of the whole body. The hollow core keeps the two-layer wall simple. Measured
  to actuate one tube while the other was held bent at 1/225 curvature: 67.6 N to
  pull the inner tube and 5.66 N to pull the outer, an order of magnitude of asymmetry
  that is exactly the lock this brick wants.'
bio_scale_mm:
- 50.0
- 300.0
print_scale_mm:
- 15.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- other
parameters:
- name: radial_wall_layers
  min: 2
  max: 2
  unit: '-'
  note: two radial layers per tube, stated in the abstract
- name: tube_pairs
  min: 2
  max: 2
  unit: '-'
  note: inner and outer coaxial tube, slid alternately
- name: held_curvature
  min: 0.0044
  max: 0.0044
  unit: 1/mm
  note: the 1/225 bend the stationary tube was held at during the pull tests
- name: lock_pull_force_inner
  min: 67.6
  max: 67.6
  unit: N
  note: force to actuate the inner tube while the outer was stiff and bent
- name: lock_pull_force_outer
  min: 5.66
  max: 5.66
  unit: N
  note: force to actuate the outer tube under the same condition
- name: bore_diameter
  min: null
  max: null
  unit: mm
  note: hollow, so an instrument or a cleaning-media line can pass through; no value
    in the abstract
- name: positive_pressure
  min: null
  max: null
  unit: kPa
  note: activation pressure not reported
references:
- doi: 10.1109/robosoft51838.2021.9479293
  arxiv: null
  title: Pneumatic Driven Hollow Variable Stiffness Mechanism Aiming Non-Contact Insertion
    of Telescopic Guide Tubes
  year: 2021
  resolved: true
tags:
- reach
- stiffen
- lock
confidence: 0.35
status: verified
restricted: false
notes: 'OVERLAP: blk_hollow_telescoping_shaft_for_tool_delivery (verified) and blk_follow_the_leader_telescoping_gap_entry
  cover the telescoping reach; blk_coaxial_direct_driven_thumb_cmc covers coaxial
  drive. The new content is the lock itself - positive pressure rather than vacuum
  between sliding layers, with the 67.6 N vs 5.66 N asymmetry and the 1/225 held bend,
  which is the only quantitative stiffness-switch evidence in this seed''s hits. Abstract
  only, no text file, so no materials, no process and no prototype dimensions are
  reported; both evidence lists are empty and bio_scale_mm is an estimate of the arm
  scale rather than a source figure. print_scale_mm 15-150 mm is a proposal for a
  printed inner tube and outer sleeve as a compliant wrist or probe. Main doubt: the
  sliding tubes must hold air pressure past a moving junction, which a 15-40 mm printed
  TPU pair will leak at, hence the low confidence.'
provenance:
  query: servo-driven variable stiffness finger sliding layers
  seed: j016
  source: s2
  worker: j016
  batch: 3
---

# Pressurised coaxial sliding-tube lock

Organism: Serpentes (snake) only in the source's own framing as a snake-like robot; no organism named for the stiffness mechanism.

Structure. Two coaxial tubes, each built as a two-radial-layer wall, one telescoped inside the other with a clear hollow bore down the middle; either tube can be driven axially past its neighbour.

Function. The arm advances into confined debris without touching the walls of the space, because a stiff tube pushes or pulls the soft one and then the roles swap, so a search arm can reach a gap that a bending finger could not enter.

Mechanism. Positive internal pressure turns one tube into a beam while leaving the other free to slide and bend, so the stiffness switch needs no vacuum and no seal-critical evacuation of the whole body. The hollow core keeps the two-layer wall simple. Measured to actuate one tube while the other was held bent at 1/225 curvature: 67.6 N to pull the inner tube and 5.66 N to pull the outer, an order of magnitude of asymmetry that is exactly the lock this brick wants.

Scale: organism 50 to 300 mm; proposed brick 15 to 150 mm.

References:
- Pneumatic Driven Hollow Variable Stiffness Mechanism Aiming Non-Contact Insertion of Telescopic Guide Tubes (2021), doi:10.1109/robosoft51838.2021.9479293

Notes. OVERLAP: blk_hollow_telescoping_shaft_for_tool_delivery (verified) and blk_follow_the_leader_telescoping_gap_entry cover the telescoping reach; blk_coaxial_direct_driven_thumb_cmc covers coaxial drive. The new content is the lock itself - positive pressure rather than vacuum between sliding layers, with the 67.6 N vs 5.66 N asymmetry and the 1/225 held bend, which is the only quantitative stiffness-switch evidence in this seed's hits. Abstract only, no text file, so no materials, no process and no prototype dimensions are reported; both evidence lists are empty and bio_scale_mm is an estimate of the arm scale rather than a source figure. print_scale_mm 15-150 mm is a proposal for a printed inner tube and outer sleeve as a compliant wrist or probe. Main doubt: the sliding tubes must hold air pressure past a moving junction, which a 15-40 mm printed TPU pair will leak at, hence the low confidence.
