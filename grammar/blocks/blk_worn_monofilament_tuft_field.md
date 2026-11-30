---
id: blk_worn_monofilament_tuft_field
name: Worn monofilament tuft field
organism: 'none (device part: tufted monofilament bristle field of a manual toothbrush,
  and its single-tuft bending behaviour after use)'
structure: 31-47 tufts per head, each a bundle of 36-54 straight cylindrical filaments
  0.17-0.20 mm in diameter and 9-11 mm long, set at a fixed grip depth in a head 26.5-30.5
  mm long and 11.5-13.5 mm wide, usually with a longer outer row and a shorter inner
  row.
function: Delivers a repeatable low contact pressure over millions of short strokes;
  as the filaments wear they splay and flatten, which changes what the field touches
  rather than simply failing.
mechanism: Filament stiffness is set by the polymer modulus and the third power of
  length, so tensile modulus falling from 1.14-1.81 GPa to 0.61-1.11 GPa after 50
  000 cycles softens the field by roughly a third to a half even at unchanged geometry.
  Cyclic bending also leaves permanent lateral set (splaying), which the tuft-level
  bending tester recorded as a large rise in deflection with no measurable tip abrasion,
  and the row that meets the load first softens faster than the row behind it, so
  a used field self-grades its own wear in the normal force it transmits.
bio_scale_mm:
- 9.0
- 30.5
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle_diameter_mm
  min: 0.17
  max: 0.2
  unit: mm
  note: measured monofilament diameter across six brushes
- name: bristle_length_mm
  min: 9.0
  max: 11.5
  unit: mm
  note: long row 11.0 mm, short row 9.0-9.5 mm (10-11.5 mm in Wüthrich 2026)
- name: filaments_per_tuft
  min: 36
  max: 54
  unit: count
  note: two-tone tufts quoted per brush as white/green filament counts
- name: tufts_per_head
  min: 31
  max: 47
  unit: count
  note: 31 for the sparsest bio-based brush, 47 for the ADA control
- name: head_length_mm
  min: 26.5
  max: 30.5
  unit: mm
  note: functional unit the array must fit
- name: bristle_modulus_gpa
  min: 0.61
  max: 1.81
  unit: GPa
  note: 1.14-1.81 GPa at baseline, 0.61-1.11 GPa after 50k cycles (single-filament
    tensile, 100 N max, 2 mm/min)
- name: wear_cycles
  min: 12500
  max: 50000
  unit: cycles
  note: 12.5k = ~1.5 months, 50k = ~6 months at 70 cycles/min with a 150 g contact
    weight
- name: target_abrasion_um
  min: 60
  max: 95
  unit: um
  note: dentin rod material removed after 50k cycles; resulting surface roughness
    Sa 3.4-3.8 um
references:
- doi: 10.1016/j.polymertesting.2025.108839
  arxiv: null
  title: Wear, mechanical and chemical properties of castor oil toothbrush bristles
  year: 2025
  resolved: true
- doi: 10.3390/ma15144890
  arxiv: null
  title: 'Analysis of the Deflection, Bristle Splaying, and Abrasion of a Single Tuft
    of a Polybutylene Terephthalate Toothbrush after Use: A Randomized Controlled
    Trial'
  year: 2022
  resolved: true
- doi: 10.3290/j.ohpd.c_2638
  arxiv: null
  title: Impact of Bristle Hardness of Manual Toothbrushes on the Cleaning Efficacy
    of Teeth with Fixed Orthodontic Appliances
  year: 2026
  resolved: true
tags:
- brush
- clean
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: pad_bristle (geometry envelope and the wear-softening claim of blk_softer_bristles_clean_better_while,
  blk_tapered_rooted_hair_bristle_array); adds the quantitative monofilament envelope
  and the modulus-after-wear numbers, which no library source appears to carry. Kaneyasu
  2022 gives only directions of change in its abstract: top-middle tuft deflection
  rose significantly after 1 month, bottom-middle after 3 months, splaying rose significantly
  for both, tip abrasion did not change, and the top-row bending stiffness fell faster
  (34 participants, PBT medium-stiffness brushes) - no numeric values were visible
  to me. Kaisarly 2025 other measurements: brush overall length 180-194 mm, head width
  11.5-13.5 mm, simulator contact weight 150 g at 70 cycles/min, micro-CT voxel size
  18 um over 695 slices for the 3D splay image, EDX composition C 54.6-62.7 %, N 19.4-24.3
  %, O 16.0-21.1 %, macroscopic wear graded 0-1 on the Conforti/van Leeuwen index,
  acceptable bristle-end rounding 73-100 % by SEM at 50x per DIN EN ISO 20126, bovine
  dentin rods 2 x 3 x 15 mm as the abraded target. Confidence is capped at 0.45 because
  0.17-0.20 mm x 11 mm free-standing filaments are not FDM-achievable (slenderness
  about 55-65); the printable analogue must coarsen to 0.6-1.2 mm and shorten, which
  changes the wear mechanics. Doubt: this card is a material-property and wear envelope,
  not a distinct new geometry. No print evidence at all in these sources - commercial
  tufted brushes only.'
provenance:
  query: 3D printed toothbrush bristles
  seed: w004
  source: openalex
  worker: w004
  batch: 4
---

# Worn monofilament tuft field

Organism: none (device part: tufted monofilament bristle field of a manual toothbrush, and its single-tuft bending behaviour after use).

Structure. 31-47 tufts per head, each a bundle of 36-54 straight cylindrical filaments 0.17-0.20 mm in diameter and 9-11 mm long, set at a fixed grip depth in a head 26.5-30.5 mm long and 11.5-13.5 mm wide, usually with a longer outer row and a shorter inner row.

Function. Delivers a repeatable low contact pressure over millions of short strokes; as the filaments wear they splay and flatten, which changes what the field touches rather than simply failing.

Mechanism. Filament stiffness is set by the polymer modulus and the third power of length, so tensile modulus falling from 1.14-1.81 GPa to 0.61-1.11 GPa after 50 000 cycles softens the field by roughly a third to a half even at unchanged geometry. Cyclic bending also leaves permanent lateral set (splaying), which the tuft-level bending tester recorded as a large rise in deflection with no measurable tip abrasion, and the row that meets the load first softens faster than the row behind it, so a used field self-grades its own wear in the normal force it transmits.

Scale: organism 9 to 30.5 mm; proposed brick 20 to 50 mm.

References:
- Wear, mechanical and chemical properties of castor oil toothbrush bristles (2025), doi:10.1016/j.polymertesting.2025.108839
- Analysis of the Deflection, Bristle Splaying, and Abrasion of a Single Tuft of a Polybutylene Terephthalate Toothbrush after Use: A Randomized Controlled Trial (2022), doi:10.3390/ma15144890
- Impact of Bristle Hardness of Manual Toothbrushes on the Cleaning Efficacy of Teeth with Fixed Orthodontic Appliances (2026), doi:10.3290/j.ohpd.c_2638

Notes. OVERLAP: pad_bristle (geometry envelope and the wear-softening claim of blk_softer_bristles_clean_better_while, blk_tapered_rooted_hair_bristle_array); adds the quantitative monofilament envelope and the modulus-after-wear numbers, which no library source appears to carry. Kaneyasu 2022 gives only directions of change in its abstract: top-middle tuft deflection rose significantly after 1 month, bottom-middle after 3 months, splaying rose significantly for both, tip abrasion did not change, and the top-row bending stiffness fell faster (34 participants, PBT medium-stiffness brushes) - no numeric values were visible to me. Kaisarly 2025 other measurements: brush overall length 180-194 mm, head width 11.5-13.5 mm, simulator contact weight 150 g at 70 cycles/min, micro-CT voxel size 18 um over 695 slices for the 3D splay image, EDX composition C 54.6-62.7 %, N 19.4-24.3 %, O 16.0-21.1 %, macroscopic wear graded 0-1 on the Conforti/van Leeuwen index, acceptable bristle-end rounding 73-100 % by SEM at 50x per DIN EN ISO 20126, bovine dentin rods 2 x 3 x 15 mm as the abraded target. Confidence is capped at 0.45 because 0.17-0.20 mm x 11 mm free-standing filaments are not FDM-achievable (slenderness about 55-65); the printable analogue must coarsen to 0.6-1.2 mm and shorten, which changes the wear mechanics. Doubt: this card is a material-property and wear envelope, not a distinct new geometry. No print evidence at all in these sources - commercial tufted brushes only.
