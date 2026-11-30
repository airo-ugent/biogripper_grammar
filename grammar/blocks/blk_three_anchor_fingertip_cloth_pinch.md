---
id: blk_three_anchor_fingertip_cloth_pinch
name: Three-anchor fingertip cloth pinch
organism: None named in the source (a two-finger robot gripper holding cloth in simulation);
  the contact line it needs is the human fingertip pulp
structure: The holding face of one fingertip carries three separate cloth contacts
  spread along its length - one near the middle and one at each extremity - instead
  of a single pinch point.
function: It keeps a limp sheet from turning about the pull axis and from sliding
  down under its own weight while the arm folds, drapes or wipes with it.
mechanism: A single point contact fixes where the cloth is but not how it rotates
  about the vertical pull line, so a sheet hung from one point spins; spreading the
  contacts along the finger turns the grip into a line constraint that resists that
  rotation and shares the self-weight torque between anchors. The authors could not
  obtain a lasting grasp from contact physics alone and had to constrain cloth nodes
  at three points per fingertip; even with an anchor, a compliant connection let the
  sheet settle about 50 mm below the gripper at force equilibrium.
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: cloth contacts per fingertip
  min: 1
  max: 3
  unit: count
  note: 'source: one anchor per gripper let the cloth spin; three were used, at the
    middle and both extremities'
- name: contact spread along the fingertip
  min: 8
  max: 25
  unit: mm
  note: proposed; the source gives no fingertip length
- name: sheet droop from one compliant anchor
  min: 50
  max: 50
  unit: mm
  note: source-reported simulation equilibrium; the slip this brick exists to prevent
- name: grasp-failure allowance
  min: 5
  max: 5
  unit: '%'
  note: the source deliberately failed 5% of simulated grasps; read as a slip margin
    to design against
- name: contact-ridge height
  min: 0.5
  max: 2
  unit: mm
  note: proposed TPU ridge that localises the three contacts without entering the
    pile
references:
- doi: null
  arxiv: '1806.07851'
  title: Sim-to-Real Reinforcement Learning for Deformable Object Manipulation
  year: 2018
  resolved: true
tags:
- grasp
- lock
- wipe
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: shares anti-slide duty with blk_point_line_plane_cloth_oppositional,
  blk_pinned_point_flattening_of_limp_fabric and the ''Human fingertip pulp point-pinch
  pad'' card, but adds a rule none of them state - how many contacts a cloth fingertip
  needs along its length, and where. EVIDENCE QUALITY: the numbers come from a contact
  model in PyBullet (full text read, section on the grasp implementation), not from
  a tested finger; the 50 mm droop and the 5% failure rate are simulation artefacts
  used here as orders of magnitude only. Nothing in this seed printed or fabricated
  this feature, so both evidence lists are empty. bio_scale_mm is the human fingertip
  contact region, not a source figure; print_scale_mm is a fingertip liner that can
  carry three raised contacts.'
provenance:
  query: towel manipulation
  seed: m003
  source: arxiv
  worker: m003
  batch: 3
---

# Three-anchor fingertip cloth pinch

Organism: None named in the source (a two-finger robot gripper holding cloth in simulation); the contact line it needs is the human fingertip pulp.

Structure. The holding face of one fingertip carries three separate cloth contacts spread along its length - one near the middle and one at each extremity - instead of a single pinch point.

Function. It keeps a limp sheet from turning about the pull axis and from sliding down under its own weight while the arm folds, drapes or wipes with it.

Mechanism. A single point contact fixes where the cloth is but not how it rotates about the vertical pull line, so a sheet hung from one point spins; spreading the contacts along the finger turns the grip into a line constraint that resists that rotation and shares the self-weight torque between anchors. The authors could not obtain a lasting grasp from contact physics alone and had to constrain cloth nodes at three points per fingertip; even with an anchor, a compliant connection let the sheet settle about 50 mm below the gripper at force equilibrium.

Scale: organism 15 to 25 mm; proposed brick 20 to 45 mm.

References:
- Sim-to-Real Reinforcement Learning for Deformable Object Manipulation (2018), arXiv:1806.07851

Notes. OVERLAP: shares anti-slide duty with blk_point_line_plane_cloth_oppositional, blk_pinned_point_flattening_of_limp_fabric and the 'Human fingertip pulp point-pinch pad' card, but adds a rule none of them state - how many contacts a cloth fingertip needs along its length, and where. EVIDENCE QUALITY: the numbers come from a contact model in PyBullet (full text read, section on the grasp implementation), not from a tested finger; the 50 mm droop and the 5% failure rate are simulation artefacts used here as orders of magnitude only. Nothing in this seed printed or fabricated this feature, so both evidence lists are empty. bio_scale_mm is the human fingertip contact region, not a source figure; print_scale_mm is a fingertip liner that can carry three raised contacts.
