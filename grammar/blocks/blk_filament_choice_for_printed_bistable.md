---
id: blk_filament_choice_for_printed_bistable
name: Filament choice for printed bistable switch
organism: none (engineered compliant bistable switch from the BYU open-source compliant-mechanism
  set)
structure: A planar compliant bistable switch printed from five filaments (PLA, PLA+,
  PETG, ABS, TPU) at 0.2 mm layer height and 30 percent infill, five samples per filament,
  alongside an ortho-planar spring and a cross-axis flexural pivot.
function: 'Engineered: a latching switch with two stable positions, used here to rank
  filaments for home-printed compliant mechanisms by cycle life.'
mechanism: The switch's flexures store energy and snap the shuttle between two stable
  positions. Cycled by hand to failure, PETG lasted 210 to 321 cycles, ABS 48 to 73,
  PLA+ 12 to 41 and PLA 5 to 21; TPU showed no bistable snap at all.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence:
- Compliant bistable switches printed from PLA, PLA+, PETG, ABS and TPU filament,
  0.2 mm layers, 30 percent infill, cycle life to failure measured, Raeed 2024
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: cycles_to_failure_petg
  min: 210
  max: 321
  unit: count
  note: measured, five samples
- name: cycles_to_failure_pla
  min: 5
  max: 21
  unit: count
  note: measured, five samples
- name: cycles_to_failure_abs
  min: 48
  max: 73
  unit: count
  note: measured
- name: layer_height_mm
  min: 0.2
  max: 0.2
  unit: mm
  note: print setting
- name: infill_pct
  min: 30
  max: 30
  unit: '%'
  note: print setting
references:
- doi: 10.30574/ijsra.2024.13.2.2230
  arxiv: null
  title: 'Effectiveness of different 3D printing filaments in fabricating compliant
    mechanisms: Mechanical properties, durability, recyclability, and cost'
  year: 2024
  resolved: true
tags:
- lock
- stiffen
confidence: 0.75
status: merged
restricted: false
notes: 'Opus escalation card for seed s014 (worker output failed the schema twice:
  an empty-string key in a card), from the abstract and full text 00 (Table 1). Directly
  answers the snap-ribbon gap''s material question: a printed PETG snap survives about
  ten times as many cycles as PLA, and TPU 95A does not snap in this geometry. No
  snap force was measured (the switch was cycled by hand). Overlaps tip_bistable and
  wrist_cross_flexure (the cross-axis pivot is in the same paper). No embedded instructions
  found.'
provenance:
  query: bistable compliant mechanism 3D printed PLA
  seed: s014
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Filament choice for printed bistable switch

Organism: none (engineered compliant bistable switch from the BYU open-source compliant-mechanism set).

Structure. A planar compliant bistable switch printed from five filaments (PLA, PLA+, PETG, ABS, TPU) at 0.2 mm layer height and 30 percent infill, five samples per filament, alongside an ortho-planar spring and a cross-axis flexural pivot.

Function. Engineered: a latching switch with two stable positions, used here to rank filaments for home-printed compliant mechanisms by cycle life.

Mechanism. The switch's flexures store energy and snap the shuttle between two stable positions. Cycled by hand to failure, PETG lasted 210 to 321 cycles, ABS 48 to 73, PLA+ 12 to 41 and PLA 5 to 21; TPU showed no bistable snap at all.

Scale: organism 20 to 80 mm; proposed brick 20 to 80 mm.

FDM evidence:
- Compliant bistable switches printed from PLA, PLA+, PETG, ABS and TPU filament, 0.2 mm layers, 30 percent infill, cycle life to failure measured, Raeed 2024

References:
- Effectiveness of different 3D printing filaments in fabricating compliant mechanisms: Mechanical properties, durability, recyclability, and cost (2024), doi:10.30574/ijsra.2024.13.2.2230

Notes. Opus escalation card for seed s014 (worker output failed the schema twice: an empty-string key in a card), from the abstract and full text 00 (Table 1). Directly answers the snap-ribbon gap's material question: a printed PETG snap survives about ten times as many cycles as PLA, and TPU 95A does not snap in this geometry. No snap force was measured (the switch was cycled by hand). Overlaps tip_bistable and wrist_cross_flexure (the cross-axis pivot is in the same paper). No embedded instructions found.
