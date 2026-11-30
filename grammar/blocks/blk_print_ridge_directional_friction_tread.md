---
id: blk_print_ridge_directional_friction_tread
name: Print-ridge directional friction tread
organism: 'None in the sources (FFF texture control); functional analogue: primate
  fingertip friction ridges and the overlapping ridge of a snake''s ventral scale'
structure: 'Grip relief that is a by-product of the deposition path: staircase layer
  ridges and raster lines whose pitch, crest height and in-plane direction follow
  layer height, raster angle and build orientation, and which can be partly erased
  afterwards by solvent vapour.'
function: Makes one printed pad grip harder across its ridges than along them, and
  lets a builder dial the same brick from grippy to slippery by changing print direction
  or by a post-print smoothing step, which matters when a finger must both hold and
  slide over a curved surface.
mechanism: Normal load is carried on ridge crests, so crest pitch and crest radius
  set the real contact area, while the grooves between them act as channels that shed
  water, foam and detached soil from under a wet pad. Ridge direction is chosen at
  print time, so the tread can be aligned with the wipe stroke for slip or across
  it for grip, and because the raster direction also sets part strength the same choice
  biases local stiffness.
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence:
- PLA tensile specimens printed by fused filament fabrication, surface roughness reported
  as significantly controlled by layer thickness and raster angle, Gajjar 2024
- Fused-filament-printed sacrificial investment-casting patterns (hip implant benchmark),
  roughness mapped over build angle, layer thickness and infill, filament material
  not named, Mukhangaliyeva 2023
- Nylon with continuous Kevlar / fibreglass / HSHT-fibreglass reinforcement printed
  by dual-extrusion fused filament fabrication, least surface roughness 1.43 micrometres
  at chosen infill pattern and fibre angle, Kaushik 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: layer height (ridge pitch)
  min: 0.1
  max: 0.4
  unit: mm
  note: coarsest layers give the tallest ridge; from Gajjar 2024 and Mukhangaliyeva
    2023
- name: raster angle to wipe stroke
  min: 0
  max: 90
  unit: deg
  note: 0-90 span used by Gajjar 2024, who also report a 40 percent strength change
    across it
- name: build angle
  min: 0
  max: 90
  unit: deg
  note: most significant roughness factor in Mukhangaliyeva 2023; 0 deg minimises
    relief, so steep faces maximise it
- name: infill density
  min: 50
  max: 100
  unit: '%'
  note: 50 percent favoured dimensional accuracy, 100 percent favoured roughness,
    Mukhangaliyeva 2023
- name: achievable surface roughness
  min: 1.43
  max: null
  unit: um Ra
  note: best value in this hit set (Kaushik 2023); no upper bound reported
- name: nozzle temperature
  min: 200
  max: 220
  unit: degC
  note: Gajjar 2024; higher temperature improves interlayer bonding and finish
- name: extrusion speed
  min: 40
  max: 60
  unit: mm/s
  note: lower feed improved bonding and finish, Gajjar 2024
- name: vapour-smoothing exposure
  min: null
  max: null
  unit: min
  note: Lavecchia 2021 smooths FFF PLA with ethyl acetate vapour over a 2^3 factorial;
    levels not in the abstract
references:
- doi: 10.1007/s40964-024-00704-y
  arxiv: null
  title: Effects of key process parameters on tensile properties and interlayer bonding
    behavior of 3D printed PLA using fused filament fabrication
  year: 2024
  resolved: true
- doi: 10.1109/icmae59650.2023.10424531
  arxiv: null
  title: Optimization of Dimensional Accuracy and Surface Roughness of Fused Filament
    Fabrication Printed Hip Implants
  year: 2023
  resolved: true
- doi: 10.4271/05-17-01-0001
  arxiv: null
  title: 'Optimization of Dual Extrusion Fused Filament Fabrication Process Parameters
    for 3D Printed Nylon-Reinforced Composites: Pathway to Mobile and Transportation
    Revolution'
  year: 2023
  resolved: true
- doi: 10.1007/s40964-021-00213-2
  arxiv: null
  title: Chemical vapor treatment to improve surface finish of 3D printed polylactic
    acid (PLA) parts realized by fused filament fabrication
  year: 2021
  resolved: true
- doi: 10.1007/s40430-025-05579-w
  arxiv: null
  title: 'Influence of process parameters on mechanical properties and surface roughness
    in fused filament fabrication: a comprehensive review'
  year: 2025
  resolved: true
tags:
- grasp
- wipe
- adhere
- clean
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: this is the process-side twin of blk_print_layer_ridge_friction_and_sealing,
  and touches blk_fingertip_friction_ridge_grip_skin, blk_primate_friction_ridge_moisture_pad,
  blk_snake_scale, blk_infill_graded_tpu_friction_face and blk_two_sided_gripper_finger_friction_facing.
  What it adds is quantitative: a published ranking (build angle first, layer thickness
  second) plus the raster-angle strength anisotropy and a measured Ra floor, and the
  fact that the texture is reversible by solvent vapour, so a brick template can carry
  a grip-budget spec. Caveat: none of these papers prints a gripper pad or measures
  friction between a printed pad and a surface; they measure roughness and mechanics,
  so the tread-to-friction step is inference. The 0.1 mm optimum nozzle temperature
  printed as ''21 degC'' in the Mukhangaliyeva abstract is an obvious typo and I did
  not use it. bio_scale_mm [8,25] is the friction-ridge bearing pad of the analogue
  and is general knowledge, not source-reported; print_scale_mm [20,80] spans a fingertip
  tile to a full finger facing. Full texts 03.txt and 07.txt are missing from the
  worktree, so the Lavecchia and Gajjar entries rest on abstracts.'
provenance:
  query: fused filament printed micropillar friction surface
  seed: g010
  source: s2
  worker: g010
  batch: 3
---

# Print-ridge directional friction tread

Organism: None in the sources (FFF texture control); functional analogue: primate fingertip friction ridges and the overlapping ridge of a snake's ventral scale.

Structure. Grip relief that is a by-product of the deposition path: staircase layer ridges and raster lines whose pitch, crest height and in-plane direction follow layer height, raster angle and build orientation, and which can be partly erased afterwards by solvent vapour.

Function. Makes one printed pad grip harder across its ridges than along them, and lets a builder dial the same brick from grippy to slippery by changing print direction or by a post-print smoothing step, which matters when a finger must both hold and slide over a curved surface.

Mechanism. Normal load is carried on ridge crests, so crest pitch and crest radius set the real contact area, while the grooves between them act as channels that shed water, foam and detached soil from under a wet pad. Ridge direction is chosen at print time, so the tread can be aligned with the wipe stroke for slip or across it for grip, and because the raster direction also sets part strength the same choice biases local stiffness.

Scale: organism 8 to 25 mm; proposed brick 20 to 80 mm.

FDM evidence:
- PLA tensile specimens printed by fused filament fabrication, surface roughness reported as significantly controlled by layer thickness and raster angle, Gajjar 2024
- Fused-filament-printed sacrificial investment-casting patterns (hip implant benchmark), roughness mapped over build angle, layer thickness and infill, filament material not named, Mukhangaliyeva 2023
- Nylon with continuous Kevlar / fibreglass / HSHT-fibreglass reinforcement printed by dual-extrusion fused filament fabrication, least surface roughness 1.43 micrometres at chosen infill pattern and fibre angle, Kaushik 2023

References:
- Effects of key process parameters on tensile properties and interlayer bonding behavior of 3D printed PLA using fused filament fabrication (2024), doi:10.1007/s40964-024-00704-y
- Optimization of Dimensional Accuracy and Surface Roughness of Fused Filament Fabrication Printed Hip Implants (2023), doi:10.1109/icmae59650.2023.10424531
- Optimization of Dual Extrusion Fused Filament Fabrication Process Parameters for 3D Printed Nylon-Reinforced Composites: Pathway to Mobile and Transportation Revolution (2023), doi:10.4271/05-17-01-0001
- Chemical vapor treatment to improve surface finish of 3D printed polylactic acid (PLA) parts realized by fused filament fabrication (2021), doi:10.1007/s40964-021-00213-2
- Influence of process parameters on mechanical properties and surface roughness in fused filament fabrication: a comprehensive review (2025), doi:10.1007/s40430-025-05579-w

Notes. Overlap: this is the process-side twin of blk_print_layer_ridge_friction_and_sealing, and touches blk_fingertip_friction_ridge_grip_skin, blk_primate_friction_ridge_moisture_pad, blk_snake_scale, blk_infill_graded_tpu_friction_face and blk_two_sided_gripper_finger_friction_facing. What it adds is quantitative: a published ranking (build angle first, layer thickness second) plus the raster-angle strength anisotropy and a measured Ra floor, and the fact that the texture is reversible by solvent vapour, so a brick template can carry a grip-budget spec. Caveat: none of these papers prints a gripper pad or measures friction between a printed pad and a surface; they measure roughness and mechanics, so the tread-to-friction step is inference. The 0.1 mm optimum nozzle temperature printed as '21 degC' in the Mukhangaliyeva abstract is an obvious typo and I did not use it. bio_scale_mm [8,25] is the friction-ridge bearing pad of the analogue and is general knowledge, not source-reported; print_scale_mm [20,80] spans a fingertip tile to a full finger facing. Full texts 03.txt and 07.txt are missing from the worktree, so the Lavecchia and Gajjar entries rest on abstracts.
