---
id: blk_pneumatic_ligament_that_stiffens_the
name: Pneumatic ligament that stiffens the joint
organism: Homo sapiens (finger ligaments and joint stiffness; the design copies the
  ligament as a load path)
structure: 'An anthropomorphic finger whose ligaments do double duty: they bind the
  phalanges together and are themselves miniature McKibben pneumatic artificial muscles,
  so every joint carries its own local stiffening element instead of a separate stiffness
  module.'
function: Low stiffness lets the finger conform when grasping; high stiffness gives
  postural stability and a larger applied force when pressing against a surface, while
  keeping the look and motion anthropomorphic and the control basic.
mechanism: Pressurising the ligament muscles tensions them across the joint, which
  raises rotational stiffness without having to move the finger - the same hardware
  part is both connector and stiffness valve, which is the paper's embodied-intelligence
  multifunctionality. Pressing a flat surface gave 6.7e-3 +/- 3.0e-3 N m/rad with
  the stiffening system against 4.8e-3 +/- 0.7e-3 N m/rad in pure compliance.
bio_scale_mm:
- 20.0
- 90.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: joint stiffness, compliance mode
  min: 0.0048
  max: 0.0048
  unit: N m/rad
  note: 'source: 4.8e-3 +/- 0.7e-3 without stiffness adaptation'
- name: joint stiffness, stiffening system on
  min: 0.0067
  max: 0.0067
  unit: N m/rad
  note: 'source: 6.7e-3 +/- 3.0e-3 tested against a flat surface'
- name: stiffness ratio
  min: 1.4
  max: 1.4
  unit: x
  note: my arithmetic on the two reported means; their error bars overlap, so treat
    the swing as small
- name: ligament muscles per joint
  min: 1
  max: 2
  unit: count
  note: not stated in the abstract; proposed as one per joint, collaterally opposed
    at two
- name: ligament muscle length
  min: 20
  max: 60
  unit: mm
  note: proposed for a phalanx-scale finger; source says miniature
- name: ligament muscle diameter
  min: 3
  max: 10
  unit: mm
  note: proposed; miniature McKibben, value not reported
- name: working pressure
  min: null
  max: null
  unit: kPa
  note: not in the abstract
- name: phalanges per finger
  min: 3
  max: 4
  unit: count
  note: anthropomorphic layout implied, not stated numerically
references:
- doi: 10.1109/lra.2023.3347139
  arxiv: null
  title: A Variable Stiffness Anthropomorphic Finger Through Embodied Intelligence
    Design
  year: 2024
  resolved: true
tags:
- stiffen
- grasp
- conform
- wrap
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: sits with blk_phalangeal_collateral_ligament_joint and the co-contraction
  cards (blk_antagonist_muscle_co_contraction_stiffening, blk_antagonistic_air_muscle_pairs_valve)
  - the biological principle is already in the library, so the value here is a joint-level
  stiffness figure in N m/rad for a ligament-format actuator, which the existing cards
  do not quantify, and the design rule that the connector part is also the stiffness
  valve. Weakest card of the seed for the gripper''s purposes: the measured swing
  is only about 1.4x with overlapping error bars, and a McKibben muscle is braided
  elastomer rather than a printed part - the printed stand-in would be a fibre-reinforced
  pneumatic bladder, which is why confidence is 0.4 and no print evidence is claimed.
  DOI/year note: the hits entry lists year 2024 while the DOI string is lra.2023;
  the year field copies the hits entry. Abstract only; [20,90] mm is human finger
  scale assigned by us.'
provenance:
  query: variable stiffness joint locking pin soft robotic finger
  seed: j017
  source: s2
  worker: j017
  batch: 3
---

# Pneumatic ligament that stiffens the joint

Organism: Homo sapiens (finger ligaments and joint stiffness; the design copies the ligament as a load path).

Structure. An anthropomorphic finger whose ligaments do double duty: they bind the phalanges together and are themselves miniature McKibben pneumatic artificial muscles, so every joint carries its own local stiffening element instead of a separate stiffness module.

Function. Low stiffness lets the finger conform when grasping; high stiffness gives postural stability and a larger applied force when pressing against a surface, while keeping the look and motion anthropomorphic and the control basic.

Mechanism. Pressurising the ligament muscles tensions them across the joint, which raises rotational stiffness without having to move the finger - the same hardware part is both connector and stiffness valve, which is the paper's embodied-intelligence multifunctionality. Pressing a flat surface gave 6.7e-3 +/- 3.0e-3 N m/rad with the stiffening system against 4.8e-3 +/- 0.7e-3 N m/rad in pure compliance.

Scale: organism 20 to 90 mm; proposed brick 60 to 110 mm.

References:
- A Variable Stiffness Anthropomorphic Finger Through Embodied Intelligence Design (2024), doi:10.1109/lra.2023.3347139

Notes. OVERLAP: sits with blk_phalangeal_collateral_ligament_joint and the co-contraction cards (blk_antagonist_muscle_co_contraction_stiffening, blk_antagonistic_air_muscle_pairs_valve) - the biological principle is already in the library, so the value here is a joint-level stiffness figure in N m/rad for a ligament-format actuator, which the existing cards do not quantify, and the design rule that the connector part is also the stiffness valve. Weakest card of the seed for the gripper's purposes: the measured swing is only about 1.4x with overlapping error bars, and a McKibben muscle is braided elastomer rather than a printed part - the printed stand-in would be a fibre-reinforced pneumatic bladder, which is why confidence is 0.4 and no print evidence is claimed. DOI/year note: the hits entry lists year 2024 while the DOI string is lra.2023; the year field copies the hits entry. Abstract only; [20,90] mm is human finger scale assigned by us.
