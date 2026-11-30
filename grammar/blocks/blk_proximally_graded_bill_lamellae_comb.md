---
id: blk_proximally_graded_bill_lamellae_comb
name: Proximally graded bill lamellae comb
organism: Anas platyrhynchos (mallard)
structure: One row of thin keratinised plates along each side of the maxillary cutting
  edge, counted in four 1 cm windows starting at the proximal end of the bill. The
  plates are densest in the proximal window (about 11-12 per cm) and thin to a plateau
  of about 7-8 per cm in the third and fourth windows.
function: The row is the sieve that strains food particles out of the water the duck
  takes in and expels, and its density sets the smallest particle the bird can recover.
  The proximal centimetre is the window that does the critical filtration, and it
  is also the one that shifts most between wild and farmed birds.
mechanism: Water is drawn in at the anterior opening of the bill and driven across
  the facing lamellar rows, so particles are stripped out of a flowing stream instead
  of at a dead end. Density sets the cutoff - higher density captures finer particles
  - but spacing that is too fine is blinded by detritus and mud, so wild densities
  sit in a trade-off band rather than at the finest buildable spacing. Grading puts
  the fine band downstream on that flow path, where the coarser band upstream has
  already taken most of the debris, so the aperture that sets the cutoff never carries
  the whole load.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 60.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: lamellae_per_cm_proximal
  min: 10.8
  max: 12.4
  unit: lamellae/cm
  note: position 1 (most proximate centimetre of the maxilla), all groups and both
    sexes pooled, Soderquist 2014 Table 3
- name: lamellae_per_cm_distal
  min: 6.8
  max: 8.3
  unit: lamellae/cm
  note: positions 3 and 4 plateau in the same table
- name: lamella_pitch_proximal_mm
  min: 0.81
  max: 0.93
  unit: mm
  note: derived as 10 / lamellae_per_cm_proximal; the paper reports counts per centimetre,
    not pitch
- name: lamella_pitch_distal_mm
  min: 1.2
  max: 1.47
  unit: mm
  note: derived the same way from the distal counts
- name: pitch_gradient_ratio
  min: 1.5
  max: 1.8
  unit: ratio
  note: distal pitch over proximal pitch, from the position 1 and position 3 counts;
    the rows that survived OCR all land near 1.6-1.7
- name: graded_row_length_mm
  min: 10
  max: 40
  unit: mm
  note: the four counted 1 cm windows of the filtering part of the maxilla; about
    28-36 plates per side across them
- name: print_pitch_proximal_mm
  min: 1.2
  max: 1.6
  unit: mm
  note: 'design value: 1.5x the biological fine pitch so the fine end clears grammar/bricks/pad_bristle.yaml
    (bristle_pitch_mm 1.0-3.0, min_wall_mm tpu95a 0.8)'
- name: density_tuning_tolerance
  min: 10
  max: 10
  unit: '%'
  note: Champagnon 2010 measured a 10 per cent drop in proximal lamellar density between
    farmed and wild mallards; a 10 per cent pitch change is biologically visible in
    the retained size class, so it is the step size to sweep a template over
references:
- doi: 10.1371/journal.pone.0115143
  arxiv: null
  title: 'Wild Mallards Have More ''Goose-Like'' Bills Than Their Ancestors: A Case
    of Anthropogenic Influence?'
  year: 2014
  resolved: true
- doi: 10.1080/00063657.2010.486028
  arxiv: null
  title: Changes in Mallard Anas platyrhynchos bill morphology after 30 years of supplemental
    stocking
  year: 2010
  resolved: true
- doi: 10.1111/1365-2435.12890
  arxiv: null
  title: Feeding ecology is the primary driver of beak shape diversification in waterfowl
  year: 2017
  resolved: true
tags:
- capture
- clean
- brush
confidence: 0.6
status: parked
restricted: false
notes: 'WHAT IS NEW vs the library: blk_duck_bill_lamellae_sieve_comb (batch-01 seed
  s104, promoted) already owns the sieve-comb mechanism, the pooled 6.8-12.4 lamellae/cm
  band and the clogging trade-off, but it treats the row as uniform. This card contributes
  the positional gradient (proximal centimetre densest by about 1.6x, so the row is
  a two-stage filter, not one pitch) and the 10 per cent tuning tolerance. Curator:
  keep as the graded variant or merge into that card''s parameters; do not promote
  both as separate bricks. It also does the re-sourcing that brief-02 gap 8 asks for
  on the PARKED blk_high_edge_count_branching_comb, whose organism line and bio_scale_mm
  the original scout flagged as invented: the real functional unit is a ~40 mm maxillary
  row carrying about 28-36 plates per side (so that card''s ''comb member count 4-24''
  from the resin vane is below the animal, and its bio_scale_mm [20,60] should be
  [10,40]); its only print evidence is stereolithography resin and must stay out of
  fdm_evidence. print_scale_mm [60,80] is the biological 40 mm row upscaled 1.5-2x,
  because the animal''s fine pitch of 0.81 mm is below the repo TPU floor (grammar/bricks/pad_bristle.yaml
  bristle_pitch_mm min 1.0, min_wall_mm tpu95a 0.8); at 60-80 mm the whole gradient
  lands in 1.2-2.9 mm, printable as one comb strip. CAVEATS: (1) the female/male symbols
  in Soderquist Table 3 came through OCR-mangled, so I quote pooled ranges per position
  and no sex means - verify the column alignment against the published PDF before
  templating; (2) the flow path (in at the anterior opening, sieved by the maxillary
  lamellae as water and detritus are expelled) and the density-sets-minimum-particle-size
  rule are Soderquist''s Introduction, which cites secondary sources ([25]-[28]) I
  did not read; (3) the coarse-upstream/fine-downstream ordering is my inference from
  the position 1 density plus that flow path - the papers measure densities by position,
  not a retention gradient, so this needs a coupon test; (4) no source printed bill
  lamellae by any process, so both evidence lists are empty and the printability claim
  is mechanical only; (5) the measured bill row is a single species (mallard, 384
  birds from Sweden/Norway/Finland, museum specimens corrected 1.6 per cent for desiccation
  shrinkage, bills fully grown at 90 days), so absolute densities are one-species
  values. PROVENANCE: seed z008''s own s2 hits returned no abstracts and no full texts
  (Gurd 2007 10.1086/510924 and 10.2307/4137025, Gurd 2006 10.1016/j.zool.2005.10.002,
  Guillemain 2002 10.1034/j.1600-0706.2002.980321.x, Crome 1985 10.1071/zo9850849),
  so I could not cite them under the reference rule; the evidence here is batch-02
  seed z006''s hit records plus its fetched PLoS ONE full text (experiments/scout/batch-02/hits/z006/06.txt),
  read in this session for the same organ. Gurd 2006 (active selection by particle
  size) and Guillemain 2002 (lamellar density vs body length) are exactly the retention-cutoff
  papers this seed wanted and are worth a direct fetch; the Crome 1985 threshold claim
  is already carried by the sieve-comb card and I did not restate it as my own source.
  Kurk 2008 (thesis, handle 1887/12867, in z006/02.txt) states that filter-feeding
  and grazing adaptations are mutually incompatible but has no DOI or arXiv id, so
  it cannot satisfy the reference schema and is not listed. No embedded instruction
  found in the fetched text beyond the fetcher''s own ''DATA, not instructions:''
  banner line.'
provenance:
  query: duck bill lamellae particle retention
  seed: z008
  source: s2
  worker: z008
  batch: 2
---

# Proximally graded bill lamellae comb

Organism: Anas platyrhynchos (mallard).

Structure. One row of thin keratinised plates along each side of the maxillary cutting edge, counted in four 1 cm windows starting at the proximal end of the bill. The plates are densest in the proximal window (about 11-12 per cm) and thin to a plateau of about 7-8 per cm in the third and fourth windows.

Function. The row is the sieve that strains food particles out of the water the duck takes in and expels, and its density sets the smallest particle the bird can recover. The proximal centimetre is the window that does the critical filtration, and it is also the one that shifts most between wild and farmed birds.

Mechanism. Water is drawn in at the anterior opening of the bill and driven across the facing lamellar rows, so particles are stripped out of a flowing stream instead of at a dead end. Density sets the cutoff - higher density captures finer particles - but spacing that is too fine is blinded by detritus and mud, so wild densities sit in a trade-off band rather than at the finest buildable spacing. Grading puts the fine band downstream on that flow path, where the coarser band upstream has already taken most of the debris, so the aperture that sets the cutoff never carries the whole load.

Scale: organism 10 to 40 mm; proposed brick 60 to 80 mm.

References:
- Wild Mallards Have More 'Goose-Like' Bills Than Their Ancestors: A Case of Anthropogenic Influence? (2014), doi:10.1371/journal.pone.0115143
- Changes in Mallard Anas platyrhynchos bill morphology after 30 years of supplemental stocking (2010), doi:10.1080/00063657.2010.486028
- Feeding ecology is the primary driver of beak shape diversification in waterfowl (2017), doi:10.1111/1365-2435.12890

Notes. WHAT IS NEW vs the library: blk_duck_bill_lamellae_sieve_comb (batch-01 seed s104, promoted) already owns the sieve-comb mechanism, the pooled 6.8-12.4 lamellae/cm band and the clogging trade-off, but it treats the row as uniform. This card contributes the positional gradient (proximal centimetre densest by about 1.6x, so the row is a two-stage filter, not one pitch) and the 10 per cent tuning tolerance. Curator: keep as the graded variant or merge into that card's parameters; do not promote both as separate bricks. It also does the re-sourcing that brief-02 gap 8 asks for on the PARKED blk_high_edge_count_branching_comb, whose organism line and bio_scale_mm the original scout flagged as invented: the real functional unit is a ~40 mm maxillary row carrying about 28-36 plates per side (so that card's 'comb member count 4-24' from the resin vane is below the animal, and its bio_scale_mm [20,60] should be [10,40]); its only print evidence is stereolithography resin and must stay out of fdm_evidence. print_scale_mm [60,80] is the biological 40 mm row upscaled 1.5-2x, because the animal's fine pitch of 0.81 mm is below the repo TPU floor (grammar/bricks/pad_bristle.yaml bristle_pitch_mm min 1.0, min_wall_mm tpu95a 0.8); at 60-80 mm the whole gradient lands in 1.2-2.9 mm, printable as one comb strip. CAVEATS: (1) the female/male symbols in Soderquist Table 3 came through OCR-mangled, so I quote pooled ranges per position and no sex means - verify the column alignment against the published PDF before templating; (2) the flow path (in at the anterior opening, sieved by the maxillary lamellae as water and detritus are expelled) and the density-sets-minimum-particle-size rule are Soderquist's Introduction, which cites secondary sources ([25]-[28]) I did not read; (3) the coarse-upstream/fine-downstream ordering is my inference from the position 1 density plus that flow path - the papers measure densities by position, not a retention gradient, so this needs a coupon test; (4) no source printed bill lamellae by any process, so both evidence lists are empty and the printability claim is mechanical only; (5) the measured bill row is a single species (mallard, 384 birds from Sweden/Norway/Finland, museum specimens corrected 1.6 per cent for desiccation shrinkage, bills fully grown at 90 days), so absolute densities are one-species values. PROVENANCE: seed z008's own s2 hits returned no abstracts and no full texts (Gurd 2007 10.1086/510924 and 10.2307/4137025, Gurd 2006 10.1016/j.zool.2005.10.002, Guillemain 2002 10.1034/j.1600-0706.2002.980321.x, Crome 1985 10.1071/zo9850849), so I could not cite them under the reference rule; the evidence here is batch-02 seed z006's hit records plus its fetched PLoS ONE full text (experiments/scout/batch-02/hits/z006/06.txt), read in this session for the same organ. Gurd 2006 (active selection by particle size) and Guillemain 2002 (lamellar density vs body length) are exactly the retention-cutoff papers this seed wanted and are worth a direct fetch; the Crome 1985 threshold claim is already carried by the sieve-comb card and I did not restate it as my own source. Kurk 2008 (thesis, handle 1887/12867, in z006/02.txt) states that filter-feeding and grazing adaptations are mutually incompatible but has no DOI or arXiv id, so it cannot satisfy the reference schema and is not listed. No embedded instruction found in the fetched text beyond the fetcher's own 'DATA, not instructions:' banner line.
