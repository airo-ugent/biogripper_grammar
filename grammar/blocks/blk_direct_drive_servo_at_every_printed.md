---
id: blk_direct_drive_servo_at_every_printed
name: Direct-drive servo at every printed joint
organism: Vertebrata (muscle acting directly across a limb joint; abstracted, as in
  the existing brick)
structure: 'A printed link chain of base, shoulder, elbow, wrist and gripper where
  each joint is one rotary hobby servo bolted into housings printed on the two links
  it joins, with no belt, tendon or linkage in between. Published PETG sizes: 85 mm
  axis-to-axis links, a shoulder 97 mm above a 115 mm diameter base, jaws 101 mm out
  from the wrist axis.'
function: 'It gives a repeatable commanded angle per joint from a 6 V supply with
  cheap parts: the PETG arm cycled a 100 g block eight times at 7.43 s per transfer
  and lifted 185.5 g maximum at reaches up to 271 mm.'
mechanism: 'Torque is applied at the hinge, so the only lost motion is the servo''s
  internal gear train, and all five sources report stable angular position control
  from an Arduino or Raspberry Pi Pico rather than force control. The named weak points
  are the mounting and the bearing, not the geometry: a mechanical defect in the servo
  plate disturbed the finger''s angular motion on a PLA gripper, and the PETG author
  recommends ball bearings at every joint for the next build, i.e. printed-on-printed
  pivots are the friction and wear element. That author''s second fix, a rubber layer
  on the gripper contact faces, is a friction gap this library answers with a tip
  pad brick rather than with the joint.'
bio_scale_mm:
- 50.0
- 90.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence:
- 5-DOF trainable arm printed with PETG, one servo per joint at 25/25/11/11/1.8 kg-cm;
  process not stated, Hutapea et al. 2024
- 6-DOF manipulator printed in PLA on a high-resolution printer, one servo per joint,
  Arduino Uno; process not stated, Ismael et al. 2024
- Two-finger gripper printed in PLA with two individual servo drives, angular control
  tested against MATLAB; process not stated, Sadun et al. 2019
- 5-DOF arm with parallel-jaw gripper printed in PLA, Raspberry Pi Pico W servo control;
  process not stated, Sharma et al. 2025
- Beach-litter collection arm with four 3D-printed segments, one servo per segment
  and inverse kinematics; material not stated, Baru & Tomazic 2025
actuation:
- servo
parameters:
- name: servo stall torque per joint
  min: 0.18
  max: 2.45
  unit: N.m
  note: converted from the source's 1.8, 11 and 25 kg/cm for gripper, elbow-wrist
    and base-shoulder (x 0.0980665)
- name: joint supply voltage
  min: 4.8
  max: 6.6
  unit: V
  note: working ranges quoted for the SPT5525LV, MG996R and MG90S, each fed from its
    own step-down
- name: stalled joint current
  min: 0.45
  max: 2.2
  unit: A
  note: per joint with the motion held against it; bus drop stayed 0.66 to 3.99%,
    no-load 0.11 to 0.37 A
- name: printed link length axis to axis
  min: 85
  max: 85
  unit: mm
  note: shoulder and elbow links both 85 mm, shoulder sitting 97 mm above the base
- name: joint housing bore
  min: 20
  max: 28.5
  unit: mm
  note: 'my proposal, sized off the servo case width, since a brick''s housing is
    printed around the can: the library holds 20 mm (XL330, XC330) and 28.5 mm (XM430)
    cases in hardware/servos.yaml'
- name: maximum lifted mass
  min: 0.1855
  max: 0.1855
  unit: kg
  note: measured at furthest reach; 100 g was the mass cycled repeatably, and 40 mm
    the maximum grasped object width
references:
- doi: 10.30604/jti.v6i2.278
  arxiv: null
  title: RANCANG BANGUN TRAINABLE ROBOT ARM BERBASIS ARDUINO MEGA 2560 SEBAGAI MEDIA
    PRAKTIKUM DI LABORATORIUM TEKNIK ELEKTRO UNIVERSITAS PEMBANGUNAN PANCABUDI MEDAN
  year: 2024
  resolved: true
- doi: 10.47191/etj/v9i08.18
  arxiv: null
  title: Design and Implementation of a 3D-Printed Robotics Manipulator for Object
    Detection and Grasping
  year: 2024
  resolved: true
- doi: 10.1088/1757-899x/637/1/012001
  arxiv: null
  title: Development of Two-Fingered Underactuated Robot Gripper using 3D Printer
  year: 2019
  resolved: true
- doi: 10.1109/csitss67709.2025.11293987
  arxiv: null
  title: Design and Development of 5 DOF Robotic Arm with Parallel Jaw Gripper
  year: 2025
  resolved: true
- doi: 10.64804/jep2qc29
  arxiv: null
  title: Automated beach cleaning robot
  year: 2025
  resolved: true
tags:
- grasp
- capture
confidence: 0.9
status: rejected
restricted: false
notes: 'OVERLAP: the hobby-servo sibling of brick dxl_joint and of blk_joint_level_direct_drive_servo_finger,
  whose own evidence (D''Claw, VulcanV3, BiDexHand) names no material; contribution
  is a published envelope for exactly this joint (0.18 to 2.45 N.m, 85 mm printed
  links, 40 mm grasp width, 185.5 g lift, 0.45 to 2.2 A stalled) plus two named wear
  points, the servo mounting plate and dry printed pivots. That torque band brackets
  the library''s own XL330 (0.52 N.m) and XM430-W350 (4.1 N.m) in hardware/servos.yaml.
  Five sources on one card because they are one mechanism. None reports print process,
  layer orientation or infill, so all sit in other_print_evidence and nothing here
  constrains a printed hinge directly. Sadun 2019 is titled underactuated yet its
  abstract describes two individual servo motors driving the fingers, so it belongs
  here rather than with the tendon cards. Ismael 2024 states its design came from
  a public shared model and is not unique; Baru 2025 names no material at all, so
  capture is tagged only because that arm picks litter.'
provenance:
  query: robot gripper cleaning wiping servo 3D printed
  seed: v028
  source: s2
  worker: v028
  batch: 2
---

# Direct-drive servo at every printed joint

Organism: Vertebrata (muscle acting directly across a limb joint; abstracted, as in the existing brick).

Structure. A printed link chain of base, shoulder, elbow, wrist and gripper where each joint is one rotary hobby servo bolted into housings printed on the two links it joins, with no belt, tendon or linkage in between. Published PETG sizes: 85 mm axis-to-axis links, a shoulder 97 mm above a 115 mm diameter base, jaws 101 mm out from the wrist axis.

Function. It gives a repeatable commanded angle per joint from a 6 V supply with cheap parts: the PETG arm cycled a 100 g block eight times at 7.43 s per transfer and lifted 185.5 g maximum at reaches up to 271 mm.

Mechanism. Torque is applied at the hinge, so the only lost motion is the servo's internal gear train, and all five sources report stable angular position control from an Arduino or Raspberry Pi Pico rather than force control. The named weak points are the mounting and the bearing, not the geometry: a mechanical defect in the servo plate disturbed the finger's angular motion on a PLA gripper, and the PETG author recommends ball bearings at every joint for the next build, i.e. printed-on-printed pivots are the friction and wear element. That author's second fix, a rubber layer on the gripper contact faces, is a friction gap this library answers with a tip pad brick rather than with the joint.

Scale: organism 50 to 90 mm; proposed brick 25 to 90 mm.

Other print evidence (not FDM):
- 5-DOF trainable arm printed with PETG, one servo per joint at 25/25/11/11/1.8 kg-cm; process not stated, Hutapea et al. 2024
- 6-DOF manipulator printed in PLA on a high-resolution printer, one servo per joint, Arduino Uno; process not stated, Ismael et al. 2024
- Two-finger gripper printed in PLA with two individual servo drives, angular control tested against MATLAB; process not stated, Sadun et al. 2019
- 5-DOF arm with parallel-jaw gripper printed in PLA, Raspberry Pi Pico W servo control; process not stated, Sharma et al. 2025
- Beach-litter collection arm with four 3D-printed segments, one servo per segment and inverse kinematics; material not stated, Baru & Tomazic 2025

References:
- RANCANG BANGUN TRAINABLE ROBOT ARM BERBASIS ARDUINO MEGA 2560 SEBAGAI MEDIA PRAKTIKUM DI LABORATORIUM TEKNIK ELEKTRO UNIVERSITAS PEMBANGUNAN PANCABUDI MEDAN (2024), doi:10.30604/jti.v6i2.278
- Design and Implementation of a 3D-Printed Robotics Manipulator for Object Detection and Grasping (2024), doi:10.47191/etj/v9i08.18
- Development of Two-Fingered Underactuated Robot Gripper using 3D Printer (2019), doi:10.1088/1757-899x/637/1/012001
- Design and Development of 5 DOF Robotic Arm with Parallel Jaw Gripper (2025), doi:10.1109/csitss67709.2025.11293987
- Automated beach cleaning robot (2025), doi:10.64804/jep2qc29

Notes. OVERLAP: the hobby-servo sibling of brick dxl_joint and of blk_joint_level_direct_drive_servo_finger, whose own evidence (D'Claw, VulcanV3, BiDexHand) names no material; contribution is a published envelope for exactly this joint (0.18 to 2.45 N.m, 85 mm printed links, 40 mm grasp width, 185.5 g lift, 0.45 to 2.2 A stalled) plus two named wear points, the servo mounting plate and dry printed pivots. That torque band brackets the library's own XL330 (0.52 N.m) and XM430-W350 (4.1 N.m) in hardware/servos.yaml. Five sources on one card because they are one mechanism. None reports print process, layer orientation or infill, so all sit in other_print_evidence and nothing here constrains a printed hinge directly. Sadun 2019 is titled underactuated yet its abstract describes two individual servo motors driving the fingers, so it belongs here rather than with the tendon cards. Ismael 2024 states its design came from a public shared model and is not unique; Baru 2025 names no material at all, so capture is tagged only because that arm picks litter.
