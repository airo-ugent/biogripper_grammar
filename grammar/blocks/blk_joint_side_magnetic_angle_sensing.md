---
id: blk_joint_side_magnetic_angle_sensing
name: Joint-side magnetic angle sensing
organism: Homo sapiens (joint capsule proprioceptors at the hinge; non-contact magnetic
  angle encoders at the ORCA finger joints)
structure: Each finger hinge carries a magnet in the moving leaf and a readout board
  on the fixed leaf so the angle is measured at the joint output, with the sensor
  wiring led through the interior of the finger and palm in PTFE tubing.
function: Reports the true joint angle rather than the motor angle, which is what
  the nervous system gets from receptors around the joint rather than in the muscle.
  For the robot it exposes contact and object state without vision or tactile sensing.
mechanism: Measuring at the output side bypasses cable stretch, slack and backlash,
  so the commanded and achieved angles agree; on the ORCA hand, policies fed direct
  joint sensing reached 11.83 RPM of in-hand cube rotation against 3.83 RPM from motor
  encoders and estimated cube position with 23.4% lower RMSE. A taut antagonistic
  flexor and extensor pair still lets the joint angle be estimated roughly from motor
  readings where no sensor is fitted, which is the sensorless fallback.
bio_scale_mm:
- 15.0
- 40.0
print_scale_mm:
- 18.0
- 40.0
fdm_evidence: []
other_print_evidence:
- ORCA finger joints instrumented with 16 AS5600 magnetic angle sensors, 3D-printed
  structure with PLA named as the printed material, process not stated, Christoph
  2025 and Yao 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: joint angle sensors per hand
  min: 16
  max: 16
  unit: count
  note: one per finger joint; wrist left unsensed in the tested build
- name: control loop rate
  min: 20
  max: 20
  unit: Hz
  note: real hardware and policy rate; simulation ran at 120 Hz
- name: cube edge in hand
  min: 55
  max: 65
  unit: mm
  note: object sizes the joint sensing had to resolve during rotation
- name: joint friction coefficient band
  min: 0.8
  max: 2.0
  unit: dimensionless
  note: randomised in simulation; the spread the joint-side sensing has to be insensitive
    to
- name: object friction coefficient band
  min: 0.3
  max: 1.0
  unit: dimensionless
  note: same randomisation range
- name: link mass scaling band
  min: 0.95
  max: 1.05
  unit: fraction
  note: sim-to-real randomisation on the printed links
references:
- doi: null
  arxiv: '2605.21330'
  title: Learning Robust Dexterous In-Hand Manipulation from Joint Sensors with Proprioceptive
    Transformer
  year: 2026
  resolved: true
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
tags:
- grasp
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: sits with blk_joint_cartridge_with_band_and_encoder (a joint cartridge
  that already carries an encoder) and rides on blk_poppable_arc_groove_pin_joint
  and the ORCA hinge; what it adds is a measured motor-versus-joint performance gap
  and a printed count of 16 joint sensors, neither of which appears in existing cards.
  Printable content is only the mechanical half, a magnet pocket and a coil-board
  recess in a hinge leaf that must survive the joint popping out and being re-seated,
  so the sensing itself is not FDM-reproducible and confidence is moderate. The sources
  give no magnet size, no air gap and no pocket tolerance, so those template dimensions
  still need to be measured from an AS5600 datasheet by whoever draws the brick, which
  is why the parameter list carries no gap value. bio_scale_mm and print_scale_mm
  are inferred from human hand size, not reported. fdm_evidence empty under the strict
  rule; the only explicit FDM statement in the readable text is the fingertip backplate.'
provenance:
  query: ORCA hand tendon
  seed: v004
  source: arxiv
  worker: v004
  batch: 2
---

# Joint-side magnetic angle sensing

Organism: Homo sapiens (joint capsule proprioceptors at the hinge; non-contact magnetic angle encoders at the ORCA finger joints).

Structure. Each finger hinge carries a magnet in the moving leaf and a readout board on the fixed leaf so the angle is measured at the joint output, with the sensor wiring led through the interior of the finger and palm in PTFE tubing.

Function. Reports the true joint angle rather than the motor angle, which is what the nervous system gets from receptors around the joint rather than in the muscle. For the robot it exposes contact and object state without vision or tactile sensing.

Mechanism. Measuring at the output side bypasses cable stretch, slack and backlash, so the commanded and achieved angles agree; on the ORCA hand, policies fed direct joint sensing reached 11.83 RPM of in-hand cube rotation against 3.83 RPM from motor encoders and estimated cube position with 23.4% lower RMSE. A taut antagonistic flexor and extensor pair still lets the joint angle be estimated roughly from motor readings where no sensor is fitted, which is the sensorless fallback.

Scale: organism 15 to 40 mm; proposed brick 18 to 40 mm.

Other print evidence (not FDM):
- ORCA finger joints instrumented with 16 AS5600 magnetic angle sensors, 3D-printed structure with PLA named as the printed material, process not stated, Christoph 2025 and Yao 2026

References:
- Learning Robust Dexterous In-Hand Manipulation from Joint Sensors with Proprioceptive Transformer (2026), arXiv:2605.21330
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259

Notes. Overlap: sits with blk_joint_cartridge_with_band_and_encoder (a joint cartridge that already carries an encoder) and rides on blk_poppable_arc_groove_pin_joint and the ORCA hinge; what it adds is a measured motor-versus-joint performance gap and a printed count of 16 joint sensors, neither of which appears in existing cards. Printable content is only the mechanical half, a magnet pocket and a coil-board recess in a hinge leaf that must survive the joint popping out and being re-seated, so the sensing itself is not FDM-reproducible and confidence is moderate. The sources give no magnet size, no air gap and no pocket tolerance, so those template dimensions still need to be measured from an AS5600 datasheet by whoever draws the brick, which is why the parameter list carries no gap value. bio_scale_mm and print_scale_mm are inferred from human hand size, not reported. fdm_evidence empty under the strict rule; the only explicit FDM statement in the readable text is the fingertip backplate.
