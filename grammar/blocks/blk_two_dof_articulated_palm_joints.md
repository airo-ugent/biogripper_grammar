---
id: blk_two_dof_articulated_palm_joints
name: Two-DoF articulated palm joints
organism: Primates incl. Homo sapiens (metacarpal row and carpal arch that let the
  palm cup)
structure: A palm built as separate printed segments joined by two rotary joints,
  so the palm itself can flex across its width instead of being a single stiff plate.
  Each finger is bolted to the palm through its own revolute ab/adduction joint and
  the thumb through a rotatable joint on a swappable insert, with an on-joint servo
  in every joint.
function: Lets the hand cup a small object, spread wide for a large one, and pinch
  with the fingertips without losing anthropomorphic finger joints. For a cleaning
  head it is how a gripper keeps tool-like shapes usable while still wrapping rounded
  or concave surfaces.
mechanism: Two palm servos change the relative height and tilt of the finger rows,
  so the contact points of the fingers move with respect to the thumb; that adds workspace
  inside the grasp rather than more finger travel. Forces and torques are distributed
  symmetrically across the motor axes by the printed linkages, which the authors credit
  for motor longevity.
bio_scale_mm:
- 87.0
- 170.0
print_scale_mm:
- 90.0
- 130.0
fdm_evidence:
- Palm segments and finger linkages printed from CPE HG100 filament, with the same
  parts specified for Onyx, PCTG, PLA, PLA+ and flexible TPU, Richardson 2025
- Fingertips printed from Filaflex 60A filament so they deform during manipulation,
  Richardson 2025
other_print_evidence: []
actuation:
- servo
parameters:
- name: hand length
  min: 255
  max: 255
  unit: mm
  note: about 50% larger than an average adult male hand
- name: hand width
  min: 130
  max: 130
  unit: mm
  note: null
- name: hand thickness
  min: 38
  max: 38
  unit: mm
  note: null
- name: total DoF
  min: 18
  max: 18
  unit: null
  note: 3 flexion DoF per finger and thumb, per-digit ab/adduction, thumb rotation,
    2 palm DoF
- name: palm DoF
  min: 2
  max: 2
  unit: null
  note: the articulated-palm contribution
- name: on-joint servo models
  min: 12
  max: 18
  unit: null
  note: 12x XL330-M288-T for flexion, 6x XC330-M288-T for ab/adduction, palm and thumb
    rotation; daisy-chained to a hub on the back of the palm
- name: pinch force
  min: 3.5
  max: 5.6
  unit: N
  note: 3.5 N thumb+index only, 5.6 N when the middle finger and palm joints are added,
    5.5 N with thumb rotation
- name: lifted payload in power grasp
  min: 3
  max: 9
  unit: kg
  note: bucket handle, max motor torque, zero failures over five repeats
references:
- doi: 10.1109/humanoids65713.2025.11203015
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-Finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
confidence: 0.75
status: parked
restricted: false
notes: 'Overlap: same mechanism family as blk_articulated_primate_palm_carpus and
  the library palm brick; it adds FDM evidence (CPE HG100 / Filaflex 60A filament
  named), a hardware budget (18 DoF for about 1300 USD, four hours assembly, 620 g)
  and the measured payoff, i.e. the palm joint raises pinch force from 3.5 to 5.6
  N and beats a flat-palm ablation in in-hand reorientation training. Ruka-v2 is cited
  only for the confined-space benefit of adding mobility at the digit base and wrist
  (cabinet interiors), not for palm geometry; its abstract is all I saw. bio_scale_mm
  87-170 mm is derived from the source''s own statement that 255 mm is about 50% larger
  than an average adult male hand. Print scale 90-130 mm: keep the 130 mm palm width
  for a full hand, trim to about 90 mm for a two- or three-finger cobot gripper; the
  two palm servos are the parts that do not shrink.'
provenance:
  query: open-source robot hand Dynamixel XC330 3D printed
  seed: v019
  source: s2
  worker: v019
  batch: 2
---

# Two-DoF articulated palm joints

Organism: Primates incl. Homo sapiens (metacarpal row and carpal arch that let the palm cup).

Structure. A palm built as separate printed segments joined by two rotary joints, so the palm itself can flex across its width instead of being a single stiff plate. Each finger is bolted to the palm through its own revolute ab/adduction joint and the thumb through a rotatable joint on a swappable insert, with an on-joint servo in every joint.

Function. Lets the hand cup a small object, spread wide for a large one, and pinch with the fingertips without losing anthropomorphic finger joints. For a cleaning head it is how a gripper keeps tool-like shapes usable while still wrapping rounded or concave surfaces.

Mechanism. Two palm servos change the relative height and tilt of the finger rows, so the contact points of the fingers move with respect to the thumb; that adds workspace inside the grasp rather than more finger travel. Forces and torques are distributed symmetrically across the motor axes by the printed linkages, which the authors credit for motor longevity.

Scale: organism 87 to 170 mm; proposed brick 90 to 130 mm.

FDM evidence:
- Palm segments and finger linkages printed from CPE HG100 filament, with the same parts specified for Onyx, PCTG, PLA, PLA+ and flexible TPU, Richardson 2025
- Fingertips printed from Filaflex 60A filament so they deform during manipulation, Richardson 2025

References:
- ISyHand: A Dexterous Multi-Finger Robot Hand with an Articulated Palm (2025), doi:10.1109/humanoids65713.2025.11203015
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660

Notes. Overlap: same mechanism family as blk_articulated_primate_palm_carpus and the library palm brick; it adds FDM evidence (CPE HG100 / Filaflex 60A filament named), a hardware budget (18 DoF for about 1300 USD, four hours assembly, 620 g) and the measured payoff, i.e. the palm joint raises pinch force from 3.5 to 5.6 N and beats a flat-palm ablation in in-hand reorientation training. Ruka-v2 is cited only for the confined-space benefit of adding mobility at the digit base and wrist (cabinet interiors), not for palm geometry; its abstract is all I saw. bio_scale_mm 87-170 mm is derived from the source's own statement that 255 mm is about 50% larger than an average adult male hand. Print scale 90-130 mm: keep the 130 mm palm width for a full hand, trim to about 90 mm for a two- or three-finger cobot gripper; the two palm servos are the parts that do not shrink.
