---
id: blk_joint_level_direct_drive_servo_finger
name: Joint-level direct-drive servo finger
organism: Vertebrata (intersegmental muscles acting directly across a limb joint;
  abstracted)
structure: 'A stack of printed links where every actuated joint is itself a smart
  servo bolted between the links - ROBEL uses Dynamixel actuators that package motor,
  embedded controller, reduction drive and bus electronics in one can, daisy-chained
  on a single serial bus - with 3D-printed fingertip caps and the digits mounted symmetrically
  on a circular base (D''Claw: three identical fingers, nine actuated DOF).'
function: Gives an exact, measurable and repeatable angle at each finger hinge with
  no transmission in between, which is what lets the same module be cloned across
  DOF while surviving thousands of hours of trial-and-error contact with objects.
mechanism: 'Actuating at joint level removes tendon slack, pulley friction and routing
  wear, and the servo''s own position, velocity and current feedback plus hardware
  limits do the safety bounding - so aggressive exploration cannot quietly destroy
  the hardware. Cost and build time scale linearly with DOF because adding an axis
  means adding a can on the same bus (D''Claw: nine DOF, four hours to build). The
  pattern repeats at higher DOF in VulcanV3 (23 direct-drive servos on an Arduino
  Mega with two PCA9685 boards, reversible left/right print, full ASL alphabet reproduced)
  and BiDexHand couples five joints mechanically through printed phalanges so that
  16 actuated DOF cover all 33 GRASP-Taxonomy grasps at 2.14 N fingertip force.'
bio_scale_mm:
- 50.0
- 90.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- D'Claw fingertip parts 3D-printed (material and process unstated) on a laser-cut
  circular base, with a laser cutter and 3D printer as the only tooling, Ahn et al.
  2019
- VulcanV3 ambidextrous 3D-printed hand with 23 direct-drive servos (material and
  process unstated), Gonzalez Amador 2025
- BiDexHand printed phalanges with five mechanically coupled joints, cable-driven,
  16 actuated DOF (material and process unstated in the abstract), Weng 2025
actuation:
- servo
parameters:
- name: total DOF
  min: 9
  max: 23
  unit: count
  note: D'Claw 9, Open Arms 28, VulcanV3 23; price and build time scale with it in
    ROBEL's modular design
- name: actuated joints per digit
  min: 3
  max: 4
  unit: count
  note: D'Claw 9 DOF over 3 fingers; BiDexHand 16 actuated plus 5 mechanically coupled
    joints; ORCA 3 per finger, 4 for the thumb
- name: servo body envelope
  min: 20
  max: 46.5
  unit: mm
  note: NOT from these papers - XL330/XC330 20 x 34 x 26 mm and XM430 28.5 x 46.5
    x 34 mm from the project's hardware/servos.yaml; the printed clamp block must
    be sized to it
- name: bus supply voltage
  min: 12
  max: 12
  unit: V
  note: ROBEL powers both platforms at 12 V
- name: serial bus baud rate
  min: 9600
  max: 4500000
  unit: bps
  note: ROBEL Table 2 (not geometric; bounds control-loop rate for a multi-joint chain)
- name: fingertip force
  min: 2.14
  max: 2.14
  unit: N
  note: BiDexHand measured, cable-driven with mechanically coupled printed joints
    - a floor to check against a cloth-wiping contact force
- name: finger count
  min: 3
  max: 5
  unit: count
  note: three identical fingers on a circular base (D'Claw) up to five anthropomorphic
    digits (ORCA, Ruka-v2, Open Arms)
- name: hardware safety limits
  min: null
  max: null
  unit: count
  note: position, velocity, PWM and current limits exposed by the actuator and counted
    as violations during learning (ROBEL)
references:
- doi: null
  arxiv: '1909.11639'
  title: 'ROBEL: Robotics Benchmarks for Learning with Low-Cost Robots'
  year: 2019
  resolved: true
- doi: null
  arxiv: '2509.03690'
  title: Low-Cost Open-Source Ambidextrous Robotic Hand with 23 Direct-Drive servos
    for American Sign Language Alphabet
  year: 2025
  resolved: true
- doi: null
  arxiv: '2504.14712'
  title: 'BiDexHand: Design and Evaluation of an Open-Source 16-DoF Biomimetic Dexterous
    Hand'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2205.12992'
  title: 'Open Arms: Open-Source Arms, Hands & Control'
  year: 2022
  resolved: true
- doi: null
  arxiv: '2508.17684'
  title: 'MEVITA: Open-Source Bipedal Robot Assembled from E-Commerce Components via
    Sheet Metal Welding'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.9
status: merged
restricted: false
notes: 'Overlap: this is the direct answer to the dxl_joint brick (pending_drawing,
  decision D7 2026-10-14, no sources yet) and to brief section ''Dynamixel-integrated
  joints'': it is the only hit set that states Dynamixel actuators at joint level
  with no transmission. Contrasts with flexure (compliant hinge, no backlash but no
  independent axes) and with the tendon route card (motors proximal); ORCA and Ruka-v2
  both argue direct drive adds distal inertia and bulk and cannot match a human form
  factor, which is the argument for the hybrid the brief asks for - servo proximal
  joint, tendon-driven or compliant distal chain. References marked by role: Open
  Arms (abstract only, 28-DoF open-source hand/arm, consumer-product manufacturing
  and prosthetics) supports modularity, not the joint; MEVITA (abstract only) is cited
  as a caution, since its authors state that printed open-source legs are size-limited
  and fragile and moved to sheet metal - a real risk for bricks at the 100-150 mm
  end. No source names a filament, so fdm_evidence is empty throughout this seed.
  bio_scale_mm (abstracted vertebrate two-link digit) and print_scale_mm (servo clamp
  block plus link) are my estimates; the papers report DOF counts, angles, forces
  and build hours but no part dimensions.'
provenance:
  query: open-source robot hand
  seed: s161
  source: arxiv
  worker: s161
  batch: 1
---

# Joint-level direct-drive servo finger

Organism: Vertebrata (intersegmental muscles acting directly across a limb joint; abstracted).

Structure. A stack of printed links where every actuated joint is itself a smart servo bolted between the links - ROBEL uses Dynamixel actuators that package motor, embedded controller, reduction drive and bus electronics in one can, daisy-chained on a single serial bus - with 3D-printed fingertip caps and the digits mounted symmetrically on a circular base (D'Claw: three identical fingers, nine actuated DOF).

Function. Gives an exact, measurable and repeatable angle at each finger hinge with no transmission in between, which is what lets the same module be cloned across DOF while surviving thousands of hours of trial-and-error contact with objects.

Mechanism. Actuating at joint level removes tendon slack, pulley friction and routing wear, and the servo's own position, velocity and current feedback plus hardware limits do the safety bounding - so aggressive exploration cannot quietly destroy the hardware. Cost and build time scale linearly with DOF because adding an axis means adding a can on the same bus (D'Claw: nine DOF, four hours to build). The pattern repeats at higher DOF in VulcanV3 (23 direct-drive servos on an Arduino Mega with two PCA9685 boards, reversible left/right print, full ASL alphabet reproduced) and BiDexHand couples five joints mechanically through printed phalanges so that 16 actuated DOF cover all 33 GRASP-Taxonomy grasps at 2.14 N fingertip force.

Scale: organism 50 to 90 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- D'Claw fingertip parts 3D-printed (material and process unstated) on a laser-cut circular base, with a laser cutter and 3D printer as the only tooling, Ahn et al. 2019
- VulcanV3 ambidextrous 3D-printed hand with 23 direct-drive servos (material and process unstated), Gonzalez Amador 2025
- BiDexHand printed phalanges with five mechanically coupled joints, cable-driven, 16 actuated DOF (material and process unstated in the abstract), Weng 2025

References:
- ROBEL: Robotics Benchmarks for Learning with Low-Cost Robots (2019), arXiv:1909.11639
- Low-Cost Open-Source Ambidextrous Robotic Hand with 23 Direct-Drive servos for American Sign Language Alphabet (2025), arXiv:2509.03690
- BiDexHand: Design and Evaluation of an Open-Source 16-DoF Biomimetic Dexterous Hand (2025), arXiv:2504.14712
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259
- Open Arms: Open-Source Arms, Hands & Control (2022), arXiv:2205.12992
- MEVITA: Open-Source Bipedal Robot Assembled from E-Commerce Components via Sheet Metal Welding (2025), arXiv:2508.17684

Notes. Overlap: this is the direct answer to the dxl_joint brick (pending_drawing, decision D7 2026-10-14, no sources yet) and to brief section 'Dynamixel-integrated joints': it is the only hit set that states Dynamixel actuators at joint level with no transmission. Contrasts with flexure (compliant hinge, no backlash but no independent axes) and with the tendon route card (motors proximal); ORCA and Ruka-v2 both argue direct drive adds distal inertia and bulk and cannot match a human form factor, which is the argument for the hybrid the brief asks for - servo proximal joint, tendon-driven or compliant distal chain. References marked by role: Open Arms (abstract only, 28-DoF open-source hand/arm, consumer-product manufacturing and prosthetics) supports modularity, not the joint; MEVITA (abstract only) is cited as a caution, since its authors state that printed open-source legs are size-limited and fragile and moved to sheet metal - a real risk for bricks at the 100-150 mm end. No source names a filament, so fdm_evidence is empty throughout this seed. bio_scale_mm (abstracted vertebrate two-link digit) and print_scale_mm (servo clamp block plus link) are my estimates; the papers report DOF counts, angles, forces and build hours but no part dimensions.
