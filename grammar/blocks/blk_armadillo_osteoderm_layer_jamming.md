---
id: blk_armadillo_osteoderm_layer_jamming
name: Armadillo osteoderm layer jamming
organism: Dasypus novemcinctus (nine-banded armadillo) flank armour
structure: Skin over the flanks is armoured by keratinous osteoderms laid as overlapping
  bands with flexible integument between them, so the panel is a stack of sliding
  plates rather than a shell. Printed versions are a compliant frame holding stacked
  friction layers (or a layered backbone) squeezed by a tendon or by vacuum, with
  connector blocks so segments stack into one arm.
function: The armour flexes for locomotion but locks solid when the animal rolls up
  or is loaded, resisting bending and crushing at the same time.
mechanism: 'While the layers are apart they shear freely; axial compression or a pressure
  difference presses the faces together, and friction plus the overlap geometry resists
  relative shear, so the stack bends as one beam and its stiffness rises non-linearly
  with the squeezing load. Measured on printed/cast robots: jammed axial stiffness
  exceeded unjammed for every material tested, with the largest gap 0.883 N/mm in
  Dragon Skin 30 (model-experiment error within 0.045 N/mm).'
bio_scale_mm:
- 50.0
- 150.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- 'SMoLBot-VS (IEEE RoboSoft 2024): 3D-printed soft backbone with a layered structure
  that becomes rigid under compression applied by a linear actuator in the module;
  filament/material not stated'
- 'Ouyang 2019: compliant segment structure, friction layers and connectors fabricated
  in lab with a 3D printer and a laser cutter; material not stated in the readable
  part'
- 'Ham et al. 2022: soft tendon-driven layer-jamming actuator compared across elastomer
  materials, Dragon Skin 30 giving the largest jammed-versus-unjammed axial stiffness
  gap; fabrication process not stated'
actuation:
- tendon
- vacuum
- passive
parameters:
- name: modules
  min: 2.0
  max: 3.0
  unit: null
  note: 'Ouyang: three stackable segments joined by a connector so arm length is set
    by adding modules; two-segment arm was tested'
- name: step_obstacle_mm
  min: 20.0
  max: 30.0
  unit: mm
  note: 'SMoLBot thresholds: 20 mm climbed in rigid mode, 30 mm in soft mode'
- name: gap_span_mm
  min: 55.0
  max: 105.0
  unit: mm
  note: 'SMoLBot: 105 mm gap bridged rigid, 55 mm soft'
- name: axial_stiffness_gap_N_per_mm
  min: 0.0
  max: 0.883
  unit: N/mm
  note: jammed minus unjammed, best of the tested elastomers (Dragon Skin 30)
- name: layer_plate_thk_mm
  min: null
  max: null
  unit: mm
  note: not reported; propose 0.6-1.2 mm printed plates so four to six layers fit
    a 2 mm stack
- name: vacuum_pressure_kPa
  min: null
  max: null
  unit: kPa
  note: Ouyang sweeps vacuum pressure for load capacity and stiffness ratio, but the
    values fall past the 20k-character truncation
references:
- doi: null
  arxiv: '1912.04473'
  title: Development of a Tendon Driven Variable Stiffness Continuum Robot with Layer
    Jamming
  year: 2019
  resolved: true
- doi: 10.1109/biorob52689.2022.9925341
  arxiv: null
  title: Development of soft variable stiffness actuator with tendon-driven layer
    jamming mechanism
  year: 2022
  resolved: true
- doi: 10.1109/robosoft60065.2024.10522033
  arxiv: null
  title: 'SMoLBot-VS: A Soft Modular Robot Capable of Modulating Backbone Stiffness'
  year: 2024
  resolved: true
tags:
- stiffen
- lock
- grasp
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'Heavy overlap, stated for the record: vertebra/intervertebral already do geometric
  interlocking armour, and jamming_string does contact jamming with beads; what this
  card adds is the flat stacked-friction-layer route driven by a compression tendon
  (no vacuum needed, per SMoLBot) plus the only quantitative printed numbers in this
  seed. Print scale chosen as a finger-sized stack (40-120 mm) from the source''s
  module-plus-connector architecture, not from the miniature SMoLBot body. Abstraction
  warning: none of the three sources names an armadillo or any organism; dermal-armour
  jamming is my mapping and the bio scale is general knowledge, not reported here.
  Caution for a wiping finger: soft mode climbed taller obstacles while rigid mode
  spanned longer gaps, so more stiffness is not monotonically better - the tradeoff
  is the useful result.'
provenance:
  query: variable stiffness mechanism tendon-driven soft robot
  seed: s043
  source: s2
  worker: s043
  batch: 1
---

# Armadillo osteoderm layer jamming

Organism: Dasypus novemcinctus (nine-banded armadillo) flank armour.

Structure. Skin over the flanks is armoured by keratinous osteoderms laid as overlapping bands with flexible integument between them, so the panel is a stack of sliding plates rather than a shell. Printed versions are a compliant frame holding stacked friction layers (or a layered backbone) squeezed by a tendon or by vacuum, with connector blocks so segments stack into one arm.

Function. The armour flexes for locomotion but locks solid when the animal rolls up or is loaded, resisting bending and crushing at the same time.

Mechanism. While the layers are apart they shear freely; axial compression or a pressure difference presses the faces together, and friction plus the overlap geometry resists relative shear, so the stack bends as one beam and its stiffness rises non-linearly with the squeezing load. Measured on printed/cast robots: jammed axial stiffness exceeded unjammed for every material tested, with the largest gap 0.883 N/mm in Dragon Skin 30 (model-experiment error within 0.045 N/mm).

Scale: organism 50 to 150 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- SMoLBot-VS (IEEE RoboSoft 2024): 3D-printed soft backbone with a layered structure that becomes rigid under compression applied by a linear actuator in the module; filament/material not stated
- Ouyang 2019: compliant segment structure, friction layers and connectors fabricated in lab with a 3D printer and a laser cutter; material not stated in the readable part
- Ham et al. 2022: soft tendon-driven layer-jamming actuator compared across elastomer materials, Dragon Skin 30 giving the largest jammed-versus-unjammed axial stiffness gap; fabrication process not stated

References:
- Development of a Tendon Driven Variable Stiffness Continuum Robot with Layer Jamming (2019), arXiv:1912.04473
- Development of soft variable stiffness actuator with tendon-driven layer jamming mechanism (2022), doi:10.1109/biorob52689.2022.9925341
- SMoLBot-VS: A Soft Modular Robot Capable of Modulating Backbone Stiffness (2024), doi:10.1109/robosoft60065.2024.10522033

Notes. Heavy overlap, stated for the record: vertebra/intervertebral already do geometric interlocking armour, and jamming_string does contact jamming with beads; what this card adds is the flat stacked-friction-layer route driven by a compression tendon (no vacuum needed, per SMoLBot) plus the only quantitative printed numbers in this seed. Print scale chosen as a finger-sized stack (40-120 mm) from the source's module-plus-connector architecture, not from the miniature SMoLBot body. Abstraction warning: none of the three sources names an armadillo or any organism; dermal-armour jamming is my mapping and the bio scale is general knowledge, not reported here. Caution for a wiping finger: soft mode climbed taller obstacles while rigid mode spanned longer gaps, so more stiffness is not monotonically better - the tradeoff is the useful result.
