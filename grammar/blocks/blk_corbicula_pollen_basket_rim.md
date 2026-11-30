---
id: blk_corbicula_pollen_basket_rim
name: Corbicula pollen basket rim
organism: Apis mellifera and corbiculate bees (honeybees, bumble bees, stingless bees)
structure: A smooth concave plate on the hind tibia, edged by a fringe of stiff curved
  hairs - the fringed plate that Thorp contrasts with the scopal brush of other bees.
  The carried load sits inside the rim as a compacted, moistened granular mass.
function: Transports a loose granular load home without a container, and lets the
  bee comb off excess while keeping the mass. Nestmates unload it with their mouthparts,
  so the same structure that holds a load also releases it on demand.
mechanism: 'The hold is geometric and passive, not adhesive: the marginal hairs are
  stiff enough to bridge over the growing mass and comb off loose grains, while the
  pressed-and-wetted mass is too cohesive to squeeze between them. That makes a size-and-cohesion
  filter - single particles pass, an agglomerate does not - and it explains why wetting
  the medium matters: capillary bridges supply the cohesion the rim relies on. A printed
  analogue is a shallow pallet whose bristle rim retains a felt, sponge or abrasive
  cake pressed into it, with no glue, clip or vacuum; reverse the combing stroke and
  the brick drops the medium.'
bio_scale_mm:
- 1.5
- 4.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: dish diameter
  min: 30
  max: 80
  unit: mm
  note: proposed as a fingertip media pallet
- name: dish depth
  min: 3
  max: 12
  unit: mm
  note: proposed; depth sets retained medium volume
- name: rim bristle pitch
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed; gap must pass loose grains and stop the compacted cake
- name: rim bristle height
  min: 4
  max: 15
  unit: mm
  note: proposed; taller rim retains a bigger load
- name: rim bristle outward lean
  min: 0
  max: 30
  unit: deg
  note: proposed; biological hairs curve over the load rather than standing upright
- name: 'inter-bristle gap : grain size'
  min: 2
  max: 20
  unit: x grain diameter
  note: proposed retention-filter ratio; these sources give no pollen grain sizes
- name: concave workpiece radius matched
  min: 20
  max: 200
  unit: mm
  note: proposed; a rimmed pallet on a dished backing is also a curved-surface wiping
    tip
- name: unload pusher stroke
  min: null
  max: null
  unit: mm
  note: biological unloading is done by another bee's mouthparts (mandible-mediated
    transfer, Saccardi 2022); printed analogue is a pusher or a reverse comb stroke,
    no source value
references:
- doi: 10.2307/2398919
  arxiv: null
  title: Structural, Behavioral, and Physiological Adaptations of Bees (Apoidea) for
    Collecting Pollen
  year: 1979
  resolved: true
- doi: 10.3390/antiox12030557
  arxiv: null
  title: 'Bee Pollen as Functional Food: Insights into Its Composition and Therapeutic
    Properties'
  year: 2023
  resolved: true
- doi: 10.3762/bjnano.13.84
  arxiv: null
  title: Interaction between honeybee mandibles and propolis
  year: 2022
  resolved: true
tags:
- capture
- lock
- conform
- clean
confidence: 0.68
status: verified
restricted: false
notes: 'Overlaps pad_bristle and pad_pocket/pad_plain in geometry, and adds a genuinely
  new brick function to the library: media handling and lock-and-hold WITHOUT adhesive,
  clamp or vacuum (relevant to the adhesion-without-vacuum and media-handling classes).
  Thorp 1979 is abstract-only (OpenAlex fragment is OCR-garbled and truncated), so
  ''fringed plate'' is the only structural claim I take from it; the wetted-then-compacted
  pollen-ball behaviour is from the El Ghouizi 2023 full text I read; the mandible-mediated
  unloading chain from Saccardi 2022. bio_scale_mm [1.5-4] is my scaling, not a source
  measurement. No printed version reported. No embedded instructions found.'
provenance:
  query: honeybee pollen brush hairs grooming
  seed: s084
  source: openalex
  worker: s084
  batch: 1
---

# Corbicula pollen basket rim

Organism: Apis mellifera and corbiculate bees (honeybees, bumble bees, stingless bees).

Structure. A smooth concave plate on the hind tibia, edged by a fringe of stiff curved hairs - the fringed plate that Thorp contrasts with the scopal brush of other bees. The carried load sits inside the rim as a compacted, moistened granular mass.

Function. Transports a loose granular load home without a container, and lets the bee comb off excess while keeping the mass. Nestmates unload it with their mouthparts, so the same structure that holds a load also releases it on demand.

Mechanism. The hold is geometric and passive, not adhesive: the marginal hairs are stiff enough to bridge over the growing mass and comb off loose grains, while the pressed-and-wetted mass is too cohesive to squeeze between them. That makes a size-and-cohesion filter - single particles pass, an agglomerate does not - and it explains why wetting the medium matters: capillary bridges supply the cohesion the rim relies on. A printed analogue is a shallow pallet whose bristle rim retains a felt, sponge or abrasive cake pressed into it, with no glue, clip or vacuum; reverse the combing stroke and the brick drops the medium.

Scale: organism 1.5 to 4 mm; proposed brick 30 to 80 mm.

References:
- Structural, Behavioral, and Physiological Adaptations of Bees (Apoidea) for Collecting Pollen (1979), doi:10.2307/2398919
- Bee Pollen as Functional Food: Insights into Its Composition and Therapeutic Properties (2023), doi:10.3390/antiox12030557
- Interaction between honeybee mandibles and propolis (2022), doi:10.3762/bjnano.13.84

Notes. Overlaps pad_bristle and pad_pocket/pad_plain in geometry, and adds a genuinely new brick function to the library: media handling and lock-and-hold WITHOUT adhesive, clamp or vacuum (relevant to the adhesion-without-vacuum and media-handling classes). Thorp 1979 is abstract-only (OpenAlex fragment is OCR-garbled and truncated), so 'fringed plate' is the only structural claim I take from it; the wetted-then-compacted pollen-ball behaviour is from the El Ghouizi 2023 full text I read; the mandible-mediated unloading chain from Saccardi 2022. bio_scale_mm [1.5-4] is my scaling, not a source measurement. No printed version reported. No embedded instructions found.
