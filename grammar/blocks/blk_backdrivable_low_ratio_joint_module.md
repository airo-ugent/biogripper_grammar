---
id: blk_backdrivable_low_ratio_joint_module
name: Backdrivable low-ratio joint module
organism: Vertebrata synovial hinge joint with antagonistic muscle (abstracted)
structure: 'A disc-shaped module: brushless motor, one low-ratio 6:1 gear stage, integrated
  driver, and a polarised magnet on the shaft read by a magnetic encoder. The two
  sizes reported are 120 mm outer diameter by 44 mm thick and 101 mm by 36 mm, both
  in the MIT Mini Cheetah actuator lineage.'
function: A biological hinge joint yields when the environment loads it and the animal
  reads that load from muscle feedback; this module does the same for a robot joint,
  inferring contact torque from motor current and surviving impacts. It is what lets
  a gripper finger press an unknown surface safely and vary its impedance on command.
mechanism: 'Small reduction with low-friction, backdrivable gearing keeps reflected
  inertia low, so an external torque turns the output and shows up as phase current.
  That current closes an inner torque loop under an outer impedance loop modelling
  a virtual spring, giving force control with no force sensor. Measured on a compact
  two-axis version: 3.75 Nm rated against 0.33 Nm backdrive torque and 10.15 Hz torque
  bandwidth; the low-ratio modules reach 34 and 72 Nm peak.'
bio_scale_mm:
- 101.0
- 120.0
print_scale_mm:
- 25.0
- 55.0
fdm_evidence: []
other_print_evidence:
- Finger links and joint housings of a quasi-direct-drive hand, majority 3D printed,
  process and filament unstated, Best & Fakhari 2024 (arXiv:2405.18730)
actuation:
- servo
- passive
parameters:
- name: joint_gear_ratio
  min: 2.57
  max: 9
  unit: :1
  note: 'one low stage: 2.57:1 belt, 4:1 and 9:1 in cited prior hands, 6:1 modules'
- name: qdd_reduction_ceiling_ratio
  min: 10
  max: 10
  unit: :1
  note: above this the joint is no longer torque-readable by current
- name: module_od_mm
  min: 101
  max: 120
  unit: mm
  note: reported modules; printed brick scales to the XL330/XC330 body 20 x 34 x 26
    mm or XM430 28.5 x 46.5 x 34 mm
- name: module_thickness_mm
  min: 36
  max: 44
  unit: mm
  note: axial budget for a joint brick
- name: rated_torque_nm
  min: 3.75
  max: 72
  unit: N*m
  note: 3.75 Nm wrist to 34 and 72 Nm peak modules
- name: backdrive_torque_nm
  min: 0.33
  max: 1
  unit: N*m
  note: 0.33 +/- 0.06 Nm measured; printed PETG/PLA gear trains sit higher, main risk
- name: torque_bandwidth_hz
  min: 5
  max: 10.15
  unit: Hz
  note: 10.15 +/- 1.34 Hz reported
- name: range_of_motion_deg
  min: 80
  max: 80
  unit: deg
  note: +/- 40 deg per axis reported; dxl_joint allows 30-180 deg
references:
- doi: null
  arxiv: '2208.04487'
  title: Fast Reflexive Grasping with a Proprioceptive Teleoperation Platform
  year: 2022
  resolved: true
- doi: null
  arxiv: '2507.01008'
  title: 'DexWrist: A Robotic Wrist for Constrained and Dynamic Manipulation'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2405.18730'
  title: Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robotic Hand
  year: 2024
  resolved: true
tags:
- grasp
- stiffen
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Second candidate for dxl_joint. The mechanism is engineered; the biology is
  the joint abstraction (yields under load, senses its own load), same style as blk_beaded_string''s
  abstracted spine. bio_scale_mm carries reported module outer diameters, no anatomical
  sizes exist in these hits. SaLoutos Table I lost its unit column in extraction (mass
  1170/620, speed 39.0/48.0, rotor inertia 5e-5/3e-5), so those values are kept out
  of parameters. Promotion rests on a mechanical argument, not printed proof: a printed
  PETG/PLA pulley with an off-the-shelf belt reproduces the low-ratio stage, and a
  backdrive-torque coupon is the experiment to run.'
provenance:
  query: quasi-direct drive gripper
  seed: s172
  source: arxiv
  worker: s172
  batch: 1
---

# Backdrivable low-ratio joint module

Organism: Vertebrata synovial hinge joint with antagonistic muscle (abstracted).

Structure. A disc-shaped module: brushless motor, one low-ratio 6:1 gear stage, integrated driver, and a polarised magnet on the shaft read by a magnetic encoder. The two sizes reported are 120 mm outer diameter by 44 mm thick and 101 mm by 36 mm, both in the MIT Mini Cheetah actuator lineage.

Function. A biological hinge joint yields when the environment loads it and the animal reads that load from muscle feedback; this module does the same for a robot joint, inferring contact torque from motor current and surviving impacts. It is what lets a gripper finger press an unknown surface safely and vary its impedance on command.

Mechanism. Small reduction with low-friction, backdrivable gearing keeps reflected inertia low, so an external torque turns the output and shows up as phase current. That current closes an inner torque loop under an outer impedance loop modelling a virtual spring, giving force control with no force sensor. Measured on a compact two-axis version: 3.75 Nm rated against 0.33 Nm backdrive torque and 10.15 Hz torque bandwidth; the low-ratio modules reach 34 and 72 Nm peak.

Scale: organism 101 to 120 mm; proposed brick 25 to 55 mm.

Other print evidence (not FDM):
- Finger links and joint housings of a quasi-direct-drive hand, majority 3D printed, process and filament unstated, Best & Fakhari 2024 (arXiv:2405.18730)

References:
- Fast Reflexive Grasping with a Proprioceptive Teleoperation Platform (2022), arXiv:2208.04487
- DexWrist: A Robotic Wrist for Constrained and Dynamic Manipulation (2025), arXiv:2507.01008
- Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robotic Hand (2024), arXiv:2405.18730

Notes. Second candidate for dxl_joint. The mechanism is engineered; the biology is the joint abstraction (yields under load, senses its own load), same style as blk_beaded_string's abstracted spine. bio_scale_mm carries reported module outer diameters, no anatomical sizes exist in these hits. SaLoutos Table I lost its unit column in extraction (mass 1170/620, speed 39.0/48.0, rotor inertia 5e-5/3e-5), so those values are kept out of parameters. Promotion rests on a mechanical argument, not printed proof: a printed PETG/PLA pulley with an off-the-shelf belt reproduces the low-ratio stage, and a backdrive-torque coupon is the experiment to run.
