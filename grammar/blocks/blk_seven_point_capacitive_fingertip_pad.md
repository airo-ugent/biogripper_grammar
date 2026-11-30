---
id: blk_seven_point_capacitive_fingertip_pad
name: Seven-point capacitive fingertip pad
organism: Homo sapiens (skin; the source frames full-hand force sensing as tactile
  sensing 'akin to human skin')
structure: 'A multi-point capacitive tactile patch on the distal phalanx of each fingertip:
  seven sensing points, four of them placed symmetrically around the centre. It sits
  on the printed pulp of a tendon-driven finger whose tip also carries a rigid nail
  plate behind the pad.'
function: 'Reports how hard and in which direction the tip is being loaded, so a held
  cloth, sponge or instrument is clamped hard enough not to slip out of the hand during
  a wiping stroke but never overloaded: 0.1 N normal and 0.25 N tangential resolution,
  and dielectric sensing of nearby materials out to 10 mm, i.e. the object is sensed
  before contact.'
mechanism: Contact force changes the electrode gap and overlap, so capacitance shifts
  per sensing point. Differencing the four symmetric central points resolves the tangential
  component and its direction, which is the shear signal a grip controller needs for
  slip; the four outer points and the 10 mm dielectric channel extend the same patch
  from force to proximity.
bio_scale_mm:
- 10.0
- 18.0
print_scale_mm:
- 12.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: sensing points per fingertip
  min: 7
  max: 7
  unit: count
  note: on the distal phalanx pad
- name: symmetric central points
  min: 4
  max: 4
  unit: count
  note: the set that is differenced to get force direction
- name: normal force resolution
  min: 0.1
  max: 0.1
  unit: N
  note: table lists 0.1 with a 20 full-scale value; the full-scale unit is stripped
    from the source text
- name: tangential force resolution
  min: 0.25
  max: 0.25
  unit: N
  note: slip-direction channel
- name: proximity sensing range
  min: 10
  max: 10
  unit: mm
  note: dielectric-constant detection of nearby materials
- name: tactile units per hand
  min: 5
  max: 5
  unit: count
  note: one per fingertip, as counted independently in the GC-PMPC abstract
references:
- doi: null
  arxiv: '2511.03481'
  title: Development of the Bioinspired Tendon-Driven DexHand 021 with Proprioceptive
    Compliance Control
  year: 2025
  resolved: true
- doi: null
  arxiv: '2504.21585'
  title: Multi-Goal Dexterous Hand Manipulation using Probabilistic Model-based Reinforcement
    Learning
  year: 2025
  resolved: true
tags:
- grasp
- wipe
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: the engineered twin of blk_bump_and_uvula_printed_force_pocket and
  of the pad_pocket brick (Hall taxel pocket with Halberd header), and it sits beside
  blk_omnidirectional_metamaterial_sensing_finger and blk_anisotropic_fingertip_shear_strain_field;
  what it adds is a concrete electrode count (7 points, 4 symmetric) and published
  normal, tangential and proximity resolutions. Only the pad and its electrode pockets
  print in TPU, PETG or PLA; the capacitive function needs conductive filament, foil
  or inserts that no source here printed, so fdm_evidence and other_print_evidence
  are both empty and confidence is the lowest of the six. Relevant to holding media
  under contact disturbance rather than to a new contact geometry, so the curator
  may want to merge it into pad_pocket instead of promoting it. Second reference is
  the GC-PMPC abstract, seen in tool results only, cited for the 5-tactile-sensor
  count and the in-hand die rotation.'
provenance:
  query: DexHand
  seed: v014
  source: arxiv
  worker: v014
  batch: 2
---

# Seven-point capacitive fingertip pad

Organism: Homo sapiens (skin; the source frames full-hand force sensing as tactile sensing 'akin to human skin').

Structure. A multi-point capacitive tactile patch on the distal phalanx of each fingertip: seven sensing points, four of them placed symmetrically around the centre. It sits on the printed pulp of a tendon-driven finger whose tip also carries a rigid nail plate behind the pad.

Function. Reports how hard and in which direction the tip is being loaded, so a held cloth, sponge or instrument is clamped hard enough not to slip out of the hand during a wiping stroke but never overloaded: 0.1 N normal and 0.25 N tangential resolution, and dielectric sensing of nearby materials out to 10 mm, i.e. the object is sensed before contact.

Mechanism. Contact force changes the electrode gap and overlap, so capacitance shifts per sensing point. Differencing the four symmetric central points resolves the tangential component and its direction, which is the shear signal a grip controller needs for slip; the four outer points and the 10 mm dielectric channel extend the same patch from force to proximity.

Scale: organism 10 to 18 mm; proposed brick 12 to 25 mm.

References:
- Development of the Bioinspired Tendon-Driven DexHand 021 with Proprioceptive Compliance Control (2025), arXiv:2511.03481
- Multi-Goal Dexterous Hand Manipulation using Probabilistic Model-based Reinforcement Learning (2025), arXiv:2504.21585

Notes. Overlap: the engineered twin of blk_bump_and_uvula_printed_force_pocket and of the pad_pocket brick (Hall taxel pocket with Halberd header), and it sits beside blk_omnidirectional_metamaterial_sensing_finger and blk_anisotropic_fingertip_shear_strain_field; what it adds is a concrete electrode count (7 points, 4 symmetric) and published normal, tangential and proximity resolutions. Only the pad and its electrode pockets print in TPU, PETG or PLA; the capacitive function needs conductive filament, foil or inserts that no source here printed, so fdm_evidence and other_print_evidence are both empty and confidence is the lowest of the six. Relevant to holding media under contact disturbance rather than to a new contact geometry, so the curator may want to merge it into pad_pocket instead of promoting it. Second reference is the GC-PMPC abstract, seen in tool results only, cited for the 5-tactile-sensor count and the in-hand die rotation.
