---
id: blk_dentate_claw_slot_for_soft_fibres
name: Dentate claw slot for soft fibres
organism: Chnootriba elaterii and Harmonia axyridis (ladybirds, Coccinellidae), Chrysolina
  herbacea (leaf beetle, Chrysomelidae) as the non-dentate comparison
structure: 'Coccinellid pretarsal claws are bifid or dentate: a basal tooth stands
  opposite the main claw, separated from it by a deep cleft that opens as a slot.
  The ladybirds also carry two hairy pads on the ventral side of the first and second
  tarsal segments, while the chrysomelid has divergent claws and three hairy pads.'
function: It lets a beetle hold on to a leaf covered in straight unbranched hairs,
  where the attachment that matters is friction against the fibres rather than against
  the cuticle. Trichomes actively enhance attachment relative to smooth glass, but
  only in proportion to their stiffness.
mechanism: Claws interlock only where the distance between adjacent substrate asperities
  exceeds the claw tip diameter, so the capture slot has to be sized to the fibre.
  The basal tooth supplies the opposing reaction face that a bare hook lacks, closing
  a loop around the fibre so load cannot lever the hook open. If the fibre is too
  soft it bends away before the hook loads, which is why retention tracks fibre stiffness
  and why the toothed claw form is the specific answer to soft, flexible hairs.
bio_scale_mm:
- 0.2
- 1.5
print_scale_mm:
- 8.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: slot cleft width (claw to basal tooth)
  min: 0.4
  max: 2.0
  unit: mm
  note: printed; must exceed the diameter of the bristle or loop to be captured
- name: basal tooth height
  min: 0.6
  max: 2.5
  unit: mm
  note: printed; the reaction face opposite the claw
- name: cleft depth along claw shaft
  min: 1.0
  max: 4.0
  unit: mm
  note: printed; source describes a deep cleft separating tooth from claw
- name: asperity spacing over claw tip diameter
  min: 1.0
  max: 5.0
  unit: '-'
  note: 'source rule: interlocking needs spacing larger than the tip diameter; below
    1 the hook cannot reach a gap'
- name: tooth angular offset
  min: 20
  max: 70
  unit: deg
  note: printed; my parameterisation of a divergent versus dentate claw plan
- name: hairy pads per tarsus
  min: 2
  max: 3
  unit: count
  note: 'source: 2 in both coccinellids, 3 in Chrysolina herbacea'
- name: fibre stiffness window for engagement
  min: null
  max: null
  unit: N/mm
  note: source states attachment gain is directly related to trichome stiffness and
    varied it with a resin replica, but the stiffness values fall in the part of the
    paper I did not read
references:
- doi: 10.1007/s00359-022-01554-1
  arxiv: null
  title: Coleoptera claws and trichome interlocking
  year: 2022
  resolved: true
tags:
- grasp
- lock
- brush
- capture
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'Read the paper''s first 20k characters (methods and figure captions), so claw
  morphology, the resin-replica route and the stiffness dependency are directly supported;
  the quantitative force and stiffness results were beyond the extract, hence the
  null parameter. Not a print: the artificial hairy substrate is a positive Epon-Araldite
  replica lifted from a silicone (President light body) negative mould of a Cucurbita
  moschata leaf, used to vary trichome stiffness, so it goes nowhere in fdm_evidence
  or other_print_evidence, but it is a cheap template-validation rig worth copying
  for a printed hook brick (cast a soft and a hard copy of the same bristle field).
  Also records the claw-ablation design (cut the tips off the last tarsal segment)
  as the way to separate hooking from pad friction. Overlaps: blk_beetle_claw_spiny_interlocking_grip
  and blk_insect_claw_frictional_self_lock_on (both beetle-claw based) - the new content
  here is the tooth-plus-cleft slot geometry and the explicit fibre-stiffness precondition
  for hooking. bio_scale_mm [0.2, 1.5] is my estimate for a ladybird claw and tarsus;
  no claw dimension in mm appears in the part I read. The bean-leaf direction of the
  same arms race is already in blk_bean_leaf_hooked_trichome_capture_field.'
provenance:
  query: ectoparasite claw attachment host hair
  seed: o016
  source: openalex
  worker: o016
  batch: 2
---

# Dentate claw slot for soft fibres

Organism: Chnootriba elaterii and Harmonia axyridis (ladybirds, Coccinellidae), Chrysolina herbacea (leaf beetle, Chrysomelidae) as the non-dentate comparison.

Structure. Coccinellid pretarsal claws are bifid or dentate: a basal tooth stands opposite the main claw, separated from it by a deep cleft that opens as a slot. The ladybirds also carry two hairy pads on the ventral side of the first and second tarsal segments, while the chrysomelid has divergent claws and three hairy pads.

Function. It lets a beetle hold on to a leaf covered in straight unbranched hairs, where the attachment that matters is friction against the fibres rather than against the cuticle. Trichomes actively enhance attachment relative to smooth glass, but only in proportion to their stiffness.

Mechanism. Claws interlock only where the distance between adjacent substrate asperities exceeds the claw tip diameter, so the capture slot has to be sized to the fibre. The basal tooth supplies the opposing reaction face that a bare hook lacks, closing a loop around the fibre so load cannot lever the hook open. If the fibre is too soft it bends away before the hook loads, which is why retention tracks fibre stiffness and why the toothed claw form is the specific answer to soft, flexible hairs.

Scale: organism 0.2 to 1.5 mm; proposed brick 8 to 25 mm.

References:
- Coleoptera claws and trichome interlocking (2022), doi:10.1007/s00359-022-01554-1

Notes. Read the paper's first 20k characters (methods and figure captions), so claw morphology, the resin-replica route and the stiffness dependency are directly supported; the quantitative force and stiffness results were beyond the extract, hence the null parameter. Not a print: the artificial hairy substrate is a positive Epon-Araldite replica lifted from a silicone (President light body) negative mould of a Cucurbita moschata leaf, used to vary trichome stiffness, so it goes nowhere in fdm_evidence or other_print_evidence, but it is a cheap template-validation rig worth copying for a printed hook brick (cast a soft and a hard copy of the same bristle field). Also records the claw-ablation design (cut the tips off the last tarsal segment) as the way to separate hooking from pad friction. Overlaps: blk_beetle_claw_spiny_interlocking_grip and blk_insect_claw_frictional_self_lock_on (both beetle-claw based) - the new content here is the tooth-plus-cleft slot geometry and the explicit fibre-stiffness precondition for hooking. bio_scale_mm [0.2, 1.5] is my estimate for a ladybird claw and tarsus; no claw dimension in mm appears in the part I read. The bean-leaf direction of the same arms race is already in blk_bean_leaf_hooked_trichome_capture_field.
