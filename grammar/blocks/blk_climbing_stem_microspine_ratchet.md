---
id: blk_climbing_stem_microspine_ratchet
name: Climbing stem microspine ratchet
organism: Ten tropical climbing-plant species from French Guiana (taxa not named in
  the abstract; Lehnebach, Rowe et al. 2022)
structure: A field of small backward-angled spines covering the stem surface, sized
  and angled so the plant's own spines do not snag each other as it grows through
  an obstacle course.
function: Lets the stem slide forward easily against a host but resists slipping back
  down under the plant's own weight, anchoring the climber with only minimal contact
  force.
mechanism: 'Attachment is anisotropic: eight of the ten species developed higher static
  and sliding forces when pulled in the basal direction than in the apical direction,
  so the spine field acts as a friction ratchet. In most species static attachment
  was not significantly stronger than maximum sliding attachment, giving a stick-slip
  contact in which a continuous drag already reaches near-peak holding force. The
  authors present this spread of functional behaviour as a set of design specifications
  for artificial climbing artefacts on different substrates.'
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: spine rake angle from stem surface
  min: 30
  max: 80
  unit: deg
  note: design proposal; the source states direction (basal-angled) but no angle
- name: spine height
  min: 0.3
  max: 1.5
  unit: mm
  note: design proposal; real microspines are likely finer than FDM resolution
- name: spine areal density
  min: null
  max: null
  unit: per mm^2
  note: not reported in the abstract
- name: pull direction
  min: null
  max: null
  unit: null
  note: apical vs basal; basal direction is the strong one in 8 of 10 species
- name: static to peak sliding force ratio
  min: null
  max: null
  unit: null
  note: near unity (stick-slip) in most species; no numeric ratio given
- name: normal preload against substrate
  min: null
  max: null
  unit: N
  note: the sled device fixes a standard surface; load range not in the abstract
- name: substrate loop or asperity scale
  min: null
  max: null
  unit: mm
  note: sets which surfaces the ratchet can bite
- name: printed spine band width
  min: 25
  max: 60
  unit: mm
  note: design proposal for a band wrapped on a finger or wrist brick
references:
- doi: 10.1093/jxb/erac205
  arxiv: null
  title: 'Microspines in tropical climbing plants: a small-scale fix for life in an
    obstacle course'
  year: 2022
  resolved: true
- doi: 10.1093/nsr/nwad042
  arxiv: null
  title: Climbing robots for manufacturing
  year: 2023
  resolved: true
tags:
- adhere
- lock
- capture
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: same anisotropic-friction idea as blk_backward_raked_setae_anchor_band,
  blk_snake_scale and blk_angled_bristle_array_anisotropic, and it is the plant counterpart
  to the pad_microspine brick family (blk_hinged_microspine_array_in_soft_pad, blk_squirrel_claw_asperity_hook_lock).
  What it adds is directional force data for a whole stem surface measured with a
  sled device, plus the stick-slip finding (static is not above peak sliding), which
  argues for a brick that holds equally in steady drag and in initial bite - useful
  for one-directional wiping strokes. Abstract-only source: bio_scale_mm [5, 60] is
  my estimate for a spine-bearing stem segment, not a reported value. print_scale_mm
  [25, 60] as a band around a finger or a wrist collar. Confidence 0.5 is deliberately
  low: at true microspine sizes FDM will not resolve the teeth, so only a coarse fabric/foam
  version is printable. NSR 2023 cited only for the general claim that adhesion is
  a key requirement of climbing machines; no print of this mechanism.'
provenance:
  query: climbing plant hooks attachment mechanics
  seed: r122
  source: openalex
  worker: r122
  batch: 2
---

# Climbing stem microspine ratchet

Organism: Ten tropical climbing-plant species from French Guiana (taxa not named in the abstract; Lehnebach, Rowe et al. 2022).

Structure. A field of small backward-angled spines covering the stem surface, sized and angled so the plant's own spines do not snag each other as it grows through an obstacle course.

Function. Lets the stem slide forward easily against a host but resists slipping back down under the plant's own weight, anchoring the climber with only minimal contact force.

Mechanism. Attachment is anisotropic: eight of the ten species developed higher static and sliding forces when pulled in the basal direction than in the apical direction, so the spine field acts as a friction ratchet. In most species static attachment was not significantly stronger than maximum sliding attachment, giving a stick-slip contact in which a continuous drag already reaches near-peak holding force. The authors present this spread of functional behaviour as a set of design specifications for artificial climbing artefacts on different substrates.

Scale: organism 5 to 60 mm; proposed brick 25 to 60 mm.

References:
- Microspines in tropical climbing plants: a small-scale fix for life in an obstacle course (2022), doi:10.1093/jxb/erac205
- Climbing robots for manufacturing (2023), doi:10.1093/nsr/nwad042

Notes. Overlap: same anisotropic-friction idea as blk_backward_raked_setae_anchor_band, blk_snake_scale and blk_angled_bristle_array_anisotropic, and it is the plant counterpart to the pad_microspine brick family (blk_hinged_microspine_array_in_soft_pad, blk_squirrel_claw_asperity_hook_lock). What it adds is directional force data for a whole stem surface measured with a sled device, plus the stick-slip finding (static is not above peak sliding), which argues for a brick that holds equally in steady drag and in initial bite - useful for one-directional wiping strokes. Abstract-only source: bio_scale_mm [5, 60] is my estimate for a spine-bearing stem segment, not a reported value. print_scale_mm [25, 60] as a band around a finger or a wrist collar. Confidence 0.5 is deliberately low: at true microspine sizes FDM will not resolve the teeth, so only a coarse fabric/foam version is printable. NSR 2023 cited only for the general claim that adhesion is a key requirement of climbing machines; no print of this mechanism.
