---
id: blk_heel_fat_pad_microchamber_macrochamber
name: Heel fat pad microchamber-macrochamber stack
organism: Homo sapiens (human heel plantar fat pad)
structure: 'The subcutaneous fat under the heel skin is not one uniform lump: ultrasound
  resolves a superficial microchamber layer and a deep macrochamber layer, each measured
  on its own, with the plantar fascia running as a separate band below them. Reported
  unloaded thickness of the whole pad is about 18 mm.'
function: The chambered stack cushions stance and heel-strike load over the calcaneus
  and spreads pressure across the contact patch. A thinner chamber stack shows up
  on the painful side in plantar fasciitis (17.9 mm vs 18.3 mm on the healthy side)
  but the difference was not significant, so the literature treats it as a supporting
  finding, not a proven cause.
mechanism: 'Compression drives the soft contents sideways into the fibroelastic septal
  walls, so the walls take tension and the pad stiffens with strain instead of behaving
  like a block of rubber. That the two layers can be imaged and probed separately,
  each with its own shear-wave velocity, is the direct evidence that the pad works
  as a stack of compartments rather than as a homogeneous mass; the two layers read
  statistically the same stiffness in men and women while thickness differs. A printed
  stand-in reproduces the same behaviour cell by cell as a two-tier lattice: fine
  cells near the contact face, coarser cells below.'
bio_scale_mm:
- 15.0
- 22.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: total pad thickness, unloaded
  min: 14.8
  max: 21.6
  unit: mm
  note: heel fat pad 17.9 +/- 3.1 mm painful side and 18.3 +/- 3.3 mm healthy side
    (Bicen 2022), plotted as +/- 1 SD; the only absolute anatomy size in this hit
    set
- name: layer count through the pad
  min: 2
  max: 2
  unit: count
  note: superficial microchamber and deep macrochamber layers, each measured separately
    by shear wave velocity (Taş 2017)
- name: 'microchamber : macrochamber depth split'
  min: null
  max: null
  unit: ratio
  note: 'free template knob: the abstracts name and measure the two layers but give
    no mm split, so a build123d template should expose it rather than fix it'
- name: tissue shear-wave velocity of the pad
  min: 9.3
  max: 34.0
  unit: m/s
  note: ranges reported for the two sides (means 23.9 and 24.7) in Bicen 2022, units
    exactly as printed; these values look high for adipose tissue, so use only as
    a relative-target quantity, not a modulus
- name: printed septal wall thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: printed proposal, not from the sources; 0.8 mm is the pad_plain min wall for
    tpu95a/petg/pla in grammar/bricks/pad_plain.yaml, so one to three extrusion widths
- name: printed cell size
  min: 2.0
  max: 8.0
  unit: mm
  note: printed proposal; FDM cannot resolve the biological whorl chambers, so keep
    at least 5 cells across a 20 mm pad with a 0.4 mm nozzle
- name: pad footprint length
  min: 12.0
  max: 30.0
  unit: mm
  note: printed proposal inside pad_plain's 8-30 mm length range
references:
- doi: 10.1177/1938640017735891
  arxiv: null
  title: Effect of Gender on Mechanical Properties of the Plantar Fascia and Heel
    Fat Pad
  year: 2017
  resolved: true
- doi: 10.17343/sdutfd.1121418
  arxiv: null
  title: Evaluation of the elasticity and thickness of the heel fat pad with ultrasound
    in plantar fasciitis
  year: 2022
  resolved: true
tags:
- conform
- stiffen
- grasp
- wipe
confidence: 0.6
status: merged
restricted: false
notes: 'Overlap: same mechanism as blk_heel_pad_compartmented_lattice (merged into
  pad_plain) and blk_heel_pad_closed_cell_septal_mesh; it is also the human counterpart
  of blk_cat_paw_pad_two_layer_lattice_cushion, blk_fingertip_pulp_septal_compartment_pad
  and blk_mammalian_plantar_pad_cushion. Its whole value is the citation those two
  batch-1 cards said they were missing - blk_heel_pad_compartmented_lattice states
  that the anatomy was the scout''s own framing and needs a zoology citation before
  promotion, and blk_heel_pad_closed_cell_septal_mesh carries a provenance warning
  that its septal description came from a secondary introduction. Taş 2017 is a primary
  imaging study that names the microchamber and macrochamber layers and measures each
  separately, which is the closest this seed gets to that. Expect a MERGE into pad_plain''s
  lattice-core variant, not a new brick. Limits: clinical ultrasound only, so no septal
  spacing, wall thickness or modulus in mm; human, against the brief''s stated preference
  for a non-human organism; no source here printed anything, so both evidence lists
  are empty and the print case still rests on the four FDM lattice studies already
  inside blk_heel_pad_compartmented_lattice. The two-layer stiffness similarity across
  sex is a null result, which weakens any claim that the layers are mechanically different.
  bio_scale_mm is the reported pad thickness (the sources give depth, not a footprint).
  print_scale_mm 12-30 mm chosen to sit inside pad_plain''s 8-30 mm length range at
  the 0.8 mm min wall. The SDU record''s Crossref title is bilingual Turkish plus
  English and I cited only the English clause.'
provenance:
  query: plantar fat pad compartment septa mechanical
  seed: z002
  source: crossref
  worker: z002
  batch: 2
---

# Heel fat pad microchamber-macrochamber stack

Organism: Homo sapiens (human heel plantar fat pad).

Structure. The subcutaneous fat under the heel skin is not one uniform lump: ultrasound resolves a superficial microchamber layer and a deep macrochamber layer, each measured on its own, with the plantar fascia running as a separate band below them. Reported unloaded thickness of the whole pad is about 18 mm.

Function. The chambered stack cushions stance and heel-strike load over the calcaneus and spreads pressure across the contact patch. A thinner chamber stack shows up on the painful side in plantar fasciitis (17.9 mm vs 18.3 mm on the healthy side) but the difference was not significant, so the literature treats it as a supporting finding, not a proven cause.

Mechanism. Compression drives the soft contents sideways into the fibroelastic septal walls, so the walls take tension and the pad stiffens with strain instead of behaving like a block of rubber. That the two layers can be imaged and probed separately, each with its own shear-wave velocity, is the direct evidence that the pad works as a stack of compartments rather than as a homogeneous mass; the two layers read statistically the same stiffness in men and women while thickness differs. A printed stand-in reproduces the same behaviour cell by cell as a two-tier lattice: fine cells near the contact face, coarser cells below.

Scale: organism 15 to 22 mm; proposed brick 12 to 30 mm.

References:
- Effect of Gender on Mechanical Properties of the Plantar Fascia and Heel Fat Pad (2017), doi:10.1177/1938640017735891
- Evaluation of the elasticity and thickness of the heel fat pad with ultrasound in plantar fasciitis (2022), doi:10.17343/sdutfd.1121418

Notes. Overlap: same mechanism as blk_heel_pad_compartmented_lattice (merged into pad_plain) and blk_heel_pad_closed_cell_septal_mesh; it is also the human counterpart of blk_cat_paw_pad_two_layer_lattice_cushion, blk_fingertip_pulp_septal_compartment_pad and blk_mammalian_plantar_pad_cushion. Its whole value is the citation those two batch-1 cards said they were missing - blk_heel_pad_compartmented_lattice states that the anatomy was the scout's own framing and needs a zoology citation before promotion, and blk_heel_pad_closed_cell_septal_mesh carries a provenance warning that its septal description came from a secondary introduction. Taş 2017 is a primary imaging study that names the microchamber and macrochamber layers and measures each separately, which is the closest this seed gets to that. Expect a MERGE into pad_plain's lattice-core variant, not a new brick. Limits: clinical ultrasound only, so no septal spacing, wall thickness or modulus in mm; human, against the brief's stated preference for a non-human organism; no source here printed anything, so both evidence lists are empty and the print case still rests on the four FDM lattice studies already inside blk_heel_pad_compartmented_lattice. The two-layer stiffness similarity across sex is a null result, which weakens any claim that the layers are mechanically different. bio_scale_mm is the reported pad thickness (the sources give depth, not a footprint). print_scale_mm 12-30 mm chosen to sit inside pad_plain's 8-30 mm length range at the 0.8 mm min wall. The SDU record's Crossref title is bilingual Turkish plus English and I cited only the English clause.
