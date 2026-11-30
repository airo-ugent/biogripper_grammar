---
id: blk_torque_sized_two_finger_adaptive_end
name: Torque-sized two-finger adaptive end effector
organism: None (engineered adaptive two-finger end effector; the source makes no biological
  analogy)
structure: A two-finger gripper modelled in Autodesk Inventor and simulated in MATLAB/SimMechanics
  as an arm end effector, driven by a Dynamixel AX-18A smart servo on 12 V. The abstract
  reports no printed body, no linkage geometry and no horn or bracket detail, so the
  servo mount is unspecified.
function: It is sized to hold a range of workpiece responses, with contact friction
  and pressure against different objects explored in simulation rather than measured
  on a bench. Its output is the motor-side envelope (power in and out, torque, speed,
  current, efficiency) that a printed finger and its servo bracket must be dimensioned
  against.
mechanism: Servo torque is traded through the finger mechanism into jaw force, so
  stall torque and no-load speed bound what the gripper can hold and how fast it closes,
  while the printed links carry only the residual. The authors' design rule is to
  swap the servo when a case needs a different specification instead of redesigning
  the mechanism, which is the argument for a brick with a standard servo interface
  and interchangeable fingers.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: servo_model
  min: null
  max: null
  unit: model
  note: Dynamixel AX-18A; not in hardware/servos.yaml, whose nearest listed model
    is xm430_w350 at 4.1 N.m and 12.0 V
- name: stall_torque_nm
  min: 1.8
  max: 1.8
  unit: N.m
  note: quoted for the AX-18A at 12 V in the abstract
- name: no_load_speed_rpm
  min: 97
  max: 97
  unit: rpm
  note: quoted for the AX-18A at 12 V in the abstract
- name: supply_voltage_v
  min: 12
  max: 12
  unit: V
  note: stated in the abstract
- name: finger_count
  min: 2
  max: 2
  unit: count
  note: two-finger gripper
- name: finger_length_mm
  min: null
  max: null
  unit: mm
  note: not reported; the simulation is the only geometry description given
- name: contact_friction_pressure
  min: null
  max: null
  unit: varied
  note: the study simulates several friction and pressure levels against different
    workpiece responses; no values in the abstract
references:
- doi: 10.33021/jmem.v3i1.532
  arxiv: null
  title: PEMODELAN DAN ANALISA STRUKTUR MEKANIKA PADA KONTROL SISTEM ADAPTIF END EFFECTOR
    DENGAN DYNAMIXEL AX-18A MOTOR SERVO
  year: 2019
  resolved: true
tags:
- grasp
- conform
confidence: 0.45
status: rejected
restricted: false
notes: 'Weakest of the three, offered mainly for the servo-sizing numbers, which no
  other card in this seed carries: a 1.8 N.m / 97 rpm / 12 V envelope is what a printed
  finger and its load shoulder must be designed around. No print evidence at all,
  so promotion criterion 1 would rest on the plain mechanical argument that a 60-120
  mm two-finger printed jaw prints fine, not on a built version. Overlap: same servo-at-the-finger-root
  territory as blk_backdrivable_low_ratio_joint_module (bricks.json:591) and blk_joint_level_direct_drive_servo_finger
  (:2451); the abstract never says whether one servo couples both fingers through
  a linkage or each finger has its own, so overlap with blk_single_servo_linkage_coupled_finger
  (:3753) is unresolved. bio_scale_mm [0,0] for want of an organism; print_scale_mm
  [60,120] is my proposal for a cobot two-finger jaw, not a source figure. Source
  is a 2019 Indonesian-journal record read from its English abstract only.'
provenance:
  query: Dynamixel AX-12A gripper 3D printed design
  seed: v021
  source: s2
  worker: v021
  batch: 2
---

# Torque-sized two-finger adaptive end effector

Organism: None (engineered adaptive two-finger end effector; the source makes no biological analogy).

Structure. A two-finger gripper modelled in Autodesk Inventor and simulated in MATLAB/SimMechanics as an arm end effector, driven by a Dynamixel AX-18A smart servo on 12 V. The abstract reports no printed body, no linkage geometry and no horn or bracket detail, so the servo mount is unspecified.

Function. It is sized to hold a range of workpiece responses, with contact friction and pressure against different objects explored in simulation rather than measured on a bench. Its output is the motor-side envelope (power in and out, torque, speed, current, efficiency) that a printed finger and its servo bracket must be dimensioned against.

Mechanism. Servo torque is traded through the finger mechanism into jaw force, so stall torque and no-load speed bound what the gripper can hold and how fast it closes, while the printed links carry only the residual. The authors' design rule is to swap the servo when a case needs a different specification instead of redesigning the mechanism, which is the argument for a brick with a standard servo interface and interchangeable fingers.

Scale: organism 0 to 0 mm; proposed brick 60 to 120 mm.

References:
- PEMODELAN DAN ANALISA STRUKTUR MEKANIKA PADA KONTROL SISTEM ADAPTIF END EFFECTOR DENGAN DYNAMIXEL AX-18A MOTOR SERVO (2019), doi:10.33021/jmem.v3i1.532

Notes. Weakest of the three, offered mainly for the servo-sizing numbers, which no other card in this seed carries: a 1.8 N.m / 97 rpm / 12 V envelope is what a printed finger and its load shoulder must be designed around. No print evidence at all, so promotion criterion 1 would rest on the plain mechanical argument that a 60-120 mm two-finger printed jaw prints fine, not on a built version. Overlap: same servo-at-the-finger-root territory as blk_backdrivable_low_ratio_joint_module (bricks.json:591) and blk_joint_level_direct_drive_servo_finger (:2451); the abstract never says whether one servo couples both fingers through a linkage or each finger has its own, so overlap with blk_single_servo_linkage_coupled_finger (:3753) is unresolved. bio_scale_mm [0,0] for want of an organism; print_scale_mm [60,120] is my proposal for a cobot two-finger jaw, not a source figure. Source is a 2019 Indonesian-journal record read from its English abstract only.
