---
id: blk_tpu_printed_hand_with_ax_12a_joint
name: TPU-printed hand with AX-12A joint servos
organism: Homo sapiens (human hand; the source reconstructs an open-source anatomical
  hand model)
structure: Skeleton and outer shell printed for an anatomically reconstructed hand,
  driven by Dynamixel AX-12A smart servos with MG90S hobby servos as the secondary
  set, wired through a custom ATmega2560 PCB to ROS-level control. The abstract does
  not say whether the servos sit in the joint, the palm or the wrist, nor how the
  horn couples to the printed link.
function: 'In the human hand a soft skin layer over a stiff skeleton gives a conforming
  contact surface while the rigid parts underneath carry joint load. The TPU shell
  keeps that split in the robot: 47 participants rated the TPU build above the PLA
  build for tactile realism, grip satisfaction and perceived responsiveness in handshakes
  and gestures (p < 0.05).'
mechanism: Closed-loop position control at each smart-servo joint gave a consistent
  angular-displacement record over repeated gestures. Compliance at the contact comes
  from local bending of the thin TPU shell rather than from whole-structure deflection,
  so the shell softens the touch without adding work at the joint. The authors attribute
  simpler wiring and better motion precision to the AX-12A/MG90S choice; no stiffness,
  force or geometry number is given.
bio_scale_mm:
- 100.0
- 190.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence:
- Robotic hand prototyped in TPU against a PLA build of the same hand, TPU and PLA
  (materials named and the title says 3D printed; the extrusion process itself is
  not named in the abstract), Choi et al. 2026
other_print_evidence: []
actuation:
- servo
parameters:
- name: servo_model
  min: null
  max: null
  unit: model
  note: Dynamixel AX-12A plus MG90S; neither is in hardware/servos.yaml, which lists
    only XL330-M288, XC330-M288 and XM430-W350
- name: outer_shell_material
  min: null
  max: null
  unit: material
  note: TPU chosen over PLA for compliance and tactile feel; Shore grade not reported,
    so no TPU 95A pairing can be claimed
- name: shell_thickness_mm
  min: null
  max: null
  unit: mm
  note: not reported; this is the one number a printed skin template actually needs
- name: finger_length_mm
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
- name: hand_envelope_mm
  min: 100
  max: 190
  unit: mm
  note: assumed adult human hand envelope of the open-source anatomical model; the
    source gives no dimension
- name: gesture_angular_repeatability
  min: null
  max: null
  unit: deg
  note: reported as consistent angular displacement across repeated gestures, no value
    in the abstract
- name: control_board_volume
  min: null
  max: null
  unit: board
  note: custom ATmega2560 PCB talking to ROS; sets the electronics volume the printed
    palm must enclose
references:
- doi: 10.3390/electronics15020262
  arxiv: null
  title: 'A TPU-Based 3D Printed Robotic Hand: Design and Its Impact on Human–Robot
    Interaction'
  year: 2026
  resolved: true
tags:
- grasp
- conform
- wrap
confidence: 0.6
status: rejected
restricted: false
notes: 'Overlap: the joint-level servo arrangement repeats blk_joint_level_direct_drive_servo_finger
  (bricks.json:2451, already merged into brick dxl_joint) and the soft-shell-over-skeleton
  idea repeats blk_kirigami_stretch_relief_skin_wrap (:2487) and blk_shear_reading_elastomeric_skin_pad
  (:3711). What it adds is printed evidence those cards lack: a hand printed in TPU
  against a PLA twin, and a named servo model, which is batch-02 gap 1 and gap 5 material;
  offered as a merge candidate rather than a new brick. print_scale_mm [60,120] was
  chosen because the transferable unit for this library is one TPU-skinned servo-driven
  finger, not a 180 mm hand; the source reports no finger dimension. bio_scale_mm
  is my anatomical assumption, not a source number. The quantitative result is perceptual
  (47 participants, p < 0.05), not mechanical, so this card carries no force or stiffness
  number. No text_file was supplied for this seed, so the card rests on the abstract
  alone; no embedded instructions found.'
provenance:
  query: Dynamixel AX-12A gripper 3D printed design
  seed: v021
  source: s2
  worker: v021
  batch: 2
---

# TPU-printed hand with AX-12A joint servos

Organism: Homo sapiens (human hand; the source reconstructs an open-source anatomical hand model).

Structure. Skeleton and outer shell printed for an anatomically reconstructed hand, driven by Dynamixel AX-12A smart servos with MG90S hobby servos as the secondary set, wired through a custom ATmega2560 PCB to ROS-level control. The abstract does not say whether the servos sit in the joint, the palm or the wrist, nor how the horn couples to the printed link.

Function. In the human hand a soft skin layer over a stiff skeleton gives a conforming contact surface while the rigid parts underneath carry joint load. The TPU shell keeps that split in the robot: 47 participants rated the TPU build above the PLA build for tactile realism, grip satisfaction and perceived responsiveness in handshakes and gestures (p < 0.05).

Mechanism. Closed-loop position control at each smart-servo joint gave a consistent angular-displacement record over repeated gestures. Compliance at the contact comes from local bending of the thin TPU shell rather than from whole-structure deflection, so the shell softens the touch without adding work at the joint. The authors attribute simpler wiring and better motion precision to the AX-12A/MG90S choice; no stiffness, force or geometry number is given.

Scale: organism 100 to 190 mm; proposed brick 60 to 120 mm.

FDM evidence:
- Robotic hand prototyped in TPU against a PLA build of the same hand, TPU and PLA (materials named and the title says 3D printed; the extrusion process itself is not named in the abstract), Choi et al. 2026

References:
- A TPU-Based 3D Printed Robotic Hand: Design and Its Impact on Human–Robot Interaction (2026), doi:10.3390/electronics15020262

Notes. Overlap: the joint-level servo arrangement repeats blk_joint_level_direct_drive_servo_finger (bricks.json:2451, already merged into brick dxl_joint) and the soft-shell-over-skeleton idea repeats blk_kirigami_stretch_relief_skin_wrap (:2487) and blk_shear_reading_elastomeric_skin_pad (:3711). What it adds is printed evidence those cards lack: a hand printed in TPU against a PLA twin, and a named servo model, which is batch-02 gap 1 and gap 5 material; offered as a merge candidate rather than a new brick. print_scale_mm [60,120] was chosen because the transferable unit for this library is one TPU-skinned servo-driven finger, not a 180 mm hand; the source reports no finger dimension. bio_scale_mm is my anatomical assumption, not a source number. The quantitative result is perceptual (47 participants, p < 0.05), not mechanical, so this card carries no force or stiffness number. No text_file was supplied for this seed, so the card rests on the abstract alone; no embedded instructions found.
