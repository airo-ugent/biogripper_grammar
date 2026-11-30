---
id: blk_servo_horn_pulley_tendon_finger_drive
name: Servo-horn pulley tendon finger drive
organism: none (purely engineered prosthetic finger drive; the source states its lever
  as the human metacarpophalangeal-to-fingertip moment arm but makes no anatomical
  design claim)
structure: A printed finger phalanx hinged at its root, loaded in tension by a flexible
  cable that leaves a servo horn acting as a 12 mm radius pulley, runs along the finger
  and wraps the joint, so one hobby servo in the palm or wrist pulls the whole digit.
  The hand, wrist and housing are printed parts sized to seat the servo horn coaxially
  with the joint axis.
function: Turns a servo's limited horn rotation into a large finger curl with the
  actuator kept away from the fingertip, and sets the finger's force capability by
  the ratio of horn pulley radius to the fingertip lever. The source's targets are
  10 N at each fingertip and a 1 kg payload at the tip while the whole device stays
  under 600 g.
mechanism: 'Tendon tension equals fingertip force times the finger lever divided by
  the pulley radius, so a 10 N tip load on a 60 mm lever needs about 10 N of cable
  pull and only 0.12 Nm of servo torque; the MG996R used is rated 1.08 Nm (11 kgcm
  at 6 V), giving roughly nine times the demanded torque as margin. Gripping is force-limited
  in software: motor-rail current above 1.5 A for more than 500 ms is read as a stall
  and the firmware releases the grip, so an overload opens the finger instead of crushing
  the object.'
bio_scale_mm:
- 60.0
- 60.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence:
- PLA printed hand, wrist and housing carrying the servo-pulley cable finger drive,
  PLA printed on an Ender 3 FDM machine at 35% infill with three perimeter walls,
  Ridwan & Solomon 2026 (other hobby servos SG90 and MG996R named, no Dynamixel or
  Feetech)
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: servo horn pulley radius
  min: 12
  max: 12
  unit: mm
  note: radius of the pulley the tendon wraps, source value
- name: finger moment arm (root joint to fingertip)
  min: 60
  max: 60
  unit: mm
  note: source design lever
- name: infill density
  min: 35
  max: 35
  unit: '%'
  note: chosen as a mass/strength compromise
- name: perimeter walls
  min: 3
  max: 3
  unit: count
  note: with 35% infill
- name: print orientation of phalanx
  min: 0
  max: 1
  unit: binary
  note: 0 = principal stress aligned with build layers to stop interlayer delamination
    (source's rule); no angle given
- name: servo holding torque
  min: 1.08
  max: 1.08
  unit: N-m
  note: MG996R at 6 V (11 kgcm); demands only 0.12 N-m
- name: fingertip force
  min: 2
  max: 10
  unit: N
  note: task range in the source; 10 N adopted as target
- name: stall release threshold
  min: 1.5
  max: 1.5
  unit: A
  note: held longer than 500 ms on the motor rail releases the grip; sets the software
    ceiling on grip force together with the two radii above
references:
- doi: 10.64388/irev10i3-1723260
  arxiv: null
  title: Design and Performance Evaluation of a Low-Cost Adaptive Myoelectric Prosthetic
    Arm with Multi-Modal Control
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- lock
- conform
- clean
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: feeds the pending_drawing brick dxl_joint and duplicates the mechanism
  of merged cards blk_joint_level_direct_drive_servo_finger, blk_joint_cartridge_with_band_and_encoder
  and blk_spiral_variable_moment_arm_tendon_pulley; its contribution is the printed-build
  numbers (12 mm horn pulley, 60 mm lever, 35% infill / 3 walls, PLA on Ender 3) and
  the stall-current force ceiling, which pairs with blk_golgi_tendon_organ_current_based_force.
  It also re-supplies the spool actuator brick''s horn-as-pulley case. Weakness: the
  source states the pulley radius but never describes the printed horn-to-link or
  bracket interface, which is exactly what the batch-02 brief asks servo cards to
  give. bio_scale_mm is a single reported lever length, not a measured organism dimension;
  print_scale_mm spans the 60 mm lever plus a phalanx stack and is my proposal, not
  a measured printed part.'
provenance:
  query: Feetech STS3215 servo low-cost gripper arm
  seed: v025
  source: s2
  worker: v025
  batch: 2
---

# Servo-horn pulley tendon finger drive

Organism: none (purely engineered prosthetic finger drive; the source states its lever as the human metacarpophalangeal-to-fingertip moment arm but makes no anatomical design claim).

Structure. A printed finger phalanx hinged at its root, loaded in tension by a flexible cable that leaves a servo horn acting as a 12 mm radius pulley, runs along the finger and wraps the joint, so one hobby servo in the palm or wrist pulls the whole digit. The hand, wrist and housing are printed parts sized to seat the servo horn coaxially with the joint axis.

Function. Turns a servo's limited horn rotation into a large finger curl with the actuator kept away from the fingertip, and sets the finger's force capability by the ratio of horn pulley radius to the fingertip lever. The source's targets are 10 N at each fingertip and a 1 kg payload at the tip while the whole device stays under 600 g.

Mechanism. Tendon tension equals fingertip force times the finger lever divided by the pulley radius, so a 10 N tip load on a 60 mm lever needs about 10 N of cable pull and only 0.12 Nm of servo torque; the MG996R used is rated 1.08 Nm (11 kgcm at 6 V), giving roughly nine times the demanded torque as margin. Gripping is force-limited in software: motor-rail current above 1.5 A for more than 500 ms is read as a stall and the firmware releases the grip, so an overload opens the finger instead of crushing the object.

Scale: organism 60 to 60 mm; proposed brick 60 to 120 mm.

FDM evidence:
- PLA printed hand, wrist and housing carrying the servo-pulley cable finger drive, PLA printed on an Ender 3 FDM machine at 35% infill with three perimeter walls, Ridwan & Solomon 2026 (other hobby servos SG90 and MG996R named, no Dynamixel or Feetech)

References:
- Design and Performance Evaluation of a Low-Cost Adaptive Myoelectric Prosthetic Arm with Multi-Modal Control (2026), doi:10.64388/irev10i3-1723260

Notes. Overlap: feeds the pending_drawing brick dxl_joint and duplicates the mechanism of merged cards blk_joint_level_direct_drive_servo_finger, blk_joint_cartridge_with_band_and_encoder and blk_spiral_variable_moment_arm_tendon_pulley; its contribution is the printed-build numbers (12 mm horn pulley, 60 mm lever, 35% infill / 3 walls, PLA on Ender 3) and the stall-current force ceiling, which pairs with blk_golgi_tendon_organ_current_based_force. It also re-supplies the spool actuator brick's horn-as-pulley case. Weakness: the source states the pulley radius but never describes the printed horn-to-link or bracket interface, which is exactly what the batch-02 brief asks servo cards to give. bio_scale_mm is a single reported lever length, not a measured organism dimension; print_scale_mm spans the 60 mm lever plus a phalanx stack and is my proposal, not a measured printed part.
