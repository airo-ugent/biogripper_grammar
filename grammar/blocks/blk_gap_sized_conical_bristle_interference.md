---
id: blk_gap_sized_conical_bristle_interference
name: Gap-sized conical bristle interference brush
organism: Homo sapiens (interproximal embrasure between adjacent teeth, the concave
  cavity cleaned)
structure: A cylindrical-to-conical bristle field whose overall diameter is a size
  step larger than the gap it is pushed through, so the bristle wall bends on entry.
  The teeth-side geometry is a concave embrasure 0.7-1.2 mm wide between crown surfaces.
function: Removes plaque biofilm from the two flanking concave surfaces of a gap that
  a flat bristle face cannot load. Most of the work happens in the first few passes,
  so the cleaning action is set by the entry fit, not by stroke count.
mechanism: 'Interference fit: an oversize cone converts axial push into radial wall
  pressure, so bristle tips press both sides of the channel while the body deflects
  elastically. An undersize head leaves the wall unloaded and efficacy falls (49.8%
  versus 86.4% in the two models), and past about the 5th stroke the plateau is reached,
  so extra motion only adds wear. Sizing the brush to the gap is therefore the single
  tuning knob.'
bio_scale_mm:
- 0.7
- 1.5
print_scale_mm:
- 10.0
- 40.0
fdm_evidence:
- bristle-like hair filaments printed on an FDM machine in PLA, conductive filament
  and iron-loaded ferromagnetic filament, printability validated per filament; this
  gap-fitted cone itself was not printed - Kamata 2023
other_print_evidence:
- 'printed substrate only, not the brush: crown and embrasure models drawn in dental
  CAD and made on a 3D printer, process unstated - Kim 2022'
actuation:
- passive
- host_jaw
parameters:
- name: bristle cone outer diameter
  min: 0.6
  max: 1.5
  unit: mm
  note: the six interdental brush sizes tested on the printed embrasure models (Kim
    2022)
- name: gap width to clean
  min: 0.7
  max: 1.2
  unit: mm
  note: the two embrasure sizes modelled and printed (Kim 2022)
- name: diameter oversizing ratio
  min: 1.25
  max: 1.71
  unit: x gap width
  note: 'derived from the reported optima: 1.2 mm brush in a 0.7 mm gap, 1.5 mm brush
    in a 1.2 mm gap (Kim 2022)'
- name: normal load during a stroke
  min: 1.96
  max: 3.43
  unit: N
  note: 200 g load (Oliveira 2025) to 350 g load (Rojas-Rueda 2025) on simulated brushing
    rigs
- name: strokes to plateau
  min: 5
  max: 9
  unit: cycles
  note: cleaning plateaued after the 5th cycle and peaked at the 9th (Kim 2022)
- name: stroke rate
  min: 60
  max: 60
  unit: reciprocal strokes per min
  note: brushing-machine setting (Oliveira 2025)
- name: cleaned area fraction
  min: 49.8
  max: 86.4
  unit: '% of surface'
  note: efficacy span over both models after 9 cycles at the matched brush size (Kim
    2022)
references:
- doi: 10.1186/s12903-022-02451-4
  arxiv: null
  title: Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed
    model base
  year: 2022
  resolved: true
- doi: 10.1145/3586182.3615823
  arxiv: null
  title: Conductive, Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive
    Objects
  year: 2023
  resolved: true
- doi: 10.1038/s41598-025-21212-1
  arxiv: null
  title: Effect of prolonged brushing with different agents on surface characteristics
    of conventional and 3D-printed denture resins
  year: 2025
  resolved: true
tags:
- brush
- clean
- reach
- conform
- wipe
confidence: 0.75
status: merged
restricted: false
notes: 'Overlaps the pad_bristle tip template and blk_diameter_graded_bristle_sets_steer_by
  (both use bristle diameter as the tuning knob) and blk_tapered_rooted_hair_bristle_array
  / blk_long_span_bridged_brush_tuft (rooted and bridged tufts). New here: a measured
  interference-fit sizing rule (oversize 1.25-1.71x the gap) and the stroke-count
  plateau at 5 cycles, which is a motion-budget number for wiping routines. print_scale_mm
  is my choice, not a source''s: no printed version of this brush exists in the seed,
  so I scaled the 0.7-1.5 mm unit up to a fingertip brush cone a cleaning gripper
  would need for corners and joints, keeping the oversizing ratio as the invariant.
  Doubt: the Kim 2022 diameters are commercial conical interdental brushes, and the
  paper prints the model, not the brush, so the bristle-field mechanics is transferred
  from a non-printed device.'
provenance:
  query: 3D printed brush bristles
  seed: p017
  source: openalex
  worker: p017
  batch: 3
---

# Gap-sized conical bristle interference brush

Organism: Homo sapiens (interproximal embrasure between adjacent teeth, the concave cavity cleaned).

Structure. A cylindrical-to-conical bristle field whose overall diameter is a size step larger than the gap it is pushed through, so the bristle wall bends on entry. The teeth-side geometry is a concave embrasure 0.7-1.2 mm wide between crown surfaces.

Function. Removes plaque biofilm from the two flanking concave surfaces of a gap that a flat bristle face cannot load. Most of the work happens in the first few passes, so the cleaning action is set by the entry fit, not by stroke count.

Mechanism. Interference fit: an oversize cone converts axial push into radial wall pressure, so bristle tips press both sides of the channel while the body deflects elastically. An undersize head leaves the wall unloaded and efficacy falls (49.8% versus 86.4% in the two models), and past about the 5th stroke the plateau is reached, so extra motion only adds wear. Sizing the brush to the gap is therefore the single tuning knob.

Scale: organism 0.7 to 1.5 mm; proposed brick 10 to 40 mm.

FDM evidence:
- bristle-like hair filaments printed on an FDM machine in PLA, conductive filament and iron-loaded ferromagnetic filament, printability validated per filament; this gap-fitted cone itself was not printed - Kamata 2023

Other print evidence (not FDM):
- printed substrate only, not the brush: crown and embrasure models drawn in dental CAD and made on a 3D printer, process unstated - Kim 2022

References:
- Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed model base (2022), doi:10.1186/s12903-022-02451-4
- Conductive, Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects (2023), doi:10.1145/3586182.3615823
- Effect of prolonged brushing with different agents on surface characteristics of conventional and 3D-printed denture resins (2025), doi:10.1038/s41598-025-21212-1

Notes. Overlaps the pad_bristle tip template and blk_diameter_graded_bristle_sets_steer_by (both use bristle diameter as the tuning knob) and blk_tapered_rooted_hair_bristle_array / blk_long_span_bridged_brush_tuft (rooted and bridged tufts). New here: a measured interference-fit sizing rule (oversize 1.25-1.71x the gap) and the stroke-count plateau at 5 cycles, which is a motion-budget number for wiping routines. print_scale_mm is my choice, not a source's: no printed version of this brush exists in the seed, so I scaled the 0.7-1.5 mm unit up to a fingertip brush cone a cleaning gripper would need for corners and joints, keeping the oversizing ratio as the invariant. Doubt: the Kim 2022 diameters are commercial conical interdental brushes, and the paper prints the model, not the brush, so the bristle-field mechanics is transferred from a non-printed device.
