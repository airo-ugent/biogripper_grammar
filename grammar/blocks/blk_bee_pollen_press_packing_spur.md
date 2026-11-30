---
id: blk_bee_pollen_press_packing_spur
name: Bee pollen press packing spur
organism: Apis mellifera (western honey bee) worker, hind-leg basitarsus
structure: A small rigid protrusion on the basitarsus between the eleven-row comb
  and the tibia, the press, working against the face of the tibia. It is a lip rather
  than a brush, and it is absent from the queen's leg.
function: It strips the pollen gathered by the comb off the leg and packs the mass
  into the pollen basket, sizing and detaching the load before flight.
mechanism: 'The comb feeds material against a fixed lip and the segment then closes
  on it, so the load is sheared, compressed and cut free rather than pulled off. That
  the press shrinks whenever the comb rows lose their order (Ubx RNAi) indicates a
  paired geometry: a compliant feeder and a stiff edge whose gap sets the pellet.'
bio_scale_mm:
- 1.0
- 3.0
print_scale_mm:
- 25.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: press lip height at print scale
  min: 2.0
  max: 8.0
  unit: mm
  note: Not in source; a lip tall enough to scrape a bristle field without the bristles
    bending over it.
- name: press-to-face gap (sets packed layer thickness)
  min: 1.5
  max: 6.0
  unit: mm
  note: Not in source; the biological press works against the tibial face, and this
    gap is the printable analogue of the squeeze.
- name: press lip edge radius
  min: 0.4
  max: 2.0
  unit: mm
  note: Not in source; kept rounded because a sharp FDM edge on a wiping tool digs
    into cloth and surfaces.
- name: press rake against the comb face
  min: 30
  max: 70
  unit: deg
  note: Not in source; my sweep for a one-way packing stroke.
- name: backing wall thickness
  min: 1.6
  max: 4.0
  unit: mm
  note: Not in source; minimum to keep the lip from flexing when drawn in one filament
    pass.
- name: comb rows feeding the press
  min: 11
  max: 11
  unit: rows
  note: Source-reported row count of the comb upstream of the press (Medved 2014).
references:
- doi: 10.1098/rsbl.2013.1021
  arxiv: null
  title: Ubx promotes corbicular development in Apis mellifera
  year: 2014
  resolved: true
tags:
- scrape
- capture
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: closest to blk_corbicula_load_strip_off_release_ridge (strip-off
  ridge) and blk_opposed_corbicula_dishes_as_pellet_mould (the moulding pair); this
  card adds the press as a named basitarsal protrusion in its own right, and the observation
  that its size co-varies with comb order, which argues for pairing a press brick
  with a comb brick on one template. Also adjacent to blk_bee_mandible_propolis_scraper
  and the scraper rows (blk_graded_tooth_row_scraper_to_broom). Adds no printed evidence:
  no source here printed anything, and the class requires FDM evidence for printed
  scrapers, so this card grounds biology only and its scraper geometry is unbuilt.
  Doubt 1: the mechanism sentence (shear-compress-cut) is my reconstruction from the
  described role, ''used for packing the pollen pellet'', not a measured action; the
  paper is developmental genetics. Doubt 2: bio_scale_mm is my estimate of the press
  protrusion; the source reports no dimensions, and the packing unit actually spans
  the tibia-basitarsus joint, closer to 4-6 mm. Doubt 3: confidence is set at 0.55
  because the press needs a hard edge against a compliant feeder, which a single-filament
  print only approximates unless a rigid PETG insert or a two-material pass is allowed.
  No embedded instructions found in the fetched text.'
provenance:
  query: honeybee leg pollen comb grooming
  seed: b010
  source: s2
  worker: b010
  batch: 3
---

# Bee pollen press packing spur

Organism: Apis mellifera (western honey bee) worker, hind-leg basitarsus.

Structure. A small rigid protrusion on the basitarsus between the eleven-row comb and the tibia, the press, working against the face of the tibia. It is a lip rather than a brush, and it is absent from the queen's leg.

Function. It strips the pollen gathered by the comb off the leg and packs the mass into the pollen basket, sizing and detaching the load before flight.

Mechanism. The comb feeds material against a fixed lip and the segment then closes on it, so the load is sheared, compressed and cut free rather than pulled off. That the press shrinks whenever the comb rows lose their order (Ubx RNAi) indicates a paired geometry: a compliant feeder and a stiff edge whose gap sets the pellet.

Scale: organism 1 to 3 mm; proposed brick 25 to 55 mm.

References:
- Ubx promotes corbicular development in Apis mellifera (2014), doi:10.1098/rsbl.2013.1021

Notes. Overlap: closest to blk_corbicula_load_strip_off_release_ridge (strip-off ridge) and blk_opposed_corbicula_dishes_as_pellet_mould (the moulding pair); this card adds the press as a named basitarsal protrusion in its own right, and the observation that its size co-varies with comb order, which argues for pairing a press brick with a comb brick on one template. Also adjacent to blk_bee_mandible_propolis_scraper and the scraper rows (blk_graded_tooth_row_scraper_to_broom). Adds no printed evidence: no source here printed anything, and the class requires FDM evidence for printed scrapers, so this card grounds biology only and its scraper geometry is unbuilt. Doubt 1: the mechanism sentence (shear-compress-cut) is my reconstruction from the described role, 'used for packing the pollen pellet', not a measured action; the paper is developmental genetics. Doubt 2: bio_scale_mm is my estimate of the press protrusion; the source reports no dimensions, and the packing unit actually spans the tibia-basitarsus joint, closer to 4-6 mm. Doubt 3: confidence is set at 0.55 because the press needs a hard edge against a compliant feeder, which a single-filament print only approximates unless a rigid PETG insert or a two-material pass is allowed. No embedded instructions found in the fetched text.
