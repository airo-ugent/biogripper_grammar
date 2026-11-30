---
id: blk_snake_scale_segmented_variable_stiffness
name: Snake-scale segmented variable-stiffness finger
organism: Serpentes (snake) scales, built into a two-finger soft gripper
structure: A soft finger carrying a wedge-type bending actuator plus two separate
  variable-stiffness units along its length, each unit made of overlapping scale-like
  elements that resist bending one way and yield the other, sealed so the unit can
  be evacuated.
function: It lets one finger hold several different clamping curvatures and stiffen
  only where the curvature must be held, so the same gripper conforms closely over
  a wide range of object sizes instead of being built for a single curvature.
mechanism: 'The wedge actuator supplies the bending and the stiffness units select
  where bending stops: evacuating a unit drives it from its low to its high stiffness
  state and locks that segment''s local curvature, leaving the remaining segments
  compliant. An explicit dynamic model predicted the stiffness change of the unit
  under operating vacuum pressure and matched the measurements, and a two-finger gripper
  was built to run the grasping trials.'
bio_scale_mm:
- 10.0
- 80.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- pneumatic
parameters:
- name: wedge top wall thickness
  min: null
  max: null
  unit: mm
  note: studied against bending angle and tip force in an orthogonal experiment; values
    not in the abstract
- name: wedge side wall thickness
  min: null
  max: null
  unit: mm
  note: studied parameter, values not reported
- name: transition layer thickness
  min: null
  max: null
  unit: mm
  note: studied parameter, values not reported
- name: wedge sidewall height
  min: null
  max: null
  unit: mm
  note: studied parameter, values not reported
- name: wedge actuator longitudinal length
  min: null
  max: null
  unit: mm
  note: studied against bending angle and tip output force; values not reported
- name: variable stiffness units per finger
  min: 2
  max: 2
  unit: count
  note: as built in the paper
- name: unit vacuum level
  min: -80
  max: -20
  unit: kPa
  note: proposed; the abstract refers to operational vacuum pressure without a value
references:
- doi: 10.1089/soro.2024.0043
  arxiv: null
  title: A Multi-Curvature Soft Gripper Based on Segmented Variable Stiffness Structure
    Inspired by Snake Scales
  year: 2025
  resolved: true
tags:
- wrap
- grasp
- conform
- stiffen
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'Off the literal fish-scale query but the same variable-stiffness family and
  the only hit in this seed that is a gripper finger. Overlap: blk_snake_scale and
  blk_keeled_snake_ventral_scale_anchor_pad use snake scales for anisotropic friction,
  whereas here the scale stack is a stiffness switch, which is new for the library;
  also overlaps blk_rotational_layer_jamming_printed_finger and blk_tendon_driven_finger_with_jamming_sheath
  (segmented stiffness along a finger). Doubts: Soft Robotics papers of this type
  are usually cast elastomer and the abstract states no manufacturing process, so
  neither evidence list has an entry and the five key geometric parameters are named
  but unvalued, which limits template use until the full text is fetched. print_scale_mm
  chosen as a complete finger (60 to 150 mm) because the design is a finger-level
  object with two units in series.'
provenance:
  query: fish scale inspired variable stiffness structure printed
  seed: j018
  source: s2
  worker: j018
  batch: 3
---

# Snake-scale segmented variable-stiffness finger

Organism: Serpentes (snake) scales, built into a two-finger soft gripper.

Structure. A soft finger carrying a wedge-type bending actuator plus two separate variable-stiffness units along its length, each unit made of overlapping scale-like elements that resist bending one way and yield the other, sealed so the unit can be evacuated.

Function. It lets one finger hold several different clamping curvatures and stiffen only where the curvature must be held, so the same gripper conforms closely over a wide range of object sizes instead of being built for a single curvature.

Mechanism. The wedge actuator supplies the bending and the stiffness units select where bending stops: evacuating a unit drives it from its low to its high stiffness state and locks that segment's local curvature, leaving the remaining segments compliant. An explicit dynamic model predicted the stiffness change of the unit under operating vacuum pressure and matched the measurements, and a two-finger gripper was built to run the grasping trials.

Scale: organism 10 to 80 mm; proposed brick 60 to 150 mm.

References:
- A Multi-Curvature Soft Gripper Based on Segmented Variable Stiffness Structure Inspired by Snake Scales (2025), doi:10.1089/soro.2024.0043

Notes. Off the literal fish-scale query but the same variable-stiffness family and the only hit in this seed that is a gripper finger. Overlap: blk_snake_scale and blk_keeled_snake_ventral_scale_anchor_pad use snake scales for anisotropic friction, whereas here the scale stack is a stiffness switch, which is new for the library; also overlaps blk_rotational_layer_jamming_printed_finger and blk_tendon_driven_finger_with_jamming_sheath (segmented stiffness along a finger). Doubts: Soft Robotics papers of this type are usually cast elastomer and the abstract states no manufacturing process, so neither evidence list has an entry and the five key geometric parameters are named but unvalued, which limits template use until the full text is fetched. print_scale_mm chosen as a complete finger (60 to 150 mm) because the design is a finger-level object with two units in series.
