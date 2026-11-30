---
id: blk_variable_friction_pinch_and_slide_thumb
name: Variable-friction pinch-and-slide thumb pad
organism: None reported by either abstract (engineered controllable-slip gripping;
  anisotropic ventral-scale friction is the nearest biological mechanism, already
  held as pad_scales, my analogy)
structure: 'Two robotic surfaces bracket one function: a cloth gripper thumb tip with
  a variable friction surface plus a reconfigurable wide base plane supporting the
  sheet (Donaire 2020), and a high-resolution vision-based tactile fingertip (GelSight)
  that measures cable pose and frictional sliding forces inside the grip (She 2021).'
function: 'They let a gripper hold limp sheet or cable material firmly enough to carry
  it, then slide the material through the pinch on demand: the cloth gripper traces
  cloth edges by pinch-and-slide, and the cable gripper follows a 1 m dangling cable
  in two to three regrasps and inserts a headphone jack.'
mechanism: A PD controller with a leaky integrator regulates grip force so frictional
  sliding stays near a setpoint, while a learned linear model of sliding dynamics
  keeps the material centred on the fingertips; the cloth thumb alternates a sticking
  and a sliding surface state via its reconfigurable friction pad, so shear can be
  switched without a full release.
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- host_jaw
- passive
parameters:
- name: followed cable length
  min: 1000
  max: 1000
  unit: mm
  note: one metre followed in random configurations per behaviour
- name: regrasps per follow
  min: 2
  max: 3
  unit: count
  note: demonstrated over the 1 m cable
- name: sliding-friction setpoint
  min: null
  max: null
  unit: N
  note: controller maintains near a suitable sliding force; numeric value not in the
    abstract
- name: thumb friction pad area
  min: null
  max: null
  unit: mm2
  note: variable-friction surface stated on the thumb tip; no dimensions in the abstract
references:
- doi: 10.1109/lra.2020.3015172
  arxiv: null
  title: A Versatile Gripper for Cloth Manipulation
  year: 2020
  resolved: true
- doi: 10.1177/02783649211027233
  arxiv: null
  title: Cable manipulation with a tactile-reactive gripper
  year: 2021
  resolved: true
tags:
- grasp
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps pad_scales (snake ventral scale anisotropic friction), blk_actively_retractable_setae_friction_gate,
  blk_origami_variable_friction_finger, blk_load_switched_roller_and_pad_friction
  and (the support plane) blk_thumb_abduction_palm_plane_scoop; it adds the control
  recipe - grip force regulated to a frictional-sliding setpoint with a leaky integrator
  - which is what a wiping or scraping cleaning task needs from a friction brick.
  Abstract-level evidence only: neither abstract names a printing process, so both
  print-evidence lists are empty and both scales are my proposed thumb-pad size for
  a cobot gripper (20-45 mm), not source figures; the 0.5 confidence reflects an unprinted,
  partially specified pad. Relevant to this library because cloth and cable handling
  is the same physics as carrying cleaning media.'
provenance:
  query: Dynamixel 3D printed gripper
  seed: v041
  source: openalex
  worker: v041
  batch: 2
---

# Variable-friction pinch-and-slide thumb pad

Organism: None reported by either abstract (engineered controllable-slip gripping; anisotropic ventral-scale friction is the nearest biological mechanism, already held as pad_scales, my analogy).

Structure. Two robotic surfaces bracket one function: a cloth gripper thumb tip with a variable friction surface plus a reconfigurable wide base plane supporting the sheet (Donaire 2020), and a high-resolution vision-based tactile fingertip (GelSight) that measures cable pose and frictional sliding forces inside the grip (She 2021).

Function. They let a gripper hold limp sheet or cable material firmly enough to carry it, then slide the material through the pinch on demand: the cloth gripper traces cloth edges by pinch-and-slide, and the cable gripper follows a 1 m dangling cable in two to three regrasps and inserts a headphone jack.

Mechanism. A PD controller with a leaky integrator regulates grip force so frictional sliding stays near a setpoint, while a learned linear model of sliding dynamics keeps the material centred on the fingertips; the cloth thumb alternates a sticking and a sliding surface state via its reconfigurable friction pad, so shear can be switched without a full release.

Scale: organism 20 to 45 mm; proposed brick 20 to 45 mm.

References:
- A Versatile Gripper for Cloth Manipulation (2020), doi:10.1109/lra.2020.3015172
- Cable manipulation with a tactile-reactive gripper (2021), doi:10.1177/02783649211027233

Notes. Overlaps pad_scales (snake ventral scale anisotropic friction), blk_actively_retractable_setae_friction_gate, blk_origami_variable_friction_finger, blk_load_switched_roller_and_pad_friction and (the support plane) blk_thumb_abduction_palm_plane_scoop; it adds the control recipe - grip force regulated to a frictional-sliding setpoint with a leaky integrator - which is what a wiping or scraping cleaning task needs from a friction brick. Abstract-level evidence only: neither abstract names a printing process, so both print-evidence lists are empty and both scales are my proposed thumb-pad size for a cobot gripper (20-45 mm), not source figures; the 0.5 confidence reflects an unprinted, partially specified pad. Relevant to this library because cloth and cable handling is the same physics as carrying cleaning media.
