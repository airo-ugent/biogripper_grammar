---
id: blk_strut_thickness_governs_auxetic_crush
name: Strut thickness governs auxetic crush
organism: None named (re-entrant auxetic structures fabricated by FDM and crushed
  axially; the source names no organism)
structure: A 2D re-entrant (negative-Poisson) honeycomb printed by FDM, described
  by three geometric variables only - strut orientation, strut angle and strut thickness
  - loaded axively until it collapses row by row.
function: No organism; as a gripper element it is the crushable core behind a scraper
  or brush face, taking impact and over-travel when the tool is pressed into a curved
  surface and returning a near-flat force over most of its stroke.
mechanism: 'The cell contracts sideways as it is compressed axially and its ligaments
  bend and buckle, so collapse travels in rows and the plateau of the force curve
  is where the energy goes. Which geometry controls that plateau is the useful result:
  across crashworthiness indicators, strut thickness dominated (74.99% of the variance
  in specific energy absorption, 63.74% in crash force efficiency), strut angle was
  second (11.45% and 7.22%) and strut orientation was nearly irrelevant (3.25% and
  0.92%).'
bio_scale_mm:
- 10.0
- 80.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence:
- 2D re-entrant auxetic structures produced by fused deposition modeling and tested
  under axial loading, filament/material not stated in the abstract, Tunay & Cetin
  2023
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: strut thickness
  min: null
  max: null
  unit: mm
  note: highest-influencing parameter for every energy-absorption criterion measured
    (74.99% of SEA variance, 63.74% of CFE variance); sweep it first and over the
    widest range; numeric values not in the abstract
- name: strut angle
  min: null
  max: null
  unit: deg
  note: second lever, 11.45% of SEA variance and 7.22% of CFE variance (Tunay & Cetin
    2023); re-entrant geometry needs the internal angle above 180 deg, per Choudhry
    2023
- name: strut orientation
  min: null
  max: null
  unit: deg
  note: weakest of the three, 3.25% of SEA and 0.92% of CFE variance, so a template
    can hold it fixed - the opposite of the emphasis in blk_auxetic_lattice_orientation_tuned_caging
- name: axial crush stroke
  min: null
  max: null
  unit: mm
  note: the plateau length is the useful travel for a backing; indicators used were
    EA, SEA, mean crash force, peak crash force and crash force efficiency, none of
    them dimensioned in the abstract
references:
- doi: 10.21203/rs.3.rs-2959272/v1
  arxiv: null
  title: Energy absorption of 2D auxetic structures fabricated by fused deposition
    modeling
  year: 2023
  resolved: true
tags:
- conform
- stiffen
- scrape
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: repeats the mechanism of blk_fdm_re_entrant_auxetic_crushing_core
  (Choudhry 2023 FDM review), ''Re-entrant auxetic bending shell'' and ''Auxetic lattice
  orientation-tuned caging finger'', and is filed only for its measured parameter
  ranking: that review card''s geometric parameters are all null with the note ''numeric
  sweep values are not in the text I read'', while this preprint quantifies the variance
  split, which says thickness should be the swept axis and orientation need not be
  varied at all. That ranking runs against the orientation-tuned caging brick, so
  it is worth a look by whoever templates auxetic faces. CAVEATS: (1) it is a Research
  Square preprint DOI, so peer-review status is unknown and it should be treated as
  a secondary reference; (2) the abstract says ''fused deposition modeling'' but never
  names the filament, so no TPU/PETG/PLA claim is made here and elastomeric behaviour
  is unverified; (3) class fit is poor - the assigned class is printed bristles, hooks
  and scrapers, and this is a crush backing, kept because it is one of only two citable
  hits in the seed. bio_scale_mm 10-80 mm is an assumed cell-to-coupon span (no anatomy,
  no sizes reported); print_scale_mm 25-90 mm copies the existing crushing-core brick
  so the two are interchangeable inside a pad_* or segment shell.'
provenance:
  query: fused deposition modeling hair-like structures
  seed: p022
  source: crossref
  worker: p022
  batch: 3
---

# Strut thickness governs auxetic crush

Organism: None named (re-entrant auxetic structures fabricated by FDM and crushed axially; the source names no organism).

Structure. A 2D re-entrant (negative-Poisson) honeycomb printed by FDM, described by three geometric variables only - strut orientation, strut angle and strut thickness - loaded axively until it collapses row by row.

Function. No organism; as a gripper element it is the crushable core behind a scraper or brush face, taking impact and over-travel when the tool is pressed into a curved surface and returning a near-flat force over most of its stroke.

Mechanism. The cell contracts sideways as it is compressed axially and its ligaments bend and buckle, so collapse travels in rows and the plateau of the force curve is where the energy goes. Which geometry controls that plateau is the useful result: across crashworthiness indicators, strut thickness dominated (74.99% of the variance in specific energy absorption, 63.74% in crash force efficiency), strut angle was second (11.45% and 7.22%) and strut orientation was nearly irrelevant (3.25% and 0.92%).

Scale: organism 10 to 80 mm; proposed brick 25 to 90 mm.

FDM evidence:
- 2D re-entrant auxetic structures produced by fused deposition modeling and tested under axial loading, filament/material not stated in the abstract, Tunay & Cetin 2023

References:
- Energy absorption of 2D auxetic structures fabricated by fused deposition modeling (2023), doi:10.21203/rs.3.rs-2959272/v1

Notes. OVERLAP: repeats the mechanism of blk_fdm_re_entrant_auxetic_crushing_core (Choudhry 2023 FDM review), 'Re-entrant auxetic bending shell' and 'Auxetic lattice orientation-tuned caging finger', and is filed only for its measured parameter ranking: that review card's geometric parameters are all null with the note 'numeric sweep values are not in the text I read', while this preprint quantifies the variance split, which says thickness should be the swept axis and orientation need not be varied at all. That ranking runs against the orientation-tuned caging brick, so it is worth a look by whoever templates auxetic faces. CAVEATS: (1) it is a Research Square preprint DOI, so peer-review status is unknown and it should be treated as a secondary reference; (2) the abstract says 'fused deposition modeling' but never names the filament, so no TPU/PETG/PLA claim is made here and elastomeric behaviour is unverified; (3) class fit is poor - the assigned class is printed bristles, hooks and scrapers, and this is a crush backing, kept because it is one of only two citable hits in the seed. bio_scale_mm 10-80 mm is an assumed cell-to-coupon span (no anatomy, no sizes reported); print_scale_mm 25-90 mm copies the existing crushing-core brick so the two are interchangeable inside a pad_* or segment shell.
