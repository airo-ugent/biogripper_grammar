---
id: blk_fingertip_suction_single_point_adhesion
name: Fingertip suction single-point adhesion
organism: None reported - suction cups integrated at the fingertips of a multi-fingered
  hand; the paper argues explicitly against copying human hand mechanics
structure: Each digit ends in its own fingertip suction cup fed by integrated suction,
  so the hand's contact set is a small number of independent adhesive points on the
  digits instead of friction between opposing palm and finger surfaces. The name implies
  a LEAP-class body; the abstract does not say what hand it is built on, and no cup
  geometry, count or vacuum routing is given in what I read.
function: It holds an object by adhesion at one point instead of by coordinated multi-point
  force closure, which the paper says makes teleoperated demonstrations stable and
  simplifies data collection, and unlocks one-handed skills that are hard or impossible
  for a human hand, such as paper cutting and in-hand writing.
mechanism: Force closure needs every contact loaded in the right combination of normal
  force, friction and gravity, so any fingertip that slips loses the grasp; single-point
  suction fixes the object to one fingertip and frees the remaining digits to steer,
  support or press without carrying the load. That converts a coordination problem
  into a placement problem at the cost of a vacuum path through the finger and no
  grip on porous, textured or curved-rough surfaces, which the abstract does not address.
bio_scale_mm:
- 12.0
- 22.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- servo
- passive
parameters:
- name: suction_cup_lip_diameter
  min: 10
  max: 20
  unit: mm
  note: proposed; the abstract gives no cup size - bounded by the fingertip footprint
    it replaces
- name: cup_lip_wall_thickness
  min: 0.8
  max: 2
  unit: mm
  note: proposed for a printed elastomer lip that must seal on a smooth tile or pipe
- name: adhesive_contact_points_per_grasp
  min: 1
  max: 4
  unit: count
  note: the mechanism's claim is that one point suffices; more points add restraint,
    not friction-based closure
- name: digits_carrying_cups
  min: 1
  max: 5
  unit: count
  note: abstract says integrated fingertip cups (plural) without a count
references:
- doi: null
  arxiv: '2509.20646'
  title: 'Suction Leap-Hand: Suction Cups on a Multi-fingered Hand Enable Embodied
    Dexterity and In-Hand Teleoperation'
  year: 2025
  resolved: true
tags:
- adhere
- grasp
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: the adhesion half collides with the adhesion-without-vacuum class
  and with the pad_tip bricks (pad_plain, pad_pocket), and it is the counter-example
  the wrist and finger bricks should know about, so I would promote it at most as
  a fingertip-mount variant. Doubts: abstract only (no text_file supplied), no print
  evidence at all, no sizes, forces or duty-cycle data, so the parameters are proposals
  and the confidence is for a printed TPU cup plus a passive micro-suction array,
  not for the reported hand. Likely fails promotion criterion 2 (vacuum is excluded),
  which is why actuation records vacuum truthfully rather than as passive - a printed
  cup array can only be listed as passive if a dry-adhesion mechanism is argued, which
  this source does not do.'
provenance:
  query: LEAP Hand
  seed: v003
  source: arxiv
  worker: v003
  batch: 2
---

# Fingertip suction single-point adhesion

Organism: None reported - suction cups integrated at the fingertips of a multi-fingered hand; the paper argues explicitly against copying human hand mechanics.

Structure. Each digit ends in its own fingertip suction cup fed by integrated suction, so the hand's contact set is a small number of independent adhesive points on the digits instead of friction between opposing palm and finger surfaces. The name implies a LEAP-class body; the abstract does not say what hand it is built on, and no cup geometry, count or vacuum routing is given in what I read.

Function. It holds an object by adhesion at one point instead of by coordinated multi-point force closure, which the paper says makes teleoperated demonstrations stable and simplifies data collection, and unlocks one-handed skills that are hard or impossible for a human hand, such as paper cutting and in-hand writing.

Mechanism. Force closure needs every contact loaded in the right combination of normal force, friction and gravity, so any fingertip that slips loses the grasp; single-point suction fixes the object to one fingertip and frees the remaining digits to steer, support or press without carrying the load. That converts a coordination problem into a placement problem at the cost of a vacuum path through the finger and no grip on porous, textured or curved-rough surfaces, which the abstract does not address.

Scale: organism 12 to 22 mm; proposed brick 15 to 30 mm.

References:
- Suction Leap-Hand: Suction Cups on a Multi-fingered Hand Enable Embodied Dexterity and In-Hand Teleoperation (2025), arXiv:2509.20646

Notes. OVERLAP: the adhesion half collides with the adhesion-without-vacuum class and with the pad_tip bricks (pad_plain, pad_pocket), and it is the counter-example the wrist and finger bricks should know about, so I would promote it at most as a fingertip-mount variant. Doubts: abstract only (no text_file supplied), no print evidence at all, no sizes, forces or duty-cycle data, so the parameters are proposals and the confidence is for a printed TPU cup plus a passive micro-suction array, not for the reported hand. Likely fails promotion criterion 2 (vacuum is excluded), which is why actuation records vacuum truthfully rather than as passive - a printed cup array can only be listed as passive if a dry-adhesion mechanism is argued, which this source does not do.
