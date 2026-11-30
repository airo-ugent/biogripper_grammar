---
id: blk_antagonistic_buckling_beam_bistable_pair
name: Antagonistic buckling-beam bistable pair
organism: none (two antagonistically coupled buckled beams, miniature bistable actuator)
structure: Two buckled beams with deliberately opposite memory shapes coupled at their
  centres, each preloading the other. Single uncoupled buckling beams of the same
  geometry serve as the monostable reference devices.
function: Latch a mechanism in one of two positions and flip it either way on command
  while holding both states with no power; the two-way version of a snap lock for
  a printed brick.
mechanism: 'Driving one beam flat pushes the pair through a compliant snap-through
  that lands in the buckled state of the other, giving bi-directional snap from one
  actuator. Travel comes from beam length: 3.65 mm stroke is more than 30 % of the
  beam length, near the practical limit for buckled-beam travel. Speed is set by heating
  and cooling, in the order of 1 Hz, so each transition takes a few hundred milliseconds.'
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- other
parameters:
- name: snap_stroke
  min: 3.65
  max: 3.65
  unit: mm
  note: Large stroke measured for the bistable actuator.
- name: stroke_to_beam_length_ratio
  min: 0.3
  max: 0.35
  unit: '-'
  note: Stroke is more than 30 % of beam length, so beam length is about 10-12 mm
    at this stroke.
- name: switching_frequency
  min: null
  max: 1
  unit: Hz
  note: In the order of 1 Hz, depending on geometry and heat-source temperature.
- name: heat_source_temperature
  min: 130
  max: 190
  unit: degC
  note: Trigger range applied by direct mechanical contact; low end quoted as a waste-heat
    route.
- name: coupling_position
  min: null
  max: null
  unit: mm
  note: Coupled at centre in the source; offsetting it is the obvious untested knob.
references:
- doi: 10.3390/act12110422
  arxiv: null
  title: Bistable Actuation Based on Antagonistic Buckling SMA Beams
  year: 2023
  resolved: true
- doi: 10.1002/adma.202110384
  arxiv: null
  title: 'Bistable and Multistable Actuators for Soft Robots: Structures, Materials,
    and Functionalities'
  year: 2022
  resolved: true
- doi: 10.1002/adfm.202408867
  arxiv: null
  title: 3D Nano-Printed Bistable Microlens Actuator for Reconfigurable Micro-Optical
    Systems
  year: 2024
  resolved: true
tags:
- lock
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'Nothing here is printed: fabrication is magnetron-sputtered shape-memory-alloy
  films patterned by lithography, so both evidence lists are empty under the brief''s
  no-inference rule. Reported values are stationary force-displacement characteristics
  versus geometry (no peak snap force in newtons in the abstract), stroke 3.65 mm
  above 30 % of beam length, order-of-1 Hz operation, heat source 130-190 degC. What
  transfers to a PETG or PLA brick is the antagonistic layout (two pre-buckled strips
  coupled at mid-span, either one snapable) and the roughly 30 % stroke-to-length
  ceiling; triggering with a tendon or heater is my proposal and is not in the sources.
  Calikoglu 2024 is cited only as the printed counterpart at the other end of scale,
  a two-photon-polymerised bistable microlens switching between two stable positions
  with 168.3 +/- 7.3 um average axial distance driven by two coils and a polymer micro-magnet;
  its process is two-photon polymerisation, never FDM. Overlap: nearest to intervertebral
  and ratchet as latches, but those are geometric locks, not elastic snap-through,
  and unlike the four existing snap bricks this one switches in both directions.'
provenance:
  query: 3D printed bistable curved beam snap-through force
  seed: s010
  source: openalex
  worker: s010
  batch: 4
---

# Antagonistic buckling-beam bistable pair

Organism: none (two antagonistically coupled buckled beams, miniature bistable actuator).

Structure. Two buckled beams with deliberately opposite memory shapes coupled at their centres, each preloading the other. Single uncoupled buckling beams of the same geometry serve as the monostable reference devices.

Function. Latch a mechanism in one of two positions and flip it either way on command while holding both states with no power; the two-way version of a snap lock for a printed brick.

Mechanism. Driving one beam flat pushes the pair through a compliant snap-through that lands in the buckled state of the other, giving bi-directional snap from one actuator. Travel comes from beam length: 3.65 mm stroke is more than 30 % of the beam length, near the practical limit for buckled-beam travel. Speed is set by heating and cooling, in the order of 1 Hz, so each transition takes a few hundred milliseconds.

Scale: organism 10 to 25 mm; proposed brick 30 to 70 mm.

References:
- Bistable Actuation Based on Antagonistic Buckling SMA Beams (2023), doi:10.3390/act12110422
- Bistable and Multistable Actuators for Soft Robots: Structures, Materials, and Functionalities (2022), doi:10.1002/adma.202110384
- 3D Nano-Printed Bistable Microlens Actuator for Reconfigurable Micro-Optical Systems (2024), doi:10.1002/adfm.202408867

Notes. Nothing here is printed: fabrication is magnetron-sputtered shape-memory-alloy films patterned by lithography, so both evidence lists are empty under the brief's no-inference rule. Reported values are stationary force-displacement characteristics versus geometry (no peak snap force in newtons in the abstract), stroke 3.65 mm above 30 % of beam length, order-of-1 Hz operation, heat source 130-190 degC. What transfers to a PETG or PLA brick is the antagonistic layout (two pre-buckled strips coupled at mid-span, either one snapable) and the roughly 30 % stroke-to-length ceiling; triggering with a tendon or heater is my proposal and is not in the sources. Calikoglu 2024 is cited only as the printed counterpart at the other end of scale, a two-photon-polymerised bistable microlens switching between two stable positions with 168.3 +/- 7.3 um average axial distance driven by two coils and a polymer micro-magnet; its process is two-photon polymerisation, never FDM. Overlap: nearest to intervertebral and ratchet as latches, but those are geometric locks, not elastic snap-through, and unlike the four existing snap bricks this one switches in both directions.
