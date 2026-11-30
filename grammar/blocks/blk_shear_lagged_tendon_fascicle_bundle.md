---
id: blk_shear_lagged_tendon_fascicle_bundle
name: Shear-lagged tendon fascicle bundle
organism: Equus caballus (horse), superficial digital flexor tendon (SDFT) fascicles
  and interfascicular matrix, with the common digital extensor tendon (CDET) as control
structure: A bundle of collagen fascicles running most of the tendon length, separated
  by a thin interfascicular matrix far more compliant than the fascicles. The energy-storing
  SDFT has a softer interface and more relative fascicle sliding than the positional
  CDET, and its fascicles fail at lower strains than the whole tendon.
function: Interface sliding lets a high-strain tendon take the large extensions of
  galloping while each fascicle stays on the flat early part of its own stress-strain
  curve, protecting the fascicles. It explains why the SDFT is extensible as an organ
  yet fragile as a fascicle, and why positional tendons are rarely injured.
mechanism: Load reaches the fascicles only after the interface has sheared, so recruitment
  is delayed and graded and the organ reads out a J-shaped response with no latch
  involved. With ageing the interfascicular matrix stiffens and sliding capacity at
  physiological loads falls significantly while whole-tendon and fascicle properties
  are unchanged, loading the fascicles earlier on the steep part of the curve.
bio_scale_mm:
- 200.0
- 400.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: strip_count
  min: 4
  max: 24
  unit: count
  note: my proposal for a bundle of parallel printed snap strips
- name: strip_gap_mm
  min: 0.2
  max: 1
  unit: mm
  note: print-in sliding clearance between PETG/PLA strips; proposal
- name: sleeve_shoreA
  min: 60
  max: 95
  unit: Shore A
  note: TPU sleeve standing in for the interfascicular matrix; proposal
- name: interface_shear_stiffness_MPa
  unit: MPa
  note: both papers measure it but no number appears in the fetched text or either
    abstract
- name: pre_engagement_stroke_mm
  unit: mm
  note: the free-sliding phase before the bundle stiffens - the printed target
references:
- doi: 10.22203/ecm.v025a04
  arxiv: null
  title: 'Capacity for sliding between tendon fascicles decreases with ageing in injury
    prone equine tendons: a possible mechanism for age-related tendinopathy?'
  year: 2013
  resolved: true
- doi: 10.1098/rsif.2012.0362
  arxiv: null
  title: Specialization of tendon mechanical properties results from interfascicular
    differences
  year: 2012
  resolved: true
tags:
- stiffen
- grasp
- lock
confidence: 0.35
status: verified
restricted: false
notes: 'Off-class for this seed: no snap-through and no print of any kind in these
  two tendon-mechanics papers, so both evidence lists are empty and confidence is
  low. Overlap: the printed analogue already exists as the jamming_string family and
  route brick blk_neutral_line_tendon_precompression, so curators may prefer to treat
  this as background for graded tendon stiffness rather than a new brick. Value if
  kept: the tendon shows a two-phase response (cheap sliding, then sudden fascicle
  engagement) which is what a snap ribbon needs to give way on a snag before it latches
  - parallel printed strips in a TPU sleeve, sliding phase then shear-locking phase.
  The text_file 04.txt held only the article landing page and abstract, so no dimension,
  force or stiffness is quotable; bio_scale_mm 200-400 mm is my own estimate for whole
  equine SDFT length.'
provenance:
  query: tendon-driven snap-through gripper
  seed: s017
  source: openalex
  worker: s017
  batch: 4
---

# Shear-lagged tendon fascicle bundle

Organism: Equus caballus (horse), superficial digital flexor tendon (SDFT) fascicles and interfascicular matrix, with the common digital extensor tendon (CDET) as control.

Structure. A bundle of collagen fascicles running most of the tendon length, separated by a thin interfascicular matrix far more compliant than the fascicles. The energy-storing SDFT has a softer interface and more relative fascicle sliding than the positional CDET, and its fascicles fail at lower strains than the whole tendon.

Function. Interface sliding lets a high-strain tendon take the large extensions of galloping while each fascicle stays on the flat early part of its own stress-strain curve, protecting the fascicles. It explains why the SDFT is extensible as an organ yet fragile as a fascicle, and why positional tendons are rarely injured.

Mechanism. Load reaches the fascicles only after the interface has sheared, so recruitment is delayed and graded and the organ reads out a J-shaped response with no latch involved. With ageing the interfascicular matrix stiffens and sliding capacity at physiological loads falls significantly while whole-tendon and fascicle properties are unchanged, loading the fascicles earlier on the steep part of the curve.

Scale: organism 200 to 400 mm; proposed brick 40 to 120 mm.

References:
- Capacity for sliding between tendon fascicles decreases with ageing in injury prone equine tendons: a possible mechanism for age-related tendinopathy? (2013), doi:10.22203/ecm.v025a04
- Specialization of tendon mechanical properties results from interfascicular differences (2012), doi:10.1098/rsif.2012.0362

Notes. Off-class for this seed: no snap-through and no print of any kind in these two tendon-mechanics papers, so both evidence lists are empty and confidence is low. Overlap: the printed analogue already exists as the jamming_string family and route brick blk_neutral_line_tendon_precompression, so curators may prefer to treat this as background for graded tendon stiffness rather than a new brick. Value if kept: the tendon shows a two-phase response (cheap sliding, then sudden fascicle engagement) which is what a snap ribbon needs to give way on a snag before it latches - parallel printed strips in a TPU sleeve, sliding phase then shear-locking phase. The text_file 04.txt held only the article landing page and abstract, so no dimension, force or stiffness is quotable; bio_scale_mm 200-400 mm is my own estimate for whole equine SDFT length.
