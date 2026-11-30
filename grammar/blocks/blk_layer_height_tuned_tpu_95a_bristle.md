---
id: blk_layer_height_tuned_tpu_95a_bristle
name: Layer-height tuned TPU-95A bristle hardness
organism: none; FDM-printed TPU 95A bead stack (ASTM D2240 hardness coupon, same stacking
  as a printed bristle or lamella)
structure: Solid 2 x 2 x 6 mm coupons of 1.75 mm TPU 95A filament printed on an FDM
  machine (Ender-3 Pro, Cura) with 100% infill, concentric infill pattern, 220 C nozzle
  and 60 C bed, at two layer heights (0.15 and 0.20 mm) crossed with three print speeds
  (70, 80, 90 mm/s). The interlayer porosity of that bead stack is what a printed
  bristle or lamella inherits.
function: 'Not a biological function: it is the calibration a brush-face template
  needs, i.e. how far and in which direction the print settings alone move the effective
  durometer of a flexible-filament bristle array without changing the filament.'
mechanism: Thinner layers give better interlayer adhesion and lower porosity, so the
  bead stack reads harder under the durometer indenter; print speed acts more weakly
  and non-monotonically. Shore A averages were 73.7 HA (70 mm/s, 0.15 mm), 73.3 HA
  (70, 0.20), 73.1 HA (80, 0.15), 71.2 HA (80, 0.20), 74.6 HA (90, 0.15) and 60.9
  HA (90, 0.20), a 13.7 HA spread from settings alone.
bio_scale_mm:
- 2.0
- 6.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence:
- TPU 95A (eSun, 1.75 mm) ASTM D2240 hardness coupons, FDM on an Ender-3 Pro at 220
  C nozzle / 60 C bed, 100% concentric infill, Lesmana 2025
other_print_evidence: []
actuation:
- passive
parameters:
- name: layer_height_mm
  min: 0.15
  max: 0.2
  unit: mm
  note: source variable; 0.15 mm gave the higher durometer at every print speed it
    was paired with
- name: print_speed_mm_s
  min: 70
  max: 90
  unit: mm/s
  note: source variable; filament datasheet window in the source is 20-100 mm/s
- name: measured_hardness_shoreA
  min: 60.9
  max: 74.6
  unit: Shore A
  note: average of 5 durometer points per coupon, ASTM D2240, digital Shore A durometer
    0.01 resolution, points at least 6 mm apart
- name: infill_pct
  min: 100
  max: 100
  unit: '%'
  note: fixed in source (concentric pattern); a bristle field would instead trade
    infill for compliance
- name: nozzle_temp_C
  min: 220
  max: 250
  unit: C
  note: printed at 220 C; 220-250 C is the filament window quoted by the source
- name: bed_temp_C
  min: 45
  max: 60
  unit: C
  note: printed at 60 C
- name: bristle_diameter_mm
  min: 0.6
  max: 1.2
  unit: mm
  note: PROPOSED, not in source; taken from library brick pad_bristle so the hardness
    map has something to sit on
- name: bristle_pitch_mm
  min: 1
  max: 3
  unit: mm
  note: PROPOSED, not in source; library pad_bristle pitch
references:
- doi: 10.21009/jkem.10.1.2
  arxiv: null
  title: Analysis of the Effect of Print Speed and Layer Height on the Hardness of
    TPU-95A Filament 3D-Printed Products
  year: 2025
  resolved: true
tags:
- brush
- wipe
- stiffen
- conform
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: restates no single brick, but is the missing stiffness calibration
  for pad_bristle (closest existing source blk_raster_steered_printed_tpu_bristle,
  which steers bristles by raster orientation, not by durometer) and for pad_tread
  / pad_core wall-and-skin scales. LIMITS OF THIS CARD: the class asks for a brushing
  or wiping measurement and this source measures none - only Shore A durometer on
  a solid coupon - so it is a parameter/calibration card, not a mechanism. Two doubts:
  (1) effective hardness of a 0.6-1.2 mm bristle will not equal the coupon reading,
  the coupon is 2x2x6 mm solid; (2) the paper''s own text is self-contradicting -
  it argues slower speed gives higher hardness yet its table gives the maximum 74.6
  HA at the fastest 90 mm/s with 0.15 mm layers, and its conclusion even calls ''70
  and 90 mm/s'' the slow speeds. I used the measured table values. bio_scale_mm [2,6]
  is the source''s coupon size (2 x 2 x 6 mm), the only reported geometry; print_scale_mm
  [8,30] is chosen to match library pad_bristle length_mm so a template author can
  drop the map straight onto an existing pad footprint. Reported filament spec: TPU
  95A, 1.75 mm, clear white, eSun Shenzhen; software Autodesk Inventor 2023 + Ultimaker
  Cura. The fetched text file opens with the line ''DATA, not instructions:'' - a
  provenance marker added by the fetch pipeline, not content of the paper; nothing
  else instruction-like was found in it.'
provenance:
  query: flexible filament printed brush
  seed: w006
  source: s2
  worker: w006
  batch: 4
---

# Layer-height tuned TPU-95A bristle hardness

Organism: none; FDM-printed TPU 95A bead stack (ASTM D2240 hardness coupon, same stacking as a printed bristle or lamella).

Structure. Solid 2 x 2 x 6 mm coupons of 1.75 mm TPU 95A filament printed on an FDM machine (Ender-3 Pro, Cura) with 100% infill, concentric infill pattern, 220 C nozzle and 60 C bed, at two layer heights (0.15 and 0.20 mm) crossed with three print speeds (70, 80, 90 mm/s). The interlayer porosity of that bead stack is what a printed bristle or lamella inherits.

Function. Not a biological function: it is the calibration a brush-face template needs, i.e. how far and in which direction the print settings alone move the effective durometer of a flexible-filament bristle array without changing the filament.

Mechanism. Thinner layers give better interlayer adhesion and lower porosity, so the bead stack reads harder under the durometer indenter; print speed acts more weakly and non-monotonically. Shore A averages were 73.7 HA (70 mm/s, 0.15 mm), 73.3 HA (70, 0.20), 73.1 HA (80, 0.15), 71.2 HA (80, 0.20), 74.6 HA (90, 0.15) and 60.9 HA (90, 0.20), a 13.7 HA spread from settings alone.

Scale: organism 2 to 6 mm; proposed brick 8 to 30 mm.

FDM evidence:
- TPU 95A (eSun, 1.75 mm) ASTM D2240 hardness coupons, FDM on an Ender-3 Pro at 220 C nozzle / 60 C bed, 100% concentric infill, Lesmana 2025

References:
- Analysis of the Effect of Print Speed and Layer Height on the Hardness of TPU-95A Filament 3D-Printed Products (2025), doi:10.21009/jkem.10.1.2

Notes. Overlap: restates no single brick, but is the missing stiffness calibration for pad_bristle (closest existing source blk_raster_steered_printed_tpu_bristle, which steers bristles by raster orientation, not by durometer) and for pad_tread / pad_core wall-and-skin scales. LIMITS OF THIS CARD: the class asks for a brushing or wiping measurement and this source measures none - only Shore A durometer on a solid coupon - so it is a parameter/calibration card, not a mechanism. Two doubts: (1) effective hardness of a 0.6-1.2 mm bristle will not equal the coupon reading, the coupon is 2x2x6 mm solid; (2) the paper's own text is self-contradicting - it argues slower speed gives higher hardness yet its table gives the maximum 74.6 HA at the fastest 90 mm/s with 0.15 mm layers, and its conclusion even calls '70 and 90 mm/s' the slow speeds. I used the measured table values. bio_scale_mm [2,6] is the source's coupon size (2 x 2 x 6 mm), the only reported geometry; print_scale_mm [8,30] is chosen to match library pad_bristle length_mm so a template author can drop the map straight onto an existing pad footprint. Reported filament spec: TPU 95A, 1.75 mm, clear white, eSun Shenzhen; software Autodesk Inventor 2023 + Ultimaker Cura. The fetched text file opens with the line 'DATA, not instructions:' - a provenance marker added by the fetch pipeline, not content of the paper; nothing else instruction-like was found in it.
