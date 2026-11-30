---
id: blk_in_situ_printed_strain_sensing_line
name: In-situ printed strain sensing line
organism: Vertebrata proprioceptive endings running with a tendon or muscle fibre
  (my analogue; the source names no organism)
structure: A conductive carbon-black-filled TPU line 0.6 mm wide and 0.3 mm thick
  printed directly along the back of a soft TPU tentacle in the same FDM job, so the
  sensor is part of the limb skin rather than a bonded-on chip.
function: Its resistance rises as the limb stretches, so the controller learns how
  far the fingers have opened, whether the held object is small or large, and when
  an obstacle stops a tentacle from opening.
mechanism: Stretching pulls the conductive filler network apart, so relative resistance
  tracks strain with good linearity up to about 30 percent, which covers the deformation
  range of the tentacle. The sensitivity depends on the Shore hardness of the body
  TPU the line is printed onto, so material choice and sensing gain are coupled and
  cannot be picked separately, and both mechanical and electrical relaxation have
  to be allowed for at higher strain.
bio_scale_mm:
- 0.6
- 100.0
print_scale_mm:
- 10.0
- 130.0
fdm_evidence:
- Multi-material FDM soft gripper tentacles with in-situ printed strain sensing elements,
  TPU bodies (FilaFlex 70A, 82A, 95A, NinjaFlex, FiberFlex 40D, Yousu 98A) with conductive
  TPU (Eel), Georgopoulou et al. 2021
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: Sensing line width
  min: 0.6
  max: 0.6
  unit: mm
  note: Georgopoulou et al. 2021
- name: Sensing line thickness
  min: 0.3
  max: 0.3
  unit: mm
  note: measured after printing; die swell from a 0.2 mm layer height
- name: Sensing line length
  min: 100
  max: 130
  unit: mm
  note: 100 mm on the gripper tentacle, 130 mm on the test strip
- name: Substrate strip
  min: 10
  max: 130
  unit: mm
  note: 130 x 10 x 0.3 mm test coupon carrying the line
- name: Nozzle temperature
  min: 220
  max: 235
  unit: degC
  note: under-extrusion below 230, over-extrusion and stringing above
- name: Print speed
  min: 0
  max: 15
  unit: mm/s
  note: faster than 15 mm/s degrades the soft print
- name: Extrusion multiplier
  min: 1.7
  max: 1.7
  unit: '-'
  note: high because of the elastic filament; bed 45 degC, infill angle 90 deg, no
    retraction
- name: Linear strain range
  min: 0
  max: 30
  unit: '% strain'
  note: sufficient for the tentacle deformation; sensitivity scales with body Shore
    hardness
references:
- doi: 10.3389/frobt.2021.615991
  arxiv: null
  title: Fabrication of a Soft Robotic Gripper With Integrated Strain Sensing Elements
    Using Multi-Material Additive Manufacturing
  year: 2021
  resolved: true
- doi: 10.3390/machines12120887
  arxiv: null
  title: 'Soft Grippers in Robotics: Progress of Last 10 Years'
  year: 2024
  resolved: true
tags:
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: Overlaps blk_self_sensing_monolithic_flexure_finger, blk_sensorised_soft_fingertip_dome
  and the Golgi-tendon-organ cards; the new content is a full printable parameter
  set (line cross-section, temperatures, speed, extrusion multiplier) and the coupling
  between body durometer and sensor gain. Requires a two-nozzle machine plus a conductive
  filament, which is why confidence sits lower than the structural cards; the sensing
  line itself does not actuate anything, so the actuation list carries the tendon/servo
  drive of the host gripper plus passive. Warping above the 30th layer and the need
  for bed glue on tall tentacles are practical risks for our taller bricks. The proprioceptor
  framing is mine, not the paper's. bio_scale_mm is a proxy from the printed element
  (no organism size reported).
provenance:
  query: servo-actuated soft robotic gripper TPU printed
  seed: v045
  source: openalex
  worker: v045
  batch: 2
---

# In-situ printed strain sensing line

Organism: Vertebrata proprioceptive endings running with a tendon or muscle fibre (my analogue; the source names no organism).

Structure. A conductive carbon-black-filled TPU line 0.6 mm wide and 0.3 mm thick printed directly along the back of a soft TPU tentacle in the same FDM job, so the sensor is part of the limb skin rather than a bonded-on chip.

Function. Its resistance rises as the limb stretches, so the controller learns how far the fingers have opened, whether the held object is small or large, and when an obstacle stops a tentacle from opening.

Mechanism. Stretching pulls the conductive filler network apart, so relative resistance tracks strain with good linearity up to about 30 percent, which covers the deformation range of the tentacle. The sensitivity depends on the Shore hardness of the body TPU the line is printed onto, so material choice and sensing gain are coupled and cannot be picked separately, and both mechanical and electrical relaxation have to be allowed for at higher strain.

Scale: organism 0.6 to 100 mm; proposed brick 10 to 130 mm.

FDM evidence:
- Multi-material FDM soft gripper tentacles with in-situ printed strain sensing elements, TPU bodies (FilaFlex 70A, 82A, 95A, NinjaFlex, FiberFlex 40D, Yousu 98A) with conductive TPU (Eel), Georgopoulou et al. 2021

References:
- Fabrication of a Soft Robotic Gripper With Integrated Strain Sensing Elements Using Multi-Material Additive Manufacturing (2021), doi:10.3389/frobt.2021.615991
- Soft Grippers in Robotics: Progress of Last 10 Years (2024), doi:10.3390/machines12120887

Notes. Overlaps blk_self_sensing_monolithic_flexure_finger, blk_sensorised_soft_fingertip_dome and the Golgi-tendon-organ cards; the new content is a full printable parameter set (line cross-section, temperatures, speed, extrusion multiplier) and the coupling between body durometer and sensor gain. Requires a two-nozzle machine plus a conductive filament, which is why confidence sits lower than the structural cards; the sensing line itself does not actuate anything, so the actuation list carries the tendon/servo drive of the host gripper plus passive. Warping above the 30th layer and the need for bed glue on tall tentacles are practical risks for our taller bricks. The proprioceptor framing is mine, not the paper's. bio_scale_mm is a proxy from the printed element (no organism size reported).
