---
id: blk_inter_bristle_contact_debris_sensor
name: Inter-bristle contact debris sensor
organism: 'none - device part: printed artificial-cilia mechanosensor carpet on a
  fingertip pad (biological model is sensory cilia that bend in shear flow, per Islam
  2022)'
structure: Array of high-aspect-ratio conductive bristles (polycaprolactone/graphene
  composite in Glass 2023) standing on a common substrate, with thickness, height,
  spacing and arrangement each set independently by the print, spaced close enough
  that neighbours touch when they lean together.
function: Reports airflow, water flow, raised features (braille) and debris on the
  sensed surface. For the cleaning gripper it says whether the brushing pad is touching,
  which way the flow or drag load is, and when the bristles have picked up enough
  debris to change the carpet's contact pattern.
mechanism: 'Sensing is by inter-cilium contact: when a pair of neighbouring bristles
  is deflected into contact the array behaves as an on/off switch instead of a graded
  deflection readout, which the authors credit with higher sensitivity and less ambiguity
  in detection. Because the trip point is a geometric gap, the trigger threshold is
  programmed at slicing time through bristle height, thickness and spacing, and stiff
  (robust) bristles can be used with a soft, easily tripped gap. Immotile biological
  cilia work the same way, reporting shear stress rather than pumping fluid (Islam
  2022).'
bio_scale_mm:
- 0.006
- 0.075
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- High-aspect-ratio polycaprolactone/graphene cilia arrays, conductive mechanosensor
  carpets; described only as 3D-printed in the abstract I read, process not stated
  - Glass 2023
actuation:
- passive
parameters:
- name: bristle_h_mm
  min: 2
  max: 10
  unit: mm
  note: Glass 2023 states height as an independent design knob, no value
- name: bristle_t_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: thickness knob; 0.4 mm nozzle floor
- name: pitch_mm
  min: 0.8
  max: 3
  unit: mm
  note: spacing knob
- name: contact_gap_mm
  min: 0.05
  max: 0.5
  unit: mm
  note: my proposal for the trip gap; set by layer-time tolerances, the weakest link
    in FDM
- name: arrangement
  min: null
  max: null
  unit: '-'
  note: staggered | square | graded pitch rows; Glass 2023 lists arrangement as customizable,
    no pattern given
- name: carpet_patch_mm
  min: 20
  max: 45
  unit: mm
  note: fingertip pad; a taxel field of a few dozen bristles
references:
- doi: 10.1002/advs.202303164
  arxiv: null
  title: '3D-Printed Artificial Cilia Arrays: A Versatile Tool for Customizable Mechanosensing'
  year: 2023
  resolved: true
- doi: 10.1039/d1lc01168e
  arxiv: null
  title: Microscopic artificial cilia - a review
  year: 2022
  resolved: true
- doi: 10.1002/aisy.202000225
  arxiv: null
  title: Tailoring Flexible Arrays for Artificial Cilia Actuators
  year: 2021
  resolved: true
tags:
- brush
- clean
- reach
confidence: 0.3
status: verified
restricted: false
notes: 'Overlaps pad_bristle for the bristle geometry and pad_pocket (Hall taxel pocket)
  for the sensing intent; the new idea is that contact between two neighbouring printed
  bristles, not a deflection measurement, is the signal - cheap to wire (two bristles,
  one circuit) and threshold set by spacing. Evidence is thin: I only have the Glass
  2023 abstract, no full text, so no measured sensitivity, trip force, resistance,
  bristle height or spacing values exist in what I read, and the abstract does not
  say FDM or name a filament (polycaprolactone is extrudable as filament, but that
  would be inference, which the brief forbids - so fdm_evidence is empty and the print
  is logged under other_print_evidence with the process called unstated). bio_scale_mm
  0.006-0.075 mm is borrowed from the sensory-cilia model (natural cilia lengths tabulated
  in Peerlinck 2023 SI, rabbit 6 um to Mytilus 75 um) because the device paper reports
  no size; state this if the card is ever promoted. Zhang 2021 review (abstract only)
  supports the framing: cilia-structured arrays of flexible polymers that move, sense
  and transport, aimed at digital microfluidics and wearable sensors. Confidence 0.3
  reflects the missing conductive-filament path and the sub-0.1 mm trip gap.'
provenance:
  query: artificial cilia 3D printed
  seed: w007
  source: openalex
  worker: w007
  batch: 4
---

# Inter-bristle contact debris sensor

Organism: none - device part: printed artificial-cilia mechanosensor carpet on a fingertip pad (biological model is sensory cilia that bend in shear flow, per Islam 2022).

Structure. Array of high-aspect-ratio conductive bristles (polycaprolactone/graphene composite in Glass 2023) standing on a common substrate, with thickness, height, spacing and arrangement each set independently by the print, spaced close enough that neighbours touch when they lean together.

Function. Reports airflow, water flow, raised features (braille) and debris on the sensed surface. For the cleaning gripper it says whether the brushing pad is touching, which way the flow or drag load is, and when the bristles have picked up enough debris to change the carpet's contact pattern.

Mechanism. Sensing is by inter-cilium contact: when a pair of neighbouring bristles is deflected into contact the array behaves as an on/off switch instead of a graded deflection readout, which the authors credit with higher sensitivity and less ambiguity in detection. Because the trip point is a geometric gap, the trigger threshold is programmed at slicing time through bristle height, thickness and spacing, and stiff (robust) bristles can be used with a soft, easily tripped gap. Immotile biological cilia work the same way, reporting shear stress rather than pumping fluid (Islam 2022).

Scale: organism 0.006 to 0.075 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- High-aspect-ratio polycaprolactone/graphene cilia arrays, conductive mechanosensor carpets; described only as 3D-printed in the abstract I read, process not stated - Glass 2023

References:
- 3D-Printed Artificial Cilia Arrays: A Versatile Tool for Customizable Mechanosensing (2023), doi:10.1002/advs.202303164
- Microscopic artificial cilia - a review (2022), doi:10.1039/d1lc01168e
- Tailoring Flexible Arrays for Artificial Cilia Actuators (2021), doi:10.1002/aisy.202000225

Notes. Overlaps pad_bristle for the bristle geometry and pad_pocket (Hall taxel pocket) for the sensing intent; the new idea is that contact between two neighbouring printed bristles, not a deflection measurement, is the signal - cheap to wire (two bristles, one circuit) and threshold set by spacing. Evidence is thin: I only have the Glass 2023 abstract, no full text, so no measured sensitivity, trip force, resistance, bristle height or spacing values exist in what I read, and the abstract does not say FDM or name a filament (polycaprolactone is extrudable as filament, but that would be inference, which the brief forbids - so fdm_evidence is empty and the print is logged under other_print_evidence with the process called unstated). bio_scale_mm 0.006-0.075 mm is borrowed from the sensory-cilia model (natural cilia lengths tabulated in Peerlinck 2023 SI, rabbit 6 um to Mytilus 75 um) because the device paper reports no size; state this if the card is ever promoted. Zhang 2021 review (abstract only) supports the framing: cilia-structured arrays of flexible polymers that move, sense and transport, aimed at digital microfluidics and wearable sensors. Confidence 0.3 reflects the missing conductive-filament path and the sub-0.1 mm trip gap.
