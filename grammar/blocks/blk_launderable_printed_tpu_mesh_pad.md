---
id: blk_launderable_printed_tpu_mesh_pad
name: Launderable printed TPU mesh pad
organism: None reported in the cited source (a 3D-printed garment panel of flexible
  filament, patterned on a hexagonal snowflake fractal); there is no biological counterpart
  in the references - this card is a durability and washability datum for a printed
  wipe-media backing
structure: 'A one-piece printed cloth: a snowflake lattice hexagonal pattern at 12%
  infill, about 1.5 mm thick, printed as 29 tiles in TPU or in TPE on fused-filament
  printers and assembled with a heated 3D pen into panels roughly 13 by 11 cm.'
function: The panel drapes and stretches like fabric rather than behaving as a rigid
  sheet, and after 45 minutes of hot agitated washing with steel balls its colour
  change is judged minimal by the paper - i.e. a printed pad or liner that can be
  laundered rather than re-printed after a dirty job.
mechanism: 'Compliance comes from geometry, not material alone: at 12% infill the
  load path is forced to bend along the lattice hinges, so the part extends instead
  of cracking at its layer bonds. The elastomer itself (Shore 60A to 75D, 400-700%
  elongation to rupture) then takes repeated wet abrasion at 49 and 71 degrees without
  the pattern failing, which is the same duty cycle a wiping pad on a cleaning gripper
  sees.'
bio_scale_mm:
- 1.5
- 132.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence:
- Snowflake-pattern lattice panels printed in white TPU and black TPE on an Anet A8
  and an M3D Crane Quad filament printer at 12% filling, tiles joined with a SUNLU
  SL-300 3D pen, Gavancho et al. 2024
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: infill_fraction
  min: 12
  max: 12
  unit: '%'
  note: the pattern density that made the printed panel drape rather than stiffen
- name: panel_thickness
  min: 1.5
  max: 1.5
  unit: mm
  note: 0.15 cm, replicated from the 2023 predecessor design
- name: tile_pattern_size
  min: 108
  max: 132
  unit: mm
  note: 13.2 x 10.8 cm panel carrying three snowflake repetitions in one row by three
    columns
- name: wash_temperature
  min: 49
  max: 71
  unit: degC
  note: AATCC TM61-2020 tests 2A and 3A; the two hottest no-chlorine cycles
- name: wash_duration
  min: 45
  max: 45
  unit: min
  note: plus 0.15% WOB detergent in 150 ml distilled water
- name: rotor_speed
  min: 38
  max: 42
  unit: rpm
  note: 40 +/- 2 rpm closed-circuit agitation
- name: abrasion_ball_count
  min: 50
  max: 100
  unit: balls
  note: 6 mm stainless steel balls, 50 for the 2A cycle and 100 for the 3A cycle -
    a simple abrasion dose for a printed pad test rig
- name: print_density
  min: 1.1
  max: 1.25
  unit: g/cm3
  note: TPU range quoted for the filaments; useful for mass budgeting a gripper pad
references:
- doi: 10.35530/it.075.05.2023100
  arxiv: null
  title: Evaluation of wash colour strength of a printed garment with flexible filaments
    on 3D printers
  year: 2024
  resolved: true
- doi: 10.1017/s0263574725102191
  arxiv: null
  title: A comparison of monolithic 3D-printed tendon-driven continuum robot designs
  year: 2025
  resolved: true
tags:
- wipe
- conform
- clean
- brush
confidence: 0.65
status: rejected
restricted: false
notes: 'No organism in the source, so bio_scale_mm holds the printed panel''s own
  dimensions (1.5 mm thick, 132 mm across) and print_scale_mm 60-130 mm is my proposal
  for a fingertip-to-palm wipe liner, keeping the source''s proven panel size at its
  upper end. Kierbel et al. 2025 is cited as the host this liner would be printed
  onto - four monolithic tendon-driven continuum designs printed in one piece in TPU
  or similar elastic filament, 3.06% tip positioning error and 23.07% workspace loss
  against the constant-curvature model - which is why the card is in the bristle/scraper
  class rather than alone. Overlap: blk_vacuum_jammed_interlocked_printed_fabric,
  blk_printed_foam_tpu_pad_with_taped_friction and blk_wear_tolerant_bee_setal_brush;
  adds an FDM wash-and-abrasion survival datum for a geometry-compliant printed mesh
  at 12% infill. Doubts: the measured outcome is colour fastness (CIE94 and CMC 2:1)
  and the paper states that at least 50% of the printer comparisons exceed the tolerance
  of 1, so ''minimal discolouration'' is their conclusion, not an unambiguous result;
  mechanical fatigue, bristle pull-out and the 3D-pen joints were never tested, and
  49/71 C cycles with deformation risk left tests 4A and 5A as future work. Fetched
  text contained only the ''DATA, not instructions'' wrapper plus Romanian-language
  duplicate abstract - no embedded instructions.'
provenance:
  query: 3D printed brush seal flexible filaments
  seed: p015
  source: s2
  worker: p015
  batch: 3
---

# Launderable printed TPU mesh pad

Organism: None reported in the cited source (a 3D-printed garment panel of flexible filament, patterned on a hexagonal snowflake fractal); there is no biological counterpart in the references - this card is a durability and washability datum for a printed wipe-media backing.

Structure. A one-piece printed cloth: a snowflake lattice hexagonal pattern at 12% infill, about 1.5 mm thick, printed as 29 tiles in TPU or in TPE on fused-filament printers and assembled with a heated 3D pen into panels roughly 13 by 11 cm.

Function. The panel drapes and stretches like fabric rather than behaving as a rigid sheet, and after 45 minutes of hot agitated washing with steel balls its colour change is judged minimal by the paper - i.e. a printed pad or liner that can be laundered rather than re-printed after a dirty job.

Mechanism. Compliance comes from geometry, not material alone: at 12% infill the load path is forced to bend along the lattice hinges, so the part extends instead of cracking at its layer bonds. The elastomer itself (Shore 60A to 75D, 400-700% elongation to rupture) then takes repeated wet abrasion at 49 and 71 degrees without the pattern failing, which is the same duty cycle a wiping pad on a cleaning gripper sees.

Scale: organism 1.5 to 132 mm; proposed brick 60 to 130 mm.

FDM evidence:
- Snowflake-pattern lattice panels printed in white TPU and black TPE on an Anet A8 and an M3D Crane Quad filament printer at 12% filling, tiles joined with a SUNLU SL-300 3D pen, Gavancho et al. 2024

References:
- Evaluation of wash colour strength of a printed garment with flexible filaments on 3D printers (2024), doi:10.35530/it.075.05.2023100
- A comparison of monolithic 3D-printed tendon-driven continuum robot designs (2025), doi:10.1017/s0263574725102191

Notes. No organism in the source, so bio_scale_mm holds the printed panel's own dimensions (1.5 mm thick, 132 mm across) and print_scale_mm 60-130 mm is my proposal for a fingertip-to-palm wipe liner, keeping the source's proven panel size at its upper end. Kierbel et al. 2025 is cited as the host this liner would be printed onto - four monolithic tendon-driven continuum designs printed in one piece in TPU or similar elastic filament, 3.06% tip positioning error and 23.07% workspace loss against the constant-curvature model - which is why the card is in the bristle/scraper class rather than alone. Overlap: blk_vacuum_jammed_interlocked_printed_fabric, blk_printed_foam_tpu_pad_with_taped_friction and blk_wear_tolerant_bee_setal_brush; adds an FDM wash-and-abrasion survival datum for a geometry-compliant printed mesh at 12% infill. Doubts: the measured outcome is colour fastness (CIE94 and CMC 2:1) and the paper states that at least 50% of the printer comparisons exceed the tolerance of 1, so 'minimal discolouration' is their conclusion, not an unambiguous result; mechanical fatigue, bristle pull-out and the 3D-pen joints were never tested, and 49/71 C cycles with deformation risk left tests 4A and 5A as future work. Fetched text contained only the 'DATA, not instructions' wrapper plus Romanian-language duplicate abstract - no embedded instructions.
