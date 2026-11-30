---
id: blk_infill_tuned_printed_vertebral_body
name: Infill-tuned printed vertebral body analogue
organism: 'Homo sapiens (L5 lumbar vertebra: cortical shell over cancellous interior)'
structure: A one-to-one printed L5 vertebral body with its two pedicles, whose dense
  outer cortical layer is set by the number of printed shells and whose spongy cancellous
  interior is set by infill density and infill pattern.
function: Provides a repeatable bone substitute of chosen mineral density, so screw
  insertion and holding can be tested without cadaver variability. For a gripper it
  shows how one filament can span a stiffness range by print settings alone.
mechanism: Stiffness and pull-out strength scale roughly linearly with infill density
  inside a fixed material, so the interior porosity carries the load of the trabecular
  bone while the shell count carries the cortical layer. Infill pattern and build
  direction change insertion torque and pull-out strongly but stiffness little, which
  is the anisotropy a printed brick must design around rather than hide.
bio_scale_mm:
- 45.0
- 65.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Seventy-three anatomically identical L5 vertebral body models (146 pedicles) printed
  in ABS, PLA and nylon with varied material, shell count, infill density, infill
  pattern and print orientation; the abstract says 'printed' and uses shell and infill
  vocabulary but never names the process, so fused filament is not admissible (Bohl
  et al. 2019)
actuation:
- passive
parameters:
- name: infill density
  min: 25
  max: 35
  unit: '%'
  note: the ABS range the paper tested; positive linear association with pull-out
    and stiffness, and with insertion torque
- name: shell count (cortical thickness)
  min: null
  max: null
  unit: shells
  note: used as the cortical-thickness control; number of shells not given in the
    abstract
- name: infill pattern
  min: null
  max: null
  unit: null
  note: significant for insertion torque (p = 0.002) and pull-out (p = 0.03), not
    for stiffness (p = 0.23); pattern names not given
- name: print orientation
  min: null
  max: null
  unit: null
  note: significant for all three outcomes (p < 0.001, p < 0.001, p = 0.002); the
    biggest single lever after material
- name: fastener diameter
  min: 6.5
  max: 6.5
  unit: mm
  note: single-threaded pedicle screw held constant across models
- name: fastener length
  min: 40.0
  max: 40.0
  unit: mm
  note: held constant
- name: thread pitch
  min: 2.6
  max: 2.6
  unit: mm
  note: held constant
references:
- doi: 10.7759/cureus.3893
  arxiv: null
  title: Biomechanical Testing of a 3D-printed L5 Vertebral Body Model
  year: 2019
  resolved: true
tags:
- conform
- stiffen
- grasp
confidence: 0.65
status: verified
restricted: false
notes: 'OUTSIDE THIS SEED''S CLASS (bristles/hooks/scrapers): a print-parameter card
  for the ''TPU and PETG compliant elements'' class. Overlaps blk_infill_graded_tpu_friction_face
  and blk_body_mass_scaled_plantar_pad_depth; unlike those it reports measured outcomes
  (stiffness, axial pull-out, insertion torque) against each print setting and separates
  the settings that scale stiffness (density, material) from those that only scale
  directional holding (pattern, orientation) - exactly the map a graded-compliance
  fingertip template needs. fdm_evidence EMPTY under the seed rule: the abstract says
  only ''printed'', ''number of shells'' and ''in-fill pattern'' without naming FDM
  or filament, so I filed it under other_print_evidence and flagged the inference
  instead of making it. bio_scale_mm is my own estimate of an adult L5 body (the paper
  says the models are anatomically identical to the dry-bone specimen geometry but
  the abstract quotes no dimension); print_scale_mm [15,60] is the pad-or-segment
  brick I would apply the recipe to.'
provenance:
  query: spine gripper 3D printed
  seed: p018
  source: openalex
  worker: p018
  batch: 3
---

# Infill-tuned printed vertebral body analogue

Organism: Homo sapiens (L5 lumbar vertebra: cortical shell over cancellous interior).

Structure. A one-to-one printed L5 vertebral body with its two pedicles, whose dense outer cortical layer is set by the number of printed shells and whose spongy cancellous interior is set by infill density and infill pattern.

Function. Provides a repeatable bone substitute of chosen mineral density, so screw insertion and holding can be tested without cadaver variability. For a gripper it shows how one filament can span a stiffness range by print settings alone.

Mechanism. Stiffness and pull-out strength scale roughly linearly with infill density inside a fixed material, so the interior porosity carries the load of the trabecular bone while the shell count carries the cortical layer. Infill pattern and build direction change insertion torque and pull-out strongly but stiffness little, which is the anisotropy a printed brick must design around rather than hide.

Scale: organism 45 to 65 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- Seventy-three anatomically identical L5 vertebral body models (146 pedicles) printed in ABS, PLA and nylon with varied material, shell count, infill density, infill pattern and print orientation; the abstract says 'printed' and uses shell and infill vocabulary but never names the process, so fused filament is not admissible (Bohl et al. 2019)

References:
- Biomechanical Testing of a 3D-printed L5 Vertebral Body Model (2019), doi:10.7759/cureus.3893

Notes. OUTSIDE THIS SEED'S CLASS (bristles/hooks/scrapers): a print-parameter card for the 'TPU and PETG compliant elements' class. Overlaps blk_infill_graded_tpu_friction_face and blk_body_mass_scaled_plantar_pad_depth; unlike those it reports measured outcomes (stiffness, axial pull-out, insertion torque) against each print setting and separates the settings that scale stiffness (density, material) from those that only scale directional holding (pattern, orientation) - exactly the map a graded-compliance fingertip template needs. fdm_evidence EMPTY under the seed rule: the abstract says only 'printed', 'number of shells' and 'in-fill pattern' without naming FDM or filament, so I filed it under other_print_evidence and flagged the inference instead of making it. bio_scale_mm is my own estimate of an adult L5 body (the paper says the models are anatomically identical to the dry-bone specimen geometry but the abstract quotes no dimension); print_scale_mm [15,60] is the pad-or-segment brick I would apply the recipe to.
