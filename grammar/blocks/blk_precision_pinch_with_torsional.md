---
id: blk_precision_pinch_with_torsional
name: Precision pinch with torsional detachment
organism: Homo sapiens (opposed thumb and index finger)
structure: Two opposed, pulp-faced digits clamp a small object between them, and the
  digit group rotates about an axis through the contact line by wrist and forearm
  action. The object in the source is a 30 mm cherry tomato on a 43.5 mm pedicel,
  which acts as the torsion element.
function: Detaches a stalked fruit with far less axial pull than a straight rip, and
  does so without displacing neighbouring fruit on the same truss.
mechanism: Normal grip force fixes the fruit so the applied torque is reacted at the
  stalk instead of sliding the jaws; torsion about the stalk axis then fails the pedicel,
  and a small lateral pull finishes the separation. Pure axial pulling alone was insufficient
  in the human measurements, so the twist is the load-bearing step. A servo gripper
  reproduces it as a current-limited grip followed by a commanded 45 degree rotation
  about the grip axis, which means the roll axis must be co-axial with the jaw closure
  axis.
bio_scale_mm:
- 25.0
- 45.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence:
- Two-jaw gripper with PLA body and TPU 95A FinRay fingertips executing the grip-twist-pull
  cycle, Bhourji et al. 2026
other_print_evidence: []
actuation:
- servo
parameters:
- name: twist angle about stalk axis
  min: 45
  max: 45
  unit: deg
  note: wrist twist commanded by the gripper after the grip phase
- name: detachment torque
  min: 17.1
  max: 21.3
  unit: N mm
  note: 19.20 +/- 2.10 N mm dominant torque about the pedicel axis, with minimal truss
    disturbance
- name: stalk length spanned
  min: 37
  max: 50
  unit: mm
  note: pedicel length 43.52 +/- 6.44 mm, the range the twist axis must clear
- name: gape on handled object
  min: 29
  max: 32
  unit: mm
  note: fruit diameter 30.25 +/- 1.30 mm; also the lever arm converting jaw force
    to stalk torque
references:
- doi: null
  arxiv: '2610.18160'
  title: Force Sensor-Based Picking Pattern Analysis and Two-Jaw Gripper Design for
    Cherry Tomato Robotic Harvesting in Greenhouse
  year: 2026
  resolved: true
tags:
- grasp
- capture
- lock
confidence: 0.62
status: verified
restricted: false
notes: 'OVERLAP: the printable joint is brick dxl_wrist (pending_drawing, biology
  seahorse tail base and vertebrate wrist, source blk_coaxial_direct_driven_thumb_cmc)
  and cards blk_thumb_saddle_cmc_opposition_joint (finger_root) and blk_roll_and_glide_carpal_wrist_axis.
  Contribution is a torque budget for a servo-driven twist DOF measured from human
  picking, which is what a wrist brick needs to be sized against, plus the requirement
  that the roll axis be co-axial with the grip axis. lock is tagged for the torque
  being reacted at the stalk by the grip, not for a printed latch. Doubt: the excerpt
  does not say whether the 45 degree twist comes from a joint in the gripper or from
  the UR5 forearm roll, so the gripper-side geometry is inferred. bio_scale_mm is
  the fruit-plus-pedicel scale, not a digit morphometric.'
provenance:
  query: Dynamixel gripper
  seed: v001
  source: arxiv
  worker: v001
  batch: 2
---

# Precision pinch with torsional detachment

Organism: Homo sapiens (opposed thumb and index finger).

Structure. Two opposed, pulp-faced digits clamp a small object between them, and the digit group rotates about an axis through the contact line by wrist and forearm action. The object in the source is a 30 mm cherry tomato on a 43.5 mm pedicel, which acts as the torsion element.

Function. Detaches a stalked fruit with far less axial pull than a straight rip, and does so without displacing neighbouring fruit on the same truss.

Mechanism. Normal grip force fixes the fruit so the applied torque is reacted at the stalk instead of sliding the jaws; torsion about the stalk axis then fails the pedicel, and a small lateral pull finishes the separation. Pure axial pulling alone was insufficient in the human measurements, so the twist is the load-bearing step. A servo gripper reproduces it as a current-limited grip followed by a commanded 45 degree rotation about the grip axis, which means the roll axis must be co-axial with the jaw closure axis.

Scale: organism 25 to 45 mm; proposed brick 60 to 120 mm.

FDM evidence:
- Two-jaw gripper with PLA body and TPU 95A FinRay fingertips executing the grip-twist-pull cycle, Bhourji et al. 2026

References:
- Force Sensor-Based Picking Pattern Analysis and Two-Jaw Gripper Design for Cherry Tomato Robotic Harvesting in Greenhouse (2026), arXiv:2610.18160

Notes. OVERLAP: the printable joint is brick dxl_wrist (pending_drawing, biology seahorse tail base and vertebrate wrist, source blk_coaxial_direct_driven_thumb_cmc) and cards blk_thumb_saddle_cmc_opposition_joint (finger_root) and blk_roll_and_glide_carpal_wrist_axis. Contribution is a torque budget for a servo-driven twist DOF measured from human picking, which is what a wrist brick needs to be sized against, plus the requirement that the roll axis be co-axial with the grip axis. lock is tagged for the torque being reacted at the stalk by the grip, not for a printed latch. Doubt: the excerpt does not say whether the 45 degree twist comes from a joint in the gripper or from the UR5 forearm roll, so the gripper-side geometry is inferred. bio_scale_mm is the fruit-plus-pedicel scale, not a digit morphometric.
