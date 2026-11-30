---
id: blk_regionally_graded_plantar_fat
name: Regionally graded plantar fat
organism: 'Homo sapiens (human plantar adipose tissue: heel pad, medial column, metatarsal
  heads)'
structure: Plantar adipose tissue is not one uniform padding - its connective configuration
  is denser or rarer depending on where in the sole it sits, matched to that region's
  mechanical job between rearfoot and forefoot.
function: The heel absorbs repeated impact, the metatarsal heads carry forefoot push-off
  far more softly, and the medial column takes the highest stiffness of the three
  sites, all from the same tissue type.
mechanism: Unconfined compression and indentation on cadaveric samples gave final
  elastic moduli spanning nearly an order of magnitude across the sole - medial region
  highest, heel pad intermediate, metatarsal lowest - while every site was non-linear
  and time-dependent, which the authors fitted with an Ogden visco-hyperelastic law.
  The differences sit in the septal architecture (wall density and cell size) rather
  than in the fat cells, which is why one material serves all regions. A printed part
  can copy that by sweeping cell size and wall density across a single contact face
  instead of assembling separate pads.
bio_scale_mm:
- 12.0
- 21.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: final elastic modulus, heel pad
  min: 51
  max: 51
  unit: MPa
  note: quoted as 51 +/- 29 MPa in the abstract; plantar fat is normally far softer,
    so use the ratios between sites and not the absolute values
- name: final elastic modulus, medial region
  min: 89
  max: 89
  unit: MPa
  note: highest site, quoted as 89 +/- 77 MPa
- name: final elastic modulus, metatarsal
  min: 11
  max: 11
  unit: MPa
  note: lowest site, quoted as 11 +/- 7
- name: modulus spread within one pad
  min: 8
  max: 8
  unit: ratio
  note: medial over metatarsal; the in-plane grading range a single template could
    sweep
- name: printed graded face size
  min: 15
  max: 45
  unit: mm
  note: proposed footprint for a wiping fingertip with a stiff heel-equivalent band
    and a soft forefoot-equivalent band; no source geometry
references:
- doi: 10.3390/bioengineering11010042
  arxiv: null
  title: 'Mechanical Behaviour of Plantar Adipose Tissue: From Experimental Tests
    to Constitutive Analysis'
  year: 2023
  resolved: true
tags:
- conform
- wipe
- grasp
- clean
confidence: 0.55
status: verified
restricted: false
notes: Overlaps blk_infill_graded_tpu_friction_face (which already grades a printed
  face in-plane by infill), blk_lamellated_graded_contact_stack, blk_elephant_trunk_graded_stiffness_sections
  and blk_curvature_graded_armor_tile_thickness; this card is the zoological grounding
  for in-plane grading of an adipose-style pad, complementing card 1's through-thickness
  grading, and adds the measured regional ratio, which the existing bricks lack. bio_scale_mm
  is the whole pad's through-thickness taken from the other hits in this seed (Pettenuzzo
  reports moduli, not geometry); print_scale_mm here is the graded contact footprint,
  not thickness. Only the abstract was available for this paper, and its MPa figures
  look too stiff for adipose tissue, hence the moderate confidence and the advice
  to grade by ratio. No printed version in this seed.
provenance:
  query: heel pad adipose chambers
  seed: rz003
  source: openalex
  worker: rz003
  batch: 3
---

# Regionally graded plantar fat

Organism: Homo sapiens (human plantar adipose tissue: heel pad, medial column, metatarsal heads).

Structure. Plantar adipose tissue is not one uniform padding - its connective configuration is denser or rarer depending on where in the sole it sits, matched to that region's mechanical job between rearfoot and forefoot.

Function. The heel absorbs repeated impact, the metatarsal heads carry forefoot push-off far more softly, and the medial column takes the highest stiffness of the three sites, all from the same tissue type.

Mechanism. Unconfined compression and indentation on cadaveric samples gave final elastic moduli spanning nearly an order of magnitude across the sole - medial region highest, heel pad intermediate, metatarsal lowest - while every site was non-linear and time-dependent, which the authors fitted with an Ogden visco-hyperelastic law. The differences sit in the septal architecture (wall density and cell size) rather than in the fat cells, which is why one material serves all regions. A printed part can copy that by sweeping cell size and wall density across a single contact face instead of assembling separate pads.

Scale: organism 12 to 21 mm; proposed brick 15 to 45 mm.

References:
- Mechanical Behaviour of Plantar Adipose Tissue: From Experimental Tests to Constitutive Analysis (2023), doi:10.3390/bioengineering11010042

Notes. Overlaps blk_infill_graded_tpu_friction_face (which already grades a printed face in-plane by infill), blk_lamellated_graded_contact_stack, blk_elephant_trunk_graded_stiffness_sections and blk_curvature_graded_armor_tile_thickness; this card is the zoological grounding for in-plane grading of an adipose-style pad, complementing card 1's through-thickness grading, and adds the measured regional ratio, which the existing bricks lack. bio_scale_mm is the whole pad's through-thickness taken from the other hits in this seed (Pettenuzzo reports moduli, not geometry); print_scale_mm here is the graded contact footprint, not thickness. Only the abstract was available for this paper, and its MPa figures look too stiff for adipose tissue, hence the moderate confidence and the advice to grade by ratio. No printed version in this seed.
