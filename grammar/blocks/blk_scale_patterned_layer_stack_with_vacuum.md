---
id: blk_scale_patterned_layer_stack_with_vacuum
name: Scale-patterned layer stack with vacuum morphing
organism: Pholidota (pangolin) and Actinopterygii (fish) scales, abstracted
structure: A compact stack of thin layers whose contacting surfaces carry an inverse-designed
  pattern of scale shapes, sealed inside an elastic envelope. The pattern, not the
  layer material, is what programs the response.
function: 'Scaled animals keep a soft, sliding integument that turns load-bearing
  when the scales are pressed together. The robotic stack does two things on one input:
  it morphs into a pre-designed curved shape and becomes stiff at the same time, so
  a single finger or landing leg can conform to a surface and then push on it.'
mechanism: Unpressurised the stack is inherently soft and the patterned scale surfaces
  slide past each other. Applying negative confining pressure pulls the envelope down
  onto the stack, the programmed scale features engage and interlock, and the body
  takes its designated shape while its apparent bending modulus rises by up to 53
  times. Actuation was run at up to 5 Hz, so the soft/stiff switch is fast enough
  to be gait- or stroke-synchronous during wiping.
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 40.0
- 160.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- tendon
- passive
parameters:
- name: apparent bending modulus ratio stiff:soft
  min: 1
  max: 53
  unit: x
  note: 'source: ''up to 53 times'' between soft and stiff states'
- name: actuation frequency
  min: 0.1
  max: 5
  unit: Hz
  note: 'source: actuated at frequencies as high as 5 hertz'
- name: scale surface pattern feature size
  min: 3
  max: 20
  unit: mm
  note: our proposal for an FDM tile at brick scale; source gives no feature size
    in the abstract
- name: number of stacked layers
  min: 2
  max: 6
  unit: count
  note: not stated in the abstract; propose a template sweep
- name: envelope wall thickness
  min: 0.3
  max: 1.0
  unit: mm
  note: our proposal for a TPU skin that still seals at -60 kPa
- name: programmed curvature radius
  min: 30
  max: 300
  unit: mm
  note: the designated shape is a design variable; the source gives no radius
references:
- doi: 10.1126/scirobotics.adl0307
  arxiv: null
  title: Scale-inspired programmable robotic structures with concurrent shape morphing
    and stiffness variation
  year: 2024
  resolved: true
- doi: 10.1002/adfm.202301581
  arxiv: null
  title: 'Toward Flexible Embodied Energy: Scale-Inspired Overlapping Lithium-Ion
    Batteries with High-Energy-Density and Variable Stiffness'
  year: 2023
  resolved: true
tags:
- stiffen
- conform
- wrap
- lock
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'The strongest stiffness numbers in the seed (53x, 5 Hz) and the closest published
  analog of what this gripper needs: conform soft, then scrape stiff, from one input.
  Overlaps blk_pangolin_imbricated_scale_shingle_skin and blk_tendon_driven_finger_with_jamming_sheath
  on the confinement principle, and blk_conform_then_lock_dual_layer_jamming / blk_overlapping_laminate_layer_jamming
  on the two-phase conform-then-lock cycle; the new content is that the shape is programmed
  into the scale pattern, so the brick swaps curvature by re-cutting the pattern instead
  of adding a mould line. Bao et al. 2023 is cited as secondary abstract-only support
  that overlapping scale geometry gives variable stiffness controlled by configuration
  and deformation mode in a device housed into grippers; it is a lithium-ion battery,
  so it is not a printable brick and gets no card. Both fdm_evidence and other_print_evidence
  are empty: the abstract says only ''after fabrication'' and never claims printing.
  Actuation is vacuum in the source; ''tendon'' is our proposed equivalent (cinch
  the envelope with a cord, cf. blk_spooled_cable_cinch_drive_mount) and ''passive''
  covers the locked shape after deformation. Neither the source nor our reading gives
  device dimensions, so bio_scale_mm (5-40 mm, an imbricated scale) and print_scale_mm
  (40-160 mm segment) are estimates - flag before promotion.'
provenance:
  query: pangolin scale inspired flexible armour stiffness
  seed: j019
  source: s2
  worker: j019
  batch: 3
---

# Scale-patterned layer stack with vacuum morphing

Organism: Pholidota (pangolin) and Actinopterygii (fish) scales, abstracted.

Structure. A compact stack of thin layers whose contacting surfaces carry an inverse-designed pattern of scale shapes, sealed inside an elastic envelope. The pattern, not the layer material, is what programs the response.

Function. Scaled animals keep a soft, sliding integument that turns load-bearing when the scales are pressed together. The robotic stack does two things on one input: it morphs into a pre-designed curved shape and becomes stiff at the same time, so a single finger or landing leg can conform to a surface and then push on it.

Mechanism. Unpressurised the stack is inherently soft and the patterned scale surfaces slide past each other. Applying negative confining pressure pulls the envelope down onto the stack, the programmed scale features engage and interlock, and the body takes its designated shape while its apparent bending modulus rises by up to 53 times. Actuation was run at up to 5 Hz, so the soft/stiff switch is fast enough to be gait- or stroke-synchronous during wiping.

Scale: organism 5 to 40 mm; proposed brick 40 to 160 mm.

References:
- Scale-inspired programmable robotic structures with concurrent shape morphing and stiffness variation (2024), doi:10.1126/scirobotics.adl0307
- Toward Flexible Embodied Energy: Scale-Inspired Overlapping Lithium-Ion Batteries with High-Energy-Density and Variable Stiffness (2023), doi:10.1002/adfm.202301581

Notes. The strongest stiffness numbers in the seed (53x, 5 Hz) and the closest published analog of what this gripper needs: conform soft, then scrape stiff, from one input. Overlaps blk_pangolin_imbricated_scale_shingle_skin and blk_tendon_driven_finger_with_jamming_sheath on the confinement principle, and blk_conform_then_lock_dual_layer_jamming / blk_overlapping_laminate_layer_jamming on the two-phase conform-then-lock cycle; the new content is that the shape is programmed into the scale pattern, so the brick swaps curvature by re-cutting the pattern instead of adding a mould line. Bao et al. 2023 is cited as secondary abstract-only support that overlapping scale geometry gives variable stiffness controlled by configuration and deformation mode in a device housed into grippers; it is a lithium-ion battery, so it is not a printable brick and gets no card. Both fdm_evidence and other_print_evidence are empty: the abstract says only 'after fabrication' and never claims printing. Actuation is vacuum in the source; 'tendon' is our proposed equivalent (cinch the envelope with a cord, cf. blk_spooled_cable_cinch_drive_mount) and 'passive' covers the locked shape after deformation. Neither the source nor our reading gives device dimensions, so bio_scale_mm (5-40 mm, an imbricated scale) and print_scale_mm (40-160 mm segment) are estimates - flag before promotion.
