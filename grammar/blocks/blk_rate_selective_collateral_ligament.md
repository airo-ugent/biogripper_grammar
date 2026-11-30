---
id: blk_rate_selective_collateral_ligament
name: Rate-selective collateral ligament rupture
organism: Homo sapiens (finger proximal interphalangeal joint collateral ligament)
structure: 'The lateral collateral band of the proximal interphalangeal joint is one
  load path with four different links in series: its collagen midsubstance, its proximal
  origin, its distal insertion on the phalanx base, and the bone just under that insertion.
  Cadaver testing on 68 finger joints (mean donor age 67 years) loaded that path in
  abduction and adduction at 1, 4 and 10 mm/s and recorded where it gave way.'
function: 'It decides how the joint gives way under excessive sideways load instead
  of damaging the articular surfaces, and it does so in one of four patterns: midsubstance
  tear, proximal detachment, distal detachment, or distal avulsion fracture carrying
  a bone chip. For a gripper the useful reading is that a restraint can be tuned to
  fail where it is cheap to replace and re-tension, not in the segment it protects.'
mechanism: 'Which link breaks depends on how fast the load arrives: slow pulls at
  1 mm/s tear the midsubstance, fast pulls at 10 mm/s fail distally or avulse bone,
  so the insertion is the rate-weak link and the span the slow-weak link. A printed
  lateral stay copies the split by under-bonding its anchor tab - fewer top layers,
  shallower potting, shorter embedded length - while keeping the span at full wall,
  so an impact crash pops the stay off its anchor and a slow overload instead stretches
  the span. The two paths are separated by grading wall thickness and infill along
  one printed band rather than by adding parts, and the popped stay becomes a field-replaceable
  item.'
bio_scale_mm:
- 4.0
- 14.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: load_rate_mm_per_s
  min: 1.0
  max: 10.0
  unit: mm/s
  note: the three rates tested, and the only parameter that switches the failure pattern
- name: failure_pattern_count
  min: 4
  max: 4
  unit: count
  note: midsubstance, proximal detachment, distal detachment, distal avulsion fracture
- name: band_width_mm
  min: 4.0
  max: 8.0
  unit: mm
  note: collateral band width from the thumb anatomy, reused for the printed stay
- name: band_length_mm
  min: 12.0
  max: 14.0
  unit: mm
  note: same source, span between the two anchors
- name: anchor_embed_diameter_mm
  min: 3.2
  max: 3.2
  unit: mm
  note: tunnel diameter available for the anchor potting; the under-bond is a fraction
    of it
- name: fault_laxity_deg
  min: 15
  max: 30
  unit: deg
  note: opening after failure, i.e. the diagnostic signature that the sacrificial
    link did its work
references:
- doi: 10.1016/0363-5023(92)90134-b
  arxiv: null
  title: A biomechanical study of the collateral ligaments of the proximal interphalangeal
    joint
  year: 1992
  resolved: true
- doi: 10.1007/s12178-017-9381-z
  arxiv: null
  title: Thumb collateral ligament injuries in the athlete
  year: 2017
  resolved: true
tags:
- stiffen
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'The weakest card in the set and deliberately kept: the rate split is measured
  biology (Rhee 1992) but nothing here shows a single-material TPU print reproducing
  two distinct failure rates, so 0.5 assumes a graded-infill or two-material approach
  and no more. The clinical corroboration is that distal avulsions heal poorly and
  stay stable anyway (nonunion reported at 25-60% without instability), i.e. the anchor
  is the acceptable place to fail. New against the library - no existing brick is
  a sacrificial or replaceable joint element; jamming_string and ratchet change state,
  they do not release. No print evidence in any source.'
provenance:
  query: ligament joint human finger collateral
  seed: s207
  source: openalex
  worker: s207
  batch: 1
---

# Rate-selective collateral ligament rupture

Organism: Homo sapiens (finger proximal interphalangeal joint collateral ligament).

Structure. The lateral collateral band of the proximal interphalangeal joint is one load path with four different links in series: its collagen midsubstance, its proximal origin, its distal insertion on the phalanx base, and the bone just under that insertion. Cadaver testing on 68 finger joints (mean donor age 67 years) loaded that path in abduction and adduction at 1, 4 and 10 mm/s and recorded where it gave way.

Function. It decides how the joint gives way under excessive sideways load instead of damaging the articular surfaces, and it does so in one of four patterns: midsubstance tear, proximal detachment, distal detachment, or distal avulsion fracture carrying a bone chip. For a gripper the useful reading is that a restraint can be tuned to fail where it is cheap to replace and re-tension, not in the segment it protects.

Mechanism. Which link breaks depends on how fast the load arrives: slow pulls at 1 mm/s tear the midsubstance, fast pulls at 10 mm/s fail distally or avulse bone, so the insertion is the rate-weak link and the span the slow-weak link. A printed lateral stay copies the split by under-bonding its anchor tab - fewer top layers, shallower potting, shorter embedded length - while keeping the span at full wall, so an impact crash pops the stay off its anchor and a slow overload instead stretches the span. The two paths are separated by grading wall thickness and infill along one printed band rather than by adding parts, and the popped stay becomes a field-replaceable item.

Scale: organism 4 to 14 mm; proposed brick 8 to 30 mm.

References:
- A biomechanical study of the collateral ligaments of the proximal interphalangeal joint (1992), doi:10.1016/0363-5023(92)90134-b
- Thumb collateral ligament injuries in the athlete (2017), doi:10.1007/s12178-017-9381-z

Notes. The weakest card in the set and deliberately kept: the rate split is measured biology (Rhee 1992) but nothing here shows a single-material TPU print reproducing two distinct failure rates, so 0.5 assumes a graded-infill or two-material approach and no more. The clinical corroboration is that distal avulsions heal poorly and stay stable anyway (nonunion reported at 25-60% without instability), i.e. the anchor is the acceptable place to fail. New against the library - no existing brick is a sacrificial or replaceable joint element; jamming_string and ratchet change state, they do not release. No print evidence in any source.
