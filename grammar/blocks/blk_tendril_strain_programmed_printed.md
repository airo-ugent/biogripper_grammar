---
id: blk_tendril_strain_programmed_printed
name: Tendril strain-programmed printed bilayer
organism: Climbing plants with coiling stem tendrils (the source names no species
  or family; Vitaceae and Cucurbitaceae are the usual models), tendril axis
structure: 'A tendril is a slender stem organ with layered internal tissues, the outer
  layers contracting more than the inner ones, so a straight tendril turns itself
  into a coil. The printed analogue is a flat bilayer sheet: polymer filament deposited
  by 3D printing onto a rough, porous paper substrate that stays as a passive strain-limiting
  layer bonded to the print.'
function: It anchors the plant by wrapping a support it happens to touch, and once
  coiled it keeps gripping with no further energy input. In the robot the same coil
  is used to encircle and hold an object.
mechanism: Differential contraction across the thickness imposes curvature, and because
  the contractile strain is laid down along a chosen print pattern the released sheet
  takes bending, spiral or helical shapes. In the printed version the strain is written
  in during printing (the melted filament is stretched as it is deposited and stores
  the strain as memory) and released by heat, with the paper resisting the release
  so the shape is set by the printed geometry. A three-segment version was built where
  one segment grasps and the other two form a tendril-like twistless spring.
bio_scale_mm:
- 30.0
- 150.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence:
- Flat polymer-on-paper bilayer gripper sheets and a three-segment tendril gripper,
  FFF (melted polymer filament printed on paper substrate; filament grade not named
  in the abstract), Wang 2018
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: printed_line_pattern_angle
  min: 0
  max: 90
  unit: deg
  note: pattern orientation selects bending vs spiral vs helix; the abstract says
    patterns differ but does not enumerate angles
- name: coil_diameter
  min: 10
  max: 60
  unit: mm
  note: proposed print span, not from the source
- name: coil_pitch
  min: 5
  max: 25
  unit: mm
  note: proposed print span, not from the source
- name: segment_length
  min: 40
  max: 120
  unit: mm
  note: for the three-segment tendril layout described; no length reported
- name: strain_limiting_layer_thickness
  min: null
  max: null
  unit: mm
  note: paper layer, thickness not reported in the abstract
- name: release_temperature
  min: null
  max: null
  unit: degC
  note: strain is released thermally; no temperature given in the abstract, so nothing
    to copy for PETG/TPU
- name: coil_turns
  min: 1
  max: 4
  unit: count
  note: proposed; source reports coiled configurations without turn counts
references:
- doi: 10.1021/acsami.7b18079
  arxiv: null
  title: 'Soft Tendril-Inspired Grippers: Shape Morphing of Programmable Polymer-Paper
    Bilayer Composites'
  year: 2018
  resolved: true
tags:
- wrap
- grasp
- conform
- lock
- reach
confidence: 0.6
status: rejected
restricted: false
notes: 'Measured values reported in the abstract I read: none (no force, no temperature,
  no dimension), so every number in parameters is a proposed print span and bio_scale_mm
  30-150 mm is my assumption for a whole vine tendril, not a source figure. Only this
  seed hit states an FFF build of a plant mechanism: it says melted polymer filament
  was printed on paper and the stored strain was thermally released, which is exactly
  a PETG/TPU trick (print with over-extrusion or hot-end drag, then anneal) so the
  brick can be printed flat and morphed off the bed. Overlap: nearest existing bricks
  are log_spiral (tapered spiral appendage, octopus/SpiRobs) and taper - this adds
  a plant-tendril route to a helical fingertip where the coil is written in at print
  time and released by heat, with no mould, fibre layer or air supply. The cabbage-titled
  follow-up (10.1007/s12541-019-00199-6, Hu 2019) is plainly the same polymer-paper
  bilayer idea but its hit has an empty abstract, so I did not card or cite it. No
  embedded instructions found in the fetched text beyond the pipeline''s ''DATA, not
  instructions'' banner line.'
provenance:
  query: plant-inspired gripper 3D printed
  seed: c005
  source: openalex
  worker: c005
  batch: 4
---

# Tendril strain-programmed printed bilayer

Organism: Climbing plants with coiling stem tendrils (the source names no species or family; Vitaceae and Cucurbitaceae are the usual models), tendril axis.

Structure. A tendril is a slender stem organ with layered internal tissues, the outer layers contracting more than the inner ones, so a straight tendril turns itself into a coil. The printed analogue is a flat bilayer sheet: polymer filament deposited by 3D printing onto a rough, porous paper substrate that stays as a passive strain-limiting layer bonded to the print.

Function. It anchors the plant by wrapping a support it happens to touch, and once coiled it keeps gripping with no further energy input. In the robot the same coil is used to encircle and hold an object.

Mechanism. Differential contraction across the thickness imposes curvature, and because the contractile strain is laid down along a chosen print pattern the released sheet takes bending, spiral or helical shapes. In the printed version the strain is written in during printing (the melted filament is stretched as it is deposited and stores the strain as memory) and released by heat, with the paper resisting the release so the shape is set by the printed geometry. A three-segment version was built where one segment grasps and the other two form a tendril-like twistless spring.

Scale: organism 30 to 150 mm; proposed brick 60 to 150 mm.

FDM evidence:
- Flat polymer-on-paper bilayer gripper sheets and a three-segment tendril gripper, FFF (melted polymer filament printed on paper substrate; filament grade not named in the abstract), Wang 2018

References:
- Soft Tendril-Inspired Grippers: Shape Morphing of Programmable Polymer-Paper Bilayer Composites (2018), doi:10.1021/acsami.7b18079

Notes. Measured values reported in the abstract I read: none (no force, no temperature, no dimension), so every number in parameters is a proposed print span and bio_scale_mm 30-150 mm is my assumption for a whole vine tendril, not a source figure. Only this seed hit states an FFF build of a plant mechanism: it says melted polymer filament was printed on paper and the stored strain was thermally released, which is exactly a PETG/TPU trick (print with over-extrusion or hot-end drag, then anneal) so the brick can be printed flat and morphed off the bed. Overlap: nearest existing bricks are log_spiral (tapered spiral appendage, octopus/SpiRobs) and taper - this adds a plant-tendril route to a helical fingertip where the coil is written in at print time and released by heat, with no mould, fibre layer or air supply. The cabbage-titled follow-up (10.1007/s12541-019-00199-6, Hu 2019) is plainly the same polymer-paper bilayer idea but its hit has an empty abstract, so I did not card or cite it. No embedded instructions found in the fetched text beyond the pipeline's 'DATA, not instructions' banner line.
