---
id: blk_assembly_free_printed_tpu_finger_joints
name: Assembly-free printed TPU finger joints
organism: Homo sapiens (adult hand morphology copied by an engineered shell)
structure: A hand and its five fingers printed as one piece of flexible TPU, each
  finger split into proximal, middle and distal links joined by three thin printed
  joints instead of pin hinges, so the only non-printed parts are the muscles. The
  whole 425 mm hand-and-forearm shell weighs 235 g.
function: Lets the digits flex under muscle pull and straighten again when the opposite
  muscle is driven, giving an adult-sized, cheap, silent hand with almost no assembly;
  the authors target objects of 50-100 mm and a 100 g-plus payload.
mechanism: 'Compliance is put in the material rather than in a bearing: the printed
  wall is thin where the joint bends and thick over the links, so the pull at the
  joint rotates the link while the link itself still pushes on the object. Finger
  return is by the antagonist muscle, not by a spring, which is why the design needs
  a pair of actuators per digit rather than one plus hardware.'
bio_scale_mm:
- 396.0
- 517.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Whole hand, fingers and joints printed in flexible TPU, process named only as 3D
  printing / additive manufacturing, Deng & Tadesse 2021
actuation:
- sma
- servo
- tendon
- passive
parameters:
- name: total_hand_and_forearm_length
  min: 396
  max: 517
  unit: mm
  note: design target quoted from adult 5-95th percentile; their build is 425 mm
- name: hand_width
  min: 120
  max: 120
  unit: mm
  note: printed envelope, measured with the thumb set at an angle to the palm plane
- name: hand_height
  min: 75
  max: 75
  unit: mm
  note: printed envelope
- name: flexible_joints_per_finger
  min: 3
  max: 3
  unit: count
  note: proximal, middle and distal phalangeal joints, all printed flexures, 3 DOF
    per finger
- name: joint_wall_thickness
  min: null
  max: null
  unit: mm
  note: not reported in the readable text window; this is the design variable that
    sets hinge stiffness and link strength, and the one a template must sweep
- name: grasped_object_width
  min: 55
  max: 81
  unit: mm
  note: object widths actually grasped by the printed hand
- name: palm_to_finger_length_ratio
  min: null
  max: null
  unit: ratio
  note: not reported; needed to keep a scaled-down brick anthropometric
references:
- doi: 10.3390/act10010006
  arxiv: null
  title: A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA
  year: 2021
  resolved: true
tags:
- grasp
- conform
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: repeats the mechanism of blk_monolithic_compliant_jointed_soft_finger
  (also blk_hinge_type_choice_in_a_compliant_finger, blk_compliant_tpu_jointless_latch_striker),
  but adds a whole-hand printed instance with measured numbers rather than a single
  finger: 8 muscles, 14 DOF, 5 fingers, 235 g, 55-81 mm grasp span, 133 g held, 7.82
  W average, 0.125 Hz, and the fact that return is by actuator instead of a spring
  (its Table 1 lists return modes across tendon hands: helical springs, torsional
  springs, elastomeric spring, actuator). PRINT SCALE: the source print is 425 x 120
  x 75 mm, far beyond a bed and beyond a cobot wrist, so I propose one finger plus
  its palm mounting at 80-150 mm, anchored on their 120 mm palm width. EVIDENCE CAVEAT:
  the paper says only 3D printing / additive manufacturing of TPU, never fused filament
  or a printer model, so the entry sits in other_print_evidence; the manufacturing
  subsection is beyond the 20k-character text window available in the repository,
  so an explicit FDM statement may exist that I could not read. No per-link dimensions
  are given, so joint wall thickness is left null.'
provenance:
  query: servo actuated 3D printed prosthetic hand underactuated
  seed: v035
  source: crossref
  worker: v035
  batch: 2
---

# Assembly-free printed TPU finger joints

Organism: Homo sapiens (adult hand morphology copied by an engineered shell).

Structure. A hand and its five fingers printed as one piece of flexible TPU, each finger split into proximal, middle and distal links joined by three thin printed joints instead of pin hinges, so the only non-printed parts are the muscles. The whole 425 mm hand-and-forearm shell weighs 235 g.

Function. Lets the digits flex under muscle pull and straighten again when the opposite muscle is driven, giving an adult-sized, cheap, silent hand with almost no assembly; the authors target objects of 50-100 mm and a 100 g-plus payload.

Mechanism. Compliance is put in the material rather than in a bearing: the printed wall is thin where the joint bends and thick over the links, so the pull at the joint rotates the link while the link itself still pushes on the object. Finger return is by the antagonist muscle, not by a spring, which is why the design needs a pair of actuators per digit rather than one plus hardware.

Scale: organism 396 to 517 mm; proposed brick 80 to 150 mm.

Other print evidence (not FDM):
- Whole hand, fingers and joints printed in flexible TPU, process named only as 3D printing / additive manufacturing, Deng & Tadesse 2021

References:
- A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA (2021), doi:10.3390/act10010006

Notes. OVERLAP: repeats the mechanism of blk_monolithic_compliant_jointed_soft_finger (also blk_hinge_type_choice_in_a_compliant_finger, blk_compliant_tpu_jointless_latch_striker), but adds a whole-hand printed instance with measured numbers rather than a single finger: 8 muscles, 14 DOF, 5 fingers, 235 g, 55-81 mm grasp span, 133 g held, 7.82 W average, 0.125 Hz, and the fact that return is by actuator instead of a spring (its Table 1 lists return modes across tendon hands: helical springs, torsional springs, elastomeric spring, actuator). PRINT SCALE: the source print is 425 x 120 x 75 mm, far beyond a bed and beyond a cobot wrist, so I propose one finger plus its palm mounting at 80-150 mm, anchored on their 120 mm palm width. EVIDENCE CAVEAT: the paper says only 3D printing / additive manufacturing of TPU, never fused filament or a printer model, so the entry sits in other_print_evidence; the manufacturing subsection is beyond the 20k-character text window available in the repository, so an explicit FDM statement may exist that I could not read. No per-link dimensions are given, so joint wall thickness is left null.
