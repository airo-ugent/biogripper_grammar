---
id: blk_mineral_coated_tooth_over_a_tough_core
name: Mineral-coated tooth over a tough core
organism: Dendronotus lacteus and Flabellina affinis (hydrozoan-eating nudibranchs)
structure: 'A chitinous carnivorous radula of slender teeth whose outer surface carries
  a thin autofluorescent coating enriched in calcium and silicon. The coating is not
  uniform: its mineral content differs between tooth regions and between ontogenetic
  zones along the ribbon.'
function: It lets a soft-bodied predator rasp living hydrozoan tissue without its
  teeth failing, taking the abrasive contact on a hard skin while the organic core
  keeps the tooth from chipping away.
mechanism: Nanoindentation puts the coated outer layer well above the inner tooth
  structure in hardness and stiffness, so the wear-relevant surface is decoupled from
  the load-bearing body - the stiff phase exists only where contact happens. Calcium
  and silicon supply the wear resistance, and the coverage varying by region and developmental
  zone hardens a tooth progressively as it matures toward the working end of the ribbon.
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 2.0
- 12.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: wear-skin thickness
  min: 0.2
  max: 0.8
  unit: mm
  note: 1-3 extrusion widths; the source reports a coating but no thickness
- name: skin-to-core stiffness ratio
  min: 2
  max: 20
  unit: x
  note: design target standing in for 'coating harder and stiffer than inner tooth'
- name: coated fraction of tooth length
  min: 0.3
  max: 1.0
  unit: fraction
  note: the source finds coating extent differs by tooth region
- name: coating zones per tooth
  min: 2
  max: 4
  unit: count
  note: region- and ontogeny-dependent mineral content
- name: core hardness
  min: 30
  max: 60
  unit: Shore A
  note: TPU core; design target, not a source value
- name: skin material
  min: null
  max: null
  unit: null
  note: PETG/PLA hard skin over TPU core, or a press-fit cap; no source states a print
    material
references:
- doi: 10.3762/bxiv.2024.25.v1
  arxiv: null
  title: Radular tooth coating in members of Dendronotidae and Flabellinidae (Nudibranchia,
    Gastropoda, Mollusca)
  year: 2024
  resolved: true
tags:
- scrape
- brush
- clean
confidence: 0.6
status: parked
restricted: false
notes: 'OVERLAP: blk_mineralized_radular_tooth_working_tips, blk_chiton_magnetite_capped_self_sharpening
  and blk_chitin_matrix_grit_anchoring_scaffold all put mineral at the tooth tip.
  New here: a two-component Ca+Si surface layer (no iron mineral) on a carnivore''s
  slender teeth, with coverage that changes along the tooth and across developmental
  zones - which argues for a printed wear-skin whose extent is tuned rather than a
  blanket hard cap. Source is the bioRxiv-style preprint; the matching Journal of
  Morphology review/decision/response DOIs under 10.1002/jmor.21773/ are peer-review
  files with no mechanism data and are not cited. No print evidence at all, so both
  evidence lists are empty; the realistic FDM route is two-nozzle skin/infill over
  TPU and its residual risk is interfacial delamination of the skin under scraping.
  bio_scale_mm estimated on the whole radula; print_scale_mm is a tooth element plus
  its wear cap on a fingertip.'
provenance:
  query: radular tooth mechanical properties
  seed: z010
  source: crossref
  worker: z010
  batch: 2
---

# Mineral-coated tooth over a tough core

Organism: Dendronotus lacteus and Flabellina affinis (hydrozoan-eating nudibranchs).

Structure. A chitinous carnivorous radula of slender teeth whose outer surface carries a thin autofluorescent coating enriched in calcium and silicon. The coating is not uniform: its mineral content differs between tooth regions and between ontogenetic zones along the ribbon.

Function. It lets a soft-bodied predator rasp living hydrozoan tissue without its teeth failing, taking the abrasive contact on a hard skin while the organic core keeps the tooth from chipping away.

Mechanism. Nanoindentation puts the coated outer layer well above the inner tooth structure in hardness and stiffness, so the wear-relevant surface is decoupled from the load-bearing body - the stiff phase exists only where contact happens. Calcium and silicon supply the wear resistance, and the coverage varying by region and developmental zone hardens a tooth progressively as it matures toward the working end of the ribbon.

Scale: organism 0.5 to 5 mm; proposed brick 2 to 12 mm.

References:
- Radular tooth coating in members of Dendronotidae and Flabellinidae (Nudibranchia, Gastropoda, Mollusca) (2024), doi:10.3762/bxiv.2024.25.v1

Notes. OVERLAP: blk_mineralized_radular_tooth_working_tips, blk_chiton_magnetite_capped_self_sharpening and blk_chitin_matrix_grit_anchoring_scaffold all put mineral at the tooth tip. New here: a two-component Ca+Si surface layer (no iron mineral) on a carnivore's slender teeth, with coverage that changes along the tooth and across developmental zones - which argues for a printed wear-skin whose extent is tuned rather than a blanket hard cap. Source is the bioRxiv-style preprint; the matching Journal of Morphology review/decision/response DOIs under 10.1002/jmor.21773/ are peer-review files with no mechanism data and are not cited. No print evidence at all, so both evidence lists are empty; the realistic FDM route is two-nozzle skin/infill over TPU and its residual risk is interfacial delamination of the skin under scraping. bio_scale_mm estimated on the whole radula; print_scale_mm is a tooth element plus its wear cap on a fingertip.
