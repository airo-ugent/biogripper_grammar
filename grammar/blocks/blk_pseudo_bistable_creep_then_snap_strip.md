---
id: blk_pseudo_bistable_creep_then_snap_strip
name: Pseudo-bistable creep-then-snap strip
organism: none (viscoelastic inverted arch and Mises truss released from held displacement)
structure: 'The inverted arch given a viscoelastic law, plus its single-degree-of-freedom
  stand-in, a modified Mises truss whose natural shape is the snapped one. Protocol:
  indent to the inverted state, hold the displacement while stress relaxes, then remove
  the constraint.'
function: 'A strip that only looks latched: after release it creeps slowly, then accelerates
  into the other state, giving either a mechanical delay timer or a latch that quietly
  gives up on a timescale set by the material. It is the failure mode for a ribbon
  that must hold a wipe or a scrape load through a long cycle.'
mechanism: 'With viscous relaxation slow compared with the elastic time, only two
  outcomes follow constraint removal: immediate snap on the elastic timescale, or
  pseudo-bistability, a slow creep followed by rapid acceleration. Telling them apart
  requires the inertial transient immediately after the load is removed, so quasi-static
  analysis mislabels the boundary. Pseudo-bistability exists only in a narrow band
  straddling the bistable/monostable bifurcation, so its duration inherits critical
  slowing down. A continuous viscoelastic arch reproduces the truss behaviour, and
  the authors argue this extends to complex viscoelastic morphing structures.'
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: viscous_to_elastic_timescale_ratio
  min: null
  max: null
  unit: '-'
  note: analysis is for viscous relaxation much slower than elastic time; no numeric
    ratio given
- name: hold_time_at_inverted_state_s
  min: 0
  max: 3600
  unit: s
  note: proposed sweep for a printed PETG ribbon; longer hold drives the outcome toward
    creep
- name: creep_delay_before_snap_s
  min: null
  max: null
  unit: s
  note: the measurable this brick is defined by; log per filament
- name: end_shortening_ratio_delta_over_L
  min: 0.05
  max: 0.3
  unit: '-'
  note: proposed; must land inside the narrow pseudo-bistable band near the bistable/monostable
    boundary
- name: strip_thickness_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed; thicker ribbons raise the elastic barrier relative to viscous flow
- name: strip_length_mm
  min: 40
  max: 120
  unit: mm
  note: proposed
- name: material
  min: null
  max: null
  unit: null
  note: PETG, PLA, nylon ranked by relaxation time; nylon and PET far more viscoelastic
    than dry PLA
references:
- doi: 10.1016/j.jmps.2018.11.020
  arxiv: null
  title: Dynamics of viscoelastic snap-through
  year: 2018
  resolved: true
- doi: 10.1038/nphys3915
  arxiv: null
  title: Critical slowing down in purely elastic 'snap-through' instabilities
  year: 2016
  resolved: true
tags:
- lock
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: complementary to tip_bistable; the warning card that an apparently
  latched PETG/PLA ribbon can creep open under load, and the only source separating
  true from pseudo-bistability. Abstract only (no text file), so no snap time or snap
  force to record; the abstract does name anomalously slow snap-through of spherical
  elastic caps as the motivation, and reports viscoelastic snap-through times from
  its own plus literature data. bio_scale_mm is my estimate; the model is dimensionless.
  Confidence 0.55: geometry prints, but the window is narrow and FDM anisotropy plus
  moisture make the creep time hard to hit on purpose, so treat as a characterisation
  test before designing a timed-release brick.'
provenance:
  query: snap-through time bistable strip dynamics
  seed: s012
  source: openalex
  worker: s012
  batch: 4
---

# Pseudo-bistable creep-then-snap strip

Organism: none (viscoelastic inverted arch and Mises truss released from held displacement).

Structure. The inverted arch given a viscoelastic law, plus its single-degree-of-freedom stand-in, a modified Mises truss whose natural shape is the snapped one. Protocol: indent to the inverted state, hold the displacement while stress relaxes, then remove the constraint.

Function. A strip that only looks latched: after release it creeps slowly, then accelerates into the other state, giving either a mechanical delay timer or a latch that quietly gives up on a timescale set by the material. It is the failure mode for a ribbon that must hold a wipe or a scrape load through a long cycle.

Mechanism. With viscous relaxation slow compared with the elastic time, only two outcomes follow constraint removal: immediate snap on the elastic timescale, or pseudo-bistability, a slow creep followed by rapid acceleration. Telling them apart requires the inertial transient immediately after the load is removed, so quasi-static analysis mislabels the boundary. Pseudo-bistability exists only in a narrow band straddling the bistable/monostable bifurcation, so its duration inherits critical slowing down. A continuous viscoelastic arch reproduces the truss behaviour, and the authors argue this extends to complex viscoelastic morphing structures.

Scale: organism 10 to 100 mm; proposed brick 40 to 100 mm.

References:
- Dynamics of viscoelastic snap-through (2018), doi:10.1016/j.jmps.2018.11.020
- Critical slowing down in purely elastic 'snap-through' instabilities (2016), doi:10.1038/nphys3915

Notes. OVERLAP: complementary to tip_bistable; the warning card that an apparently latched PETG/PLA ribbon can creep open under load, and the only source separating true from pseudo-bistability. Abstract only (no text file), so no snap time or snap force to record; the abstract does name anomalously slow snap-through of spherical elastic caps as the motivation, and reports viscoelastic snap-through times from its own plus literature data. bio_scale_mm is my estimate; the model is dimensionless. Confidence 0.55: geometry prints, but the window is narrow and FDM anisotropy plus moisture make the creep time hard to hit on purpose, so treat as a characterisation test before designing a timed-release brick.
