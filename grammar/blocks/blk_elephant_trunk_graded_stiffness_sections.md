---
id: blk_elephant_trunk_graded_stiffness_sections
name: Elephant trunk graded stiffness sections
organism: Loxodonta africana (African elephant)
structure: 'One organ with two jobs: a thick anchored root at the shoulder that acts
  as a load-carrying column, and a thin free distal end ending in finger-like projections
  that acts as a fine manipulator. The engineering analogue is a wrist built from
  two sections in series, a stiff accurate notched tube near the base and a very small
  low-stiffness concentric-tube section near the tip.'
function: The base positions and braces while the tip reaches into narrow gaps between
  branches, turns, and picks up small objects; the same organ is also used to blow
  water and dust off skin. For a gripper this is the argument for putting the stiffness
  where the load is and the dexterity where the contact is.
mechanism: Stiffness is graded along the length instead of being uniform, so the proximal
  column can carry push and reaction torque while the distal part stays small and
  compliant. In the hybrid continuum versions the notched section supplies workspace,
  stiffness and an open lumen, the nested precurved tube section supplies a sub-millimetre
  diameter without any internal cable, and combining them enlarges the reachable area
  beyond either section alone. The cost is that the two sections need different models,
  so the tip can jump between equilibria unless the design keeps the concentric part
  out of its unstable range.
bio_scale_mm:
- 50.0
- 1500.0
print_scale_mm:
- 20.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- hydraulic
- other
parameters:
- name: dexterity_gain_vs_concentric_only_x
  min: 1.231
  max: 1.472
  unit: x
  note: workspace 1.231x and dexterity 1.472x of the notched plus concentric-tube
    compound robot over the concentric-tube robot alone (Zhang 2022, simulated)
- name: length_optimisation_gain_x
  min: 1.069
  max: 1.069
  unit: x
  note: extra dexterity after redistributing section lengths with a fruit-fly optimiser
    (Zhang 2022, simulated)
- name: section_length_ratio
  min: null
  max: null
  unit: '-'
  note: the ratio of notched-section length to concentric-section length is the design
    variable that is optimised (Zhang 2022); no numeric bound reported
- name: repetition_positioning_error_mm
  min: 0.4745
  max: 0.4745
  unit: mm
  note: built hybrid notch plus concentric-tube manipulator (Zhang 2025)
- name: operation_error_mm
  min: 1.7801
  max: 1.7801
  unit: mm
  note: same built hybrid manipulator during operation (Zhang 2025)
- name: kinematic_model_error_reduction_pct
  min: 77.4
  max: 77.4
  unit: '%'
  note: achieved by the accuracy optimisation while keeping computational speed (Zhang
    2025)
- name: positioner_motion_error_mm
  min: 2.8
  max: 2.8
  unit: mm
  note: mean motion error of a three-tube precurved concentric positioner carrying
    a wristed tool (He 2023)
- name: shared_hollow_axis_for_second_tool
  min: null
  max: null
  unit: null
  note: the wrist and its forceps keep a common hollow axis so a soft tube for irrigation
    or suction is deployed inside the positioner (He 2023); diameter not reported
references:
- doi: 10.3390/machines10060468
  arxiv: null
  title: Design and Modeling of a Bio-Inspired Compound Continuum Robot for Minimally
    Invasive Surgery
  year: 2022
  resolved: true
- doi: 10.1109/tmrb.2025.3573034
  arxiv: null
  title: 'A Hybrid Continuum Manipulator for Minimally Invasive Surgery: Design, Modeling,
    and Validation'
  year: 2025
  resolved: true
- doi: 10.1109/icra48891.2023.10160446
  arxiv: null
  title: A Hybrid Steerable Robot with Magnetic Wrist for Minimally Invasive Epilepsy
    Surgery
  year: 2023
  resolved: true
- doi: 10.1142/s2424905x21400043
  arxiv: null
  title: 'Beyond Constant Curvature: A New Mechanics Model for Unidirectional Notched-Tube
    Continuum Wrists'
  year: 2021
  resolved: true
- doi: 10.1109/icarm58088.2023.10218764
  arxiv: null
  title: 'A Static Model of a Notched Continuum Robot with Non-Constant Curvature
    for Minimally Invasive Surgery: Base on Taylor Expansion Approach'
  year: 2023
  resolved: true
tags:
- reach
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps log_spiral (elephant trunk, SpiRobs), taper (brittle-star and seahorse
  tapers) and dxl_wrist/wrist, so treat it as a section-stacking rule rather than
  a new hinge geometry. Honest caveats: the elephant-trunk attribution rests on one
  framing sentence in the 06 full text that lists snakes, octopus tentacles and elephant
  trunks as the dexterity templates, and the stiffness-grading mapping to the notched-plus-concentric
  hybrid is my own inference, not a claim the paper makes; the 06 paper is simulation-only
  and its own introduction says the compound continuum design is still at the theoretical
  stage, so the only hard accuracy figures here are the built hybrid in Zhang 2025
  and the concentric positioner in He 2023. No print evidence at all: those prototypes
  are Nitinol and polyimide and no print process is stated. bio_scale_mm is general
  knowledge (distal finger-like tip to whole trunk), not source-reported. Confidence
  0.55 because printing a two-section graded wrist is straightforward in TPU plus
  a stiff PETG insert, but the unstable-jump behaviour of the compliant section is
  a control problem a printed brick cannot solve by geometry alone.'
provenance:
  query: notched tube continuum wrist minimally invasive
  seed: s143
  source: s2
  worker: s143
  batch: 1
---

# Elephant trunk graded stiffness sections

Organism: Loxodonta africana (African elephant).

Structure. One organ with two jobs: a thick anchored root at the shoulder that acts as a load-carrying column, and a thin free distal end ending in finger-like projections that acts as a fine manipulator. The engineering analogue is a wrist built from two sections in series, a stiff accurate notched tube near the base and a very small low-stiffness concentric-tube section near the tip.

Function. The base positions and braces while the tip reaches into narrow gaps between branches, turns, and picks up small objects; the same organ is also used to blow water and dust off skin. For a gripper this is the argument for putting the stiffness where the load is and the dexterity where the contact is.

Mechanism. Stiffness is graded along the length instead of being uniform, so the proximal column can carry push and reaction torque while the distal part stays small and compliant. In the hybrid continuum versions the notched section supplies workspace, stiffness and an open lumen, the nested precurved tube section supplies a sub-millimetre diameter without any internal cable, and combining them enlarges the reachable area beyond either section alone. The cost is that the two sections need different models, so the tip can jump between equilibria unless the design keeps the concentric part out of its unstable range.

Scale: organism 50 to 1500 mm; proposed brick 20 to 150 mm.

References:
- Design and Modeling of a Bio-Inspired Compound Continuum Robot for Minimally Invasive Surgery (2022), doi:10.3390/machines10060468
- A Hybrid Continuum Manipulator for Minimally Invasive Surgery: Design, Modeling, and Validation (2025), doi:10.1109/tmrb.2025.3573034
- A Hybrid Steerable Robot with Magnetic Wrist for Minimally Invasive Epilepsy Surgery (2023), doi:10.1109/icra48891.2023.10160446
- Beyond Constant Curvature: A New Mechanics Model for Unidirectional Notched-Tube Continuum Wrists (2021), doi:10.1142/s2424905x21400043
- A Static Model of a Notched Continuum Robot with Non-Constant Curvature for Minimally Invasive Surgery: Base on Taylor Expansion Approach (2023), doi:10.1109/icarm58088.2023.10218764

Notes. Overlaps log_spiral (elephant trunk, SpiRobs), taper (brittle-star and seahorse tapers) and dxl_wrist/wrist, so treat it as a section-stacking rule rather than a new hinge geometry. Honest caveats: the elephant-trunk attribution rests on one framing sentence in the 06 full text that lists snakes, octopus tentacles and elephant trunks as the dexterity templates, and the stiffness-grading mapping to the notched-plus-concentric hybrid is my own inference, not a claim the paper makes; the 06 paper is simulation-only and its own introduction says the compound continuum design is still at the theoretical stage, so the only hard accuracy figures here are the built hybrid in Zhang 2025 and the concentric positioner in He 2023. No print evidence at all: those prototypes are Nitinol and polyimide and no print process is stated. bio_scale_mm is general knowledge (distal finger-like tip to whole trunk), not source-reported. Confidence 0.55 because printing a two-section graded wrist is straightforward in TPU plus a stiff PETG insert, but the unstable-jump behaviour of the compliant section is a control problem a printed brick cannot solve by geometry alone.
