---
id: blk_brittle_star_disc
name: Brittle-star central disc
organism: Ophiuroidea (brittle stars)
structure: A central disc carries five (or more) arms at even angles and houses the
  nerve ring that coordinates them.
function: 'Mechanical hub and coordination centre: any arm can lead while the others
  push or pull.'
mechanism: Arms radiate from one rigid body; their combined, coordinated bending moves
  or anchors the disc, so the hub sets arm count, spacing and mounting angle.
bio_scale_mm:
- 3.0
- 30.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence:
- 'Nijs P5 hub (2026): topcap PLA, 74 mm, three finger slots; disc PETG 58 mm on a
  PETG tube with a 17.5 mm ball; housing PLA 71.3 mm; 15% infill (assets/nijs/p5/hub/)'
- Nijs P2 floating differential disc 64 x 5 mm and P3 ball-joint disc, PETG (assets/nijs/early/trans-gripper/)
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: finger_count
  min: 2
  max: 3
  unit: null
  note: enum 2 or 3 in the palm brick; the animal has five or more arms
- name: spacing_mm
  min: 20
  max: 80
  unit: mm
  note: null
- name: angle_deg
  min: 0
  max: 30
  unit: deg
  note: finger mount angle; P2 used 30 deg dovetails
- name: diameter_mm
  min: 50
  max: 90
  unit: mm
  note: P5 topcap 74 mm
references:
- doi: 10.1098/rsif.2019.0374
  arxiv: null
  title: A general model of locomotion of brittle stars with a variable number of
    arms
  year: 2020
  resolved: true
- doi: 10.1098/rsos.171200
  arxiv: null
  title: A brittle star-like robot capable of immediately adapting to unexpected physical
    damage
  year: 2017
  resolved: true
tags:
- grasp
- wrap
confidence: 0.6
status: promoted
restricted: false
notes: 'Cited by brick palm. Design source: Nijs, S. (2026), Design and prototyping
  of a bio-inspired soft gripper that translates brittle star morphology into a versatile,
  gentle, and adaptive grasping mechanism for handling fragile and irregular objects,
  MSc thesis, Ghent University (unpublished), pp. 44, 49-55 and 64-65. The biological
  analogy is loose: the gripper hub routes tendons and fixes finger layout; it does
  not reproduce the nerve ring.'
provenance:
  query: Nijs thesis brief section 2C; brittle star locomotion central disc arm coordination
  seed: s000
  source: curator
  worker: curator
  batch: 0
---

# Brittle-star central disc

Organism: Ophiuroidea (brittle stars).

Structure. A central disc carries five (or more) arms at even angles and houses the nerve ring that coordinates them.

Function. Mechanical hub and coordination centre: any arm can lead while the others push or pull.

Mechanism. Arms radiate from one rigid body; their combined, coordinated bending moves or anchors the disc, so the hub sets arm count, spacing and mounting angle.

Scale: organism 3 to 30 mm; proposed brick 50 to 90 mm.

FDM evidence:
- Nijs P5 hub (2026): topcap PLA, 74 mm, three finger slots; disc PETG 58 mm on a PETG tube with a 17.5 mm ball; housing PLA 71.3 mm; 15% infill (assets/nijs/p5/hub/)
- Nijs P2 floating differential disc 64 x 5 mm and P3 ball-joint disc, PETG (assets/nijs/early/trans-gripper/)

References:
- A general model of locomotion of brittle stars with a variable number of arms (2020), doi:10.1098/rsif.2019.0374
- A brittle star-like robot capable of immediately adapting to unexpected physical damage (2017), doi:10.1098/rsos.171200

Notes. Cited by brick palm. Design source: Nijs, S. (2026), Design and prototyping of a bio-inspired soft gripper that translates brittle star morphology into a versatile, gentle, and adaptive grasping mechanism for handling fragile and irregular objects, MSc thesis, Ghent University (unpublished), pp. 44, 49-55 and 64-65. The biological analogy is loose: the gripper hub routes tendons and fixes finger layout; it does not reproduce the nerve ring.
