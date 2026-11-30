---
id: blk_sma_triggered_prestretched_membrane
name: SMA-triggered prestretched-membrane bistable shell
organism: 'none (engineered bistable actuator: prestretched membrane between two printed
  frames)'
structure: A prestretched elastomer membrane sandwiched between two 3D-printed frames
  that carry shape-memory-alloy coils; the assembly rests curved one way or the other.
function: 'Engineered: a compact actuator that flips between two oppositely curved
  states and holds either one without power, used for crawling, swimming and jumping
  robots.'
mechanism: Heating the SMA coils bends the frames until the shell passes its critical
  curvature and snaps through, releasing the membrane's stored energy. The source
  reports 0.3 N through the snap after 0.2 s of activation at 21.1 W (4.22 J), repeatable
  over 580 cycles.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Two 3D-printed frames with embedded SMA coils, process and material not stated in
  the abstract, Highly Dynamic Bistable Soft Actuator 2022
actuation:
- sma
- passive
parameters:
- name: snap_force_n
  min: 0.3
  max: 0.3
  unit: N
  note: measured
- name: time_to_snap_s
  min: 0.2
  max: 0.2
  unit: s
  note: measured from electrical activation
- name: cycles
  min: 580
  max: 580
  unit: count
  note: cyclic test
- name: membrane_prestretch
  min: null
  max: null
  unit: ratio
  note: energy store; value not in the abstract
- name: frame_span_mm
  min: 20
  max: 60
  unit: mm
  note: my proposal
references:
- doi: 10.1002/admt.202201259
  arxiv: null
  title: Highly Dynamic Bistable Soft Actuator for Reconfigurable Multimodal Soft
    Robots
  year: 2022
  resolved: true
tags:
- lock
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'Opus escalation card for seed s005 (worker output failed the schema twice:
  cards without restricted), from hits/s005.json abstracts. One of few hits with both
  a measured snap force (0.3 N) and a snap time (0.2 s). SMA fails criterion 2; a
  tendon pulling the frames would be the printable variant and needs its own snap-force
  measurement. The membrane-between-frames shell is close to tip_bistable but adds
  the prestretch energy store. No embedded instructions found.'
provenance:
  query: 3D printed bistable beam snap-through force PLA
  seed: s005
  source: s2
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# SMA-triggered prestretched-membrane bistable shell

Organism: none (engineered bistable actuator: prestretched membrane between two printed frames).

Structure. A prestretched elastomer membrane sandwiched between two 3D-printed frames that carry shape-memory-alloy coils; the assembly rests curved one way or the other.

Function. Engineered: a compact actuator that flips between two oppositely curved states and holds either one without power, used for crawling, swimming and jumping robots.

Mechanism. Heating the SMA coils bends the frames until the shell passes its critical curvature and snaps through, releasing the membrane's stored energy. The source reports 0.3 N through the snap after 0.2 s of activation at 21.1 W (4.22 J), repeatable over 580 cycles.

Scale: organism 20 to 60 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Two 3D-printed frames with embedded SMA coils, process and material not stated in the abstract, Highly Dynamic Bistable Soft Actuator 2022

References:
- Highly Dynamic Bistable Soft Actuator for Reconfigurable Multimodal Soft Robots (2022), doi:10.1002/admt.202201259

Notes. Opus escalation card for seed s005 (worker output failed the schema twice: cards without restricted), from hits/s005.json abstracts. One of few hits with both a measured snap force (0.3 N) and a snap time (0.2 s). SMA fails criterion 2; a tendon pulling the frames would be the printable variant and needs its own snap-force measurement. The membrane-between-frames shell is close to tip_bistable but adds the prestretch energy store. No embedded instructions found.
