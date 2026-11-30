---
id: blk_single_motor_whole_hand_synergy_cable
name: Single-motor whole-hand synergy cable drive
organism: 'Homo sapiens (hand synergies: principal components of finger joint angles
  during grasp)'
structure: One cable threaded through all five digits and the thumb, joined in the
  palm to a compact power-transmission block that splits the pull between the thumb
  side and the finger side, with an elastic band running the back of the hand to reopen
  it.
function: Turns one actuator's single stroke into the curl-and-spread posture that
  covers most of the grasp repertoire, so the hand is self-contained, light and nearly
  sensor-free while still closing around objects whose shape it does not know.
mechanism: 'Human joint angles are not independent: the first two principal components
  reproduce roughly 80 percent of observed movement, so one prescribed cable pull
  is enough for most grasps. Where the differential splits the pull, a digit blocked
  early takes more of the stroke while the others keep closing, which is what makes
  the grasp adaptive without sensing. The elastic band stores opening energy passively,
  adding compliance for safe contact and returning the fingers without a second motor.'
bio_scale_mm:
- 62.8
- 210.0
print_scale_mm:
- 100.0
- 180.0
fdm_evidence: []
other_print_evidence:
- Single-actuated cable-driven hand with the palm power-transmission block, 3D printed,
  process and material not stated (Nikafrooz & Leonessa 2021)
actuation:
- tendon
- servo
- passive
parameters:
- name: actuators
  min: 1
  max: 1
  unit: count
  note: single actuation source for the whole hand
- name: hand degrees of freedom
  min: 19
  max: 19
  unit: count
  note: matched to the reported human hand count
- name: degrees of freedom per actuator
  min: 19
  max: 19
  unit: ratio
  note: 'derived: 19 over 1'
- name: grasp coverage of the first synergies
  min: 80
  max: 80
  unit: percent
  note: two principal components reproduce up to about 80 percent of hand movements
    in the PCA study the source cites
- name: hand overall length
  min: 210
  max: 210
  unit: mm
  note: palm width 88 mm, thickness 62.8 mm
- name: hand mass
  min: 338
  max: 338
  unit: g
  note: from the same group's cable-driven hand in the slip-detection paper; indicative
    only
- name: finger count
  min: 4
  max: 5
  unit: count
  note: five including the thumb in the source; a two-to-four finger gripper brick
    is a subset of the same route
- name: return element stiffness
  min: null
  max: null
  unit: N/mm
  note: one elastic band runs the back of the hand; stiffness and anchor spacing not
    reported
references:
- doi: 10.3390/robotics10040109
  arxiv: null
  title: A Single-Actuated, Cable-Driven, and Self-Contained Robotic Hand Designed
    for Adaptive Grasps
  year: 2021
  resolved: true
- doi: 10.48550/arxiv.2202.06140
  arxiv: null
  title: Grasp Control of a Cable-Driven Robotic Hand Using a PVDF Slip Detection
    Sensor
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP with blk_whiffletree_tendon_differential, blk_clutch_spool_soft_synergy_drive,
  blk_differential_two_joint_finger_drive, blk_equal_displacement_tendon_coupling_slider,
  blk_human_finger_underactuated_tendon_coupling and brick palm: worth filing because
  it is a fully printed one-actuator / 19-DoF instance with dimensions, i.e. a sizing
  anchor for the palm and route bricks. The transmission internals are Section 3.2,
  which falls outside the 20 000-character text window, so the force-distribution
  behaviour comes from abstract and introduction only and the mechanism type (spring
  equaliser, lever or pulley block) is unidentified. print_scale_mm 100-180 mm exceeds
  the 150 mm single-print comfort band, but the parts that actually print are a palm
  block under 90 mm plus finger segments; confidence 0.65 reflects cable friction
  and derailment risk rather than printability. Source says only ''3D printed'', so
  evidence is under other_print_evidence.'
provenance:
  query: Dynamixel tendon-driven robotic hand
  seed: v042
  source: openalex
  worker: v042
  batch: 2
---

# Single-motor whole-hand synergy cable drive

Organism: Homo sapiens (hand synergies: principal components of finger joint angles during grasp).

Structure. One cable threaded through all five digits and the thumb, joined in the palm to a compact power-transmission block that splits the pull between the thumb side and the finger side, with an elastic band running the back of the hand to reopen it.

Function. Turns one actuator's single stroke into the curl-and-spread posture that covers most of the grasp repertoire, so the hand is self-contained, light and nearly sensor-free while still closing around objects whose shape it does not know.

Mechanism. Human joint angles are not independent: the first two principal components reproduce roughly 80 percent of observed movement, so one prescribed cable pull is enough for most grasps. Where the differential splits the pull, a digit blocked early takes more of the stroke while the others keep closing, which is what makes the grasp adaptive without sensing. The elastic band stores opening energy passively, adding compliance for safe contact and returning the fingers without a second motor.

Scale: organism 62.8 to 210 mm; proposed brick 100 to 180 mm.

Other print evidence (not FDM):
- Single-actuated cable-driven hand with the palm power-transmission block, 3D printed, process and material not stated (Nikafrooz & Leonessa 2021)

References:
- A Single-Actuated, Cable-Driven, and Self-Contained Robotic Hand Designed for Adaptive Grasps (2021), doi:10.3390/robotics10040109
- Grasp Control of a Cable-Driven Robotic Hand Using a PVDF Slip Detection Sensor (2022), doi:10.48550/arxiv.2202.06140

Notes. OVERLAP with blk_whiffletree_tendon_differential, blk_clutch_spool_soft_synergy_drive, blk_differential_two_joint_finger_drive, blk_equal_displacement_tendon_coupling_slider, blk_human_finger_underactuated_tendon_coupling and brick palm: worth filing because it is a fully printed one-actuator / 19-DoF instance with dimensions, i.e. a sizing anchor for the palm and route bricks. The transmission internals are Section 3.2, which falls outside the 20 000-character text window, so the force-distribution behaviour comes from abstract and introduction only and the mechanism type (spring equaliser, lever or pulley block) is unidentified. print_scale_mm 100-180 mm exceeds the 150 mm single-print comfort band, but the parts that actually print are a palm block under 90 mm plus finger segments; confidence 0.65 reflects cable friction and derailment risk rather than printability. Source says only '3D printed', so evidence is under other_print_evidence.
