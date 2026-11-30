---
id: blk_overlapping_printed_scale_plate_armour
name: Overlapping printed scale plate armour
organism: Actinopterygii (elasmoid, ganoid and placoid fish scales) and carapace scutes
structure: Additively manufactured armour built from many small plates in nylon, arranged
  either as overlapping shingles or as edge-interlocking tiles, and compared with
  a continuous sheet of the same material and mass.
function: Surface scaling in fish and reptiles is one of the most effective puncture-resisting
  structures in nature, stopping a penetrator while the animal still flexes. Here
  the same layouts protect against a direct stab, and by extension against a hard
  edge dragged across a compliant finger.
mechanism: 'Three effects are separated out: interlocking gives the array a flexibility
  a continuum sheet of the same material does not have; overlap means a penetrator
  must defeat more than one plate before the structure perforates; and segmenting
  into smaller plates changes how the impact force and depth develop. Force-time curves
  and penetration depth were measured against the HOSDB 2017 body-armour protocol,
  and the scaled layouts beat the continuum nylon sheet.'
bio_scale_mm:
- 2.0
- 30.0
print_scale_mm:
- 10.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Biomimetic scaled armour (overlapping and interlocking plate layouts) manufactured
  by additive manufacturing in nylon, tested to a replicated HOSDB 2017 stab protocol;
  the specific AM process is not stated, so it is not recorded as FDM - Sharma & Alam
  2025
actuation:
- passive
- host_jaw
parameters:
- name: plate length
  min: 10
  max: 40
  unit: mm
  note: our proposal for a fingertip armour patch; the abstract gives no plate dimension
- name: arrangement
  min: null
  max: null
  unit: categorical
  note: overlapping shingle vs edge-interlocking vs tessellating scute vs segmented
    plate - the paper's design variables
- name: plates defeated before perforation
  min: 2
  max: 3
  unit: count
  note: 'from the stated overlap effect: extra penetration depth required because
    a plate lies over the next'
- name: number of armour layers
  min: 1
  max: 3
  unit: count
  note: not stated in the abstract; swept as a template variable
- name: segment count per patch
  min: 9
  max: 144
  unit: count
  note: our proposal; segmentation is the paper's third stated mechanism
references:
- doi: 10.3390/materproc2025020006
  arxiv: null
  title: Fish Scale-Inspired Stab-Resistant Body Armour
  year: 2025
  resolved: true
tags:
- scrape
- conform
- stiffen
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Weakest card in the set on stiffness switching - there is no active switch
  here at all - but it is the only hit in the seed that quantifies what a printed
  scale skin buys a scraping finger: the ordering ''interlocking is more flexible
  than a continuum sheet'' and ''overlap multiplies the penetration path'', plus a
  named test standard (HOSDB 2017) we could copy for abrasion/edge-resistance of a
  printed brick. Overlaps blk_boxfish_tessellated_scute_armor, blk_pangolin_imbricated_scale_shingle_skin,
  blk_curvature_graded_armor_tile_thickness, blk_dual_faced_re_entrant_interlocked_mail,
  blk_chain_mail_of_interlocked_truss_grains and blk_leatherback_turtle_wedge_groove_scale;
  it adds a printed, mechanically tested comparison rather than a new layout. It is
  a short conference paper (Materials Proceedings, IOCB 2024) with an open-access
  DOI but no fetched text, so everything here is abstract-level: no plate sizes, no
  thicknesses, no force values, and the numbers marked ''our proposal'' must not be
  read as measurements. bio_scale_mm 2-30 mm is a generic fish scale/scute size from
  general knowledge, not from this source.'
provenance:
  query: pangolin scale inspired flexible armour stiffness
  seed: j019
  source: s2
  worker: j019
  batch: 3
---

# Overlapping printed scale plate armour

Organism: Actinopterygii (elasmoid, ganoid and placoid fish scales) and carapace scutes.

Structure. Additively manufactured armour built from many small plates in nylon, arranged either as overlapping shingles or as edge-interlocking tiles, and compared with a continuous sheet of the same material and mass.

Function. Surface scaling in fish and reptiles is one of the most effective puncture-resisting structures in nature, stopping a penetrator while the animal still flexes. Here the same layouts protect against a direct stab, and by extension against a hard edge dragged across a compliant finger.

Mechanism. Three effects are separated out: interlocking gives the array a flexibility a continuum sheet of the same material does not have; overlap means a penetrator must defeat more than one plate before the structure perforates; and segmenting into smaller plates changes how the impact force and depth develop. Force-time curves and penetration depth were measured against the HOSDB 2017 body-armour protocol, and the scaled layouts beat the continuum nylon sheet.

Scale: organism 2 to 30 mm; proposed brick 10 to 120 mm.

Other print evidence (not FDM):
- Biomimetic scaled armour (overlapping and interlocking plate layouts) manufactured by additive manufacturing in nylon, tested to a replicated HOSDB 2017 stab protocol; the specific AM process is not stated, so it is not recorded as FDM - Sharma & Alam 2025

References:
- Fish Scale-Inspired Stab-Resistant Body Armour (2025), doi:10.3390/materproc2025020006

Notes. Weakest card in the set on stiffness switching - there is no active switch here at all - but it is the only hit in the seed that quantifies what a printed scale skin buys a scraping finger: the ordering 'interlocking is more flexible than a continuum sheet' and 'overlap multiplies the penetration path', plus a named test standard (HOSDB 2017) we could copy for abrasion/edge-resistance of a printed brick. Overlaps blk_boxfish_tessellated_scute_armor, blk_pangolin_imbricated_scale_shingle_skin, blk_curvature_graded_armor_tile_thickness, blk_dual_faced_re_entrant_interlocked_mail, blk_chain_mail_of_interlocked_truss_grains and blk_leatherback_turtle_wedge_groove_scale; it adds a printed, mechanically tested comparison rather than a new layout. It is a short conference paper (Materials Proceedings, IOCB 2024) with an open-access DOI but no fetched text, so everything here is abstract-level: no plate sizes, no thicknesses, no force values, and the numbers marked 'our proposal' must not be read as measurements. bio_scale_mm 2-30 mm is a generic fish scale/scute size from general knowledge, not from this source.
