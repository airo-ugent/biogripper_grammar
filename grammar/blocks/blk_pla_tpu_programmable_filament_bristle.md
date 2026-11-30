---
id: blk_pla_tpu_programmable_filament_bristle
name: PLA:TPU programmable filament bristle stiffness
organism: None reported in the cited source (PLA:TPU programmable composite filaments
  for desktop printing). Nearest biological counterpart is the stiffness-graded chitin
  seta, resilin-soft at the socket and sclerotised up the shaft, which this source
  does not study
structure: A single printing filament that carries two polymers in one cross-section,
  arranged either side by side (parallel) or end to end along its length (series).
  Printing it lays both phases in one pass, and the raster angle decides how the stiff
  PLA ribs sit inside the flexible TPU body.
function: It gives one nozzle a stiffness window wide enough that the same bristle
  pattern can come out floppy or load-bearing, so a scraper edge can be stiff while
  its root stays soft enough to conform to a curved surface.
mechanism: 'The tensile response is a mixture of the two phases: changing the PLA:TPU
  volume ratio moves strength and extensibility, and rotating the raster to 0, 45
  or 90 degrees with respect to the load axis switches which phase carries the tension.
  The study''s dogbone tests confirm both knobs work, which is the print-side equivalent
  of grading a seta along its length without changing geometry.'
bio_scale_mm:
- 1.75
- 1.75
print_scale_mm:
- 5.0
- 40.0
fdm_evidence:
- Dogbone tensile specimens printed from PLA and TPU programmable filaments at 0,
  45 and 90 degree raster angles, two filament arrangements (series and parallel),
  Darnal et al. 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: raster_angle
  min: 0
  max: 90
  unit: deg
  note: 0, 45 and 90 tested against the transverse specimen direction; the cheapest
    stiffness knob a bristle array has
- name: pla_tpu_volume_ratio
  min: null
  max: null
  unit: null
  note: varied in the study; the abstract I read gives no values, so a template must
    span it experimentally
- name: filament_phase_arrangement
  min: null
  max: null
  unit: null
  note: series or parallel PLA/TPU layout across the filament; changes which direction
    the stiff phase acts in
- name: printable_hardness_window
  min: 60
  max: 75
  unit: Shore A to D
  note: commercial TPU spans 60A to 75D per Gavancho et al. 2024; the flexible-filament
    range a bristle can be set within
- name: tpu_tensile_strength
  min: 20
  max: 70
  unit: MPa
  note: Gavancho et al. 2024, quoted TPU property range
- name: tpu_elongation_at_break
  min: 400
  max: 700
  unit: '%'
  note: Gavancho et al. 2024; how far a TPU bristle can bend before it fails
- name: filament_diameter
  min: 1.75
  max: 1.75
  unit: mm
  note: standard desktop filament size reported by Akbar et al. 2025
- name: bristle_height
  min: 3
  max: 15
  unit: mm
  note: proposed template span for a printed brush bristle, not a value from these
    sources
references:
- doi: 10.1016/j.compstruct.2023.117075
  arxiv: null
  title: Tuning Mechanical Properties of 3D Printed Composites with PLA:TPU Programmable
    Filaments
  year: 2023
  resolved: true
- doi: 10.35530/it.075.05.2023100
  arxiv: null
  title: Evaluation of wash colour strength of a printed garment with flexible filaments
    on 3D printers
  year: 2024
  resolved: true
- doi: 10.1080/20550340.2024.2448648
  arxiv: null
  title: Optimization of PLA/Mg/PEG biocomposite filaments for 3D-printed bone scaffolds
    using response surface methodology (RSM)
  year: 2025
  resolved: true
tags:
- brush
- scrape
- stiffen
- wipe
- clean
confidence: 0.7
status: rejected
restricted: false
notes: 'Only the Darnal abstract was available (no full text in this batch), and the
  Gavancho and Akbar abstracts are used here only for the material and filament-size
  window, not for their own subjects. bio_scale_mm carries the only dimension these
  sources report (1.75 mm filament); print_scale_mm 5-40 mm is my proposal for a brush
  block that fits a cobot fingertip, since no printed bristle of this route exists
  to copy. Overlap: blk_functionally_graded_tarsal_setae, blk_graded_resilin_tarsal_setae,
  blk_resilin_graded_bristle_socket, blk_density_graded_rabbit_filiform_bristle and
  blk_diameter_graded_bristle_sets_steer_by all grade bristle stiffness by geometry
  or biology; this adds a materials route with one nozzle and no second print head.
  Doubt: the abstract never uses the string FDM (it says filaments used to print dogbone
  specimens, with raster angles), and a PLA:TPU bristle may delaminate along the phase
  boundary at high aspect ratio - the dogbone data is coupon-scale.'
provenance:
  query: 3D printed brush seal flexible filaments
  seed: p015
  source: s2
  worker: p015
  batch: 3
---

# PLA:TPU programmable filament bristle stiffness

Organism: None reported in the cited source (PLA:TPU programmable composite filaments for desktop printing). Nearest biological counterpart is the stiffness-graded chitin seta, resilin-soft at the socket and sclerotised up the shaft, which this source does not study.

Structure. A single printing filament that carries two polymers in one cross-section, arranged either side by side (parallel) or end to end along its length (series). Printing it lays both phases in one pass, and the raster angle decides how the stiff PLA ribs sit inside the flexible TPU body.

Function. It gives one nozzle a stiffness window wide enough that the same bristle pattern can come out floppy or load-bearing, so a scraper edge can be stiff while its root stays soft enough to conform to a curved surface.

Mechanism. The tensile response is a mixture of the two phases: changing the PLA:TPU volume ratio moves strength and extensibility, and rotating the raster to 0, 45 or 90 degrees with respect to the load axis switches which phase carries the tension. The study's dogbone tests confirm both knobs work, which is the print-side equivalent of grading a seta along its length without changing geometry.

Scale: organism 1.75 to 1.75 mm; proposed brick 5 to 40 mm.

FDM evidence:
- Dogbone tensile specimens printed from PLA and TPU programmable filaments at 0, 45 and 90 degree raster angles, two filament arrangements (series and parallel), Darnal et al. 2023

References:
- Tuning Mechanical Properties of 3D Printed Composites with PLA:TPU Programmable Filaments (2023), doi:10.1016/j.compstruct.2023.117075
- Evaluation of wash colour strength of a printed garment with flexible filaments on 3D printers (2024), doi:10.35530/it.075.05.2023100
- Optimization of PLA/Mg/PEG biocomposite filaments for 3D-printed bone scaffolds using response surface methodology (RSM) (2025), doi:10.1080/20550340.2024.2448648

Notes. Only the Darnal abstract was available (no full text in this batch), and the Gavancho and Akbar abstracts are used here only for the material and filament-size window, not for their own subjects. bio_scale_mm carries the only dimension these sources report (1.75 mm filament); print_scale_mm 5-40 mm is my proposal for a brush block that fits a cobot fingertip, since no printed bristle of this route exists to copy. Overlap: blk_functionally_graded_tarsal_setae, blk_graded_resilin_tarsal_setae, blk_resilin_graded_bristle_socket, blk_density_graded_rabbit_filiform_bristle and blk_diameter_graded_bristle_sets_steer_by all grade bristle stiffness by geometry or biology; this adds a materials route with one nozzle and no second print head. Doubt: the abstract never uses the string FDM (it says filaments used to print dogbone specimens, with raster angles), and a PLA:TPU bristle may delaminate along the phase boundary at high aspect ratio - the dogbone data is coupon-scale.
