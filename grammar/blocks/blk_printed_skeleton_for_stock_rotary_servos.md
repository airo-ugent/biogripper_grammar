---
id: blk_printed_skeleton_for_stock_rotary_servos
name: Printed skeleton for stock rotary servos
organism: None surveyed (printed link, gear-train and servo-housing skeletons built
  around off-the-shelf rotary actuators; the anthropomorphic human arm-hand is the
  implicit template, not a claimed biological mechanism)
structure: 'Four sources print the entire mechanical skeleton around stock rotary
  actuators: a three-finger gripper of minimal printed parts with an underactuated
  gear-train finger and one off-the-shelf servo per finger (Telegenov 2015); a PLA
  educational manipulator with servo motors and an Arduino joystick controller (Terziyski
  2025); the life-scale Reachy arm, seven joints shoulder to wrist on printed structure
  with off-the-shelf actuators (Mick 2019); and the entirely 3D-printed child-sized
  igus humanoid (Allgeuer 2018).'
function: For the robot these printed skeletons convert a small set of purchased rotary
  servos into a complete backdrivable hand or arm that is cheap to rebuild when a
  link breaks, and open to modification as an education and research platform.
mechanism: Servos mount directly into printed housings at joint level, and printed
  gears or linkages between joints implement the underactuation, so one actuator drives
  several finger joints in a fixed adaptive coupling; curved printed surfaces and
  press or push fits replace machined pins and fasteners wherever possible.
bio_scale_mm:
- 50.0
- 150.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence:
- MK2 educational manipulator structure, PLA with servo motors, Terziyski 2025
other_print_evidence:
- Three-finger gripper components, 3-D printed, process unstated, Telegenov 2015
- Reachy life-scale arm structure, 3D printed, process unstated, Mick 2019
- igus Humanoid Open Platform structure (90 cm), entirely 3D printed, process unstated,
  Allgeuer 2018
actuation:
- servo
parameters:
- name: gripper fingers
  min: 3
  max: 3
  unit: count
  note: Telegenov platform; one off-the-shelf servo actuator discussed per finger
- name: arm joints (shoulder to wrist)
  min: 7
  max: 7
  unit: count
  note: Reachy, for context on scaling a joint-module brick up a limb
- name: robot height
  min: 900
  max: 900
  unit: mm
  note: igus humanoid, the largest printed device in this set
- name: servo model / torque
  min: null
  max: null
  unit: N m
  note: these four abstracts do not name servo models; the only explicit Dynamixel
    data in the seed set is XL430 1.4 N m versus XM430 4.1 N m (InstaGrasp, cited
    on the tendon card)
references:
- doi: 10.1109/access.2015.2433937
  arxiv: null
  title: A Low-Cost Open-Source 3-D-Printed Three-Finger Gripper Platform for Research
    and Educational Purposes
  year: 2015
  resolved: true
- doi: 10.3390/engproc2025104002
  arxiv: null
  title: An Embedded Control System for a 3D-Printed Robot for Training
  year: 2025
  resolved: true
- doi: 10.3389/fnbot.2019.00065
  arxiv: null
  title: Reachy, a 3D-Printed Human-Like Robotic Arm as a Testbed for Human-Robot
    Control Strategies
  year: 2019
  resolved: true
- doi: 10.48550/arxiv.1809.10701
  arxiv: null
  title: Child-sized 3D Printed igus Humanoid Open Platform
  year: 2018
  resolved: true
tags:
- grasp
- reach
confidence: 0.7
status: rejected
restricted: false
notes: This is the seed's literal theme (servo-integrated printed hands) and it overlaps
  the dxl_joint and dxl_wrist bricks plus blk_joint_level_direct_drive_servo_finger,
  blk_single_servo_linkage_coupled_finger and blk_joint_cartridge_with_band_and_encoder;
  its value is the evidence chain that printed skeletons around stock servos are routine
  at gripper-to-torso scale, which bounds a joint-module template. Abstract-level
  sources only, and none of the four gives joint dimensions, so bio_scale_mm and print_scale_mm
  are my proposed cobot gripper joint-module span (about 60 to 150 mm), not source
  measurements; confidence is for printability of the concept, not of stated numbers.
  Only the MK2 abstract says filament (PLA), so the other three sit in other_print_evidence.
provenance:
  query: Dynamixel 3D printed gripper
  seed: v041
  source: openalex
  worker: v041
  batch: 2
---

# Printed skeleton for stock rotary servos

Organism: None surveyed (printed link, gear-train and servo-housing skeletons built around off-the-shelf rotary actuators; the anthropomorphic human arm-hand is the implicit template, not a claimed biological mechanism).

Structure. Four sources print the entire mechanical skeleton around stock rotary actuators: a three-finger gripper of minimal printed parts with an underactuated gear-train finger and one off-the-shelf servo per finger (Telegenov 2015); a PLA educational manipulator with servo motors and an Arduino joystick controller (Terziyski 2025); the life-scale Reachy arm, seven joints shoulder to wrist on printed structure with off-the-shelf actuators (Mick 2019); and the entirely 3D-printed child-sized igus humanoid (Allgeuer 2018).

Function. For the robot these printed skeletons convert a small set of purchased rotary servos into a complete backdrivable hand or arm that is cheap to rebuild when a link breaks, and open to modification as an education and research platform.

Mechanism. Servos mount directly into printed housings at joint level, and printed gears or linkages between joints implement the underactuation, so one actuator drives several finger joints in a fixed adaptive coupling; curved printed surfaces and press or push fits replace machined pins and fasteners wherever possible.

Scale: organism 50 to 150 mm; proposed brick 60 to 150 mm.

FDM evidence:
- MK2 educational manipulator structure, PLA with servo motors, Terziyski 2025

Other print evidence (not FDM):
- Three-finger gripper components, 3-D printed, process unstated, Telegenov 2015
- Reachy life-scale arm structure, 3D printed, process unstated, Mick 2019
- igus Humanoid Open Platform structure (90 cm), entirely 3D printed, process unstated, Allgeuer 2018

References:
- A Low-Cost Open-Source 3-D-Printed Three-Finger Gripper Platform for Research and Educational Purposes (2015), doi:10.1109/access.2015.2433937
- An Embedded Control System for a 3D-Printed Robot for Training (2025), doi:10.3390/engproc2025104002
- Reachy, a 3D-Printed Human-Like Robotic Arm as a Testbed for Human-Robot Control Strategies (2019), doi:10.3389/fnbot.2019.00065
- Child-sized 3D Printed igus Humanoid Open Platform (2018), doi:10.48550/arxiv.1809.10701

Notes. This is the seed's literal theme (servo-integrated printed hands) and it overlaps the dxl_joint and dxl_wrist bricks plus blk_joint_level_direct_drive_servo_finger, blk_single_servo_linkage_coupled_finger and blk_joint_cartridge_with_band_and_encoder; its value is the evidence chain that printed skeletons around stock servos are routine at gripper-to-torso scale, which bounds a joint-module template. Abstract-level sources only, and none of the four gives joint dimensions, so bio_scale_mm and print_scale_mm are my proposed cobot gripper joint-module span (about 60 to 150 mm), not source measurements; confidence is for printability of the concept, not of stated numbers. Only the MK2 abstract says filament (PLA), so the other three sit in other_print_evidence.
