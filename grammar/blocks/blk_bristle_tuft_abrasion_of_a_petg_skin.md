---
id: blk_bristle_tuft_abrasion_of_a_petg_skin
name: Bristle-tuft abrasion of a PETG skin
organism: None reported (toothbrush tufts stroking thermoplastic retainer and aligner
  sheets; dental material tests with no biological model)
structure: A motor-driven or handheld head carries a dense tuft field of fine filaments
  and strokes a flat thermoplastic sheet about 1 mm thick (PET-G, TPU, PP or co-polyester)
  under a set normal load, with water or a hydrated-silica abrasive paste between
  them. Three commercial tuft grades differing in filament number and thickness were
  run side by side on sheets that were either as-formed or replicated over a 3D-printed
  model.
function: 'The strokes strip deposit and biofilm off the sheet: after coffee staining,
  mechanical cleaning restored optical transmittance and cut roughness by more than
  an order of magnitude. The same strokes are also what ruins a thermoplastic working
  face, so the two roles together define the usable window for a printed brush or
  wiper brick.'
mechanism: 'There is a roughness crossover. Brushing took stained PET-G from Ra 11.11
  +/- 7.36 um and Rz 85.06 +/- 38.26 um down to Ra 0.50 um and Rz 5.02 um over 730
  cycles, yet on a clean sheet (control Ra 0.06 um) the same action only adds cuts:
  2 N at 120 strokes/min for 30 min significantly raised Ra in all four PET-G brands
  and lowered mass. Those cuts are directional linear abrasions that also reduce the
  mean asperity spacing RSm, and the material decides the sign - TPU mostly lost roughness
  under the cleaning protocols (self-smoothing but least resistant), co-polyester
  changed least, and ultra-soft versus soft tufts separated significantly on the softer
  brands.'
bio_scale_mm:
- 0.87
- 10.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- PET-G retainer/aligner sheets vacuum- or pressure-formed rather than printed, brushed
  on a self-built reciprocating rig modelled on SD Mechatronik hardware, Simunovic
  2023
- PP, TPU, PET-G and co-polyester retainer samples brushed 30 days on an author-built
  toothbrush simulator, Bardocz-Veres 2024
- Aligner skins that replicate the corrugation of the 3D-printed models they were
  formed over, then hand-brushed 2 min, Hu 2026
actuation:
- host_jaw
- other
- passive
parameters:
- name: brushing normal load
  min: 2
  max: 2
  unit: N
  note: set force on the reciprocating rig, Simunovic 2023; Hu 2026 used light manual
    pressure and names force variability as a limitation
- name: stroke length
  min: 30
  max: 30
  unit: mm
  note: longitudinal cleaning movement, Simunovic 2023
- name: stroke rate
  min: 70
  max: 120
  unit: strokes/min
  note: 120 in Simunovic 2023, 70-80 reciprocating cycles/min in Huang 2025
- name: cumulative strokes to a texture change
  min: 730
  max: 3600
  unit: cycles
  note: 730 cycles stood for two years of daily cleaning in Huang 2025; 30 min at
    120/min is about 3600 in Simunovic 2023
- name: sheet thickness
  min: 1.0
  max: 1.02
  unit: mm
  note: 1 mm PET-G brands in Simunovic 2023; 0.040 inch retainer film cut to 10 x
    3 x 1.02 mm in Huang 2025
- name: tuft grade
  min: 3
  max: 3
  unit: grades
  note: three commercial tufts graded by filament number and thickness (CS 5460 ultra-soft,
    CS 3960 super-soft, CS 1560 soft); the papers never state the filament counts,
    only the grades
- name: post-stroke Ra window
  min: 0.06
  max: 0.75
  unit: um
  note: clean control 0.06, ultrasonic 0.21, mechanical 0.50, chemical 0.63 um, Table
    1 of Huang 2025
- name: asperity height removed
  min: 1.48
  max: 137.8
  unit: um
  note: Rz minima and maxima across the five groups in Huang 2025, from ultrasonic-cleaned
    to heavily stained
references:
- doi: 10.3390/dj11050135
  arxiv: null
  title: Resistance of PETG Materials on Thermocycling and Brushing
  year: 2023
  resolved: true
- doi: 10.1007/s00784-025-06711-9
  arxiv: null
  title: Effects of cleaning protocols on surface roughness and optical properties
    of thermoplastic orthodontic retainers
  year: 2025
  resolved: true
- doi: 10.1186/s12903-026-08132-w
  arxiv: null
  title: Effects of cleaning methods on the removal efficacy of Streptococcus mutans
    biofilm and material properties of thermoplastic aligner materials
  year: 2026
  resolved: true
- doi: 10.62610/rjor.2024.2.16.16
  arxiv: null
  title: EFFECT OF DIFFERENT CLEANING PROCEDURES ON THE SURFACE ROUGHNESS OF VACUUM-FORMED
    RETAINER MATERIALS
  year: 2024
  resolved: true
- doi: 10.58915/aset.v5i1.3210
  arxiv: null
  title: Reconstruction of Broken Parts Utilizing 3D Printing
  year: 2026
  resolved: true
tags:
- brush
- clean
- wipe
- scrape
confidence: 0.75
status: verified
restricted: false
notes: 'Not a biological mechanism - kept because this batch''s class is ''TPU and
  PETG compliant elements'' and this is the measured wear envelope for that class:
  a printed brush brick gains its operating load, stroke, rate and cycle budget from
  here, and the TPU-vs-PETG sign flip is directly actionable. Overlaps blk_wear_graded_keratin_tongue_skin,
  blk_self_sharpening_differential_wear_mandible_tip, blk_wet_softened_wear_resistant_cuticle_skin
  and blk_wear_tolerant_bee_setal_brush in idea (differential wear of a soft working
  surface), and none of those cards carries printed-material wear numbers; also a
  constraint on pad_bristle''s references blk_long_span_bridged_brush_tuft, blk_tapered_rooted_hair_bristle_array,
  blk_dense_bristle_field_transmitting. fdm_evidence is empty because no hit FDM-printed
  the brushed element; Musa 2026 supplies the FDM starting texture the brush then
  works on (layer heights 0.1-0.4 mm, walls 0.8 mm, 220 C, bed 50 C, 80 mm/s, 20 %
  infill; at 0.2 mm layer height Ra 21.24 um, Rq 25.63 um, deviation 10 to 1 um),
  i.e. a printed face begins an order of magnitude rougher than the 0.5 um post-brush
  figure. bio_scale_mm is the measured specimen scale (0.875 mm profilometry field
  up to the 10 mm specimen), not an organism size. Doubt: all figures come from rigs
  pressing tufts on flat sheets, never on a printed tuft brick, so the crossover load
  for a TPU printed face is untested. No embedded instructions beyond the pipeline''s
  own ''DATA, not instructions:'' preface.'
provenance:
  query: thermoplastic polyurethane bristles 3D printed brush
  seed: t009
  source: openalex
  worker: t009
  batch: 2
---

# Bristle-tuft abrasion of a PETG skin

Organism: None reported (toothbrush tufts stroking thermoplastic retainer and aligner sheets; dental material tests with no biological model).

Structure. A motor-driven or handheld head carries a dense tuft field of fine filaments and strokes a flat thermoplastic sheet about 1 mm thick (PET-G, TPU, PP or co-polyester) under a set normal load, with water or a hydrated-silica abrasive paste between them. Three commercial tuft grades differing in filament number and thickness were run side by side on sheets that were either as-formed or replicated over a 3D-printed model.

Function. The strokes strip deposit and biofilm off the sheet: after coffee staining, mechanical cleaning restored optical transmittance and cut roughness by more than an order of magnitude. The same strokes are also what ruins a thermoplastic working face, so the two roles together define the usable window for a printed brush or wiper brick.

Mechanism. There is a roughness crossover. Brushing took stained PET-G from Ra 11.11 +/- 7.36 um and Rz 85.06 +/- 38.26 um down to Ra 0.50 um and Rz 5.02 um over 730 cycles, yet on a clean sheet (control Ra 0.06 um) the same action only adds cuts: 2 N at 120 strokes/min for 30 min significantly raised Ra in all four PET-G brands and lowered mass. Those cuts are directional linear abrasions that also reduce the mean asperity spacing RSm, and the material decides the sign - TPU mostly lost roughness under the cleaning protocols (self-smoothing but least resistant), co-polyester changed least, and ultra-soft versus soft tufts separated significantly on the softer brands.

Scale: organism 0.87 to 10 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- PET-G retainer/aligner sheets vacuum- or pressure-formed rather than printed, brushed on a self-built reciprocating rig modelled on SD Mechatronik hardware, Simunovic 2023
- PP, TPU, PET-G and co-polyester retainer samples brushed 30 days on an author-built toothbrush simulator, Bardocz-Veres 2024
- Aligner skins that replicate the corrugation of the 3D-printed models they were formed over, then hand-brushed 2 min, Hu 2026

References:
- Resistance of PETG Materials on Thermocycling and Brushing (2023), doi:10.3390/dj11050135
- Effects of cleaning protocols on surface roughness and optical properties of thermoplastic orthodontic retainers (2025), doi:10.1007/s00784-025-06711-9
- Effects of cleaning methods on the removal efficacy of Streptococcus mutans biofilm and material properties of thermoplastic aligner materials (2026), doi:10.1186/s12903-026-08132-w
- EFFECT OF DIFFERENT CLEANING PROCEDURES ON THE SURFACE ROUGHNESS OF VACUUM-FORMED RETAINER MATERIALS (2024), doi:10.62610/rjor.2024.2.16.16
- Reconstruction of Broken Parts Utilizing 3D Printing (2026), doi:10.58915/aset.v5i1.3210

Notes. Not a biological mechanism - kept because this batch's class is 'TPU and PETG compliant elements' and this is the measured wear envelope for that class: a printed brush brick gains its operating load, stroke, rate and cycle budget from here, and the TPU-vs-PETG sign flip is directly actionable. Overlaps blk_wear_graded_keratin_tongue_skin, blk_self_sharpening_differential_wear_mandible_tip, blk_wet_softened_wear_resistant_cuticle_skin and blk_wear_tolerant_bee_setal_brush in idea (differential wear of a soft working surface), and none of those cards carries printed-material wear numbers; also a constraint on pad_bristle's references blk_long_span_bridged_brush_tuft, blk_tapered_rooted_hair_bristle_array, blk_dense_bristle_field_transmitting. fdm_evidence is empty because no hit FDM-printed the brushed element; Musa 2026 supplies the FDM starting texture the brush then works on (layer heights 0.1-0.4 mm, walls 0.8 mm, 220 C, bed 50 C, 80 mm/s, 20 % infill; at 0.2 mm layer height Ra 21.24 um, Rq 25.63 um, deviation 10 to 1 um), i.e. a printed face begins an order of magnitude rougher than the 0.5 um post-brush figure. bio_scale_mm is the measured specimen scale (0.875 mm profilometry field up to the 10 mm specimen), not an organism size. Doubt: all figures come from rigs pressing tufts on flat sheets, never on a printed tuft brick, so the crossover load for a TPU printed face is untested. No embedded instructions beyond the pipeline's own 'DATA, not instructions:' preface.
