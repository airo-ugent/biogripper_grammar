---
id: blk_coupled_two_axis_thumb_one_servo
name: Coupled two-axis thumb, one servo
organism: 'Homo sapiens (thumb carpometacarpal saddle joint: flexion plus abduction,
  i.e. opposition)'
structure: A thumb root module with two rotational degrees of freedom whose axes are
  mechanically coupled and driven together by a single joint-level servo, in a hand
  whose proximal joints are direct-driven and whose distal joints are tendon-driven.
function: Produces a curved, opposition-like thumb path from one motor instead of
  two, so the thumb can meet any finger for pinch while the whole 16-degree-of-freedom
  hand runs on three Dynamixel XM430-W350-R servos.
mechanism: Coupling the two axes forces the thumb along a prescribed trajectory rather
  than leaving each axis free, which the source presents as more dexterous than a
  conventional underactuated thumb. Splitting the drive between direct drive at the
  joints and tendons further out puts motor torque where contact loads are, and the
  hand reaches a Kapandji score of 9 of 11 with peak contact forces of 19.43 N in
  pinch and 35.24 N in power grasps.
bio_scale_mm:
- 62.8
- 210.0
print_scale_mm:
- 45.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Hand structure printed by Selective Laser Sintering in nylon, with silicone rubber
  moulded parts (Chapman, Dwivedi & Liarokapis 2022)
actuation:
- servo
- tendon
parameters:
- name: hand degrees of freedom
  min: 16
  max: 16
  unit: count
  note: whole hand
- name: actuators
  min: 3
  max: 3
  unit: count
  note: three Dynamixel XM430-W350-R
- name: degrees of freedom per actuator
  min: 5
  max: 6
  unit: ratio
  note: 'derived: 16 over 3'
- name: thumb degrees of freedom
  min: 2
  max: 2
  unit: count
  note: coupled in one mechanism driven together
- name: peak pinch contact force
  min: 19.43
  max: 19.43
  unit: N
  note: measured
- name: peak power-grasp contact force
  min: 35.24
  max: 35.24
  unit: N
  note: measured
- name: Kapandji thumb-opposition score
  min: 9
  max: 11
  unit: score
  note: 9 reached of 11; a pass/fail target for a printed thumb brick
- name: hand mass
  min: 603
  max: 603
  unit: g
  note: reported build cost about 1000 USD
references:
- doi: 10.1109/humanoids53995.2022.10000237
  arxiv: null
  title: 'A Dexterous, Adaptive, Affordable, Humanlike Robot Hand: Towards Prostheses
    with Dexterous Manipulation Capabilities'
  year: 2022
  resolved: true
tags:
- grasp
- capture
confidence: 0.55
status: rejected
restricted: false
notes: 'OVERLAP with blk_coaxial_direct_driven_thumb_cmc (the source brick dxl_wrist
  already cites), blk_saddle_thumb_with_cable_crossed_abduction, blk_primate_mcp_two_axis_differential_joint
  and blk_joint_level_direct_drive_servo_finger (a source of dxl_joint). It adds measured
  numbers those kinematic cards lack: 19.43 N pinch, 35.24 N power, Kapandji 9/11,
  603 g, 3 XM430 driving 16 DoF, plus SLS-nylon and silicone-mould evidence. LOW CONFIDENCE:
  the abstract does not say how the axes are coupled (gears, links or cam), and a
  20-35 N two-axis thumb in PLA or PETG means loaded printed teeth, where FDM usually
  fails; TPU is too soft. bio_scale_mm is NOT from this source, which gives no dimensions;
  I used the anthropomorphic envelope reported by the sister printed hand in the same
  seed (10.3390/robotics10040109). print_scale_mm 45-120 mm is my proposal for a thumb
  module that clears an XM430-class motor and still reaches pinch distance. Abstract
  only, no full text for this hit.'
provenance:
  query: Dynamixel tendon-driven robotic hand
  seed: v042
  source: openalex
  worker: v042
  batch: 2
---

# Coupled two-axis thumb, one servo

Organism: Homo sapiens (thumb carpometacarpal saddle joint: flexion plus abduction, i.e. opposition).

Structure. A thumb root module with two rotational degrees of freedom whose axes are mechanically coupled and driven together by a single joint-level servo, in a hand whose proximal joints are direct-driven and whose distal joints are tendon-driven.

Function. Produces a curved, opposition-like thumb path from one motor instead of two, so the thumb can meet any finger for pinch while the whole 16-degree-of-freedom hand runs on three Dynamixel XM430-W350-R servos.

Mechanism. Coupling the two axes forces the thumb along a prescribed trajectory rather than leaving each axis free, which the source presents as more dexterous than a conventional underactuated thumb. Splitting the drive between direct drive at the joints and tendons further out puts motor torque where contact loads are, and the hand reaches a Kapandji score of 9 of 11 with peak contact forces of 19.43 N in pinch and 35.24 N in power grasps.

Scale: organism 62.8 to 210 mm; proposed brick 45 to 120 mm.

Other print evidence (not FDM):
- Hand structure printed by Selective Laser Sintering in nylon, with silicone rubber moulded parts (Chapman, Dwivedi & Liarokapis 2022)

References:
- A Dexterous, Adaptive, Affordable, Humanlike Robot Hand: Towards Prostheses with Dexterous Manipulation Capabilities (2022), doi:10.1109/humanoids53995.2022.10000237

Notes. OVERLAP with blk_coaxial_direct_driven_thumb_cmc (the source brick dxl_wrist already cites), blk_saddle_thumb_with_cable_crossed_abduction, blk_primate_mcp_two_axis_differential_joint and blk_joint_level_direct_drive_servo_finger (a source of dxl_joint). It adds measured numbers those kinematic cards lack: 19.43 N pinch, 35.24 N power, Kapandji 9/11, 603 g, 3 XM430 driving 16 DoF, plus SLS-nylon and silicone-mould evidence. LOW CONFIDENCE: the abstract does not say how the axes are coupled (gears, links or cam), and a 20-35 N two-axis thumb in PLA or PETG means loaded printed teeth, where FDM usually fails; TPU is too soft. bio_scale_mm is NOT from this source, which gives no dimensions; I used the anthropomorphic envelope reported by the sister printed hand in the same seed (10.3390/robotics10040109). print_scale_mm 45-120 mm is my proposal for a thumb module that clears an XM430-class motor and still reaches pinch distance. Abstract only, no full text for this hit.
