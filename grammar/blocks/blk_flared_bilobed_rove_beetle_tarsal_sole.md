---
id: blk_flared_bilobed_rove_beetle_tarsal_sole
name: Flared bilobed rove-beetle tarsal sole
organism: Stenus (rove beetles, Staphylinidae), widened bilobed tarsomeres and their
  tenent setae
structure: Tarsomeres flattened and expanded sideways into two lobes, giving a broad
  felty sole whose underside carries a dense field of tenent setae; widening came
  with a considerably higher seta count. Paired claws sit at the tip as usual.
function: Holds the beetle firmly on smooth vertical plant surfaces while it climbs,
  and the same soles are also supported by the surface of water when it walks on it.
mechanism: Pull-off force scales with how many setal tips are actually loaded, so
  flaring the sole multiplies contact count without lengthening the leg, and species
  with wide tarsi attain significantly higher maximum vertical pulling forces, most
  of all on smooth surfaces. On a rough substrate the claws do the work instead; on
  a substrate that is part smooth and part rough both contribute, i.e. the two devices
  add. Contact-angle measurements showed every species studied, narrow or wide, is
  supported on water, so the width change tracked attachment to plants, not to water.
bio_scale_mm:
- 0.423
- 4.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: flared sole width
  min: 8
  max: 20
  unit: mm
  note: the printable version of the widened sole on a fingertip
- name: flare ratio, sole width to segment width
  min: 1.5
  max: 3
  unit: ratio
  note: Betz 2002 compares slender with wide tarsi and ties width to seta count but
    gives no ratio; range is a template guess
- name: lobes per sole element
  min: 2
  max: 4
  unit: count
  note: the bilobed tarsomere gives two opposed inclined faces
- name: printed bristle diameter
  min: 0.4
  max: 1.0
  unit: mm
  note: FDM limit; tenent setae are micrometre-scale and cannot be reproduced
- name: printed bristle height
  min: 2
  max: 6
  unit: mm
  note: long enough to conform, short enough not to mat
- name: bristle areal density
  min: 0.1
  max: 4
  unit: per mm^2
  note: the insect surrogate is about 10,000 setae per mm^2 of tarsomere footprint
    (23,600 setae over tarsomeres 1-3 of a Monochamus foreleg, Voigt 2017), so an
    FDM array is four orders coarser and works by edge friction, not setal adhesion
- name: substrate wettability
  min: 30
  max: 110
  unit: deg water contact angle
  note: the tested range spans hydrophilic glass to plant cuticle; force differences
    tracked texture, not wetting
references:
- doi: 10.1242/jeb.205.8.1097
  arxiv: null
  title: Performance and adaptive value of tarsal morphology in rove beetles of the
    genusStenus(Coleoptera, Staphylinidae)
  year: 2002
  resolved: true
- doi: 10.1186/s40851-017-0076-5
  arxiv: null
  title: 'Strongest grip on the rod: tarsal morphology and attachment of Japanese
    pine sawyer beetles'
  year: 2017
  resolved: true
tags:
- adhere
- conform
- wipe
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'Overlaps blk_flattened_tenent_setae_anisotropic_array, blk_functionally_graded_tarsal_setae,
  blk_zoned_directional_tarsal_pads, blk_ladybird_beetle_tarsal_setae_pad and blk_claw_rim_with_soft_pad_synergy.
  The angle none of them carries is the area rule at appendage scale (flare the sole,
  raise the setal count, raise the pull-off force) plus the clean texture split: setae
  win on smooth, claws win on rough, both add on mixed. That is directly useful for
  a wiping fingertip that has to work on tile and on grout in one stroke. bio_scale_mm
  is a surrogate from Monochamus alternatus (Voigt 2017, full text read: 0.423-0.866
  mm tarsomere widths, 4.0 mm visible-chain length), because Betz 2002 is available
  to me as an abstract only and reports no dimensions. Confidence is the lowest of
  the batch (0.4) for that reason: the mechanism''s gain comes from setal density
  that FDM cannot approach, so a printed brick reproduces the flare and the two-sided
  faces, and only crudely the adhesion. No print evidence in any source.'
provenance:
  query: beetle tarsal claw attachment
  seed: b001
  source: openalex
  worker: b001
  batch: 3
---

# Flared bilobed rove-beetle tarsal sole

Organism: Stenus (rove beetles, Staphylinidae), widened bilobed tarsomeres and their tenent setae.

Structure. Tarsomeres flattened and expanded sideways into two lobes, giving a broad felty sole whose underside carries a dense field of tenent setae; widening came with a considerably higher seta count. Paired claws sit at the tip as usual.

Function. Holds the beetle firmly on smooth vertical plant surfaces while it climbs, and the same soles are also supported by the surface of water when it walks on it.

Mechanism. Pull-off force scales with how many setal tips are actually loaded, so flaring the sole multiplies contact count without lengthening the leg, and species with wide tarsi attain significantly higher maximum vertical pulling forces, most of all on smooth surfaces. On a rough substrate the claws do the work instead; on a substrate that is part smooth and part rough both contribute, i.e. the two devices add. Contact-angle measurements showed every species studied, narrow or wide, is supported on water, so the width change tracked attachment to plants, not to water.

Scale: organism 0.423 to 4 mm; proposed brick 15 to 45 mm.

References:
- Performance and adaptive value of tarsal morphology in rove beetles of the genusStenus(Coleoptera, Staphylinidae) (2002), doi:10.1242/jeb.205.8.1097
- Strongest grip on the rod: tarsal morphology and attachment of Japanese pine sawyer beetles (2017), doi:10.1186/s40851-017-0076-5

Notes. Overlaps blk_flattened_tenent_setae_anisotropic_array, blk_functionally_graded_tarsal_setae, blk_zoned_directional_tarsal_pads, blk_ladybird_beetle_tarsal_setae_pad and blk_claw_rim_with_soft_pad_synergy. The angle none of them carries is the area rule at appendage scale (flare the sole, raise the setal count, raise the pull-off force) plus the clean texture split: setae win on smooth, claws win on rough, both add on mixed. That is directly useful for a wiping fingertip that has to work on tile and on grout in one stroke. bio_scale_mm is a surrogate from Monochamus alternatus (Voigt 2017, full text read: 0.423-0.866 mm tarsomere widths, 4.0 mm visible-chain length), because Betz 2002 is available to me as an abstract only and reports no dimensions. Confidence is the lowest of the batch (0.4) for that reason: the mechanism's gain comes from setal density that FDM cannot approach, so a printed brick reproduces the flare and the two-sided faces, and only crudely the adhesion. No print evidence in any source.
