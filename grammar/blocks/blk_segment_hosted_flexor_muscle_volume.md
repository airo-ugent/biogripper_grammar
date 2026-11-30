---
id: blk_segment_hosted_flexor_muscle_volume
name: Segment-hosted flexor muscle volume
organism: 'Mantodea (praying mantises, five species with varying size dimorphism;
  also Mantispa styriaca). Body part: femur of the raptorial foreleg and its intrinsic
  musculature.'
structure: The femur is a thick, almost triangular box, widest in the middle, whose
  interior is filled with the muscles that flex the tibia - the depressor tibiae originate
  on the inner anterodorsal and ventral faces of the femur and pull on the tibia beyond
  the joint. Around fifteen extrinsic muscles move the segment relative to the body
  and around fifteen intrinsic muscles act inside it, and this set is essentially
  the same in males and females and across the five species examined.
function: It supplies the closing force that holds struggling prey against the spiny
  femoral face, and it does so from inside the segment that also forms the gripping
  surface. Bigger femur girth means more muscle and more holding force.
mechanism: 'Force is bought with internal volume: the girth of the segment bounds
  the flexor volume, and that volume is what sets holding force, independently of
  the length of the closing element. Since the same muscle layout appears in both
  sexes despite strong female-biased size dimorphism and in five species, the design
  is scale-invariant - one template, printed larger or smaller, keeps its function.
  The trade-off is that the segment that carries the actuator must also stay narrow
  enough not to open the capture gap, so the girth and the capture size are set by
  different dimensions and can be swept separately.'
bio_scale_mm:
- 5.0
- 35.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: internal cavity volume fraction of the segment
  min: 0.3
  max: 0.6
  unit: fraction
  note: print choice standing in for flexor volume; Dan 2024 ties femur width to flexor
    muscle volume and holding force
- name: segment cross-section sides
  min: 3
  max: 3
  unit: count
  note: the femur is described as almost triangular with the widest and thickest area
    mid-length (Busse 2021); a three-sided hollow section gives flat faces for tendon
    routes
- name: wall thickness
  min: 1.2
  max: 3
  unit: mm
  note: my print choice at the 30-80 mm segment scale; the biological wall is sclerotised
    anteriorly and patched with softer cuticle posteriorly
- name: muscle count per leg
  min: 30
  max: 32
  unit: count
  note: fifteen extrinsic and fifteen intrinsic muscles, including one newly described,
    confirmed across five mantis species (Baumler 2023) and expanded by one new muscle
    in Mantispa (Busse 2021)
- name: scale range of one unchanged template
  min: 1
  max: 1.5
  unit: ratio
  note: Baumler 2023 found almost no muscular differences between males and females
    despite strong size dimorphism, which is what licenses scaling one template
- name: girth to prey size decoupling
  min: null
  max: null
  unit: ratio
  note: 'Dan 2024: thick-femur species cannot grasp larger prey than median species,
    so girth buys force while tibial length buys size - the two knobs are separable'
references:
- doi: 10.1002/jmor.21590
  arxiv: null
  title: Extrinsic and intrinsic musculature of the raptorial forelegs in Mantodea
    (Insecta) in the light of functionality and sexual dimorphism
  year: 2023
  resolved: true
- doi: 10.1101/2024.04.18.590067
  arxiv: null
  title: The geometry of prey capture in praying mantis forelegs
  year: 2024
  resolved: true
- doi: 10.1007/s00435-021-00524-6
  arxiv: null
  title: 'Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta:
    Neuroptera)'
  year: 2021
  resolved: true
tags:
- grasp
- stiffen
- lock
- wrap
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: shares territory with the dxl_joint bricks that put the motor in
  the link (blk_per_joint_direct_drive_printed_phalanx, blk_joint_level_direct_drive_servo_finger,
  blk_joint_level_servo_finger_module_d_claw) and with blk_servo_current_stiffness_probe_finger
  for stiffness-by-motor. The biological contribution is the sizing rule, not the
  layout: segment girth sets holding force and is decoupled from the length that sets
  capture size (Dan 2024), and the muscle layout is unchanged across a dimorphic size
  range (Baumler 2023), which is direct support for one template scaled rather than
  re-designed. DOUBTS: micro-CT anatomy and image morphometrics only; no robot and
  no print in any of the three sources, so both evidence lists empty. Confidence is
  high because printing a hollow thick segment with an internal tendon or a captive
  servo is ordinary FDM work, not because anyone reproduced a mantis. INSTRUCTIONS
  IN FETCHED TEXT: none.'
provenance:
  query: praying mantis raptorial foreleg
  seed: b003
  source: openalex
  worker: b003
  batch: 3
---

# Segment-hosted flexor muscle volume

Organism: Mantodea (praying mantises, five species with varying size dimorphism; also Mantispa styriaca). Body part: femur of the raptorial foreleg and its intrinsic musculature..

Structure. The femur is a thick, almost triangular box, widest in the middle, whose interior is filled with the muscles that flex the tibia - the depressor tibiae originate on the inner anterodorsal and ventral faces of the femur and pull on the tibia beyond the joint. Around fifteen extrinsic muscles move the segment relative to the body and around fifteen intrinsic muscles act inside it, and this set is essentially the same in males and females and across the five species examined.

Function. It supplies the closing force that holds struggling prey against the spiny femoral face, and it does so from inside the segment that also forms the gripping surface. Bigger femur girth means more muscle and more holding force.

Mechanism. Force is bought with internal volume: the girth of the segment bounds the flexor volume, and that volume is what sets holding force, independently of the length of the closing element. Since the same muscle layout appears in both sexes despite strong female-biased size dimorphism and in five species, the design is scale-invariant - one template, printed larger or smaller, keeps its function. The trade-off is that the segment that carries the actuator must also stay narrow enough not to open the capture gap, so the girth and the capture size are set by different dimensions and can be swept separately.

Scale: organism 5 to 35 mm; proposed brick 30 to 80 mm.

References:
- Extrinsic and intrinsic musculature of the raptorial forelegs in Mantodea (Insecta) in the light of functionality and sexual dimorphism (2023), doi:10.1002/jmor.21590
- The geometry of prey capture in praying mantis forelegs (2024), doi:10.1101/2024.04.18.590067
- Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta: Neuroptera) (2021), doi:10.1007/s00435-021-00524-6

Notes. OVERLAP: shares territory with the dxl_joint bricks that put the motor in the link (blk_per_joint_direct_drive_printed_phalanx, blk_joint_level_direct_drive_servo_finger, blk_joint_level_servo_finger_module_d_claw) and with blk_servo_current_stiffness_probe_finger for stiffness-by-motor. The biological contribution is the sizing rule, not the layout: segment girth sets holding force and is decoupled from the length that sets capture size (Dan 2024), and the muscle layout is unchanged across a dimorphic size range (Baumler 2023), which is direct support for one template scaled rather than re-designed. DOUBTS: micro-CT anatomy and image morphometrics only; no robot and no print in any of the three sources, so both evidence lists empty. Confidence is high because printing a hollow thick segment with an internal tendon or a captive servo is ordinary FDM work, not because anyone reproduced a mantis. INSTRUCTIONS IN FETCHED TEXT: none.
