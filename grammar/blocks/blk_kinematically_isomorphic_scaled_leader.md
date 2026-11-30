---
id: blk_kinematically_isomorphic_scaled_leader
name: Kinematically isomorphic scaled leader chain
organism: None reported - 3D-printed scaled replica of a UR5 / xArm7 / Franka kinematic
  chain held in the operator's hand
structure: The leader's link lengths are read off the follower's Denavit-Hartenberg
  table and multiplied by a single scale factor, keeping every joint axis, offset
  and twist in the same order and with the same orientation. The result is a miniature
  articulated chain, printed with the servo joints of card 1, that shares the follower's
  joint coordinates one-for-one.
function: It lets a person drive a full-size arm by moving a small one, feeling the
  follower's joint limits and singularities as physical resistance in their own hand
  instead of discovering them as a software fault. Used for two hands at once it also
  gives bimanual and contact-rich control for demonstration collection.
mechanism: 'Because both chains have identical topology, leader joint angles are forwarded
  as follower joint references with no inverse kinematics, no retargeting and no task-space
  mapping, which removes a latency stage and a failure source. This is exactly what
  VR controllers and 3D mice cannot do: their morphology mismatch hides kinematic
  constraints from the operator near singularities and self-collisions. A field system
  of printed XArm7 replicas runs position teleoperation at 100 Hz with sub-30 ms latency,
  which is the performance a printed replica pair can be expected to reach.'
bio_scale_mm:
- 120.0
- 400.0
print_scale_mm:
- 80.0
- 250.0
fdm_evidence: []
other_print_evidence:
- Printed miniature leader arms for Franka, UR5 and xArm built from 3D-printed parts,
  process and material unstated, Wu et al. 2023 (arXiv 2309.13037)
- 3D-printed kinematic replicas of two XArm7 arms used as teleoperation consoles,
  process and material unstated, Bhat et al. 2026 (arXiv 2603.13987)
actuation:
- servo
- passive
parameters:
- name: link scale factor
  min: null
  max: null
  unit: '-'
  note: one global multiplier on follower DH lengths; the source states a value it
    found effective but the number is a typeset symbol that was stripped from the
    text I could read - must be recovered from the paper or its open-source repo,
    not guessed
- name: chain DoF
  min: 6
  max: 7
  unit: '-'
  note: UR5, xArm7 and Franka instantiations
- name: control rate
  min: 100
  max: 100
  unit: Hz
  note: field replica pair; joint-angle mapping makes this the whole control law
- name: closed-loop latency
  min: 30
  max: 30
  unit: ms
  note: reported as sub-30 ms for the printed replica consoles
- name: leader joint offset fidelity
  min: 0
  max: 1
  unit: mm
  note: 'proposal: printable print tolerance budget for keeping replica axes coaxial
    with the intended DH offsets, since the whole idea rests on identical topology'
references:
- doi: null
  arxiv: '2309.13037'
  title: 'GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot
    Manipulators'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2603.13987'
  title: Vision-guided Autonomous Dual-arm Extraction Robot for Bell Pepper Harvesting
  year: 2026
  resolved: true
tags:
- grasp
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Robot-derived card; the brick-usable form for this library is a printed finger
  or wrist chain whose joint axes duplicate an existing host gripper one-for-one,
  so a leader replica and a follower tool share one print geometry up to scale - that
  is a template rule (scale the whole DH chain, never the link lengths alone) rather
  than a shape. Overlaps blk_joint_level_direct_drive_servo_finger and dxl_joint in
  hardware, but no existing brick covers kinematic isomorphism or scale-replica mapping;
  ''reach'' is tagged for the operator-perceived constraint sense, not for physical
  gap reach. The missing scale-factor number is the main gap: flagged above rather
  than filled from memory. No printing process is named in either source, so both
  print records sit in other_print_evidence.'
provenance:
  query: GELLO teleoperation
  seed: v007
  source: arxiv
  worker: v007
  batch: 2
---

# Kinematically isomorphic scaled leader chain

Organism: None reported - 3D-printed scaled replica of a UR5 / xArm7 / Franka kinematic chain held in the operator's hand.

Structure. The leader's link lengths are read off the follower's Denavit-Hartenberg table and multiplied by a single scale factor, keeping every joint axis, offset and twist in the same order and with the same orientation. The result is a miniature articulated chain, printed with the servo joints of card 1, that shares the follower's joint coordinates one-for-one.

Function. It lets a person drive a full-size arm by moving a small one, feeling the follower's joint limits and singularities as physical resistance in their own hand instead of discovering them as a software fault. Used for two hands at once it also gives bimanual and contact-rich control for demonstration collection.

Mechanism. Because both chains have identical topology, leader joint angles are forwarded as follower joint references with no inverse kinematics, no retargeting and no task-space mapping, which removes a latency stage and a failure source. This is exactly what VR controllers and 3D mice cannot do: their morphology mismatch hides kinematic constraints from the operator near singularities and self-collisions. A field system of printed XArm7 replicas runs position teleoperation at 100 Hz with sub-30 ms latency, which is the performance a printed replica pair can be expected to reach.

Scale: organism 120 to 400 mm; proposed brick 80 to 250 mm.

Other print evidence (not FDM):
- Printed miniature leader arms for Franka, UR5 and xArm built from 3D-printed parts, process and material unstated, Wu et al. 2023 (arXiv 2309.13037)
- 3D-printed kinematic replicas of two XArm7 arms used as teleoperation consoles, process and material unstated, Bhat et al. 2026 (arXiv 2603.13987)

References:
- GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot Manipulators (2023), arXiv:2309.13037
- Vision-guided Autonomous Dual-arm Extraction Robot for Bell Pepper Harvesting (2026), arXiv:2603.13987

Notes. Robot-derived card; the brick-usable form for this library is a printed finger or wrist chain whose joint axes duplicate an existing host gripper one-for-one, so a leader replica and a follower tool share one print geometry up to scale - that is a template rule (scale the whole DH chain, never the link lengths alone) rather than a shape. Overlaps blk_joint_level_direct_drive_servo_finger and dxl_joint in hardware, but no existing brick covers kinematic isomorphism or scale-replica mapping; 'reach' is tagged for the operator-perceived constraint sense, not for physical gap reach. The missing scale-factor number is the main gap: flagged above rather than filled from memory. No printing process is named in either source, so both print records sit in other_print_evidence.
