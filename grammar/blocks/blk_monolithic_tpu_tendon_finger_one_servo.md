---
id: blk_monolithic_tpu_tendon_finger_one_servo
name: Monolithic TPU tendon finger, one servo
organism: Mammalia digit (source calls it a bio-inspired three-joint finger without
  naming a taxon; human-scale hand size taken from Wong 2024)
structure: 'One printed piece: three phalange-length rigid segments joined by compliant
  printed hinges in a continuous TPU body with an internal tendon path, so there are
  no pivots, fasteners or assembly steps. Three such fingers mount radially on a printed
  palm ahead of a robotic arm.'
function: A single tendon pull bends the three joints in sequence so the finger wraps
  and passively conforms to the object, and pick-and-place tests held cylindrical,
  spherical, cubic and irregular objects of varying weight, in a gripper pitched at
  lightweight and assistive manipulation.
mechanism: Tendon tension loads the compliant element first, so the softest hinge
  rotates before the stiffer ones and the finger forms around the object instead of
  pressing it; the monolithic wall stores the elastic energy that opens the finger
  again when the servo reverses. Sizing was done with hyperelastic finite elements
  (Mooney-Rivlin) at two scales, whole-finger bending under a 1 N tendon pull and
  stress in one joint under 0.1 N, which is how a hinge thickness gets chosen rather
  than guessed. Fishing-line tendons from one servo through the palm make all fingers
  underactuated, so preprogrammed motions run without low-level joint control.
bio_scale_mm:
- 70.0
- 90.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence:
- single-piece three-joint gripper finger, TPU, Lee/Heinemann-Rueda/Han 2026
- finger and thumb exoskeleton links with IMU mounts, PLA, Wong 2024 (a servo-driven
  printed digit worn on a hand, not a gripper finger)
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: joints_per_finger
  min: 3
  max: 3
  unit: '-'
  note: three-joint finger, printed as one monolithic body
- name: fingers
  min: 3
  max: 3
  unit: '-'
  note: radial three-finger configuration on an arm platform
- name: full_finger_tendon_load
  min: 1
  max: 1
  unit: N
  note: tensile load used for the whole-finger bending simulation
- name: single_joint_load
  min: 0.1
  max: 0.1
  unit: N
  note: load used to map stress in an individual joint
- name: servos
  min: 1
  max: 1
  unit: '-'
  note: one servo pulls all tendons, which are tied together
- name: tendon_line
  min: null
  max: null
  unit: mm
  note: monofilament fishing line; the gauge is not stated in the abstract
- name: hand_length_reference
  min: 155
  max: 180
  unit: mm
  note: participant hand span accommodated by the printed servo finger exoskeleton,
    used here only to scale the finger
- name: tpu_durometer
  min: null
  max: null
  unit: Shore A
  note: grade and the fitted Mooney-Rivlin constants are not reported in the abstract
references:
- doi: 10.1109/icmre69538.2026.11533947
  arxiv: null
  title: Design and Characterization of a Tendon-Driven Soft Robotic Gripper for Lightweight
    Manipulation
  year: 2026
  resolved: true
- doi: 10.1109/iecbes61011.2024.10990948
  arxiv: null
  title: Development of a 3D-Printed IoT-Enabled Finger Exoskeleton for Fine Motor
    Training
  year: 2024
  resolved: true
- doi: 10.1109/cbs65871.2025.11267540
  arxiv: null
  title: Design of a Soft Robotic Finger Inspired by the Fin Ray Effect with Anthropomorphic
    Features
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: blk_monolithic_compliant_jointed_soft_finger and blk_cable_underactuated_soft_bending_finger
  already hold this mechanism, and blk_human_finger_underactuated_tendon_coupling
  plus blk_bifurcated_tendon_wrap_cascade hold the biology. Its value is a printed-and-tested
  record: one monolithic TPU fused-deposition print, three joints, one servo for all
  fingers, and a two-load simulation protocol (1 N whole finger, 0.1 N per joint)
  a template generator can copy. Capsi-Morales 2025 is cited here as the same design
  space from the abstract only (three joints on one servo, DIP and PIP tendon-driven,
  MCP in a four-bar, printed in compliant material, process not named): it overlaps
  blk_fin_ray and blk_fish_fin_ray_crossbeam_conforming_finger, so I did not give
  it its own card. Scale arrays are my estimates: neither source states a finger length,
  so the 70-90 mm biological unit is derived from an adult hand of the 155-180 mm
  range that the exoskeleton paper reports, and the print range is a cobot fingertip-to-root
  segment. Residual risk from abstract-only reading: hinge wall thickness, print orientation,
  and whether the tendon runs in a printed channel or an added tube are all unstated.'
provenance:
  query: XL-320 servo gripper printed fingers
  seed: v022
  source: s2
  worker: v022
  batch: 2
---

# Monolithic TPU tendon finger, one servo

Organism: Mammalia digit (source calls it a bio-inspired three-joint finger without naming a taxon; human-scale hand size taken from Wong 2024).

Structure. One printed piece: three phalange-length rigid segments joined by compliant printed hinges in a continuous TPU body with an internal tendon path, so there are no pivots, fasteners or assembly steps. Three such fingers mount radially on a printed palm ahead of a robotic arm.

Function. A single tendon pull bends the three joints in sequence so the finger wraps and passively conforms to the object, and pick-and-place tests held cylindrical, spherical, cubic and irregular objects of varying weight, in a gripper pitched at lightweight and assistive manipulation.

Mechanism. Tendon tension loads the compliant element first, so the softest hinge rotates before the stiffer ones and the finger forms around the object instead of pressing it; the monolithic wall stores the elastic energy that opens the finger again when the servo reverses. Sizing was done with hyperelastic finite elements (Mooney-Rivlin) at two scales, whole-finger bending under a 1 N tendon pull and stress in one joint under 0.1 N, which is how a hinge thickness gets chosen rather than guessed. Fishing-line tendons from one servo through the palm make all fingers underactuated, so preprogrammed motions run without low-level joint control.

Scale: organism 70 to 90 mm; proposed brick 60 to 100 mm.

FDM evidence:
- single-piece three-joint gripper finger, TPU, Lee/Heinemann-Rueda/Han 2026
- finger and thumb exoskeleton links with IMU mounts, PLA, Wong 2024 (a servo-driven printed digit worn on a hand, not a gripper finger)

References:
- Design and Characterization of a Tendon-Driven Soft Robotic Gripper for Lightweight Manipulation (2026), doi:10.1109/icmre69538.2026.11533947
- Development of a 3D-Printed IoT-Enabled Finger Exoskeleton for Fine Motor Training (2024), doi:10.1109/iecbes61011.2024.10990948
- Design of a Soft Robotic Finger Inspired by the Fin Ray Effect with Anthropomorphic Features (2025), doi:10.1109/cbs65871.2025.11267540

Notes. Overlap: blk_monolithic_compliant_jointed_soft_finger and blk_cable_underactuated_soft_bending_finger already hold this mechanism, and blk_human_finger_underactuated_tendon_coupling plus blk_bifurcated_tendon_wrap_cascade hold the biology. Its value is a printed-and-tested record: one monolithic TPU fused-deposition print, three joints, one servo for all fingers, and a two-load simulation protocol (1 N whole finger, 0.1 N per joint) a template generator can copy. Capsi-Morales 2025 is cited here as the same design space from the abstract only (three joints on one servo, DIP and PIP tendon-driven, MCP in a four-bar, printed in compliant material, process not named): it overlaps blk_fin_ray and blk_fish_fin_ray_crossbeam_conforming_finger, so I did not give it its own card. Scale arrays are my estimates: neither source states a finger length, so the 70-90 mm biological unit is derived from an adult hand of the 155-180 mm range that the exoskeleton paper reports, and the print range is a cobot fingertip-to-root segment. Residual risk from abstract-only reading: hinge wall thickness, print orientation, and whether the tendon runs in a printed channel or an added tube are all unstated.
