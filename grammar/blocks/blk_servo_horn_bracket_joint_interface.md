---
id: blk_servo_horn_bracket_joint_interface
name: Servo horn bracket joint interface
organism: none (purely engineered joint interface practice in a low-cost prosthetic)
structure: A hand built as separate modules whose finger-to-phalange joints are standard
  hobby servo horns and splines, with the servo cases bracked into the palm module,
  so the horn is the joint and the bracket is the load shoulder.
function: Gives a gripper or hand module a joint that a printed part can mate to without
  custom bearings, and lets a temporary structure be swapped for a printed one without
  re-doing the control code.
mechanism: The splined bore of the horn takes the joint's rotation directly and a
  printed or sheet bracket reacts the case torque against the palm, so the only interface
  geometry is the horn spline and the bolt pattern. The source is a pre-print prototype
  (plywood and cardboard) whose stated purpose for that interface choice is exactly
  the later printed replacement.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 'No printed build: the 2025 prototype is plywood, cardboard and foam padding, with
  3D-printed PLA parts only named as future work, Kumar 2025'
actuation:
- servo
- other
parameters:
- name: servo count in hand module
  min: 1
  max: 4
  unit: count
  note: four finger servos (SG90 class), one per finger or grouped digits
- name: servo count in elbow module
  min: 2
  max: 2
  unit: count
  note: higher-torque pair for flexion and extension
- name: finger drive option
  min: 1
  max: 1
  unit: binary
  note: tendon cable or pushrod linkage to the phalanges - the source lists both,
    chose neither
- name: horn interface
  min: 1
  max: 1
  unit: binary
  note: standard servo horn plus spline; dimensions not reported
- name: total prototype cost
  min: 240
  max: 240
  unit: USD
  note: most of it the commercial EEG headset
references:
- doi: 10.48550/arxiv.2512.16929
  arxiv: '2512.16929'
  title: 'BIONIX: A Wireless, Low-Cost Prosthetic Arm with Dual-Signal EEG and EMG
    Control'
  year: 2025
  resolved: true
tags:
- grasp
confidence: 0.45
status: rejected
restricted: false
notes: 'Weakest card of the seed and fails brief criterion 1 (no built printed version)
  and the servo-model naming rule: SG90 is a payload class, not the joint servo the
  brief wants (Dynamixel/Feetech), and no horn dimensions, material or grip force
  are given. Its only real value to the library is the design-intent statement that
  joints were made as standard servo-horn interfaces precisely so printed parts could
  replace them later, which is context for the dxl_joint mount design. Overlap: blk_joint_level_direct_drive_servo_finger
  and blk_joint_cartridge_with_band_and_encoder. bio_scale_mm [0,0] is a placeholder
  (no organism); print_scale_mm 20-60 mm is my proposal for a horn-plus-bracket cartridge.'
provenance:
  query: Feetech STS3215 servo low-cost gripper arm
  seed: v025
  source: s2
  worker: v025
  batch: 2
---

# Servo horn bracket joint interface

Organism: none (purely engineered joint interface practice in a low-cost prosthetic).

Structure. A hand built as separate modules whose finger-to-phalange joints are standard hobby servo horns and splines, with the servo cases bracked into the palm module, so the horn is the joint and the bracket is the load shoulder.

Function. Gives a gripper or hand module a joint that a printed part can mate to without custom bearings, and lets a temporary structure be swapped for a printed one without re-doing the control code.

Mechanism. The splined bore of the horn takes the joint's rotation directly and a printed or sheet bracket reacts the case torque against the palm, so the only interface geometry is the horn spline and the bolt pattern. The source is a pre-print prototype (plywood and cardboard) whose stated purpose for that interface choice is exactly the later printed replacement.

Scale: organism 0 to 0 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- No printed build: the 2025 prototype is plywood, cardboard and foam padding, with 3D-printed PLA parts only named as future work, Kumar 2025

References:
- BIONIX: A Wireless, Low-Cost Prosthetic Arm with Dual-Signal EEG and EMG Control (2025), doi:10.48550/arxiv.2512.16929

Notes. Weakest card of the seed and fails brief criterion 1 (no built printed version) and the servo-model naming rule: SG90 is a payload class, not the joint servo the brief wants (Dynamixel/Feetech), and no horn dimensions, material or grip force are given. Its only real value to the library is the design-intent statement that joints were made as standard servo-horn interfaces precisely so printed parts could replace them later, which is context for the dxl_joint mount design. Overlap: blk_joint_level_direct_drive_servo_finger and blk_joint_cartridge_with_band_and_encoder. bio_scale_mm [0,0] is a placeholder (no organism); print_scale_mm 20-60 mm is my proposal for a horn-plus-bracket cartridge.
