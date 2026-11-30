---
id: blk_vacuum_jammed_scale_layered_morphing
name: Vacuum-jammed scale-layered morphing skin
organism: Manis (pangolin) and Actinopterygii (fish) scales, as named by Chen et al.
  2024
structure: Patterned rigid scale layers stacked inside an elastic envelope; the surface
  pattern of each layer is inverse-designed so that one confining pressure produces
  one target shape. The stack is inherently soft and flexible before the envelope
  is evacuated.
function: It changes shape and changes stiffness at the same time in one compact body,
  which the authors use for an amphibious adaptive soft robot and for tunable drone
  landing gear that accommodates different loads. For us it is a skin that conforms
  to an odd surface and then holds that surface.
mechanism: Negative confining pressure pulls the envelope tight around the layered
  scales, so neighbouring layers engage and seat and the stack snaps into its programmed
  shape while its bending modulus rises; releasing the pressure returns it to the
  soft, free-bending state. Actuation works up to 5 hertz and the apparent bending
  modulus changes by up to 53 times between the two states.
bio_scale_mm:
- 10.0
- 80.0
print_scale_mm:
- 30.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- pneumatic
parameters:
- name: apparent bending modulus ratio
  min: 53
  max: 53
  unit: '-'
  note: reported ceiling between soft and stiff states (Chen et al. 2024)
- name: actuation frequency
  min: null
  max: 5
  unit: Hz
  note: reported maximum switching rate; low bound not given
- name: layers in stack
  min: 2
  max: 6
  unit: count
  note: proposed
- name: layer thickness
  min: 0.5
  max: 2
  unit: mm
  note: proposed; PETG or PLA sheet-like layers
- name: envelope wall thickness
  min: 0.8
  max: 2
  unit: mm
  note: proposed; must hold vacuum, likely TPU plus sealing
- name: confining gauge pressure
  min: -80
  max: -20
  unit: kPa
  note: proposed vacuum-jamming range; the abstract says negative confining pressure
    without values
- name: scale surface pattern period
  min: 2
  max: 15
  unit: mm
  note: proposed; the pattern is what programs the morphed shape
- name: patch size
  min: 30
  max: 120
  unit: mm
  note: proposed
references:
- doi: 10.1126/scirobotics.adl0307
  arxiv: null
  title: Scale-inspired programmable robotic structures with concurrent shape morphing
    and stiffness variation
  year: 2024
  resolved: true
tags:
- stiffen
- lock
- conform
- wrap
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'Strongest card of this seed: a 2024 Science Robotics structure with quantified
  stiffness ratio and bandwidth, and it is the only hit that combines stiffness switching
  with shape change in one element. Overlap: blk_rotational_layer_jamming_printed_finger,
  blk_overlapping_laminate_layer_jamming, blk_conform_then_lock_dual_layer_jamming,
  blk_helical_electrostatic_layer_jamming and blk_vacuum_jammed_mail_wrist_cuff all
  jam layers or particles under vacuum; the new content is that the printed layer
  pattern programs shape and stiffness together, so the brick needs no separate bending
  actuator. Doubts: the abstract says only ''after fabrication'', so no print process
  goes in either evidence field. Main FDM risk is gas-tightness of a printed envelope
  (infill, ironing, or a bonded TPU liner). print_scale_mm chosen as a segment-to-whole-finger
  panel (30 to 150 mm) since the paper demonstrates robot body and drone landing gear,
  both larger than a fingertip.'
provenance:
  query: fish scale inspired variable stiffness structure printed
  seed: j018
  source: s2
  worker: j018
  batch: 3
---

# Vacuum-jammed scale-layered morphing skin

Organism: Manis (pangolin) and Actinopterygii (fish) scales, as named by Chen et al. 2024.

Structure. Patterned rigid scale layers stacked inside an elastic envelope; the surface pattern of each layer is inverse-designed so that one confining pressure produces one target shape. The stack is inherently soft and flexible before the envelope is evacuated.

Function. It changes shape and changes stiffness at the same time in one compact body, which the authors use for an amphibious adaptive soft robot and for tunable drone landing gear that accommodates different loads. For us it is a skin that conforms to an odd surface and then holds that surface.

Mechanism. Negative confining pressure pulls the envelope tight around the layered scales, so neighbouring layers engage and seat and the stack snaps into its programmed shape while its bending modulus rises; releasing the pressure returns it to the soft, free-bending state. Actuation works up to 5 hertz and the apparent bending modulus changes by up to 53 times between the two states.

Scale: organism 10 to 80 mm; proposed brick 30 to 150 mm.

References:
- Scale-inspired programmable robotic structures with concurrent shape morphing and stiffness variation (2024), doi:10.1126/scirobotics.adl0307

Notes. Strongest card of this seed: a 2024 Science Robotics structure with quantified stiffness ratio and bandwidth, and it is the only hit that combines stiffness switching with shape change in one element. Overlap: blk_rotational_layer_jamming_printed_finger, blk_overlapping_laminate_layer_jamming, blk_conform_then_lock_dual_layer_jamming, blk_helical_electrostatic_layer_jamming and blk_vacuum_jammed_mail_wrist_cuff all jam layers or particles under vacuum; the new content is that the printed layer pattern programs shape and stiffness together, so the brick needs no separate bending actuator. Doubts: the abstract says only 'after fabrication', so no print process goes in either evidence field. Main FDM risk is gas-tightness of a printed envelope (infill, ironing, or a bonded TPU liner). print_scale_mm chosen as a segment-to-whole-finger panel (30 to 150 mm) since the paper demonstrates robot body and drone landing gear, both larger than a fingertip.
