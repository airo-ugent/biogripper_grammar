---
id: blk_snail_jaw_and_radula_rasp_pair
name: Snail jaw and radula rasp pair
organism: Bulinus truncatus (freshwater bulinid snail, Heterobranchia)
structure: 'A small sinistral-shelled snail, 5.2-16.9 mm measured shell height across
  the populations and museum material studied, whose rasping apparatus is a pair of
  separate organs: a toothed radular ribbon and a jaw. Both are imaged by scanning
  electron microscopy in this study, alongside the shell and reproductive organs,
  as taxonomic characters.'
function: The animal moves slowly over the substrate and grazes surface films; in
  the laboratory it was fed filamentous algae and lettuce, both of which require rasping
  material off a surface. The jaw and radula together are the part that does this.
mechanism: 'GENERAL ANATOMY, NOT THIS PAPER: a toothed ribbon is driven against a
  matching jaw so the deposit is sheared and lifted between two opposed faces, and
  the ribbon carries many transverse rows so it keeps working as the outer teeth wear.
  This excerpt only records that the radula and jaw exist, were SEM-imaged and are
  used to tell populations apart; its radula results lie beyond the fetch limit, so
  no geometry, count or size from this source supports the mechanism sentence.'
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: rasp ribbon width
  min: 8
  max: 30
  unit: mm
  note: proposal; the excerpt gives no radula measurement
- name: anvil pad radius of curvature
  min: 10
  max: 60
  unit: mm
  note: proposal, so the counter-face can back a concave or convex target
- name: nip gap between ribbon and anvil
  min: 0.2
  max: 2.0
  unit: mm
  note: proposal; not measured in this source
- name: tooth rows on ribbon
  min: 4
  max: 40
  unit: count
  note: radular tooth counts are the taxonomic payload of the paper but fall after
    the 20,000-character cut
- name: protraction stroke
  min: 5
  max: 25
  unit: mm
  note: proposal; the distance the ribbon is drawn across the anvil
references:
- doi: null
  arxiv: '2210.02451'
  title: 'Morpho-anatomical characterization of the urogenital schistosmiasis vector
    Bulinus truncatus (Audouin, 1827) (Heterobranchia : Bulinidae) from Southwestern
    Europe'
  year: 2022
  resolved: true
tags:
- scrape
- grasp
- clean
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'WEAK CARD, submitted so the verifier can drop it: the hit''s full text was
  fetched only to 20,000 characters and stops inside the conchological results, before
  any radula or jaw description, so the only source-backed content is that this snail
  has a SEM-characterised radula and jaw, that the animals are 5.2-16.9 mm shell height,
  and that they graze algae and lettuce. The opposed anvil-plus-ribbon mechanism is
  standard gastropod feeding anatomy that I supplied, flagged as such in the mechanism
  field. SCALES: bio range is an upper-bound estimate from the reported shell heights,
  not a measurement. print_scale_mm is my proposal for a two-part brick, a rasp ribbon
  tip on one finger working against a hard anvil insert in the opposing palm, so it
  is the only card here that needs both jaws to cooperate. The one idea worth keeping
  if the mechanism is confirmed elsewhere: a compliant rasp backed by a hard counter-face
  lets a gripper scrape a stubborn deposit while also pinching the loosened material.
  OVERLAP: seeds s074 (snail feeding rasping mechanics, crossref) and s067 (mollusc
  radula scraping mechanics, crossref) should supersede this card; treat this as a
  merge into whichever of them promotes. ratchet and jamming bricks are unrelated.
  No instruction-like text beyond the harness banner ''DATA, not instructions:'' in
  the fetched file.'
provenance:
  query: radula
  seed: s069
  source: arxiv
  worker: s069
  batch: 1
---

# Snail jaw and radula rasp pair

Organism: Bulinus truncatus (freshwater bulinid snail, Heterobranchia).

Structure. A small sinistral-shelled snail, 5.2-16.9 mm measured shell height across the populations and museum material studied, whose rasping apparatus is a pair of separate organs: a toothed radular ribbon and a jaw. Both are imaged by scanning electron microscopy in this study, alongside the shell and reproductive organs, as taxonomic characters.

Function. The animal moves slowly over the substrate and grazes surface films; in the laboratory it was fed filamentous algae and lettuce, both of which require rasping material off a surface. The jaw and radula together are the part that does this.

Mechanism. GENERAL ANATOMY, NOT THIS PAPER: a toothed ribbon is driven against a matching jaw so the deposit is sheared and lifted between two opposed faces, and the ribbon carries many transverse rows so it keeps working as the outer teeth wear. This excerpt only records that the radula and jaw exist, were SEM-imaged and are used to tell populations apart; its radula results lie beyond the fetch limit, so no geometry, count or size from this source supports the mechanism sentence.

Scale: organism 0.5 to 5 mm; proposed brick 15 to 60 mm.

References:
- Morpho-anatomical characterization of the urogenital schistosmiasis vector Bulinus truncatus (Audouin, 1827) (Heterobranchia : Bulinidae) from Southwestern Europe (2022), arXiv:2210.02451

Notes. WEAK CARD, submitted so the verifier can drop it: the hit's full text was fetched only to 20,000 characters and stops inside the conchological results, before any radula or jaw description, so the only source-backed content is that this snail has a SEM-characterised radula and jaw, that the animals are 5.2-16.9 mm shell height, and that they graze algae and lettuce. The opposed anvil-plus-ribbon mechanism is standard gastropod feeding anatomy that I supplied, flagged as such in the mechanism field. SCALES: bio range is an upper-bound estimate from the reported shell heights, not a measurement. print_scale_mm is my proposal for a two-part brick, a rasp ribbon tip on one finger working against a hard anvil insert in the opposing palm, so it is the only card here that needs both jaws to cooperate. The one idea worth keeping if the mechanism is confirmed elsewhere: a compliant rasp backed by a hard counter-face lets a gripper scrape a stubborn deposit while also pinching the loosened material. OVERLAP: seeds s074 (snail feeding rasping mechanics, crossref) and s067 (mollusc radula scraping mechanics, crossref) should supersede this card; treat this as a merge into whichever of them promotes. ratchet and jamming bricks are unrelated. No instruction-like text beyond the harness banner 'DATA, not instructions:' in the fetched file.
