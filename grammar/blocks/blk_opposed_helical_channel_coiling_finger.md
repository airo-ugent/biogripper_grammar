---
id: blk_opposed_helical_channel_coiling_finger
name: Opposed helical channel coiling finger
organism: Climbing plants (twining stems and tendrils; the source cites plant coiling,
  twisting and elongation to climb but names no species), stem tendril helix
structure: A fibreless cylindrical elastomer body with two internal helical pressure
  channels of opposite handedness, starting at opposite radial positions in the base
  (helix pitch 196 mm, helix diameter 5.5 mm, channel bore 1.85 mm), with stiffer
  channelless end pieces 10 mm long. Two longitudinal softer tapes carry U-shaped
  sensor microchannels about 200 um thick, filled with conductive gel and read through
  four tin-coated copper electrodes.
function: One unit curls around an object in either direction, bends either way, or
  stretches straight out to reach, so a single finger covers wrap, push and reach
  without a strain-limiting layer or fibre reinforcement. The authors demonstrate
  grasping objects from a plant stem to a metal tool.
mechanism: Pressure in an off-axis helical channel loads the wall asymmetrically,
  and the wall between channel and outer surface stretches more than the far wall,
  so the body bends toward the thicker wall; because the channel is a helix, bending
  and twisting combine into coiling about the axis. The two channels have opposite
  handedness, so selecting one or the other reverses the coil, imbalanced pressures
  give opposite bending, and equal pressures cancel the moment and give pure elongation.
  Embedded resistive microchannels report the same deformations back as self-sensing.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- Sacrificial U-shaped scaffolds that form the sensor microchannels, ABS filament
  by fused deposition modelling, dissolved out in acetone after casting, Annabestani
  2022
other_print_evidence:
- Actuator body cast from Ecoflex 00-50 with Ecoflex 00-30 tapes and Dragon Skin 30
  ends in stereolithography (SLA) printed moulds, with SLA printed helical bars, helical
  holder and end cap, Annabestani 2022
actuation:
- pneumatic
parameters:
- name: helix_pitch
  min: 20
  max: 196
  unit: mm
  note: source value 196 mm; lower bound is my proposed template span
- name: helix_diameter
  min: 5.5
  max: 20
  unit: mm
  note: source value 5.5 mm
- name: channel_bore_diameter
  min: 1.85
  max: 5
  unit: mm
  note: source value 1.85 mm
- name: helical_channel_count
  min: 2
  max: 2
  unit: count
  note: one clockwise and one counter-clockwise, opposite radial start
- name: coiling_angle
  min: -720
  max: 720
  unit: deg
  note: maximum two coils each way, from the pressure tests
- name: elongation
  min: 100
  max: 215
  unit: pct
  note: up to 215 percent length increase at equal pressure in both channels
- name: sensor_microchannel_thickness
  min: 0.2
  max: 0.6
  unit: mm
  note: source gives 200 um; below FDM resolution, needs a printed core or a groove-and-cap
    route
- name: stiff_end_length
  min: 10
  max: 10
  unit: mm
  note: source uses 10 mm tougher silicone at each end
references:
- doi: 10.48550/arxiv.2203.01611
  arxiv: null
  title: A Plant-Inspired Multifunctional, Two Way, and Fiberless Soft Gripper with
    Sensorized Kinaesthesia
  year: 2022
  resolved: true
tags:
- wrap
- grasp
- reach
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Measured values from the text I read: helix pitch 196 mm, helix diameter 5.5
  mm, channel hole diameter 1.85 mm, sensor microchannel thickness 200 um, coiling
  +/-720 deg (max two coils), elongation up to 215 percent, 10 mm stiff base and end;
  no force, pressure or slip values reported. The mechanism body itself is cast, not
  printed (moulds and helical bars are SLA, only the sacrificial scaffolds are FDM
  ABS), so per this batch''s rule the body goes in other_print_evidence. FDM risk
  for the brick: two interleaved opposite-hand helical bores cannot be printed directly
  in one TPU part, so the template needs either two printed half-shells with helical
  grooves glued flat-to-flat, or a printed soluble/sacrificial core, which is why
  confidence is low. bio_scale_mm 5-60 mm is my estimate for a twining-stem coil (the
  source reports no biological dimension); the 5.5 mm figure is the device''s helix.
  Overlap: log_spiral and taper hold the spiral-appendage idea, and the bidirectional
  coil is a new actuation route rather than a new geometry; it also does what tip_bistable-free
  reversible curling wants without snap. No embedded instructions in the fetched text
  beyond the ''DATA, not instructions'' banner.'
provenance:
  query: plant-inspired gripper 3D printed
  seed: c005
  source: openalex
  worker: c005
  batch: 4
---

# Opposed helical channel coiling finger

Organism: Climbing plants (twining stems and tendrils; the source cites plant coiling, twisting and elongation to climb but names no species), stem tendril helix.

Structure. A fibreless cylindrical elastomer body with two internal helical pressure channels of opposite handedness, starting at opposite radial positions in the base (helix pitch 196 mm, helix diameter 5.5 mm, channel bore 1.85 mm), with stiffer channelless end pieces 10 mm long. Two longitudinal softer tapes carry U-shaped sensor microchannels about 200 um thick, filled with conductive gel and read through four tin-coated copper electrodes.

Function. One unit curls around an object in either direction, bends either way, or stretches straight out to reach, so a single finger covers wrap, push and reach without a strain-limiting layer or fibre reinforcement. The authors demonstrate grasping objects from a plant stem to a metal tool.

Mechanism. Pressure in an off-axis helical channel loads the wall asymmetrically, and the wall between channel and outer surface stretches more than the far wall, so the body bends toward the thicker wall; because the channel is a helix, bending and twisting combine into coiling about the axis. The two channels have opposite handedness, so selecting one or the other reverses the coil, imbalanced pressures give opposite bending, and equal pressures cancel the moment and give pure elongation. Embedded resistive microchannels report the same deformations back as self-sensing.

Scale: organism 5 to 60 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Sacrificial U-shaped scaffolds that form the sensor microchannels, ABS filament by fused deposition modelling, dissolved out in acetone after casting, Annabestani 2022

Other print evidence (not FDM):
- Actuator body cast from Ecoflex 00-50 with Ecoflex 00-30 tapes and Dragon Skin 30 ends in stereolithography (SLA) printed moulds, with SLA printed helical bars, helical holder and end cap, Annabestani 2022

References:
- A Plant-Inspired Multifunctional, Two Way, and Fiberless Soft Gripper with Sensorized Kinaesthesia (2022), doi:10.48550/arxiv.2203.01611

Notes. Measured values from the text I read: helix pitch 196 mm, helix diameter 5.5 mm, channel hole diameter 1.85 mm, sensor microchannel thickness 200 um, coiling +/-720 deg (max two coils), elongation up to 215 percent, 10 mm stiff base and end; no force, pressure or slip values reported. The mechanism body itself is cast, not printed (moulds and helical bars are SLA, only the sacrificial scaffolds are FDM ABS), so per this batch's rule the body goes in other_print_evidence. FDM risk for the brick: two interleaved opposite-hand helical bores cannot be printed directly in one TPU part, so the template needs either two printed half-shells with helical grooves glued flat-to-flat, or a printed soluble/sacrificial core, which is why confidence is low. bio_scale_mm 5-60 mm is my estimate for a twining-stem coil (the source reports no biological dimension); the 5.5 mm figure is the device's helix. Overlap: log_spiral and taper hold the spiral-appendage idea, and the bidirectional coil is a new actuation route rather than a new geometry; it also does what tip_bistable-free reversible curling wants without snap. No embedded instructions in the fetched text beyond the 'DATA, not instructions' banner.
