---
id: blk_87_row_hardness_ladder_replacement
name: 87-row hardness ladder replacement ribbon
organism: Polyplacophora (chitons); radula of Acanthopleura hirtosa
structure: 'One radula holds the whole tool library at once: rows of curved teeth
  on a ribbon that advances in a conveyor-belt fashion, with about 87 rows in A. hirtosa
  so that every stage from an unmineralised organic cusp to a fully mineralised cutting
  tooth stands side by side in the same organ. Sectioning several teeth from one radula
  gives the sequence directly (the study images tooth -1, 0, 3 and 4, numbered from
  the first tooth showing orange colouration).'
function: 'Grazing destroys the front teeth continuously, so the animal feeds without
  ever stopping to make a new tool: worn rows are pushed out and fresh rows move up
  behind them. It also keeps several hardness states in one organ at the same time.'
mechanism: 'A printed brick is a linked ribbon of tooth elements carried over a drum
  or along a finger arc, where each element sits at a different stage of a hardening
  process (filler loading, post-cure, or a sacrificial coat), and the worn hard elements
  ride round to be shed while soft elements arrive at the front. Because the row works
  collectively, a chipped tooth does not stop the tool. The ladder is also a calibration
  feature: one print run yields a sweep of stiffness states to test in place.'
bio_scale_mm:
- 0.02
- 0.3
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: tooth rows carried per radula
  min: 87
  max: 87
  unit: rows
  note: stated for Acanthopleura hirtosa in McCoey 2019 (Fig. 1a)
- name: developmental stages imaged in one ribbon
  min: -1
  max: 4
  unit: row index
  note: tooth -1 before mineralisation, tooth 0 at onset, teeth 3 and 4 after phase
    transformation (McCoey 2019)
- name: hardness states on the printed ladder
  min: 3
  max: 8
  unit: distinct stages
  note: design proposal; the biology runs tens, a print template should span a testable
    few
- name: printed tooth pitch
  min: 2
  max: 6
  unit: mm
  note: design proposal so 8-15 teeth fit the working arc
- name: ribbon length versus feeding guild
  min: null
  max: null
  unit: null
  note: Sigwart and Schwabe 2017 report that proportionate radula length and its mineralisation
    are not strongly correlated with feeding type, so ribbon length is largely a free
    design variable rather than a task-locked one
- name: µCT sectioning resolution used to read the sequence
  min: 0.0128
  max: 0.0128
  unit: mm
  note: 12.8 um isotropic voxel, 1 um sections (McCoey 2019 methods) - shows the sequence
    is resolvable but far below print resolution
references:
- doi: 10.48550/arxiv.1902.09637
  arxiv: null
  title: Quantum magnetic imaging of iron biomineralisation in teeth of the chiton
    Acanthopleura hirtosa
  year: 2019
  resolved: true
- doi: 10.15298/invertzool.14.2.16
  arxiv: null
  title: Anatomy of the many feeding types in polyplacophoran molluscs
  year: 2017
  resolved: true
tags:
- scrape
- brush
- clean
- conform
confidence: 0.5
status: parked
restricted: false
notes: 'Overlap: this is largely the mechanism of blk_chiton_radula_conveyor_belt_tooth_rows,
  blk_advancing_radular_tooth_row_ribbon and blk_collectively_loaded_radular_tooth_rows.
  Its real contribution is a citable count (87 rows, A. hirtosa) and the ''discrete
  mineralisation stage per row'' reading from a paper I read in full text, which the
  earlier cards sourced from DOI-less Murdoch theses. Doubt and low confidence reason:
  the biology''s advantage is continuous replacement during use, and a printed ribbon
  that advances under load needs a drive, a tensioner and replaceable elements - a
  link chain in TPU is printable but the ladder of hardening states inside one print
  run is the weak link. print_scale_mm chosen as a ribbon segment that wraps a 25-40
  mm drum on a 40-80 mm finger; nothing in the sources reports ribbon length in mm.'
provenance:
  query: chiton radula teeth mineralised
  seed: z012
  source: openalex
  worker: z012
  batch: 2
---

# 87-row hardness ladder replacement ribbon

Organism: Polyplacophora (chitons); radula of Acanthopleura hirtosa.

Structure. One radula holds the whole tool library at once: rows of curved teeth on a ribbon that advances in a conveyor-belt fashion, with about 87 rows in A. hirtosa so that every stage from an unmineralised organic cusp to a fully mineralised cutting tooth stands side by side in the same organ. Sectioning several teeth from one radula gives the sequence directly (the study images tooth -1, 0, 3 and 4, numbered from the first tooth showing orange colouration).

Function. Grazing destroys the front teeth continuously, so the animal feeds without ever stopping to make a new tool: worn rows are pushed out and fresh rows move up behind them. It also keeps several hardness states in one organ at the same time.

Mechanism. A printed brick is a linked ribbon of tooth elements carried over a drum or along a finger arc, where each element sits at a different stage of a hardening process (filler loading, post-cure, or a sacrificial coat), and the worn hard elements ride round to be shed while soft elements arrive at the front. Because the row works collectively, a chipped tooth does not stop the tool. The ladder is also a calibration feature: one print run yields a sweep of stiffness states to test in place.

Scale: organism 0.02 to 0.3 mm; proposed brick 30 to 80 mm.

References:
- Quantum magnetic imaging of iron biomineralisation in teeth of the chiton Acanthopleura hirtosa (2019), doi:10.48550/arxiv.1902.09637
- Anatomy of the many feeding types in polyplacophoran molluscs (2017), doi:10.15298/invertzool.14.2.16

Notes. Overlap: this is largely the mechanism of blk_chiton_radula_conveyor_belt_tooth_rows, blk_advancing_radular_tooth_row_ribbon and blk_collectively_loaded_radular_tooth_rows. Its real contribution is a citable count (87 rows, A. hirtosa) and the 'discrete mineralisation stage per row' reading from a paper I read in full text, which the earlier cards sourced from DOI-less Murdoch theses. Doubt and low confidence reason: the biology's advantage is continuous replacement during use, and a printed ribbon that advances under load needs a drive, a tensioner and replaceable elements - a link chain in TPU is printable but the ladder of hardening states inside one print run is the weak link. print_scale_mm chosen as a ribbon segment that wraps a 25-40 mm drum on a 40-80 mm finger; nothing in the sources reports ribbon length in mm.
