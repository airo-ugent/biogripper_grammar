---
id: blk_spiny_pollen_snagged_in_fabric_pile
name: Spiny pollen snagged in fabric pile
organism: Ambrosia artemisiifolia (common ragweed), Chenopodium album, Corylus avellana,
  Parietaria officinalis and Platanus x acerifolia, pollen grain surface
structure: 'Wind-dispersed pollen grains whose sculptured outer coat carries spines,
  ridges and pores (ragweed and goosefoot grains are echinate and porate), presented
  against five cloth structures: denim, artificial leather, lacoste cotton, linen
  and printed cotton.'
function: The grain's spiny coat catches on fibre loops and yarn crimps so the pollen
  stays on the cloth through wear and laundering, which is why it persists as an allergen
  load on clothing and as recoverable forensic trace evidence.
mechanism: 'Retention is topographic rather than chemical: high-aspect-ratio spines
  and edge features penetrate and hook over surface pile, so how long a particle stays
  is set by the cloth''s structure, with denim and artificial leather holding the
  load while linen, printed cotton and lacoste cotton release it. Most grains are
  driven off by the first wash''s mechanical agitation, yet grains remained detectable
  by light and electron microscopy after six washes in the retentive cloths - a graded
  story of capture versus release that a printed hook field can be tuned along.'
bio_scale_mm:
- 0.01
- 0.05
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: hook_height_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed 10-50x scale-up of grain spine height so a printed hook can engage
    a lint or dust particle rather than a 20 um grain; the paper reports no numbers
- name: hook_pitch_mm
  min: 0.6
  max: 2.5
  unit: mm
  note: proposed; must be near the debris size the brick is meant to catch, the cloth-structure
    effect the paper shows
- name: hook_tip_radius_mm
  min: 0.1
  max: 0.4
  unit: mm
  note: proposed, near a 0.4 mm nozzle's minimum feature
- name: pile_areal_density
  min: 5
  max: 40
  unit: hooks/cm2
  note: proposed span between the open linen-like and dense denim-like structures
    that the paper ranks
- name: retention_wash_cycles
  min: 1
  max: 6
  unit: cycles
  note: 'from source: first wash removes most pollen, some cloths still positive after
    six washes - the release target for a rinsed brick'
references:
- doi: 10.1016/j.micron.2024.103781
  arxiv: null
  title: 'Microscopic investigation of pollen attachment on different fabric types:
    Implications for forensic and allergy research.'
  year: 2024
  resolved: true
tags:
- capture
- clean
- adhere
- brush
confidence: 0.55
status: verified
restricted: false
notes: 'Abstract-only card, no printing of any kind in the source, so both evidence
  lists are empty and the FDM decision for this class rests on the ''FFF strands keyed
  into fabric backing'' card. bio_scale_mm [0.01, 0.05] mm is a typical wind-pollen
  grain diameter stated for orientation only - the abstract reports no measurements,
  only light and scanning electron microscopy of grains on five fabrics - and it sits
  below the 5-150 mm print band, which is why the printed brick reproduces the snagging
  geometry at 10-50x rather than the particle. Measured values from the source are
  qualitative ranks (pollen adhesion capacity and persistence vary with fabric structure;
  easiest removal from linen, printed cotton and lacoste cotton than from denim and
  artificial leather; first wash most effective; detectable after six washes). Overlaps
  pad_bristle (insect grooming setae and combs, debris combing) and pad_microspine
  (hook lock); the distinct contribution is the retention-versus-release axis: a hook
  pile sized so captured soil can be washed out, which is a cleaning-brick requirement
  the anchoring bricks do not address. Confidence 0.55 because the mechanism is inferred
  from structure-property ranking, with no force or adhesion numbers to design against.'
provenance:
  query: printed hooks textile attachment
  seed: h004
  source: s2
  worker: h004
  batch: 4
---

# Spiny pollen snagged in fabric pile

Organism: Ambrosia artemisiifolia (common ragweed), Chenopodium album, Corylus avellana, Parietaria officinalis and Platanus x acerifolia, pollen grain surface.

Structure. Wind-dispersed pollen grains whose sculptured outer coat carries spines, ridges and pores (ragweed and goosefoot grains are echinate and porate), presented against five cloth structures: denim, artificial leather, lacoste cotton, linen and printed cotton.

Function. The grain's spiny coat catches on fibre loops and yarn crimps so the pollen stays on the cloth through wear and laundering, which is why it persists as an allergen load on clothing and as recoverable forensic trace evidence.

Mechanism. Retention is topographic rather than chemical: high-aspect-ratio spines and edge features penetrate and hook over surface pile, so how long a particle stays is set by the cloth's structure, with denim and artificial leather holding the load while linen, printed cotton and lacoste cotton release it. Most grains are driven off by the first wash's mechanical agitation, yet grains remained detectable by light and electron microscopy after six washes in the retentive cloths - a graded story of capture versus release that a printed hook field can be tuned along.

Scale: organism 0.01 to 0.05 mm; proposed brick 20 to 50 mm.

References:
- Microscopic investigation of pollen attachment on different fabric types: Implications for forensic and allergy research. (2024), doi:10.1016/j.micron.2024.103781

Notes. Abstract-only card, no printing of any kind in the source, so both evidence lists are empty and the FDM decision for this class rests on the 'FFF strands keyed into fabric backing' card. bio_scale_mm [0.01, 0.05] mm is a typical wind-pollen grain diameter stated for orientation only - the abstract reports no measurements, only light and scanning electron microscopy of grains on five fabrics - and it sits below the 5-150 mm print band, which is why the printed brick reproduces the snagging geometry at 10-50x rather than the particle. Measured values from the source are qualitative ranks (pollen adhesion capacity and persistence vary with fabric structure; easiest removal from linen, printed cotton and lacoste cotton than from denim and artificial leather; first wash most effective; detectable after six washes). Overlaps pad_bristle (insect grooming setae and combs, debris combing) and pad_microspine (hook lock); the distinct contribution is the retention-versus-release axis: a hook pile sized so captured soil can be washed out, which is a cleaning-brick requirement the anchoring bricks do not address. Confidence 0.55 because the mechanism is inferred from structure-property ranking, with no force or adhesion numbers to design against.
