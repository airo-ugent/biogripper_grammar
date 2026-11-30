---
id: blk_structure_tuned_shore_hardness_of
name: Structure-tuned Shore hardness of printed pads
organism: None reported - FFF elastomer parameter study; the bricks it calibrates
  are soft pad and fingertip inserts
structure: No organism in the sources. The functional unit is a printed elastomer
  wall or pad insert whose effective hardness comes from how the bead is laid down
  - layer height, speed, infill, extruder type, contour shells - at least as much
  as from the filament's nominal Shore rating.
function: It gives one pad geometry in one material a usable stiffness ladder, so
  a designer can trade conformability against load carrying without changing filament,
  and it says what hardness a brick actually arrives at.
mechanism: 'A nominally 95A TPU printed at 100 percent concentric infill measured
  60.9-74.6 Shore A across two layer heights and three speeds, with 0.20 mm layers
  at 90 mm/s the softest and 0.15 mm layers the hardest, so interlayer density and
  porosity read out directly as hardness. Material and feed choices multiply that:
  70A plus high infill on a direct drive gave the most ductility (703 percent elongation)
  while 95A plus 100 percent infill on a direct drive gave the highest strength (41.2
  MPa UTS, 43.8 MPa modulus), and Shore hardness was the dominant factor over every
  print setting in that design. Above room temperature the ladder is not fixed - deposition
  settings were the parameters that most influenced TPU 95A''s thermomechanical response,
  and the recommended setup was 225 degC, 0.10 mm layer height, 50 mm/s, 80 degC bed.'
bio_scale_mm:
- 8.0
- 20.0
print_scale_mm:
- 10.0
- 80.0
fdm_evidence:
- ASTM D2240 hardness specimens 2 x 2 x 6 mm at six speed/layer-height combinations,
  TPU 95A printed on an Ender-3 Pro (FDM/FFF), Lesmana 2025
- ASTM D638 Type IV tensile specimens at three Shore hardness levels, two extruder
  types and three infill ratios, TPU FDM, Yunlu 2026
- Box-Behnken FFF specimens over 210-230 degC, 200-400 um layer, 30-50 mm/s, then
  THF chemical smoothing, TPU, Srinivasan 2026
- Design-of-experiments tensile and DMA specimens for TPU 95A and Z-PEEK, fused filament
  fabrication, Crespo-Sanchez 2026
- FFF filaments and tensile specimens in two PEBA grades plus multi-material bars,
  Pebax Rnew 35R53 and 1100, Schar 2022
- ISO 37 Type 2 and DIN 53504 S3A tensile bars plus 6 h stress-relaxation specimens,
  polyether TPU Filaflex 70A, Bruere 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: printed Shore A of a 95A filament
  min: 60.9
  max: 74.6
  unit: Shore A
  note: layer height 0.15 mm harder than 0.20 mm; 2 x 2 x 6 mm coupons, five points
    each (Lesmana 2025)
- name: filament hardness ladder
  min: 70
  max: 95
  unit: Shore A
  note: dominant factor on all mechanical response (Yunlu 2026); flexible FFF market
    ladder runs 22 D/70 A up to 40 D/92 A with moduli 20-90 MPa (Schar 2022 Table
    1)
- name: layer height
  min: 0.1
  max: 0.4
  unit: mm
  note: thinner is harder and stronger; 0.10 mm optimal for TPU 95A in the MCDM study
    (Crespo-Sanchez 2026)
- name: print speed
  min: 10
  max: 90
  unit: mm/s
  note: 10-15 mm/s for soft filament on a Bowden (Bruere 2023), 30-50 swept (Srinivasan
    2026), 70-90 for hardness (Lesmana 2025), 50 optimal (Crespo-Sanchez 2026)
- name: nozzle temperature
  min: 210
  max: 240
  unit: degC
  note: Srinivasan 2026 range; Bruere used 240 degC; eSun TPU 95A datasheet window
    220-250 degC (Lesmana 2025)
- name: bed temperature
  min: 60
  max: 80
  unit: degC
  note: 60 degC used for hardness coupons (Lesmana 2025), 80 degC in the optimum (Crespo-Sanchez
    2026)
- name: infill ratio
  min: 50
  max: 100
  unit: '%'
  note: 50 percent halved strength at 95A (Yunlu 2026); infill pattern concentric
    there, 100 percent solid elsewhere
- name: extruder type
  min: null
  max: null
  unit: null
  note: direct drive beat Bowden tube on every property through better interlayer
    fusion (Yunlu 2026); Bowden scatter cost 11 percent on Bruere's replicate bars
references:
- doi: 10.21009/jkem.10.1.2
  arxiv: null
  title: Analysis of the Effect of Print Speed and Layer Height on the Hardness of
    TPU-95A Filament 3D-Printed Products
  year: 2025
  resolved: true
- doi: 10.29137/ijerad.1855607
  arxiv: null
  title: Effect of Extruder Type, Shore Hardness, and Infill Ratio on the Mechanical
    Properties of FDM Manufactured TPU Parts
  year: 2026
  resolved: true
- doi: 10.3390/polym18121468
  arxiv: null
  title: Selection of 3D-Printing Optimal Parameters via MCDM for Maximizing the Thermomechanical
    Response of TPU and PEEK
  year: 2026
  resolved: true
- doi: 10.3390/polym18030391
  arxiv: null
  title: NSGA-II-Based Multi-Objective Optimization of Fused Filament Fabrication
    Process Parameters for TPU Parts with Chemical Smoothing
  year: 2026
  resolved: true
- doi: 10.3390/polym14235092
  arxiv: null
  title: Fused Filament Fabrication of Bio-Based Polyether-Block-Amide Polymers (PEBAX)
    and Their Related Properties
  year: 2022
  resolved: true
- doi: 10.1007/s40964-023-00418-7
  arxiv: null
  title: The influence of printing parameters on the mechanical properties of 3D printed
    TPU-based elastomers
  year: 2023
  resolved: true
tags:
- conform
- grasp
- stiffen
- wipe
confidence: 0.9
status: rejected
restricted: false
notes: 'Deliberately an engineering calibration card, not a biological mechanism,
  following the precedent already in the library (blk_compliant_tpu_jointless_latch_striker,
  organism field reads ''None - engineering compliant door latch, carded for its FDM
  parameters''). Overlaps every pad brick that assumes a printed Shore A: pad_plain,
  blk_mammalian_plantar_pad_cushion, blk_primate_fingertip_rubber_contact_pad, blk_gradient_stiffness_frog_pad_micropillars,
  blk_ostrich_toe_pad_trilayer_stack. Its whole point is a warning: a print specified
  as TPU 95A came out at 60.9-74.6 Shore A, so pad stiffness claims in the library
  must be measured on printed coupons, not on the spool. Lesmana 2025 is internally
  inconsistent - the text and conclusion argue that slower speeds give higher hardness,
  yet their own table puts the maximum at the fastest 90 mm/s with 0.15 mm layers
  - I have used their table values and flag the contradiction. bio_scale_mm 8-20 mm
  is the human fingertip pad the inserts copy, unsourced here; print_scale_mm 10-80
  mm, though the supporting coupons are 2 x 2 x 6 mm and ASTM bars, so the ladder
  is extrapolated across an order of magnitude in part size and is orientation-dependent
  (Z/interlayer behaviour is the weak direction in every one of these papers).'
provenance:
  query: TPU 95A mechanical properties fused filament fabrication
  seed: t024
  source: openalex
  worker: t024
  batch: 2
---

# Structure-tuned Shore hardness of printed pads

Organism: None reported - FFF elastomer parameter study; the bricks it calibrates are soft pad and fingertip inserts.

Structure. No organism in the sources. The functional unit is a printed elastomer wall or pad insert whose effective hardness comes from how the bead is laid down - layer height, speed, infill, extruder type, contour shells - at least as much as from the filament's nominal Shore rating.

Function. It gives one pad geometry in one material a usable stiffness ladder, so a designer can trade conformability against load carrying without changing filament, and it says what hardness a brick actually arrives at.

Mechanism. A nominally 95A TPU printed at 100 percent concentric infill measured 60.9-74.6 Shore A across two layer heights and three speeds, with 0.20 mm layers at 90 mm/s the softest and 0.15 mm layers the hardest, so interlayer density and porosity read out directly as hardness. Material and feed choices multiply that: 70A plus high infill on a direct drive gave the most ductility (703 percent elongation) while 95A plus 100 percent infill on a direct drive gave the highest strength (41.2 MPa UTS, 43.8 MPa modulus), and Shore hardness was the dominant factor over every print setting in that design. Above room temperature the ladder is not fixed - deposition settings were the parameters that most influenced TPU 95A's thermomechanical response, and the recommended setup was 225 degC, 0.10 mm layer height, 50 mm/s, 80 degC bed.

Scale: organism 8 to 20 mm; proposed brick 10 to 80 mm.

FDM evidence:
- ASTM D2240 hardness specimens 2 x 2 x 6 mm at six speed/layer-height combinations, TPU 95A printed on an Ender-3 Pro (FDM/FFF), Lesmana 2025
- ASTM D638 Type IV tensile specimens at three Shore hardness levels, two extruder types and three infill ratios, TPU FDM, Yunlu 2026
- Box-Behnken FFF specimens over 210-230 degC, 200-400 um layer, 30-50 mm/s, then THF chemical smoothing, TPU, Srinivasan 2026
- Design-of-experiments tensile and DMA specimens for TPU 95A and Z-PEEK, fused filament fabrication, Crespo-Sanchez 2026
- FFF filaments and tensile specimens in two PEBA grades plus multi-material bars, Pebax Rnew 35R53 and 1100, Schar 2022
- ISO 37 Type 2 and DIN 53504 S3A tensile bars plus 6 h stress-relaxation specimens, polyether TPU Filaflex 70A, Bruere 2023

References:
- Analysis of the Effect of Print Speed and Layer Height on the Hardness of TPU-95A Filament 3D-Printed Products (2025), doi:10.21009/jkem.10.1.2
- Effect of Extruder Type, Shore Hardness, and Infill Ratio on the Mechanical Properties of FDM Manufactured TPU Parts (2026), doi:10.29137/ijerad.1855607
- Selection of 3D-Printing Optimal Parameters via MCDM for Maximizing the Thermomechanical Response of TPU and PEEK (2026), doi:10.3390/polym18121468
- NSGA-II-Based Multi-Objective Optimization of Fused Filament Fabrication Process Parameters for TPU Parts with Chemical Smoothing (2026), doi:10.3390/polym18030391
- Fused Filament Fabrication of Bio-Based Polyether-Block-Amide Polymers (PEBAX) and Their Related Properties (2022), doi:10.3390/polym14235092
- The influence of printing parameters on the mechanical properties of 3D printed TPU-based elastomers (2023), doi:10.1007/s40964-023-00418-7

Notes. Deliberately an engineering calibration card, not a biological mechanism, following the precedent already in the library (blk_compliant_tpu_jointless_latch_striker, organism field reads 'None - engineering compliant door latch, carded for its FDM parameters'). Overlaps every pad brick that assumes a printed Shore A: pad_plain, blk_mammalian_plantar_pad_cushion, blk_primate_fingertip_rubber_contact_pad, blk_gradient_stiffness_frog_pad_micropillars, blk_ostrich_toe_pad_trilayer_stack. Its whole point is a warning: a print specified as TPU 95A came out at 60.9-74.6 Shore A, so pad stiffness claims in the library must be measured on printed coupons, not on the spool. Lesmana 2025 is internally inconsistent - the text and conclusion argue that slower speeds give higher hardness, yet their own table puts the maximum at the fastest 90 mm/s with 0.15 mm layers - I have used their table values and flag the contradiction. bio_scale_mm 8-20 mm is the human fingertip pad the inserts copy, unsourced here; print_scale_mm 10-80 mm, though the supporting coupons are 2 x 2 x 6 mm and ASTM bars, so the ladder is extrapolated across an order of magnitude in part size and is orientation-dependent (Z/interlayer behaviour is the weak direction in every one of these papers).
