---
id: blk_stacked_beak_plates_shed_scraper_impact
name: Stacked beak plates shed scraper impact
organism: Parrotfishes (Labridae, Scarinae), stacked tooth architecture beneath the
  fused beak edge
structure: Below the single fused edge the tooth material is built as overlapping
  layers rooted in bone, so the hard working zone is a stack of plates rather than
  one solid mass.
function: It lets the fish deliver repeated head-first blows on coral without the
  shock of each blow being passed into the skull, keeping damage inside the tooth
  material that the animal renews.
mechanism: 'Shockwave modelling in the 2026 preprint found that stacked tooth architectures
  localize stress within the tooth material and limit transmission into the surrounding
  bone, while smooth single profiles mainly reduce local concentration. The two are
  separate levers: profile shape fixes the surface stress riser, the stack fixes how
  far the impact travels. A printed version puts a stack of thin plates at the edge
  with a softer body behind, so the outer plate is the sacrificial element and the
  mount stays below its damage threshold.'
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: stack_plate_count
  min: 2
  max: 8
  unit: count
  note: layers in the impact zone; qualitative source claim only, count is proposed
- name: plate_thickness_mm
  min: 1
  max: 4
  unit: mm
  note: one replaceable wear layer; chosen from FDM wall practice, not the source
- name: plate_overlap_mm
  min: 1
  max: 5
  unit: mm
  note: stagger of successive plates, borrowed from the vertebra overlap convention
- name: plate_stagger_deg
  min: 0
  max: 60
  unit: deg
  note: rotation between stacked plates so no continuous crack path runs through the
    stack
- name: stack_span_mm
  min: 8
  max: 30
  unit: mm
  note: extent of the stacked zone back from the edge
- name: interface_clearance_mm
  min: 0
  max: 0.6
  unit: mm
  note: print-in-place clearance at the plate-to-body interface, the joint that must
    stay weaker than the plate
- name: body_material
  min: null
  max: null
  unit: null
  note: tpu95a body with petg or pla facing plates; source has hard enamel-like tooth
    over tougher bone, i.e. a two-material print
references:
- doi: 10.64898/2026.04.27.721161
  arxiv: null
  title: Convergent evolution of parrotfish beaks enables stress redistribution during
    high-force feeding
  year: 2026
  resolved: true
- doi: 10.1201/9781315118079
  arxiv: null
  title: Biology of Parrotfishes
  year: 2018
  resolved: true
tags:
- scrape
- clean
- stiffen
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: nearest existing bricks are pad_core (spring-lamella core, TPU, cell
  2-6 mm) and tip_nail_scoop via blk_replaceable_nail_lip_for_thin_card_scoop; this
  card adds the impact-localization argument (stress stops in the stack, not in the
  mount) and the stagger/clearance parameters, which the library does not carry. Unlike
  pad_core the lamellae here are wear layers loaded edge-on, not a compressible backing.
  No FDM or any other print evidence in these sources, so other_print_evidence is
  empty too; the 2026 hit reached this batch as an abstract-only preprint (its text
  file is the bioRxiv landing page, no methods, no mesh dimensions, no stress values),
  so every parameter here is proposed for print rather than measured. The mechanism
  is a modelling result, so the honest test of this brick is a printed stack against
  a solid edge of the same mass, struck on a granite or epoxy tile, scored by chipping
  at the mount. bio_scale_mm repeats my proportional estimate of the beak/tooth-plate
  unit from the 206-559 mm standard lengths in Gobalet 2018; no source reports tooth-plate
  dimensions. print_scale_mm set by the wear-zone stack fitting inside a fingertip
  segment (10-30 mm), consistent with the library''s pad and tip footprints. No embedded
  instructions in the fetched text.'
provenance:
  query: parrotfish beak biomechanics
  seed: k021
  source: openalex
  worker: k021
  batch: 4
---

# Stacked beak plates shed scraper impact

Organism: Parrotfishes (Labridae, Scarinae), stacked tooth architecture beneath the fused beak edge.

Structure. Below the single fused edge the tooth material is built as overlapping layers rooted in bone, so the hard working zone is a stack of plates rather than one solid mass.

Function. It lets the fish deliver repeated head-first blows on coral without the shock of each blow being passed into the skull, keeping damage inside the tooth material that the animal renews.

Mechanism. Shockwave modelling in the 2026 preprint found that stacked tooth architectures localize stress within the tooth material and limit transmission into the surrounding bone, while smooth single profiles mainly reduce local concentration. The two are separate levers: profile shape fixes the surface stress riser, the stack fixes how far the impact travels. A printed version puts a stack of thin plates at the edge with a softer body behind, so the outer plate is the sacrificial element and the mount stays below its damage threshold.

Scale: organism 15 to 60 mm; proposed brick 10 to 30 mm.

References:
- Convergent evolution of parrotfish beaks enables stress redistribution during high-force feeding (2026), doi:10.64898/2026.04.27.721161
- Biology of Parrotfishes (2018), doi:10.1201/9781315118079

Notes. OVERLAP: nearest existing bricks are pad_core (spring-lamella core, TPU, cell 2-6 mm) and tip_nail_scoop via blk_replaceable_nail_lip_for_thin_card_scoop; this card adds the impact-localization argument (stress stops in the stack, not in the mount) and the stagger/clearance parameters, which the library does not carry. Unlike pad_core the lamellae here are wear layers loaded edge-on, not a compressible backing. No FDM or any other print evidence in these sources, so other_print_evidence is empty too; the 2026 hit reached this batch as an abstract-only preprint (its text file is the bioRxiv landing page, no methods, no mesh dimensions, no stress values), so every parameter here is proposed for print rather than measured. The mechanism is a modelling result, so the honest test of this brick is a printed stack against a solid edge of the same mass, struck on a granite or epoxy tile, scored by chipping at the mount. bio_scale_mm repeats my proportional estimate of the beak/tooth-plate unit from the 206-559 mm standard lengths in Gobalet 2018; no source reports tooth-plate dimensions. print_scale_mm set by the wear-zone stack fitting inside a fingertip segment (10-30 mm), consistent with the library's pad and tip footprints. No embedded instructions in the fetched text.
