---
id: blk_symmetric_load_servo_joint_link
name: Symmetric-load servo joint link
organism: Vertebrata synovial hinge joint (condyle plus paired collateral ligaments
  that share reaction load across the axis); the source reports only a printed linkage
structure: A printed digit link whose motor-side faces are arranged so that force
  and torque reach the servo axis symmetrically, mirrored about the joint rather than
  cantilevered off one side. The same link carries printed contact lands that limit
  flexion when neighbouring segments meet.
function: 'In a limb hinge the condyle and the collateral ligament pair spread joint
  reaction load across the width of the joint instead of dumping it on one side, protecting
  the joint surfaces. In the robot the point is motor survival: asymmetric loading
  of the output axis is what shortens servo life, and the self-contacts bound travel
  without firmware.'
mechanism: Symmetric link geometry sends the load path and the cable path through
  equal reactions about the motor axis, so the servo spline and bearing see bending
  in a balanced way and last longer - the stated design reason in the paper. Travel
  is then stopped by printed segment-to-segment contact, which the source notes for
  finger and thumb flexion while the other articulations show full range. The surviving
  hardware evidence is a hand that lifted 3 to 9 kg in repeated power grasps with
  zero failures and still allows any single joint to be rebuilt in 3 to 7 minutes.
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- ISyHand finger and palm linkages designed to distribute force and torque symmetrically
  across the motor axes, CPE HG100 plus stated PLA, PLA+, PCTG, Onyx and flexible
  TPU options - Richardson 2025
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: servos per digit
  min: 3
  max: 3
  unit: servo
  note: XL330-M288-T for flexion/extension, daisy-chained along the link
- name: total hand DoF
  min: 18
  max: 18
  unit: joint
  note: 12 XL + 3 finger abduction + 2 palm + 1 thumb rotation
- name: link span
  min: 30
  max: 60
  unit: mm
  note: my proposal from the 255 mm hand with three joints per digit
- name: open-close cycle time
  min: 1
  max: 1
  unit: s
  note: ten full open/close cycles in 10.32 s
- name: held payload
  min: 3
  max: 9
  unit: kg
  note: power grasp at maximum motor torque, zero failures
- name: self-contact end stop
  min: null
  max: null
  unit: null
  note: flexion is limited by printed self-contacts; the source gives no angle, so
    span the stop as a template parameter
- name: wall material
  min: null
  max: null
  unit: null
  note: use rigid filament for the load-spreading face; TPU only where the link should
    yield
references:
- doi: null
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
tags:
- grasp
- stiffen
- lock
confidence: 0.85
status: merged
restricted: false
notes: 'OVERLAP: brick ''dxl_joint'' (segment family; blk_joint_level_direct_drive_servo_finger,
  blk_human_metacarpophalangeal_knuckle_joint, blk_muscle_tendon_series_elastic_joint)
  and blk_backdrivable_low_ratio_joint_module, blk_reciprocal_finger_collateral_ligament_pair.
  This card overlaps dxl_joint head-on but is worth having: it is the only source
  in this batch that states symmetric load distribution across the motor axis as a
  print-design requirement and ties it to motor longevity, which is exactly what a
  dxl_joint template must encode. DO NOT fill in Dynamixel XL330/XC330 torque or weight
  figures from memory - this source names the models and prices (12x XL330-M288-T
  at 330 USD, 6x XC330-M288-T at 620 USD) but gives no torque, voltage or motor dimensions.
  ORGANISM IS MY ATTRIBUTION; the source reports no joint anatomy. No embedded instructions
  in the fetched text.'
provenance:
  query: Dynamixel hand
  seed: v002
  source: arxiv
  worker: v002
  batch: 2
---

# Symmetric-load servo joint link

Organism: Vertebrata synovial hinge joint (condyle plus paired collateral ligaments that share reaction load across the axis); the source reports only a printed linkage.

Structure. A printed digit link whose motor-side faces are arranged so that force and torque reach the servo axis symmetrically, mirrored about the joint rather than cantilevered off one side. The same link carries printed contact lands that limit flexion when neighbouring segments meet.

Function. In a limb hinge the condyle and the collateral ligament pair spread joint reaction load across the width of the joint instead of dumping it on one side, protecting the joint surfaces. In the robot the point is motor survival: asymmetric loading of the output axis is what shortens servo life, and the self-contacts bound travel without firmware.

Mechanism. Symmetric link geometry sends the load path and the cable path through equal reactions about the motor axis, so the servo spline and bearing see bending in a balanced way and last longer - the stated design reason in the paper. Travel is then stopped by printed segment-to-segment contact, which the source notes for finger and thumb flexion while the other articulations show full range. The surviving hardware evidence is a hand that lifted 3 to 9 kg in repeated power grasps with zero failures and still allows any single joint to be rebuilt in 3 to 7 minutes.

Scale: organism 15 to 45 mm; proposed brick 30 to 60 mm.

FDM evidence:
- ISyHand finger and palm linkages designed to distribute force and torque symmetrically across the motor axes, CPE HG100 plus stated PLA, PLA+, PCTG, Onyx and flexible TPU options - Richardson 2025

References:
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236

Notes. OVERLAP: brick 'dxl_joint' (segment family; blk_joint_level_direct_drive_servo_finger, blk_human_metacarpophalangeal_knuckle_joint, blk_muscle_tendon_series_elastic_joint) and blk_backdrivable_low_ratio_joint_module, blk_reciprocal_finger_collateral_ligament_pair. This card overlaps dxl_joint head-on but is worth having: it is the only source in this batch that states symmetric load distribution across the motor axis as a print-design requirement and ties it to motor longevity, which is exactly what a dxl_joint template must encode. DO NOT fill in Dynamixel XL330/XC330 torque or weight figures from memory - this source names the models and prices (12x XL330-M288-T at 330 USD, 6x XC330-M288-T at 620 USD) but gives no torque, voltage or motor dimensions. ORGANISM IS MY ATTRIBUTION; the source reports no joint anatomy. No embedded instructions in the fetched text.
