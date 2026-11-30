---
id: blk_insect_claw_frictional_self_lock_on
name: Insect claw frictional self-lock on protrusions
organism: Coleoptera pretarsal claws (beetles such as Pachnoda marginata and Serica
  orientalis); claw-shape rule also from Anolis equestris
structure: A single stiff, curved, needle-pointed claw terminal to each tarsus, defined
  by its height h, its curvature and a very small tip radius. Insects carry the pair
  side by side at the pretarsus, backed by a soft pad in many species.
function: It catches surface asperities so the animal can push, pull and hold on coarse
  substrates (bark, masonry, grit) where a smooth pad cannot touch. It contributes
  nothing on fine or polished surfaces.
mechanism: The tip rests in the shadow of a protrusion whose radius R is comparable
  to or smaller than the claw height, so the contact angle theta = asin(1 - h/R) stays
  below the friction angle phi = arctan(mu_s); the pull-out load then increases the
  normal force instead of releasing the tip. Measured mu_s was 0.139 +/- 0.018 (phi
  = 7.79 deg), and at R = 7 mm the contact angle was only 1.85 +/- 0.33 deg, giving
  4.17 +/- 0.47 N lateral. Once R reaches about 8-10 mm the contact angle exceeds
  the friction angle, the lock fails and lateral force collapses.
bio_scale_mm:
- 0.05
- 1.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: asperity radius to claw height ratio R/h
  min: 0.9
  max: 1.15
  unit: '-'
  note: self-lock holds around R/h ~ 1; failure once the contact angle passes the
    friction angle
- name: substrate asperity radius
  min: 7.0
  max: 15.0
  unit: mm
  note: steel-sphere test range of the mm-scale biomimetic claw; force falls sharply
    above about 8 mm
- name: contact angle
  min: 0.0
  max: 8.0
  unit: deg
  note: theta = asin(1 - h/R); must stay below the friction angle
- name: tip-to-substrate static friction coefficient
  min: 0.13
  max: 0.14
  unit: '-'
  note: measured for the biomimetic claw tips; sets the lock angle, so a stickier
    printed material widens it
- name: hook (claw) height
  min: 5.0
  max: 15.0
  unit: mm
  note: 'derived, not stated: the device locked on 7 mm spheres, so its h was about
    7-9 mm; scale h to the target asperity size'
- name: tip diameter
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed print range (FDM floor about 0.3-0.4 mm); no absolute value in the
    read sources, but narrower claw tips gave significantly higher friction on interlocking
    substrates (Pamfilie 2023)
- name: claw curvature, length and depth
  min: null
  max: null
  unit: null
  note: geometric-morphometric descriptors in Pamfilie 2023; all influence friction
    but the sign depends on substrate roughness, and the abstract gives no millimetre
    values
references:
- doi: 10.1038/srep26219
  arxiv: null
  title: The synergy between the insect-inspired claws and adhesive pads increases
    the attachment ability on various rough surfaces
  year: 2016
  resolved: true
- doi: 10.26599/frict.2025.9440991
  arxiv: null
  title: 'Why insect pretarsi are equipped with two claws: Elastically connected claws
    and their interlocking dynamics with the rough substrate'
  year: 2025
  resolved: true
- doi: 10.1016/j.zool.2023.126078
  arxiv: null
  title: 'Get to the point: Claw morphology impacts frictional interactions on rough
    substrates'
  year: 2023
  resolved: true
tags:
- adhere
- lock
confidence: 0.72
status: verified
restricted: false
notes: 'NEW for the library: no existing brick uses hooked interlock. pad_plain is
  a flat tip and pad_scales (blk_snake_scale) works by anisotropic friction of overlapping
  scales, not by catching asperities, so this is the mechanism behind an ''anti-slip
  toothed tip'' rather than a duplicate. Overlap risk with sibling cards from seeds
  s113 (microspine gripper) and s125 (claw perching gripper) - the curator should
  merge if those carry the same hook geometry; this card''s distinct asset is the
  numeric self-lock criterion (theta < arctan mu) and the R/h window. Doubts: bio_scale_mm
  is my order-of-magnitude estimate for beetle pretarsal claws (the read sources give
  no absolute claw size, only that the device was a scale-up, not a same-scale replica);
  tip diameter and hook height ranges are proposals, flagged as such in the parameter
  notes. Song 2016 built an artificial mm-scale claw device and Zhang 2026 a claw-spine
  test platform, but neither text portion I hold states a printing process, so both
  evidence lists are empty rather than guessed. Functional caveat for this gripper:
  the mechanism needs asperities of roughly 0.5-2 mm or larger, so it will grip grout
  lines, brick, wood grain and a coarse woven cloth but not a glazed tile - pair it
  with a pad (see the hybrid card).'
provenance:
  query: insect claw interlocking rough surface attachment
  seed: s114
  source: s2
  worker: s114
  batch: 1
---

# Insect claw frictional self-lock on protrusions

Organism: Coleoptera pretarsal claws (beetles such as Pachnoda marginata and Serica orientalis); claw-shape rule also from Anolis equestris.

Structure. A single stiff, curved, needle-pointed claw terminal to each tarsus, defined by its height h, its curvature and a very small tip radius. Insects carry the pair side by side at the pretarsus, backed by a soft pad in many species.

Function. It catches surface asperities so the animal can push, pull and hold on coarse substrates (bark, masonry, grit) where a smooth pad cannot touch. It contributes nothing on fine or polished surfaces.

Mechanism. The tip rests in the shadow of a protrusion whose radius R is comparable to or smaller than the claw height, so the contact angle theta = asin(1 - h/R) stays below the friction angle phi = arctan(mu_s); the pull-out load then increases the normal force instead of releasing the tip. Measured mu_s was 0.139 +/- 0.018 (phi = 7.79 deg), and at R = 7 mm the contact angle was only 1.85 +/- 0.33 deg, giving 4.17 +/- 0.47 N lateral. Once R reaches about 8-10 mm the contact angle exceeds the friction angle, the lock fails and lateral force collapses.

Scale: organism 0.05 to 1 mm; proposed brick 12 to 40 mm.

References:
- The synergy between the insect-inspired claws and adhesive pads increases the attachment ability on various rough surfaces (2016), doi:10.1038/srep26219
- Why insect pretarsi are equipped with two claws: Elastically connected claws and their interlocking dynamics with the rough substrate (2025), doi:10.26599/frict.2025.9440991
- Get to the point: Claw morphology impacts frictional interactions on rough substrates (2023), doi:10.1016/j.zool.2023.126078

Notes. NEW for the library: no existing brick uses hooked interlock. pad_plain is a flat tip and pad_scales (blk_snake_scale) works by anisotropic friction of overlapping scales, not by catching asperities, so this is the mechanism behind an 'anti-slip toothed tip' rather than a duplicate. Overlap risk with sibling cards from seeds s113 (microspine gripper) and s125 (claw perching gripper) - the curator should merge if those carry the same hook geometry; this card's distinct asset is the numeric self-lock criterion (theta < arctan mu) and the R/h window. Doubts: bio_scale_mm is my order-of-magnitude estimate for beetle pretarsal claws (the read sources give no absolute claw size, only that the device was a scale-up, not a same-scale replica); tip diameter and hook height ranges are proposals, flagged as such in the parameter notes. Song 2016 built an artificial mm-scale claw device and Zhang 2026 a claw-spine test platform, but neither text portion I hold states a printing process, so both evidence lists are empty rather than guessed. Functional caveat for this gripper: the mechanism needs asperities of roughly 0.5-2 mm or larger, so it will grip grout lines, brick, wood grain and a coarse woven cloth but not a glazed tile - pair it with a pad (see the hybrid card).
