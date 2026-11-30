---
id: blk_golgi_tendon_organ_current_based_force
name: Golgi tendon organ current-based force read
organism: Vertebrata (skeletal muscle-tendon Golgi tendon organs)
structure: Spindle-shaped capsules of collagenous fascicles strung in series between
  muscle fibres and tendon, with sensory endings wrapped around the fibres, so they
  are loaded by tendon tension itself rather than by a separate sensor. In the gripper
  analogue the capsule is replaced by a gearless motor mounted coaxially inside the
  joint, the printed link being the tendon.
function: It tells the nervous system how hard the muscle is pulling on the tendon,
  so grip load rises the moment an object begins to slip. The robot equivalent detects
  contact onset and load change from motor current alone, with no tactile or force
  sensor in the finger.
mechanism: Torque reaches the joint with no gearbox between, so quadrature current
  maps nearly linearly to joint torque through a motor-specific constant, and feeding
  the controller the change in torque from step to step removes the offset that gravity
  and friction leave behind - the same 'change, not absolute' signal a tendon organ
  encodes. The datasheet constant overestimated the dynamometer-calibrated one by
  38.0% and 7.8% on the two motor sizes, so the constant has to be measured per motor
  type before current can be trusted as force, and the residual scatter was only 0.0023-0.0098
  Nm. A three-finger 9-DoF direct-drive gripper grasped, lifted and held with position
  plus torque-change feedback alone, succeeding on 100% of nine trained objects and
  99% over 21 objects including twelve unseen ones.
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- other
parameters:
- name: gear reduction at the joint
  min: 1
  max: 1
  unit: ratio
  note: motor integrated coaxially with no mechanical transmission (arXiv 2609.29031)
- name: motor diameter (bore to print around)
  min: 46.5
  max: 69
  unit: mm
  note: GL40 KV70 and GL60 KV25
- name: calibrated torque constant
  min: 0.1392
  max: 0.326
  unit: Nm/A
  note: dynamometer-fitted slope; use this, not the datasheet value
- name: datasheet torque overestimate
  min: 7.8
  max: 38.0
  unit: '%'
  note: per motor type, the reason a bench calibration step belongs in the brick's
    assembly
- name: torque-signal noise (regression RMSE)
  min: 0.0023
  max: 0.0098
  unit: Nm
  note: sets the smallest load change the joint can feel through current
- name: observation bandwidth (control rate)
  min: 20
  max: 20
  unit: Hz
  note: policy runs on joint position plus torque difference
- name: unpowered passive stiffness floor
  min: 9.5
  max: 50.1
  unit: N/m
  note: the low friction that makes the current read usable also sets this (arXiv
    2608.09198)
references:
- doi: null
  arxiv: '2609.29031'
  title: Simple Torque-Observation Alignment for Zero-Shot Sim-to-Real Grasping with
    a Direct-Drive Gripper
  year: 2026
  resolved: true
- doi: null
  arxiv: '2608.09198'
  title: Ultra-Low-Impedance Robotic Gripper for High-Bandwidth and Transparent Physical
    Interaction
  year: 2026
  resolved: true
- doi: null
  arxiv: '2004.01269'
  title: Series Elastic Force Control for Soft Robotic Fluid Actuators
  year: 2020
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'This is the design rule for the joint brick rather than a shape: keep the
  printed transmission gearless or near-gearless so the DynamoXel''s own current is
  the force sensor, and read torque change instead of absolute torque. It competes
  directly with the existing pad_pocket brick (Hall taxel pocket) - if a joint brick
  can carry the force read itself, fingertip sensing electronics move out of the tip
  - and overlaps dxl_joint, adding the quantitative side (torque constants, noise
  floor, calibration error) that no other card has. No print evidence at all for this
  one: the source describes commercial motors, drivers and a CAN microcontroller and
  never says how its links were made, so both evidence lists are empty by rule. print_scale_mm
  is the coaxial motor bore plus surrounding link wall, from the 46.5 and 69 mm motor
  diameters. Confidence is mid because the printing part is easy (a bore, printed
  bushings, a tendon-like load path) while the sensing part depends on printed bearing
  friction staying low enough not to swamp a 0.002-0.010 Nm signal - that is the real
  unknown to test. Golgi tendon organ anatomy is my framing from general vertebrate
  physiology; none of the cited sources is a biology paper and none reports biological
  dimensions, so bio_scale_mm is my estimate for a muscle-tendon unit spanning a digit
  joint.'
provenance:
  query: direct drive gripper
  seed: s164
  source: arxiv
  worker: s164
  batch: 1
---

# Golgi tendon organ current-based force read

Organism: Vertebrata (skeletal muscle-tendon Golgi tendon organs).

Structure. Spindle-shaped capsules of collagenous fascicles strung in series between muscle fibres and tendon, with sensory endings wrapped around the fibres, so they are loaded by tendon tension itself rather than by a separate sensor. In the gripper analogue the capsule is replaced by a gearless motor mounted coaxially inside the joint, the printed link being the tendon.

Function. It tells the nervous system how hard the muscle is pulling on the tendon, so grip load rises the moment an object begins to slip. The robot equivalent detects contact onset and load change from motor current alone, with no tactile or force sensor in the finger.

Mechanism. Torque reaches the joint with no gearbox between, so quadrature current maps nearly linearly to joint torque through a motor-specific constant, and feeding the controller the change in torque from step to step removes the offset that gravity and friction leave behind - the same 'change, not absolute' signal a tendon organ encodes. The datasheet constant overestimated the dynamometer-calibrated one by 38.0% and 7.8% on the two motor sizes, so the constant has to be measured per motor type before current can be trusted as force, and the residual scatter was only 0.0023-0.0098 Nm. A three-finger 9-DoF direct-drive gripper grasped, lifted and held with position plus torque-change feedback alone, succeeding on 100% of nine trained objects and 99% over 21 objects including twelve unseen ones.

Scale: organism 30 to 120 mm; proposed brick 40 to 80 mm.

References:
- Simple Torque-Observation Alignment for Zero-Shot Sim-to-Real Grasping with a Direct-Drive Gripper (2026), arXiv:2609.29031
- Ultra-Low-Impedance Robotic Gripper for High-Bandwidth and Transparent Physical Interaction (2026), arXiv:2608.09198
- Series Elastic Force Control for Soft Robotic Fluid Actuators (2020), arXiv:2004.01269

Notes. This is the design rule for the joint brick rather than a shape: keep the printed transmission gearless or near-gearless so the DynamoXel's own current is the force sensor, and read torque change instead of absolute torque. It competes directly with the existing pad_pocket brick (Hall taxel pocket) - if a joint brick can carry the force read itself, fingertip sensing electronics move out of the tip - and overlaps dxl_joint, adding the quantitative side (torque constants, noise floor, calibration error) that no other card has. No print evidence at all for this one: the source describes commercial motors, drivers and a CAN microcontroller and never says how its links were made, so both evidence lists are empty by rule. print_scale_mm is the coaxial motor bore plus surrounding link wall, from the 46.5 and 69 mm motor diameters. Confidence is mid because the printing part is easy (a bore, printed bushings, a tendon-like load path) while the sensing part depends on printed bearing friction staying low enough not to swamp a 0.002-0.010 Nm signal - that is the real unknown to test. Golgi tendon organ anatomy is my framing from general vertebrate physiology; none of the cited sources is a biology paper and none reports biological dimensions, so bio_scale_mm is my estimate for a muscle-tendon unit spanning a digit joint.
