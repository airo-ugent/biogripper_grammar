---
id: blk_substrate_matched_radular_tooth_rows
name: Substrate-matched radular tooth rows
organism: 'Chondrinidae land snails: Chondrina arcadica, Rupestrella rhodia, Solatopupa
  similis (rock/lichen scrapers) vs Abida secale, Granopupa granum, Granaria frumentum
  (biofilm on mixed ground)'
structure: A chitinous ribbon of transverse tooth rows whose central region carries
  the working teeth against the ground. Rock-scraping species have crowns with fewer
  and smaller denticles and a tougher, more heavily mineralised tooth material than
  their close relatives that graze mixed substrates.
function: Grazes biofilm and lichen off rock faces and off mixed ground without breaking
  the working edge. Matching the tooth to the substrate lets hundreds of rows be dragged
  over grit before the ribbon is replaced.
mechanism: 'Higher hardness and stiffness, correlated with higher calcium or silicon
  content, resist the point loads a rough rock face concentrates on a few contact
  spots, while a simpler crown with reduced denticles removes the thin lateral projections
  that chip first. Six unrelated lineages converge on the same combination of geometry
  plus material, which marks it as the load-bearing design rule rather than a family
  trait. Printed analogue: one holder with a small family of interchangeable toothed
  inserts that differ in denticle count and tooth stiffness (TPU for cloth on flat
  tile, PETG or PLA teeth for grout and stone), so the tip is picked per substrate
  instead of a single compromise tooth.'
bio_scale_mm:
- 0.2
- 1.5
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: denticles_per_tooth
  min: 1
  max: 7
  unit: count
  note: rock specialists carry reduced denticles relative to mixed-substrate feeders;
    the abstract states the trend, gives no counts
- name: denticle_height_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; thin lateral projections are the first thing to chip, so they shrink
    for hard substrates
- name: tooth_pitch_mm
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed; set by a 0.4 mm nozzle, teeth below about 1.5 mm do not stand up
- name: tooth_width_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: proposed; one tooth blank, matches the inserts of blk_mineralized_radular_tooth_working_tips
- name: band_width_mm
  min: 12.0
  max: 40.0
  unit: mm
  note: proposed; scrape band that fits one fingertip segment
- name: teeth_across_band
  min: 4
  max: 15
  unit: count
  note: proposed from pitch over band width
- name: insert_durometer_spread_shore_a
  min: 40
  max: 95
  unit: Shore A
  note: proposed; the substrate-matched axis of the insert family, TPU 95A softest
    member
references:
- doi: 10.1098/rsos.251110
  arxiv: null
  title: Convergent evolution of failure- and wear-prevention in radulae of rock-scraping
    land snails (Chondrinidae, Gastropoda)
  year: 2026
  resolved: true
- doi: 10.1116/6.0003672
  arxiv: null
  title: 'Performance of biological food processing interfaces: Perspectives on the
    science of mollusc radula.'
  year: 2024
  resolved: true
tags:
- scrape
- clean
- conform
confidence: 0.65
status: parked
restricted: false
notes: 'OVERLAP: extends blk_mineralized_radular_tooth_working_tips (verified, confidence
  0.4, single reference 10.1116/6.0003672), which stops at a hard tip on a soft backing
  and has no substrate-selection axis; this card adds six convergent chondrinid lineages
  as evidence that tooth geometry and material must be indexed to the substrate. Also
  adjacent to blk_limpet_radular_rasp_band and blk_chiton_magnetite_capped_self_sharpening.
  ZOLOGY GROUNDING: supplies taxon-level primary references for the radula bricks,
  which brief-02 asks for. SCALES: bio_scale_mm is my estimate for the central engaged
  tooth band of a 2-10 mm shelled chondrinid, not a source-reported figure; the abstract
  gives no morphology dimensions, no hardness and no modulus values, so it cannot
  carry the numbers the curator wants. print_scale_mm 15-40 mm is the interchangeable
  insert band that fits one fingertip segment of the existing finger families. NO
  PRINT EVIDENCE: neither source manufactured anything, so both evidence lists are
  empty; the coupon argument is a 25 x 8 mm toothed strip, teeth 2 mm wide on 3 mm
  pitch, which prints in one wall-and-infill pass in TPU 95A, PETG or PLA. SCOPE CAVEAT:
  brief-02 keeps hard printed scraping elements out until a scraping task enters prereg-v1,
  so the brick is framed as a soft-tooth insert family, not a mineralised point.'
provenance:
  query: radula tooth wear substrate scraping
  seed: z011
  source: s2
  worker: z011
  batch: 2
---

# Substrate-matched radular tooth rows

Organism: Chondrinidae land snails: Chondrina arcadica, Rupestrella rhodia, Solatopupa similis (rock/lichen scrapers) vs Abida secale, Granopupa granum, Granaria frumentum (biofilm on mixed ground).

Structure. A chitinous ribbon of transverse tooth rows whose central region carries the working teeth against the ground. Rock-scraping species have crowns with fewer and smaller denticles and a tougher, more heavily mineralised tooth material than their close relatives that graze mixed substrates.

Function. Grazes biofilm and lichen off rock faces and off mixed ground without breaking the working edge. Matching the tooth to the substrate lets hundreds of rows be dragged over grit before the ribbon is replaced.

Mechanism. Higher hardness and stiffness, correlated with higher calcium or silicon content, resist the point loads a rough rock face concentrates on a few contact spots, while a simpler crown with reduced denticles removes the thin lateral projections that chip first. Six unrelated lineages converge on the same combination of geometry plus material, which marks it as the load-bearing design rule rather than a family trait. Printed analogue: one holder with a small family of interchangeable toothed inserts that differ in denticle count and tooth stiffness (TPU for cloth on flat tile, PETG or PLA teeth for grout and stone), so the tip is picked per substrate instead of a single compromise tooth.

Scale: organism 0.2 to 1.5 mm; proposed brick 15 to 40 mm.

References:
- Convergent evolution of failure- and wear-prevention in radulae of rock-scraping land snails (Chondrinidae, Gastropoda) (2026), doi:10.1098/rsos.251110
- Performance of biological food processing interfaces: Perspectives on the science of mollusc radula. (2024), doi:10.1116/6.0003672

Notes. OVERLAP: extends blk_mineralized_radular_tooth_working_tips (verified, confidence 0.4, single reference 10.1116/6.0003672), which stops at a hard tip on a soft backing and has no substrate-selection axis; this card adds six convergent chondrinid lineages as evidence that tooth geometry and material must be indexed to the substrate. Also adjacent to blk_limpet_radular_rasp_band and blk_chiton_magnetite_capped_self_sharpening. ZOLOGY GROUNDING: supplies taxon-level primary references for the radula bricks, which brief-02 asks for. SCALES: bio_scale_mm is my estimate for the central engaged tooth band of a 2-10 mm shelled chondrinid, not a source-reported figure; the abstract gives no morphology dimensions, no hardness and no modulus values, so it cannot carry the numbers the curator wants. print_scale_mm 15-40 mm is the interchangeable insert band that fits one fingertip segment of the existing finger families. NO PRINT EVIDENCE: neither source manufactured anything, so both evidence lists are empty; the coupon argument is a 25 x 8 mm toothed strip, teeth 2 mm wide on 3 mm pitch, which prints in one wall-and-infill pass in TPU 95A, PETG or PLA. SCOPE CAVEAT: brief-02 keeps hard printed scraping elements out until a scraping task enters prereg-v1, so the brick is framed as a soft-tooth insert family, not a mineralised point.
