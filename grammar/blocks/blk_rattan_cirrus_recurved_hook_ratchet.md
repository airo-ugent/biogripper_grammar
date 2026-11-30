---
id: blk_rattan_cirrus_recurved_hook_ratchet
name: Rattan cirrus recurved-hook ratchet
organism: 'Rattan palms (Arecaceae: Calamoideae - Calamus, Daemonorops, Korthalsia)
  and Desmoncus (Arecoideae); recurved hooks and grapnels on the leaf-rachis cirrus
  and on the flagellum'
structure: A long whip-like extension of the leaf rachis past the terminal leaflets
  (the cirrus), or of a modified inflorescence (the flagellum), carrying rows of recurved
  woody hooks along its length. Hook size and the strength of each hook's attachment
  to the axis both increase toward the base of the organ.
function: 'It holds the climbing palm to its host while the stem is pushed up toward
  the canopy: the organ can be drawn onto a support distally but resists being pulled
  off proximally. The same hook rows let rattans grip large-diameter trunks and branches,
  and small understory palms work both thin twigs and thick trunks with fine sharp
  hooks.'
mechanism: Each hook is a recurved cantilever pressed into the substrate so that pull-out
  load tightens its engagement and drives its tip in deeper. Over-load breaks the
  hook itself rather than the hook-to-axis joint or the axis - in strength tests the
  hooks always failed first and their strength rose toward the base - so the row works
  as a ratchet of sacrificial, progressively stronger teeth. The organ's geometry
  is built to combine bending and torsion so that pushing and twisting steer the hooks
  into the support.
bio_scale_mm:
- 60.0
- 230.0
print_scale_mm:
- 40.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook_height
  min: 3
  max: 12
  unit: mm
  note: proposed print range; sources read give no hook dimensions, only that larger
    palms bear larger hooks and understory species bear fine sharp ones
- name: recurved_tip_angle
  min: 90
  max: 170
  unit: deg
  note: proposed; 'recurved' is the source's descriptor, no angle is reported
- name: basal_to_distal_strength_gradient
  min: null
  max: null
  unit: ratio
  note: 'Isnard & Rowe 2008: hook strength increases toward the base of the attachment
    organ; no numeric gradient in the abstract read'
- name: hook_to_axis_strength_ratio
  min: 0.2
  max: 0.9
  unit: fraction of axis strength
  note: must stay below 1 - hooks always failed before the axis in the source's strength
    tests; the printed band is my proposal
- name: support_diameter_band
  min: 60
  max: 230
  unit: mm
  note: stem diameters of cirrus- and flagellum-bearing rattans measured by Baitika
    et al. 2018 (6-23 cm); the hook row must work across this spread
- name: hook_row_pitch
  min: 3
  max: 15
  unit: mm
  note: proposed; hook density along the cirrus is not quantified in the sources read
- name: embedment_depth
  min: 0.5
  max: 3
  unit: mm
  note: proposed; Campbell et al. 2017 states the recurved hooks embed into branches
    and trunks, without a depth
references:
- doi: 10.3732/ajb.0700005
  arxiv: null
  title: 'The climbing habit in palms: Biomechanics of the cirrus and flagellum'
  year: 2008
  resolved: true
- doi: 10.1038/s41598-017-06590-5
  arxiv: null
  title: Forest edge disturbance increases rattan abundance in tropical rain forest
    fragments
  year: 2017
  resolved: true
- doi: 10.26554/sti.2018.3.2.66-72
  arxiv: null
  title: Morphological Diversity of Rattan on The Three Conservation Areas In South
    Sumatera
  year: 2018
  resolved: true
tags:
- capture
- lock
- adhere
- wipe
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: nearest existing cards are blk_climbing_stem_microspine_ratchet (Lehnebach/Rowe
  2022 climbing plants) and blk_cleavers_hooked_trichome_shear_anchor; this adds a
  palm organ carrying two rules none of the hook-array cards have - a strength gradient
  along the row, and the tooth failing before its base so the carrier and the surface
  being wiped survive. Also adjacent to blk_burr_hook_interlayer_lock_between_laminae
  and blk_density_governed_hook_array_engagement. bio_scale_mm is not a hook size:
  none of the sources read dimensions a hook, so I report rattan stem diameters (6-23
  cm, Baitika 2018) as the engagement scale. print_scale_mm 40-60 mm is my proposal
  for the hook row on a roughly 50 mm fingertip pad, sized to a wipe face rather than
  to the plant. No printed precedent in this seed. Doubt: reproducing ''hooks fail
  before the axis'' in one material needs a deliberate weak neck, or the print will
  delaminate at the wrong place - prototype that first. Gripper use: a hook skin that
  holds a cloth or foam through a wipe stroke and tears loose instead of shredding
  the cleaned surface.'
provenance:
  query: climbing rattan hooks cirrus
  seed: b015
  source: openalex
  worker: b015
  batch: 3
---

# Rattan cirrus recurved-hook ratchet

Organism: Rattan palms (Arecaceae: Calamoideae - Calamus, Daemonorops, Korthalsia) and Desmoncus (Arecoideae); recurved hooks and grapnels on the leaf-rachis cirrus and on the flagellum.

Structure. A long whip-like extension of the leaf rachis past the terminal leaflets (the cirrus), or of a modified inflorescence (the flagellum), carrying rows of recurved woody hooks along its length. Hook size and the strength of each hook's attachment to the axis both increase toward the base of the organ.

Function. It holds the climbing palm to its host while the stem is pushed up toward the canopy: the organ can be drawn onto a support distally but resists being pulled off proximally. The same hook rows let rattans grip large-diameter trunks and branches, and small understory palms work both thin twigs and thick trunks with fine sharp hooks.

Mechanism. Each hook is a recurved cantilever pressed into the substrate so that pull-out load tightens its engagement and drives its tip in deeper. Over-load breaks the hook itself rather than the hook-to-axis joint or the axis - in strength tests the hooks always failed first and their strength rose toward the base - so the row works as a ratchet of sacrificial, progressively stronger teeth. The organ's geometry is built to combine bending and torsion so that pushing and twisting steer the hooks into the support.

Scale: organism 60 to 230 mm; proposed brick 40 to 60 mm.

References:
- The climbing habit in palms: Biomechanics of the cirrus and flagellum (2008), doi:10.3732/ajb.0700005
- Forest edge disturbance increases rattan abundance in tropical rain forest fragments (2017), doi:10.1038/s41598-017-06590-5
- Morphological Diversity of Rattan on The Three Conservation Areas In South Sumatera (2018), doi:10.26554/sti.2018.3.2.66-72

Notes. Overlap: nearest existing cards are blk_climbing_stem_microspine_ratchet (Lehnebach/Rowe 2022 climbing plants) and blk_cleavers_hooked_trichome_shear_anchor; this adds a palm organ carrying two rules none of the hook-array cards have - a strength gradient along the row, and the tooth failing before its base so the carrier and the surface being wiped survive. Also adjacent to blk_burr_hook_interlayer_lock_between_laminae and blk_density_governed_hook_array_engagement. bio_scale_mm is not a hook size: none of the sources read dimensions a hook, so I report rattan stem diameters (6-23 cm, Baitika 2018) as the engagement scale. print_scale_mm 40-60 mm is my proposal for the hook row on a roughly 50 mm fingertip pad, sized to a wipe face rather than to the plant. No printed precedent in this seed. Doubt: reproducing 'hooks fail before the axis' in one material needs a deliberate weak neck, or the print will delaminate at the wrong place - prototype that first. Gripper use: a hook skin that holds a cloth or foam through a wipe stroke and tears loose instead of shredding the cleaned surface.
