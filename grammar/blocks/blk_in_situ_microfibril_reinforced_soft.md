---
id: blk_in_situ_microfibril_reinforced_soft
name: In-situ microfibril reinforced soft spine
organism: Arthropoda setae and Mammalia hair (aligned stiff microfibrils in a softer
  matrix shaft)
structure: 'A soft TPU part carrying continuous PLA microfibres laid down in the same
  FDM pass from a customised two-filament printer: the stiff phase survives as high-aspect-ratio
  fibres inside the extruded strand and the finished part, and the print path sets
  the fibre direction, so printing along a bristle axis puts the fibres along the
  shaft.'
function: 'Biology: the fibril-in-matrix build lets a seta or hair bend far without
  breaking and carry tension without pulling out. Printed: a thin scraping spine or
  long bristle that survives the repeated bending of wiping strokes without the notch-driven
  failure of a plain soft FDM strand.'
mechanism: 'Transverse bending is carried mostly by the elastomer while axial load
  transfers into the aligned stiff fibres, so the section is compliant sideways and
  strong along its length, the same split that lets a hair flex and still resist combing
  pull. FDM deposition raised tensile strength about 90 percent over compression-moulded
  reference samples while halving elongation at break, so this print route buys strength
  by spending strain capacity: right for a scraper spine, wrong for a conforming pad
  face.'
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence:
- TPU-based soft parts reinforced with in situ PLA microfibres, fabricated on a customised
  FDM printer; SEM shows large-aspect-ratio microfibres in extruded strands and printed
  parts, tensile strength about 90 percent above a compression-moulded sample with
  elongation at break about halved, Leng 2019 (tensile and compression specimens,
  not bristles)
other_print_evidence:
- compression-moulded TPU/PLA-microfibre reference specimens, the comparison build
  rather than a print, Leng 2019
actuation:
- passive
- host_jaw
parameters:
- name: print path angle to bristle axis
  min: 0
  max: 90
  unit: deg
  note: the fibre direction is the nozzle path; 0 deg gives the axial reinforcement
    this brick wants
- name: bristle diameter
  min: 0.8
  max: 3
  unit: mm
  note: estimate; the composite needs a few bead widths across
- name: bristle length
  min: 5
  max: 25
  unit: mm
  note: estimate, scraper-spine to brush range
- name: fibre aspect ratio
  min: null
  max: null
  unit: null
  note: Leng 2019 report large aspect ratio microfibres without a number
- name: tensile strength gain over moulded
  min: 90
  max: 90
  unit: percent
  note: single reported value, not a range; deposition-induced effect
- name: elongation at break change
  min: -50
  max: -50
  unit: percent
  note: 'single reported value: the composite is stronger but far less stretchable'
references:
- doi: 10.1021/acs.iecr.9b04285
  arxiv: null
  title: 'Preparation of Thermoplastic Polyurethane Parts Reinforced with in Situ
    Polylactic Acid Microfibers during Fused Deposition Modeling: The Influences of
    Deposition-Induced Effects'
  year: 2019
  resolved: true
- doi: 10.1002/masy.202000203
  arxiv: null
  title: 3D Printing with Flexible Materials – Mechanical Properties and Material
    Fatigue
  year: 2021
  resolved: true
tags:
- scrape
- brush
- stiffen
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps blk_co_printed_pla_tpu_gyroid_graded_core and blk_carbon_filled_tpu_tunable_compliant
  (other ways to get a stiff phase inside soft printed TPU) and blk_self_sharpening_differential_wear
  plus blk_wear_tolerant_bee_setal_brush (the wear argument this spine serves); it
  adds the in-situ continuous-microfibre route, where the fibres are drawn by the
  deposition itself rather than co-printed as a separate phase. Real constraint: this
  needs a customised two-filament FDM head, and the paper did not print any bristle,
  spine or scraper geometry, only coupons, so the bristle behaviour is extrapolated
  from specimen data. The biological anchor is stated as a build principle, not a
  measurement — no source in this seed reports seta or hair dimensions or fibril angles.
  print_scale_mm [25, 70] is a finger or fingertip spine row sized to the gripper.'
provenance:
  query: 3D printed hair fused deposition modeling soft strands bristles
  seed: p006
  source: s2
  worker: p006
  batch: 3
---

# In-situ microfibril reinforced soft spine

Organism: Arthropoda setae and Mammalia hair (aligned stiff microfibrils in a softer matrix shaft).

Structure. A soft TPU part carrying continuous PLA microfibres laid down in the same FDM pass from a customised two-filament printer: the stiff phase survives as high-aspect-ratio fibres inside the extruded strand and the finished part, and the print path sets the fibre direction, so printing along a bristle axis puts the fibres along the shaft.

Function. Biology: the fibril-in-matrix build lets a seta or hair bend far without breaking and carry tension without pulling out. Printed: a thin scraping spine or long bristle that survives the repeated bending of wiping strokes without the notch-driven failure of a plain soft FDM strand.

Mechanism. Transverse bending is carried mostly by the elastomer while axial load transfers into the aligned stiff fibres, so the section is compliant sideways and strong along its length, the same split that lets a hair flex and still resist combing pull. FDM deposition raised tensile strength about 90 percent over compression-moulded reference samples while halving elongation at break, so this print route buys strength by spending strain capacity: right for a scraper spine, wrong for a conforming pad face.

Scale: organism 1 to 20 mm; proposed brick 25 to 70 mm.

FDM evidence:
- TPU-based soft parts reinforced with in situ PLA microfibres, fabricated on a customised FDM printer; SEM shows large-aspect-ratio microfibres in extruded strands and printed parts, tensile strength about 90 percent above a compression-moulded sample with elongation at break about halved, Leng 2019 (tensile and compression specimens, not bristles)

Other print evidence (not FDM):
- compression-moulded TPU/PLA-microfibre reference specimens, the comparison build rather than a print, Leng 2019

References:
- Preparation of Thermoplastic Polyurethane Parts Reinforced with in Situ Polylactic Acid Microfibers during Fused Deposition Modeling: The Influences of Deposition-Induced Effects (2019), doi:10.1021/acs.iecr.9b04285
- 3D Printing with Flexible Materials – Mechanical Properties and Material Fatigue (2021), doi:10.1002/masy.202000203

Notes. Overlaps blk_co_printed_pla_tpu_gyroid_graded_core and blk_carbon_filled_tpu_tunable_compliant (other ways to get a stiff phase inside soft printed TPU) and blk_self_sharpening_differential_wear plus blk_wear_tolerant_bee_setal_brush (the wear argument this spine serves); it adds the in-situ continuous-microfibre route, where the fibres are drawn by the deposition itself rather than co-printed as a separate phase. Real constraint: this needs a customised two-filament FDM head, and the paper did not print any bristle, spine or scraper geometry, only coupons, so the bristle behaviour is extrapolated from specimen data. The biological anchor is stated as a build principle, not a measurement — no source in this seed reports seta or hair dimensions or fibril angles. print_scale_mm [25, 70] is a finger or fingertip spine row sized to the gripper.
