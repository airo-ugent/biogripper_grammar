---
id: blk_joule_heated_pla_stiffness_switching
name: Joule-heated PLA stiffness-switching finger
organism: None (thermal glass-transition stiffening of printed PLA; source cites no
  biological model)
structure: A dual-jaw three-finger gripper printed from PLA with an embedded heating
  element of enameled copper wire wound on a steel needle inside each link, driven
  non-contact by magnetic coupling.
function: 'Switches the finger between rigid and compliant on demand: rigid to approach,
  compliant to wrap the object, rigid again to hold, supporting over 300 g at room
  temperature.'
mechanism: Joule heating locally raises PLA past its glass transition so the printed
  link bends (up to 33 degrees at the optimal 1.8 A current), and passive cooling
  restores stiffness for load-bearing; the magnetic drive keeps actuation external
  and contactless.
bio_scale_mm:
- 80.0
- 140.0
print_scale_mm:
- 80.0
- 140.0
fdm_evidence: []
other_print_evidence:
- Dual-jaw three-finger gripper printed from PLA ('3D-printed polylactic acid', process
  family not stated in the abstract), Fang 2026
actuation:
- other
- passive
parameters:
- name: heating current
  min: null
  max: 1.8
  unit: A
  note: optimum for the rigid-to-compliant transition
- name: maximum joint bending angle
  min: 33
  max: 33
  unit: deg
  note: in the heated compliant state
- name: room-temperature load capacity
  min: 0.3
  max: null
  unit: kg
  note: '''over 300 g'' in the rigid state'
- name: cyclic durability
  min: 40
  max: 40
  unit: cycles
  note: repeatable deformation demonstrated
- name: finger count / jaws
  min: 3
  max: 3
  unit: fingers
  note: three fingers in a dual-jaw layout
references:
- doi: 10.1108/ir-11-2025-0432
  arxiv: null
  title: Variable stiffness gripper based on 3D-printed PLA with Joule heating and
    magnetic actuation
  year: 2026
  resolved: true
tags:
- stiffen
- grasp
- wrap
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: belongs to the stiffness-switching family already covered by blk_rotational_layer_jamming_printed_finger,
  blk_overlapping_laminate_layer_jamming and blk_helical_electrostatic_layer_jamming,
  but the physics is thermal (PLA glass transition) rather than jamming, so it is
  a genuinely different brick for that class; also relevant to the batch''s ''stiffness
  switching'' and ''TPU and PETG compliant elements'' classes. Abstract only; actuation
  ''other'' = Joule heating plus magnetic non-contact drive. Sizes not reported -
  [80, 140] mm estimated for a cobot finger; PLA implies filament printing but the
  abstract does not name FDM, so evidence stays in other_print_evidence per the no-inference
  rule.'
provenance:
  query: TPU 95A printed compliant gripper finger
  seed: t025
  source: s2
  worker: t025
  batch: 2
---

# Joule-heated PLA stiffness-switching finger

Organism: None (thermal glass-transition stiffening of printed PLA; source cites no biological model).

Structure. A dual-jaw three-finger gripper printed from PLA with an embedded heating element of enameled copper wire wound on a steel needle inside each link, driven non-contact by magnetic coupling.

Function. Switches the finger between rigid and compliant on demand: rigid to approach, compliant to wrap the object, rigid again to hold, supporting over 300 g at room temperature.

Mechanism. Joule heating locally raises PLA past its glass transition so the printed link bends (up to 33 degrees at the optimal 1.8 A current), and passive cooling restores stiffness for load-bearing; the magnetic drive keeps actuation external and contactless.

Scale: organism 80 to 140 mm; proposed brick 80 to 140 mm.

Other print evidence (not FDM):
- Dual-jaw three-finger gripper printed from PLA ('3D-printed polylactic acid', process family not stated in the abstract), Fang 2026

References:
- Variable stiffness gripper based on 3D-printed PLA with Joule heating and magnetic actuation (2026), doi:10.1108/ir-11-2025-0432

Notes. Overlap: belongs to the stiffness-switching family already covered by blk_rotational_layer_jamming_printed_finger, blk_overlapping_laminate_layer_jamming and blk_helical_electrostatic_layer_jamming, but the physics is thermal (PLA glass transition) rather than jamming, so it is a genuinely different brick for that class; also relevant to the batch's 'stiffness switching' and 'TPU and PETG compliant elements' classes. Abstract only; actuation 'other' = Joule heating plus magnetic non-contact drive. Sizes not reported - [80, 140] mm estimated for a cobot finger; PLA implies filament printing but the abstract does not name FDM, so evidence stays in other_print_evidence per the no-inference rule.
