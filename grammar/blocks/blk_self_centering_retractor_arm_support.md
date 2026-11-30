---
id: blk_self_centering_retractor_arm_support
name: Self-centering retractor arm support
organism: Homo sapiens (the teleoperator's shoulder, wrist and hand are what it unloads;
  ALOHA 2 names the lumbricals and flags over-rotation of the leader wrists). Ligamentous
  resting tension as a joint centring device is an analogy proposed by this scout.
structure: Adjustable off-the-shelf hanging load retractors on a cable, clipped to
  the arms and to an overhead 20 x 20 mm aluminium extrusion frame, tuned by the operator
  to their own comfort.
function: It carries most of the arm weight during hours of teleoperation and gives
  the arms a natural home pose, which the team observed keeps the leader wrists from
  over-rotating. Because it needs no joint torque, the leader actuators can be fully
  disabled, which they report as safer.
mechanism: 'A pre-tensioned elastic line in series with the limb: the retractor pays
  out and takes up line, so the lift stays roughly constant while displacement from
  the neutral pose grows a restoring pull. In a six-operator shape-insertion study
  the passive rig beat an active inverse-dynamics gravity feed-forward at 1.38 vs
  0.97 shapes per minute, which the team attributes to smoother, more predictable
  force than servo counter-torque with untuned gains and latency. The same logic appears
  one level down in Mobile ALOHA, where the operator is tethered at the waist and
  backdrives the wheels (13 N rolling resistance), so collision feedback arrives mechanically
  instead of through sensors.'
bio_scale_mm:
- 20.0
- 300.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: anchor frame profile
  min: 20
  max: 20
  unit: mm
  note: 20 x 20 mm extrusion carries the retractor anchor points
- name: height adjustment of tether and leader mounts
  min: 0
  max: 300
  unit: mm
  note: 'Mobile ALOHA: independently adjustable up to 30 cm'
- name: retractor tension setting
  min: null
  max: null
  unit: null
  note: operator-adjustable; no force value reported
- name: restoring moment at the wrist
  min: null
  max: null
  unit: null
  note: 'reported qualitatively only: the wrists stop over-rotating'
- name: operator insertion rate
  min: 0.97
  max: 1.38
  unit: shapes/min
  note: active feed-forward vs passive retractor, 6 users, 10-minute sessions
- name: backdrive resistance of the supported joint
  min: 0.84
  max: 14.68
  unit: N
  note: leader jaw force in the same rig; friction dominated it more than mass
references:
- doi: null
  arxiv: '2405.02292'
  title: 'ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2401.02117'
  title: 'Mobile ALOHA: Learning Bimanual Mobile Manipulation with Low-Cost Whole-Body
    Teleoperation'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2510.13284'
  title: ALOHA2 Robot Kitchen Application Scenario Reproduction Report
  year: 2025
  resolved: true
tags:
- reach
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: direct human-factors evidence for blk_scotch_yoke_spring_centred_wrist_mount,
  blk_spring_centred_wrist_with_unidirectional, blk_spring_return_single_tendon_wrist
  (already a source of brick wrist) and blk_return_strip, blk_sliding_anchor_belt_torsion_spring,
  blk_cable_spring_passive_finger_extension_return. Its value is evidence, not geometry:
  a head-to-head study in which passive elastic centring outperformed model-based
  active compensation argues for passively centred wrist bricks over sensor-plus-servo
  versions. The team keeps the opposite view open (they speculate a tuned active system
  could surpass the passive one). bio_scale_mm carries the only lengths the sources
  give for this rig (20 mm profile, 300 mm adjustment) because there is no specimen
  and no retractor dimension. Both evidence lists are empty: the retractor is off-the-shelf
  and nothing printed is described, so the printed analogue is our own problem - a
  leaf-spring or buckling cam, which other cards already cover. Confidence 0.5 reflects
  that only the anchor and guide are printable.'
provenance:
  query: ALOHA teleoperation
  seed: v006
  source: arxiv
  worker: v006
  batch: 2
---

# Self-centering retractor arm support

Organism: Homo sapiens (the teleoperator's shoulder, wrist and hand are what it unloads; ALOHA 2 names the lumbricals and flags over-rotation of the leader wrists). Ligamentous resting tension as a joint centring device is an analogy proposed by this scout..

Structure. Adjustable off-the-shelf hanging load retractors on a cable, clipped to the arms and to an overhead 20 x 20 mm aluminium extrusion frame, tuned by the operator to their own comfort.

Function. It carries most of the arm weight during hours of teleoperation and gives the arms a natural home pose, which the team observed keeps the leader wrists from over-rotating. Because it needs no joint torque, the leader actuators can be fully disabled, which they report as safer.

Mechanism. A pre-tensioned elastic line in series with the limb: the retractor pays out and takes up line, so the lift stays roughly constant while displacement from the neutral pose grows a restoring pull. In a six-operator shape-insertion study the passive rig beat an active inverse-dynamics gravity feed-forward at 1.38 vs 0.97 shapes per minute, which the team attributes to smoother, more predictable force than servo counter-torque with untuned gains and latency. The same logic appears one level down in Mobile ALOHA, where the operator is tethered at the waist and backdrives the wheels (13 N rolling resistance), so collision feedback arrives mechanically instead of through sensors.

Scale: organism 20 to 300 mm; proposed brick 20 to 60 mm.

References:
- ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation (2024), arXiv:2405.02292
- Mobile ALOHA: Learning Bimanual Mobile Manipulation with Low-Cost Whole-Body Teleoperation (2024), arXiv:2401.02117
- ALOHA2 Robot Kitchen Application Scenario Reproduction Report (2025), arXiv:2510.13284

Notes. Overlap: direct human-factors evidence for blk_scotch_yoke_spring_centred_wrist_mount, blk_spring_centred_wrist_with_unidirectional, blk_spring_return_single_tendon_wrist (already a source of brick wrist) and blk_return_strip, blk_sliding_anchor_belt_torsion_spring, blk_cable_spring_passive_finger_extension_return. Its value is evidence, not geometry: a head-to-head study in which passive elastic centring outperformed model-based active compensation argues for passively centred wrist bricks over sensor-plus-servo versions. The team keeps the opposite view open (they speculate a tuned active system could surpass the passive one). bio_scale_mm carries the only lengths the sources give for this rig (20 mm profile, 300 mm adjustment) because there is no specimen and no retractor dimension. Both evidence lists are empty: the retractor is off-the-shelf and nothing printed is described, so the printed analogue is our own problem - a leaf-spring or buckling cam, which other cards already cover. Confidence 0.5 reflects that only the anchor and guide are printable.
