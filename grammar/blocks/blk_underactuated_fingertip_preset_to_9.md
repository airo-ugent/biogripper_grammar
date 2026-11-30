---
id: blk_underactuated_fingertip_preset_to_9
name: Underactuated fingertip preset to -9 degrees
organism: Homo sapiens (finger with DIP, PIP, MPP joints; the source states the hand
  'mimics the human hand's anatomy')
structure: Two motor-tendon units in a shared bracket flex the proximal joints of
  a finger, and an underactuated linkage carries the distal joint along with them;
  the distal joint naturally rests at -9 degrees, and the distal phalanx carries a
  nail structure for fine work. All four fingers use this one module, and the thumb
  repeats the same skeleton with its own joint layout.
function: 'Cuts the actuator count while keeping a three-joint curl: 12 motors give
  19 DoFs (12 active, 7 passive) in a 1 kg hand with single-finger load above 10 N,
  reported to execute 33 GRASP taxonomy motions. The pre-flexed tip puts the pulp
  on the object before the finger looks closed.'
mechanism: Tendon travel is divided between the coupled joints by the linkage, so
  the tip lags the proximal joint and the finger wraps whatever it meets instead of
  squashing it. The fixed -9 degree rest angle biases the tip toward the palm, which
  the source says improves fingertip coordination, and the nail plate behind the pulp
  gives a rigid back for pinch.
bio_scale_mm:
- 15.0
- 100.0
print_scale_mm:
- 45.0
- 95.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: DIP rest angle
  min: -9
  max: -9
  unit: deg
  note: same value for thumb and four fingers; negative is pre-flexed toward the palm
- name: tendon units per finger
  min: 2
  max: 3
  unit: count
  note: two drive three joints in the four-finger module, three drive four joints
    in the thumb module
- name: active / passive DoFs
  min: 12
  max: 19
  unit: count
  note: 12 active plus 7 passive equals 19 total
- name: single-finger load
  min: 10
  max: 50
  unit: N
  note: above 10 N reported in the abstract; table lists 50 N for the manipulation
    fingers and 10 N for the grasping fingers
- name: joint speed
  min: 200
  max: 200
  unit: deg/s
  note: from the source parameter table
- name: fingertip repeatability
  min: 0.001
  max: 0.001
  unit: m
  note: 1 mm; absolute positioning error 0.002 m
- name: hand envelope
  min: 56.5
  max: 296.2
  unit: mm
  note: 296.2 x 113.2 x 56.5 mm overall, 1 kg
- name: nail back plate
  min: null
  max: null
  unit: null
  note: present on the distal phalanx for precision tasks; dimensions not reported
references:
- doi: null
  arxiv: '2511.03481'
  title: Development of the Bioinspired Tendon-Driven DexHand 021 with Proprioceptive
    Compliance Control
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: a variant of blk_single_servo_linkage_coupled_finger, blk_interphalangeal_tendon_coupled_hinge
  and blk_flexor_tenodesis_joint_coupling, and the nail plate repeats the tip_nail_scoop
  family; its value is the -9 degree preset and the two-tendons-for-three-joints budget
  that batch 1 cards did not carry. Nothing printed: DexHand 021 brackets are machined
  plastic and its core parts machined copper or aluminium, so both evidence lists
  are empty and the printability claim rests on a mechanical argument (a printed linkage
  with a fixed stop at the tip joint). bio_scale_mm is my estimate of human distal-phalanx
  to whole-finger size; the source reports only the robot. Units: the arXiv HTML of
  this paper strips most units from body text, so every figure above is taken from
  the abstract or from table rows where the unit survives; ''about 6 W per muscle
  unit'' and ''24 x 58 x 8 mm driver'' are the two cases where I inferred the unit
  from context.'
provenance:
  query: DexHand
  seed: v014
  source: arxiv
  worker: v014
  batch: 2
---

# Underactuated fingertip preset to -9 degrees

Organism: Homo sapiens (finger with DIP, PIP, MPP joints; the source states the hand 'mimics the human hand's anatomy').

Structure. Two motor-tendon units in a shared bracket flex the proximal joints of a finger, and an underactuated linkage carries the distal joint along with them; the distal joint naturally rests at -9 degrees, and the distal phalanx carries a nail structure for fine work. All four fingers use this one module, and the thumb repeats the same skeleton with its own joint layout.

Function. Cuts the actuator count while keeping a three-joint curl: 12 motors give 19 DoFs (12 active, 7 passive) in a 1 kg hand with single-finger load above 10 N, reported to execute 33 GRASP taxonomy motions. The pre-flexed tip puts the pulp on the object before the finger looks closed.

Mechanism. Tendon travel is divided between the coupled joints by the linkage, so the tip lags the proximal joint and the finger wraps whatever it meets instead of squashing it. The fixed -9 degree rest angle biases the tip toward the palm, which the source says improves fingertip coordination, and the nail plate behind the pulp gives a rigid back for pinch.

Scale: organism 15 to 100 mm; proposed brick 45 to 95 mm.

References:
- Development of the Bioinspired Tendon-Driven DexHand 021 with Proprioceptive Compliance Control (2025), arXiv:2511.03481

Notes. Overlap: a variant of blk_single_servo_linkage_coupled_finger, blk_interphalangeal_tendon_coupled_hinge and blk_flexor_tenodesis_joint_coupling, and the nail plate repeats the tip_nail_scoop family; its value is the -9 degree preset and the two-tendons-for-three-joints budget that batch 1 cards did not carry. Nothing printed: DexHand 021 brackets are machined plastic and its core parts machined copper or aluminium, so both evidence lists are empty and the printability claim rests on a mechanical argument (a printed linkage with a fixed stop at the tip joint). bio_scale_mm is my estimate of human distal-phalanx to whole-finger size; the source reports only the robot. Units: the arXiv HTML of this paper strips most units from body text, so every figure above is taken from the abstract or from table rows where the unit survives; 'about 6 W per muscle unit' and '24 x 58 x 8 mm driver' are the two cases where I inferred the unit from context.
