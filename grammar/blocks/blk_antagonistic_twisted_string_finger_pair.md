---
id: blk_antagonistic_twisted_string_finger_pair
name: Antagonistic twisted-string finger pair
organism: Homo sapiens (the gripper is explicitly inspired by the human hand); the
  twisted-string actuator is an abstraction of a vertebrate muscle-tendon unit
structure: Two twisted-filament actuators of opposite winding handedness mounted across
  each anthropomorphic finger, one along the flexor side and one along the extensor
  side, so contracting one bends the finger and contracting both tensions it.
function: Delivers finger bending and a tunable finger stiffness from the same two
  strands, which the authors characterise together with bending angle, actuation speed
  and blocked force, and reports a grasp capability near full coverage of the standard
  human grasp taxonomy.
mechanism: Rotating a twisted pair of threads converts rotation into coiling, which
  shortens the actuator and pulls the tendon, so an antagonistic pair across a finger
  both positions and pre-tensions it, and raising both shortenings increases the finger's
  resistance to an external load. That is a tendon-level stiffness switch rather than
  a material one. The authors note twisted string actuators are common in robotics
  but rare inside soft robots, and that they answer the low force output, small actuation
  range and poor compactness of soft actuators.
bio_scale_mm:
- 100.0
- 190.0
print_scale_mm:
- 70.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: twisted-string actuators per finger
  min: 2
  max: 2
  unit: strands
  note: one flexor-side and one extensor-side actuator of opposite winding handedness,
    stated as antagonistic TSAs in the abstract
- name: maximum grasping force
  min: 72
  max: 72
  unit: N
  note: source-reported ceiling for the whole gripper; the load a printed TPU or PETG
    finger body must carry without stripping its anchor
- name: grasp force to gripper weight ratio
  min: 13
  max: 13
  unit: x
  note: almost 13 times its own weight; sets the mass budget a printed version inherits
- name: twist pitch of the string pair
  min: null
  max: null
  unit: mm/turn
  note: not in the abstract; the parameter trading stroke against torque and therefore
    finger bending range
- name: input rotation range
  min: null
  max: null
  unit: deg
  note: not in the abstract; governs both contraction and the pre-tension level that
    sets stiffness
- name: finger bending angle range
  min: null
  max: null
  unit: deg
  note: experimentally characterised by the source but values are not in the abstract
- name: opposition score achieved
  min: 6
  max: 6
  unit: Kapandji
  note: thumb-to-index opposition capability; a target for a printed thumb rather
    than a geometric input
- name: grasp taxonomy coverage
  min: 31
  max: 33
  unit: Feix grasps
  note: the geometry set that an antagonistic-pair-per-finger layout has to reproduce
references:
- doi: null
  arxiv: '2207.03603'
  title: Anthropomorphic Twisted String-Actuated Soft Robotic Gripper with Tendon-Based
    Stiffening
  year: 2022
  resolved: true
tags:
- stiffen
- grasp
- wrap
- reach
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: the actuator element is already in the library as blk_twisted_string_tendon_muscle
  and blk_tendril_chirality_transfer_twisted, and the layout duplicates blk_antagonistic_dual_tendon_underactuated.
  What this hit adds is a measured performance envelope for antagonistic twisted-string
  stiffening (72 N at about 13x self weight, 31 of 33 Feix grasps), which is the evidence
  a stiffness-switching brick needs to argue that tendon pre-tension can replace a
  rigid drive train. WEAK EVIDENCE, ABSTRACT ONLY: this hit has no text_file, so nothing
  here comes from the paper body; the abstract never states a fabrication process
  or material, which is why both evidence lists are empty even though the gripper
  is called soft and anthropomorphic and is plausibly additively manufactured - an
  inference I decline to record as evidence. bio_scale_mm [100, 190] mm and print_scale_mm
  [70, 110] mm are my own estimates for an adult-hand finger plus its printed counterpart,
  neither source-reported. Confidence 0.45 reflects that the string actuator (twisted
  filament, rotation input, an anchor surviving cycling) is the hard part in FDM TPU/PETG,
  not the finger geometry. Follow-up should pull the full text for finger material,
  string ply and pitch, and the measured stiffness range.'
provenance:
  query: antagonistic stiffness tendon
  seed: j005
  source: arxiv
  worker: j005
  batch: 3
---

# Antagonistic twisted-string finger pair

Organism: Homo sapiens (the gripper is explicitly inspired by the human hand); the twisted-string actuator is an abstraction of a vertebrate muscle-tendon unit.

Structure. Two twisted-filament actuators of opposite winding handedness mounted across each anthropomorphic finger, one along the flexor side and one along the extensor side, so contracting one bends the finger and contracting both tensions it.

Function. Delivers finger bending and a tunable finger stiffness from the same two strands, which the authors characterise together with bending angle, actuation speed and blocked force, and reports a grasp capability near full coverage of the standard human grasp taxonomy.

Mechanism. Rotating a twisted pair of threads converts rotation into coiling, which shortens the actuator and pulls the tendon, so an antagonistic pair across a finger both positions and pre-tensions it, and raising both shortenings increases the finger's resistance to an external load. That is a tendon-level stiffness switch rather than a material one. The authors note twisted string actuators are common in robotics but rare inside soft robots, and that they answer the low force output, small actuation range and poor compactness of soft actuators.

Scale: organism 100 to 190 mm; proposed brick 70 to 110 mm.

References:
- Anthropomorphic Twisted String-Actuated Soft Robotic Gripper with Tendon-Based Stiffening (2022), arXiv:2207.03603

Notes. OVERLAP: the actuator element is already in the library as blk_twisted_string_tendon_muscle and blk_tendril_chirality_transfer_twisted, and the layout duplicates blk_antagonistic_dual_tendon_underactuated. What this hit adds is a measured performance envelope for antagonistic twisted-string stiffening (72 N at about 13x self weight, 31 of 33 Feix grasps), which is the evidence a stiffness-switching brick needs to argue that tendon pre-tension can replace a rigid drive train. WEAK EVIDENCE, ABSTRACT ONLY: this hit has no text_file, so nothing here comes from the paper body; the abstract never states a fabrication process or material, which is why both evidence lists are empty even though the gripper is called soft and anthropomorphic and is plausibly additively manufactured - an inference I decline to record as evidence. bio_scale_mm [100, 190] mm and print_scale_mm [70, 110] mm are my own estimates for an adult-hand finger plus its printed counterpart, neither source-reported. Confidence 0.45 reflects that the string actuator (twisted filament, rotation input, an anchor surviving cycling) is the hard part in FDM TPU/PETG, not the finger geometry. Follow-up should pull the full text for finger material, string ply and pitch, and the measured stiffness range.
