---
id: blk_octopus_arm_muscular_hydrostat
name: Octopus arm muscular hydrostat
organism: Octopoda (octopuses)
structure: A skeleton-free arm built from three mutually orthogonal smooth-muscle
  sheets (longitudinal, transverse, radial) wrapped around a central neural axis,
  and skinned with an inextensible dermis reinforced by oblique collagen fibres. The
  printed counterpart is a fluid-filled or tendon-loaded compliant segment whose wall
  reinforcement or inlay plays the part of that skin.
function: It probes and pulls prey out of rock crevices and under shells, then locks
  locally so the rest of the arm can push against the anchored part. Because there
  is no joint at all, any point along the arm can be turned into a bend or into a
  rigid post.
mechanism: 'Muscle volume is conserved, so contracting one sheet bulges another: circumferential
  contraction elongates and thins the arm, longitudinal contraction shortens and thickens
  it, and the inextensible skin converts that bulge into a bend or a stiffening instead
  of a length change. A robot gets the same effect from hydraulic or pneumatic volume
  transfer or from tendons inside a compliant chamber, and can be locked by stopping
  the fluid path or by a phase-change filler. In the surgical copies the hydrostat
  is hybridised with a notched tube, which supplies the axial push a pure hydrostat
  lacks and preserves a lumen for a second tool.'
bio_scale_mm:
- 40.0
- 300.0
print_scale_mm:
- 20.0
- 150.0
fdm_evidence: []
other_print_evidence:
- '2.14 mm OD polymer hydraulic continuum robot: notched polyimide tube with an internal
  ~1.08 mm hydraulic actuator held by 3D-printed blocks, printing process unstated,
  Gu 2026'
- magnetic continua manufactured by multi-material 3D printing with heterogeneous
  magnetisation, process unstated, Kong 2025
actuation:
- hydraulic
- pneumatic
- tendon
- other
- passive
parameters:
- name: tip_deflection_model_rmse_deg
  min: 2.26
  max: 2.26
  unit: deg
  note: Preisach hysteresis model relating actuation force to tip deflection in the
    polymer hydraulic joint (Gu 2026)
- name: joint_twist_reduction_pct
  min: 58.8
  max: 58.8
  unit: '%'
  note: best of three actuator routing and attachment designs, versus a hydrostat
    that also twists when bent (Gu 2026)
- name: internal_actuator_od_mm
  min: 1.08
  max: 1.08
  unit: mm
  note: hydraulic actuator routed inside the lumen (Gu 2026); printed version wants
    4-8 mm channels
- name: driving_range_deg
  min: 270
  max: 270
  unit: deg
  note: range over which the multi-stiffness continuum follows a trajectory with above
    90% fit rate (Yang 2026)
- name: stability_gain_pct
  min: 50
  max: 50
  unit: '%'
  note: reduction of end-effector hopping from a distal remote constraint (Yang 2026);
    useful when a soft section pushes on a curved surface
- name: variable_stiffness_filler
  min: null
  max: null
  unit: null
  note: Field's metal and Bi-In-Sn composites switch continuum stiffness in real time
    by phase transition (Kong 2025); melting points not given in the text I read
- name: wall_reinforcement_helix_angle_deg
  min: 40
  max: 70
  unit: deg
  note: 'my proposal, not a source value: printed inlay angle that mimics the inextensible
    octopus skin so internal pressure becomes bending, not ballooning'
references:
- doi: 10.3390/machines10060468
  arxiv: null
  title: Design and Modeling of a Bio-Inspired Compound Continuum Robot for Minimally
    Invasive Surgery
  year: 2022
  resolved: true
- doi: 10.1109/ismr69606.2026.11536507
  arxiv: null
  title: Design and Modeling of a Polymer-Based Hydraulic Continuum Robot for Minimally
    Invasive Surgery
  year: 2026
  resolved: true
- doi: 10.1109/tmrb.2026.3699226
  arxiv: null
  title: Motion Analysis of a Multi-Stiffness Concentric Tube Magnetic Continuum Robot
    and Its Remote Constraint Application for Minimally Invasive Surgical Operations
  year: 2026
  resolved: true
- doi: 10.3390/mi16050561
  arxiv: null
  title: 'Advances in Magnetically Controlled Medical Robotics: A Review of Actuation
    Systems, Continuum Designs, and Clinical Prospects for Minimally Invasive Therapies'
  year: 2025
  resolved: true
tags:
- reach
- stiffen
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps log_spiral (octopus arms and elephant trunk via SpiRobs) and jamming_string
  (lock while bent), and sits partly in the stiffness-switching class. What it adds
  beyond log_spiral: a fluid-driven bending section combined with a NOTCHED backbone,
  the printed routing blocks that make the force transfer work, and quantified twist
  and hysteresis that a hydrostat brick template needs as design targets. The 06 full
  text names octopus tentacles as one of the three dexterity templates and credits
  Greer and Laschi for the fluid-driven lineage, which is the licence for the card.
  Doubts: bio_scale_mm is my own figure for a mid-size octopus arm, no source here
  reports anatomy dimensions; the low-melting-point-alloy stiffening route is cited
  only from a review''s prose and I did not see a temperature or a filled-volume ratio;
  no source states its print process, so both print entries are in other_print_evidence
  and fdm_evidence is deliberately empty. Confidence 0.6 because a watertight TPU
  hydraulic chamber with anti-extension reinforcement is printable at 20-150 mm but
  the sealing and the pressure supply are the risk, not the geometry.'
provenance:
  query: notched tube continuum wrist minimally invasive
  seed: s143
  source: s2
  worker: s143
  batch: 1
---

# Octopus arm muscular hydrostat

Organism: Octopoda (octopuses).

Structure. A skeleton-free arm built from three mutually orthogonal smooth-muscle sheets (longitudinal, transverse, radial) wrapped around a central neural axis, and skinned with an inextensible dermis reinforced by oblique collagen fibres. The printed counterpart is a fluid-filled or tendon-loaded compliant segment whose wall reinforcement or inlay plays the part of that skin.

Function. It probes and pulls prey out of rock crevices and under shells, then locks locally so the rest of the arm can push against the anchored part. Because there is no joint at all, any point along the arm can be turned into a bend or into a rigid post.

Mechanism. Muscle volume is conserved, so contracting one sheet bulges another: circumferential contraction elongates and thins the arm, longitudinal contraction shortens and thickens it, and the inextensible skin converts that bulge into a bend or a stiffening instead of a length change. A robot gets the same effect from hydraulic or pneumatic volume transfer or from tendons inside a compliant chamber, and can be locked by stopping the fluid path or by a phase-change filler. In the surgical copies the hydrostat is hybridised with a notched tube, which supplies the axial push a pure hydrostat lacks and preserves a lumen for a second tool.

Scale: organism 40 to 300 mm; proposed brick 20 to 150 mm.

Other print evidence (not FDM):
- 2.14 mm OD polymer hydraulic continuum robot: notched polyimide tube with an internal ~1.08 mm hydraulic actuator held by 3D-printed blocks, printing process unstated, Gu 2026
- magnetic continua manufactured by multi-material 3D printing with heterogeneous magnetisation, process unstated, Kong 2025

References:
- Design and Modeling of a Bio-Inspired Compound Continuum Robot for Minimally Invasive Surgery (2022), doi:10.3390/machines10060468
- Design and Modeling of a Polymer-Based Hydraulic Continuum Robot for Minimally Invasive Surgery (2026), doi:10.1109/ismr69606.2026.11536507
- Motion Analysis of a Multi-Stiffness Concentric Tube Magnetic Continuum Robot and Its Remote Constraint Application for Minimally Invasive Surgical Operations (2026), doi:10.1109/tmrb.2026.3699226
- Advances in Magnetically Controlled Medical Robotics: A Review of Actuation Systems, Continuum Designs, and Clinical Prospects for Minimally Invasive Therapies (2025), doi:10.3390/mi16050561

Notes. Overlaps log_spiral (octopus arms and elephant trunk via SpiRobs) and jamming_string (lock while bent), and sits partly in the stiffness-switching class. What it adds beyond log_spiral: a fluid-driven bending section combined with a NOTCHED backbone, the printed routing blocks that make the force transfer work, and quantified twist and hysteresis that a hydrostat brick template needs as design targets. The 06 full text names octopus tentacles as one of the three dexterity templates and credits Greer and Laschi for the fluid-driven lineage, which is the licence for the card. Doubts: bio_scale_mm is my own figure for a mid-size octopus arm, no source here reports anatomy dimensions; the low-melting-point-alloy stiffening route is cited only from a review's prose and I did not see a temperature or a filled-volume ratio; no source states its print process, so both print entries are in other_print_evidence and fdm_evidence is deliberately empty. Confidence 0.6 because a watertight TPU hydraulic chamber with anti-extension reinforcement is printable at 20-150 mm but the sealing and the pressure supply are the risk, not the geometry.
