---
id: blk_interhemal_ventral_tension_chain
name: Interhemal ventral tension chain
organism: Lagothrix lagotricha, Ateles paniscus, Alouatta seniculus and A. palliata,
  Cebus apella; Eulemur fulvus, Saimiri sciureus, Macaca fascicularis and others as
  nonprehensile comparison
structure: 'The most medial ventral belt, flexor caudae brevis, which runs from the
  sacrum to the tail tip: its cranial bundles are indistinct and span 3-7 vertebrae,
  its caudad bundles are discrete and span 3, and some of its bipennate fibres pass
  directly between adjacent hemapophyses and their sesamoids, which Lemelin calls
  an interhemal chain. Prehensile-tailed monkeys, atelines especially, have more of
  these segments in the cranial region, matching the 7-8 caudal vertebrae with lumbar-like
  facets there against 6 in Cebus and 4-5 in nonprehensile primates.'
function: It flexes the tail ventrally and, together with the long flexor tendons
  that join it at each hemapophysis, holds the ventral face of the chain closed while
  the animal hangs or sits from its tail, so the intervertebral joints do not gap
  open under body weight.
mechanism: Short links strung between successive ventral pegs carry the tensile load
  of a suspension on a segmental strap instead of on the joint capsule, and each peg
  is a shared insertion for the strap and for a long tendon, so one anchor takes both.
  On the concave side of a wrapped cylinder that strap is also the member resisting
  pull-off, because the wrap's tension runs along the ventral face and every peg re-engages
  a link. A printed version is a ventral strap with a peg at each link, thickened
  toward the tip where the ventral-to-dorsal mass ratio rises, with the flexor tendon
  rings riding on the same pegs.
bio_scale_mm:
- 320.0
- 838.0
print_scale_mm:
- 50.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: segment_span_vertebrae
  min: 3
  max: 7
  unit: null
  note: cranial flexor caudae brevis segments span 3-7 vertebrae, each caudad segment
    3
- name: cranial_region_vertebrae
  min: 4
  max: 8
  unit: null
  note: 'vertebrae of the cranial tail region: 7-8 atelines, 6 Cebus, 4-5 nonprehensile
    primates; more links and more segments where the tail must both steer and hold'
- name: peg_pitch_mm
  min: 10
  max: 35
  unit: mm
  note: proposed; one hemapophysis-equivalent peg per link
- name: strap_thickness_mm
  min: 1.5
  max: 4
  unit: mm
  note: proposed, graded thicker toward the tip
- name: strap_width_mm
  min: 3
  max: 10
  unit: mm
  note: proposed; wide flat insertions are the reported shape for the neighbouring
    abductor and intertransversarii tendons
- name: shared_anchor_routes
  min: 2
  max: 3
  unit: null
  note: each hemapophysis apex and sesamoid takes the short brevis tendon plus one
    longus network tendon, sometimes fused
- name: link_count
  min: 4
  max: 8
  unit: null
  note: proposed for a 50-140 mm wrap finger
- name: tail_length_mm
  min: 320
  max: 838
  unit: mm
  note: reported tail lengths, sacrocaudal junction to tip (table 1); the only millimetre
    figures in the paper
references:
- doi: 10.1002/jmor.1052240308
  arxiv: null
  title: Comparative and functional myology of the prehensile tail in New World monkeys
  year: 1995
  resolved: true
- doi: 10.1002/9781118584538.ieba0396
  arxiv: null
  title: Prehensile tail
  year: 2018
  resolved: true
tags:
- grasp
- wrap
- stiffen
confidence: 0.6
status: parked
restricted: false
notes: 'The interhemal chain is a quoted phrase in one paragraph of the full text
  and no fibre dimension accompanies it, so the strap''s pull-off role is my mechanical
  reading of the reported arrangement plus the paper''s own claim that the flexor
  set keeps the intervertebral joints sound while the body hangs from the tail. Overlaps
  bricks intervertebral (a boss-and-recess lock against the same gapping, different
  geometry), return_strip (the dorsal antagonist strap is the mirror of this ventral
  one), route and vertebra; overlaps batch-01 blk_graded_prehensile_tail_vertebral_chain
  and blk_backward_raked_setae_anchor_band (peg-anchored ventral strap in an invertebrate).
  New numbers over those: 3-vertebra caudad segment span versus 3-7 cranial, the 6/7-8
  versus 4-5 cranial-region vertebral counts, and the greater cranial segment count
  of the flexor brevis in atelines. Second reference is an encyclopedia entry that
  reached me only as an abstract inside experiments/scout/batch-01/hits/h02.json:105-118
  in this session, never fetched or read in full; I use it solely for the definition
  that a prehensile tail grasps and sustains the whole body mass, and the curator
  should treat it as secondary. bio_scale_mm [320, 838] is table 1; the taxon-to-value
  mapping is scrambled by the OCR so only the range is used. No print evidence; plain
  print argument is a TPU 95A strap with PETG pegs, or a single-matter TPU part with
  the strap as a thicker distal band.'
provenance:
  query: Comparative and functional myology of the prehensile tail in New World monkeys
  seed: h02
  source: human
  worker: h02
  batch: 2
---

# Interhemal ventral tension chain

Organism: Lagothrix lagotricha, Ateles paniscus, Alouatta seniculus and A. palliata, Cebus apella; Eulemur fulvus, Saimiri sciureus, Macaca fascicularis and others as nonprehensile comparison.

Structure. The most medial ventral belt, flexor caudae brevis, which runs from the sacrum to the tail tip: its cranial bundles are indistinct and span 3-7 vertebrae, its caudad bundles are discrete and span 3, and some of its bipennate fibres pass directly between adjacent hemapophyses and their sesamoids, which Lemelin calls an interhemal chain. Prehensile-tailed monkeys, atelines especially, have more of these segments in the cranial region, matching the 7-8 caudal vertebrae with lumbar-like facets there against 6 in Cebus and 4-5 in nonprehensile primates.

Function. It flexes the tail ventrally and, together with the long flexor tendons that join it at each hemapophysis, holds the ventral face of the chain closed while the animal hangs or sits from its tail, so the intervertebral joints do not gap open under body weight.

Mechanism. Short links strung between successive ventral pegs carry the tensile load of a suspension on a segmental strap instead of on the joint capsule, and each peg is a shared insertion for the strap and for a long tendon, so one anchor takes both. On the concave side of a wrapped cylinder that strap is also the member resisting pull-off, because the wrap's tension runs along the ventral face and every peg re-engages a link. A printed version is a ventral strap with a peg at each link, thickened toward the tip where the ventral-to-dorsal mass ratio rises, with the flexor tendon rings riding on the same pegs.

Scale: organism 320 to 838 mm; proposed brick 50 to 140 mm.

References:
- Comparative and functional myology of the prehensile tail in New World monkeys (1995), doi:10.1002/jmor.1052240308
- Prehensile tail (2018), doi:10.1002/9781118584538.ieba0396

Notes. The interhemal chain is a quoted phrase in one paragraph of the full text and no fibre dimension accompanies it, so the strap's pull-off role is my mechanical reading of the reported arrangement plus the paper's own claim that the flexor set keeps the intervertebral joints sound while the body hangs from the tail. Overlaps bricks intervertebral (a boss-and-recess lock against the same gapping, different geometry), return_strip (the dorsal antagonist strap is the mirror of this ventral one), route and vertebra; overlaps batch-01 blk_graded_prehensile_tail_vertebral_chain and blk_backward_raked_setae_anchor_band (peg-anchored ventral strap in an invertebrate). New numbers over those: 3-vertebra caudad segment span versus 3-7 cranial, the 6/7-8 versus 4-5 cranial-region vertebral counts, and the greater cranial segment count of the flexor brevis in atelines. Second reference is an encyclopedia entry that reached me only as an abstract inside experiments/scout/batch-01/hits/h02.json:105-118 in this session, never fetched or read in full; I use it solely for the definition that a prehensile tail grasps and sustains the whole body mass, and the curator should treat it as secondary. bio_scale_mm [320, 838] is table 1; the taxon-to-value mapping is scrambled by the OCR so only the range is used. No print evidence; plain print argument is a TPU 95A strap with PETG pegs, or a single-matter TPU part with the strap as a thicker distal band.
