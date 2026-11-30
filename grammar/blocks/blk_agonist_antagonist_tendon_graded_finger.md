---
id: blk_agonist_antagonist_tendon_graded_finger
name: Agonist-antagonist tendon graded finger
organism: Homo sapiens (finger flexor/extensor antagonistic tendon pair; abstraction,
  the source builds a robot finger)
structure: 'A one-piece printed finger body whose stiffness is graded inside the same
  print: a rigid thermoplastic and a soft stretchable thermoplastic are co-extruded
  through a static intermixer fitted in the nozzle, so the two phases are mechanically
  interlocked rather than merely laid side by side. An agonist and an antagonist tendon
  run along opposite sides of the flexion axis of that body.'
function: 'A digit tunes its own stiffness by co-contracting antagonists instead of
  engaging a clutch, so it can stay compliant while wrapping and become rigid while
  loading. The printed version does the same: one tendon curls the finger, and pulling
  both together raises its apparent stiffness without changing the pose, while the
  graded body keeps the tip soft where it must conform and firm where it must carry
  the load.'
mechanism: 'Balanced two-tendon tension superposes an internal preload on the compliant
  body, which is what changes the force-deflection slope the object sees. The interlocked
  hard/soft interface, not the bond line of a side-by-side print, is what survives
  the peel and shear that this preload produces: adjacent intermixed fibres hold at
  least twelve times better and the finger ran 10,000 actuation cycles with no interface
  failure, where side-by-side samples delaminated first.'
bio_scale_mm:
- 70.0
- 110.0
print_scale_mm:
- 80.0
- 120.0
fdm_evidence:
- Tendon-driven soft robotic finger with functionally graded hard and soft thermoplastics,
  FDM multi-input printer with a static intermixer in the nozzle, Khondoker 2019
- Gripper built from these printed fingers, intermixed co-extrusion of rigid and soft
  polymer, no interface failure after 10,000 operating cycles, Khondoker 2019
other_print_evidence:
- Monolithic dual-extrusion 3D-printed finger integrating rigid and soft materials
  for a parallel-jaw gripper, filament names not given in the abstract, Zwirnmann
  2023
actuation:
- tendon
- servo
parameters:
- name: elastic-modulus contrast between the soft and hard phase
  min: 100
  max: 1000
  unit: x
  note: source says the two polymers differ by nearly three orders of magnitude in
    elastic modulus
- name: fibre-to-fibre bond strength, intermixed over side-by-side co-extrusion
  min: 12
  max: 12
  unit: x
  note: minimum reported gain; this is the interface a tendon preload tries to peel
- name: actuation cycles without interface failure
  min: 10000
  max: 10000
  unit: cycles
  note: intermixed samples; side-by-side samples delaminated before 10,000
- name: tendons per finger
  min: 2
  max: 2
  unit: count
  note: agonist-antagonist balanced pair used specifically to control stiffness during
    operation
- name: finger length
  min: 80
  max: 120
  unit: mm
  note: not stated by this source; matched to the 115 mm fully printed tendon finger
    of Li 2024
- name: object size relative to nominal grasp envelope
  min: null
  max: null
  unit: null
  note: the gripper is reported to grasp irregular objects larger than its nominal
    holding range; no number given
references:
- doi: 10.1089/3dp.2018.0102
  arxiv: null
  title: Tendon-Driven Functionally Gradient Soft Robotic Gripper 3D Printed with
    Intermixed Extrudate of Hard and Soft Thermoplastics
  year: 2019
  resolved: true
- doi: 10.1109/iros55552.2023.10342218
  arxiv: '2302.03644'
  title: 'Towards Flexible Biolaboratory Automation: Container Taxonomy-Based, 3D-Printed
    Gripper Fingers'
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- stiffen
confidence: 0.85
status: merged
restricted: false
notes: Overlaps blk_functionally_graded_hard_soft_printed (same paper, already verified)
  and blk_balanced_two_tendon_stiffness_control / blk_two_motor_pretensioned_tpu_finger
  on the two-tendon idea, and blk_graded_multi_material_compliant_finger on the stiffness
  gradient. What is new here is the durability number for a graded print that carries
  tendon load (12x interface gain, 10,000 cycles) - the failure mode a PETG/TPU tendon
  finger actually dies of. Zwirnmann 2023 is abstract-only and adds the case that
  a monolithic rigid-plus-soft print can resist cleaning chemicals and heat, which
  matters for a wiping gripper. bio_scale_mm is the human finger scale for the abstraction,
  not a measurement in either source.
provenance:
  query: multistable 3D printed mechanism gripper tendon
  seed: j036
  source: s2
  worker: j036
  batch: 3
---

# Agonist-antagonist tendon graded finger

Organism: Homo sapiens (finger flexor/extensor antagonistic tendon pair; abstraction, the source builds a robot finger).

Structure. A one-piece printed finger body whose stiffness is graded inside the same print: a rigid thermoplastic and a soft stretchable thermoplastic are co-extruded through a static intermixer fitted in the nozzle, so the two phases are mechanically interlocked rather than merely laid side by side. An agonist and an antagonist tendon run along opposite sides of the flexion axis of that body.

Function. A digit tunes its own stiffness by co-contracting antagonists instead of engaging a clutch, so it can stay compliant while wrapping and become rigid while loading. The printed version does the same: one tendon curls the finger, and pulling both together raises its apparent stiffness without changing the pose, while the graded body keeps the tip soft where it must conform and firm where it must carry the load.

Mechanism. Balanced two-tendon tension superposes an internal preload on the compliant body, which is what changes the force-deflection slope the object sees. The interlocked hard/soft interface, not the bond line of a side-by-side print, is what survives the peel and shear that this preload produces: adjacent intermixed fibres hold at least twelve times better and the finger ran 10,000 actuation cycles with no interface failure, where side-by-side samples delaminated first.

Scale: organism 70 to 110 mm; proposed brick 80 to 120 mm.

FDM evidence:
- Tendon-driven soft robotic finger with functionally graded hard and soft thermoplastics, FDM multi-input printer with a static intermixer in the nozzle, Khondoker 2019
- Gripper built from these printed fingers, intermixed co-extrusion of rigid and soft polymer, no interface failure after 10,000 operating cycles, Khondoker 2019

Other print evidence (not FDM):
- Monolithic dual-extrusion 3D-printed finger integrating rigid and soft materials for a parallel-jaw gripper, filament names not given in the abstract, Zwirnmann 2023

References:
- Tendon-Driven Functionally Gradient Soft Robotic Gripper 3D Printed with Intermixed Extrudate of Hard and Soft Thermoplastics (2019), doi:10.1089/3dp.2018.0102
- Towards Flexible Biolaboratory Automation: Container Taxonomy-Based, 3D-Printed Gripper Fingers (2023), doi:10.1109/iros55552.2023.10342218

Notes. Overlaps blk_functionally_graded_hard_soft_printed (same paper, already verified) and blk_balanced_two_tendon_stiffness_control / blk_two_motor_pretensioned_tpu_finger on the two-tendon idea, and blk_graded_multi_material_compliant_finger on the stiffness gradient. What is new here is the durability number for a graded print that carries tendon load (12x interface gain, 10,000 cycles) - the failure mode a PETG/TPU tendon finger actually dies of. Zwirnmann 2023 is abstract-only and adds the case that a monolithic rigid-plus-soft print can resist cleaning chemicals and heat, which matters for a wiping gripper. bio_scale_mm is the human finger scale for the abstraction, not a measurement in either source.
