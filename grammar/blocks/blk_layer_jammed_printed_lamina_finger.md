---
id: blk_layer_jammed_printed_lamina_finger
name: Layer-jammed printed lamina finger
organism: None reported (stacked laminae; the biological analogue is overlapping dermal
  plates, already carried by blk_armadillo_osteoderm_layer_jamming)
structure: Each of the three fingers is a compliant backbone of flat 3D-printed PLA
  laminae in a row, sandwiched between thin film sheets, with a tension cable running
  along it and a sealed volume around the stack so pressure can be dropped inside.
function: The finger bends freely while it is being placed, then locks at the chosen
  shape and carries far more load afterwards, so one finger can wrap a soft or irregular
  object gently and only then support its weight.
mechanism: A servo pulls the cable to bend the lamina stack to the desired shape;
  negative pressure between the layers presses the film onto the plates, and friction
  across the many contact surfaces stops them sliding past one another, freezing the
  configuration. The reported gain is 180-fold in single-finger stiffness and 30-fold
  in the gripper's load capacity. Because stiffness is switched rather than designed
  in, free-state flexibility and load capacity stop competing for the same wall thickness.
bio_scale_mm:
- 50.0
- 80.0
print_scale_mm:
- 50.0
- 80.0
fdm_evidence: []
other_print_evidence:
- compliant finger backbone of 3D-printed PLA laminae sandwiched between thin films
  (PLA named, process not named in the abstract), Gao 2019
actuation:
- tendon
- servo
- vacuum
- passive
parameters:
- name: stiffness_increase
  min: 180
  max: 180
  unit: x
  note: single finger, free state versus jammed state
- name: load_capacity_increase
  min: 30
  max: 30
  unit: x
  note: whole gripper, single-finger stiffness and gripper capacity tested separately
- name: fingers
  min: 3
  max: 3
  unit: '-'
  note: three variable-stiffness fingers
- name: shape_actuation
  min: 1
  max: 1
  unit: '-'
  note: tension cable driven by a servo motor
- name: vacuum_pressure
  min: null
  max: null
  unit: kPa
  note: stated as negative pressure, not quantified in the abstract
- name: lamina_thickness
  min: null
  max: null
  unit: mm
  note: not given; perimeter loops of PLA laminae plus film sheets is what the abstract
    describes
- name: film_interlayer
  min: null
  max: null
  unit: mm
  note: thin film sheets carry the clamping pressure that produces the friction
references:
- doi: 10.1115/detc2019-98294
  arxiv: null
  title: A Novel Variable Stiffness Compliant Robotic Gripper Based on Layer Jamming
  year: 2019
  resolved: true
tags:
- stiffen
- lock
- grasp
- wrap
confidence: 0.8
status: rejected
restricted: false
notes: 'Heavy overlap, kept for its numbers: blk_rotational_layer_jamming_printed_finger,
  blk_overlapping_laminate_layer_jamming_sheath, blk_cross_layer_jamming_finger_body,
  blk_helical_electrostatic_layer_jamming_sleeve and blk_armadillo_osteoderm_layer_jamming
  already occupy this mechanism, and blk_jamming_string / blk_beaded_string cover
  the granular relative. What it adds is a printed-PLA lamina backbone with a servo
  cable for shape and vacuum for state, and hard measured gains (180x stiffness, 30x
  load capacity) that a template generator can use as an acceptance target instead
  of a claim. It also sequences two actions a cleaning gripper wants, conform then
  stiffen. fdm_evidence stays empty under the rule that PLA alone is not a process
  statement. Scale arrays are my estimates; no dimension appears in the abstract,
  and there is no organism to scale.'
provenance:
  query: XL-320 servo gripper printed fingers
  seed: v022
  source: s2
  worker: v022
  batch: 2
---

# Layer-jammed printed lamina finger

Organism: None reported (stacked laminae; the biological analogue is overlapping dermal plates, already carried by blk_armadillo_osteoderm_layer_jamming).

Structure. Each of the three fingers is a compliant backbone of flat 3D-printed PLA laminae in a row, sandwiched between thin film sheets, with a tension cable running along it and a sealed volume around the stack so pressure can be dropped inside.

Function. The finger bends freely while it is being placed, then locks at the chosen shape and carries far more load afterwards, so one finger can wrap a soft or irregular object gently and only then support its weight.

Mechanism. A servo pulls the cable to bend the lamina stack to the desired shape; negative pressure between the layers presses the film onto the plates, and friction across the many contact surfaces stops them sliding past one another, freezing the configuration. The reported gain is 180-fold in single-finger stiffness and 30-fold in the gripper's load capacity. Because stiffness is switched rather than designed in, free-state flexibility and load capacity stop competing for the same wall thickness.

Scale: organism 50 to 80 mm; proposed brick 50 to 80 mm.

Other print evidence (not FDM):
- compliant finger backbone of 3D-printed PLA laminae sandwiched between thin films (PLA named, process not named in the abstract), Gao 2019

References:
- A Novel Variable Stiffness Compliant Robotic Gripper Based on Layer Jamming (2019), doi:10.1115/detc2019-98294

Notes. Heavy overlap, kept for its numbers: blk_rotational_layer_jamming_printed_finger, blk_overlapping_laminate_layer_jamming_sheath, blk_cross_layer_jamming_finger_body, blk_helical_electrostatic_layer_jamming_sleeve and blk_armadillo_osteoderm_layer_jamming already occupy this mechanism, and blk_jamming_string / blk_beaded_string cover the granular relative. What it adds is a printed-PLA lamina backbone with a servo cable for shape and vacuum for state, and hard measured gains (180x stiffness, 30x load capacity) that a template generator can use as an acceptance target instead of a claim. It also sequences two actions a cleaning gripper wants, conform then stiffen. fdm_evidence stays empty under the rule that PLA alone is not a process statement. Scale arrays are my estimates; no dimension appears in the abstract, and there is no organism to scale.
