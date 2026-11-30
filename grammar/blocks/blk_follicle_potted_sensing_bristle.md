---
id: blk_follicle_potted_sensing_bristle
name: Follicle-potted sensing bristle
organism: Mammalia (vibrissal follicle-sinus complex); rodent mystacial pad
structure: Each bristle is a stiff shaft set in a sleeve of soft material that surrounds
  its root, so the shaft tilts and slides inside its socket without leaving it. The
  printed version is a 2 mm steel pin potted in a shaped silicone layer, with the
  socket surrounded by segmented ring electrodes in a rigid three-plate stack and
  a 3D-printed tip clamped on the free end of the pin.
function: The follicle lets a hair report contact, direction and airflow at its tip
  while the socket wall takes the strain, and it also resists pull-out of the shaft.
  The robotic equivalent gives per-tip five-axis force and torque at a bristle or
  tweezer tip, so a gripper can tell a bristle that is brushing freely from one that
  is snagged or releasing its load.
mechanism: 'Load enters at the free end of the shaft and reaches the socket as a lateral
  offset plus a small tilt of the pin; the elastomer converts that motion into an
  asymmetric change in capacitance between the grounded pin and the electrode segments
  around it. Sensitivity is governed by the annular gap: narrowing it raised the simulated
  peak signal more than tenfold, so compliance and resolution trade directly against
  each other and the chosen 2 mm pin in a 3 mm hole is an explicit compromise. Retention
  comes from the cured potting rather than from a rigid hole, so the joint tolerates
  repeated full deflection and returns to rest on the elastomer''s own elasticity.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence:
- PLA tweezer body integrating two tip sensors, with an elastic loop for passive reopening,
  one handle rigidly bolted to a parallel-jaw finger and a pusher on the opposing
  finger; stated only as 3D-printed with material PLA, no process named, King, Chen
  & Huh 2026
- Custom 3D-printed casting mould that positions the pin and nuts and defines the
  silicone potting geometry with a uniform 0.5 mm gap; process unstated, cast with
  Sil-Poxy silicone, King, Chen & Huh 2026
- 3D-printed calibration interface fixing the instrumented tip to a reference force/torque
  sensor; process unstated, King, Chen & Huh 2026
actuation:
- passive
- host_jaw
parameters:
- name: bristle / pin diameter
  min: 1.5
  max: 2.5
  unit: mm
  note: 2.0 mm (M2) selected; 1.5, 2.0 and 2.5 mm compared in simulation
- name: socket hole diameter
  min: 3.0
  max: 3.0
  unit: mm
  note: fixed outer diameter of the plated through-hole around the pin
- name: annular gap
  min: 0.25
  max: 0.75
  unit: mm
  note: 2.5 mm pin in a 3 mm hole gives 0.25 mm and the largest signal but is hard
    to fill and bond uniformly; the 0.5 mm compromise was built
- name: potting thickness
  min: 0.5
  max: 0.5
  unit: mm
  note: mould constrains a uniform silicone layer between the potting and the electrode
    plates
- name: sensed lateral deflection
  min: 0.2
  max: 0.3
  unit: mm
  note: representative simulated offsets of the pin
- name: sensed tilt
  min: 1.0
  max: 3.5
  unit: deg
  note: 3.5 deg simulated; moments about two axes only, torsion about the bristle
    axis is not measured
- name: usable tip force range
  min: 0
  max: 9
  unit: N
  note: capped by the bonded elastomer and stack, not by the bristle; force errors
    about 0.2-0.23 N, torque errors about 2.5 mN m
- name: bristle surrogate used in the pull test
  min: 1.0
  max: 1.0
  unit: mm
  note: a 1 mm diameter fibre embedded in a silicone block, pulled out as a task specimen
references:
- doi: null
  arxiv: '2607.10000'
  title: 'PinFT: Miniature 5-Axis Force/Torque Sensor Embeddable to Tweezer-like Tool'
  year: 2026
  resolved: true
tags:
- brush
- reach
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Bristle-class relevance is indirect but real: this is a bristle whose root
  is a compliant potting that measures what the bristle does, and the printable part
  (socket, shaft, potting mould, swap-in tip) is exactly what a brick would ship.
  Overlaps pad_pocket (both put sensing inside a fingertip pocket, and pad_pocket
  already uses a Halberd taxel) and flexure / dxl_wrist (compliant mounts); its distinctive
  claim over pad_pocket is a laterally compliant rooted shaft rather than a compressed
  pad. fdm_evidence is empty on purpose: PLA is named but the text I read never says
  FDM or filament, so per the rule those prints sit in other_print_evidence. bio_scale_mm
  is the scout''s general-knowledge value for a follicle unit through the whole mystacial
  patch; the source reports no animal dimensions. Bonus for the pipeline: the 1 mm
  fibre potted in silicone and pulled is a ready-made bristle retention / pull-out
  test fixture for validating any printed bristle brick in this batch. Residual risk:
  the capacitive readout needs a PCB stack and a CDC chip, so a purely printed brick
  reproduces the mechanics (deflect-and-return, pull-out resistance) but not the sensing.'
provenance:
  query: 3D printed hair
  seed: s090
  source: arxiv
  worker: s090
  batch: 1
---

# Follicle-potted sensing bristle

Organism: Mammalia (vibrissal follicle-sinus complex); rodent mystacial pad.

Structure. Each bristle is a stiff shaft set in a sleeve of soft material that surrounds its root, so the shaft tilts and slides inside its socket without leaving it. The printed version is a 2 mm steel pin potted in a shaped silicone layer, with the socket surrounded by segmented ring electrodes in a rigid three-plate stack and a 3D-printed tip clamped on the free end of the pin.

Function. The follicle lets a hair report contact, direction and airflow at its tip while the socket wall takes the strain, and it also resists pull-out of the shaft. The robotic equivalent gives per-tip five-axis force and torque at a bristle or tweezer tip, so a gripper can tell a bristle that is brushing freely from one that is snagged or releasing its load.

Mechanism. Load enters at the free end of the shaft and reaches the socket as a lateral offset plus a small tilt of the pin; the elastomer converts that motion into an asymmetric change in capacitance between the grounded pin and the electrode segments around it. Sensitivity is governed by the annular gap: narrowing it raised the simulated peak signal more than tenfold, so compliance and resolution trade directly against each other and the chosen 2 mm pin in a 3 mm hole is an explicit compromise. Retention comes from the cured potting rather than from a rigid hole, so the joint tolerates repeated full deflection and returns to rest on the elastomer's own elasticity.

Scale: organism 2 to 20 mm; proposed brick 20 to 50 mm.

Other print evidence (not FDM):
- PLA tweezer body integrating two tip sensors, with an elastic loop for passive reopening, one handle rigidly bolted to a parallel-jaw finger and a pusher on the opposing finger; stated only as 3D-printed with material PLA, no process named, King, Chen & Huh 2026
- Custom 3D-printed casting mould that positions the pin and nuts and defines the silicone potting geometry with a uniform 0.5 mm gap; process unstated, cast with Sil-Poxy silicone, King, Chen & Huh 2026
- 3D-printed calibration interface fixing the instrumented tip to a reference force/torque sensor; process unstated, King, Chen & Huh 2026

References:
- PinFT: Miniature 5-Axis Force/Torque Sensor Embeddable to Tweezer-like Tool (2026), arXiv:2607.10000

Notes. Bristle-class relevance is indirect but real: this is a bristle whose root is a compliant potting that measures what the bristle does, and the printable part (socket, shaft, potting mould, swap-in tip) is exactly what a brick would ship. Overlaps pad_pocket (both put sensing inside a fingertip pocket, and pad_pocket already uses a Halberd taxel) and flexure / dxl_wrist (compliant mounts); its distinctive claim over pad_pocket is a laterally compliant rooted shaft rather than a compressed pad. fdm_evidence is empty on purpose: PLA is named but the text I read never says FDM or filament, so per the rule those prints sit in other_print_evidence. bio_scale_mm is the scout's general-knowledge value for a follicle unit through the whole mystacial patch; the source reports no animal dimensions. Bonus for the pipeline: the 1 mm fibre potted in silicone and pulled is a ready-made bristle retention / pull-out test fixture for validating any printed bristle brick in this batch. Residual risk: the capacitive readout needs a PCB stack and a CDC chip, so a purely printed brick reproduces the mechanics (deflect-and-return, pull-out resistance) but not the sensing.
