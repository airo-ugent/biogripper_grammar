---
id: blk_bat_brush_tongue_lapping_papillae
name: Bat brush-tongue lapping papillae
organism: Phyllostomus discolor and Anoura geoffroyi (nectar-feeding phyllostomid
  bats)
structure: The tongue surface is furred with hair-like papillae that form a continuous
  brush, seen by electron microscopy in both species. The specialist A. geoffroyi
  has a longer, more flexible tongue with longer and more abundant papillae; the generalist
  P. discolor has a shorter, less flexible tongue with shorter, sparser papillae.
function: Both species take up liquid nectar by lapping; the brush picks up and holds
  a fluid film on each lick and carries it into the mouth, and the two species' papillae
  and protrusion kinematics explain their difference in nectar extracted per visit
  despite similar licking frequencies.
mechanism: A dense array of fine compliant filaments traps and retains liquid between
  hairs by capillary and wetting forces, so a lick transports fluid rather than merely
  touching the surface. Papilla length and abundance set the volume carried per lick,
  while protrusion distance and tongue flexibility set how deep the brush can work
  and at what contact geometry. Because both species converge on the same brush-and-lap
  mechanism and differ only in these geometric and kinematic variables, the variables
  are exactly the span a printed template should cover.
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: bristle length
  min: 2
  max: 12
  unit: mm
  note: printed proposal; the abstract reports only that one species' papillae are
    shorter, no measurement
- name: bristle diameter
  min: 0.4
  max: 1.6
  unit: mm
  note: printed proposal; lower bound is a drawn or bridged TPU filament at FDM resolution
- name: bristle areal density
  min: 5
  max: 60
  unit: per cm2
  note: printed proposal; the source's 'less abundant papillae' is the qualitative
    variable
- name: brush pad area
  min: 150
  max: 900
  unit: mm2
  note: printed proposal
- name: flexible protrusion length
  min: 20
  max: 60
  unit: mm
  note: printed proposal for a slender tongue segment reaching into a concave or flower-shaped
    cavity; abstract gives no length
- name: lap stroke amplitude
  min: 5
  max: 30
  unit: mm
  note: printed proposal; the paper ties protrusion distance and bout length, not
    stroke, to efficiency
references:
- doi: 10.1242/jeb.251404
  arxiv: null
  title: 'Convergent mechanisms, divergent strategies: a comparison of nectar intake
    between a generalist and a specialist bat species'
  year: 2026
  resolved: true
tags:
- brush
- wipe
- clean
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Class drift: read from the scraping-and-wiping seed s065 but functionally
  a bristle-and-comb array, and the fluid-carrying counterpart of a cat-tongue scraper.
  Best used as the missing source card for pad_bristle (registry gap, currently empty)
  together with seeds s087 (honey possum tongue brush), s088 (bat tongue hairs) and
  s096 (honeybee tongue hairs) - the curator should expect duplicates here and merge.
  Abstract only; no full text was fetched for this hit, so all bio_scale_mm and print_scale_mm
  values and every parameter except the qualitative length/abundance contrast are
  proposals, not source-reported - that is why confidence is 0.5 rather than higher.
  No print evidence of any kind. Mechanism relevance to the task set is fluid and
  media handling (carrying cleaning medium to a concave target) more than dry debris
  removal.'
provenance:
  query: cat tongue papillae grooming mechanics
  seed: s065
  source: openalex
  worker: s065
  batch: 1
---

# Bat brush-tongue lapping papillae

Organism: Phyllostomus discolor and Anoura geoffroyi (nectar-feeding phyllostomid bats).

Structure. The tongue surface is furred with hair-like papillae that form a continuous brush, seen by electron microscopy in both species. The specialist A. geoffroyi has a longer, more flexible tongue with longer and more abundant papillae; the generalist P. discolor has a shorter, less flexible tongue with shorter, sparser papillae.

Function. Both species take up liquid nectar by lapping; the brush picks up and holds a fluid film on each lick and carries it into the mouth, and the two species' papillae and protrusion kinematics explain their difference in nectar extracted per visit despite similar licking frequencies.

Mechanism. A dense array of fine compliant filaments traps and retains liquid between hairs by capillary and wetting forces, so a lick transports fluid rather than merely touching the surface. Papilla length and abundance set the volume carried per lick, while protrusion distance and tongue flexibility set how deep the brush can work and at what contact geometry. Because both species converge on the same brush-and-lap mechanism and differ only in these geometric and kinematic variables, the variables are exactly the span a printed template should cover.

Scale: organism 15 to 45 mm; proposed brick 30 to 70 mm.

References:
- Convergent mechanisms, divergent strategies: a comparison of nectar intake between a generalist and a specialist bat species (2026), doi:10.1242/jeb.251404

Notes. Class drift: read from the scraping-and-wiping seed s065 but functionally a bristle-and-comb array, and the fluid-carrying counterpart of a cat-tongue scraper. Best used as the missing source card for pad_bristle (registry gap, currently empty) together with seeds s087 (honey possum tongue brush), s088 (bat tongue hairs) and s096 (honeybee tongue hairs) - the curator should expect duplicates here and merge. Abstract only; no full text was fetched for this hit, so all bio_scale_mm and print_scale_mm values and every parameter except the qualitative length/abundance contrast are proposals, not source-reported - that is why confidence is 0.5 rather than higher. No print evidence of any kind. Mechanism relevance to the task set is fluid and media handling (carrying cleaning medium to a concave target) more than dry debris removal.
