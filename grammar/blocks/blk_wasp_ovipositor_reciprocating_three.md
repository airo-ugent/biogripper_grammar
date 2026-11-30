---
id: blk_wasp_ovipositor_reciprocating_three
name: Wasp ovipositor reciprocating three-valve gait
organism: Parasitic wasps (Hymenoptera; species not named by these sources)
structure: A slender needle-like tube built from three longitudinal valves, one dorsal
  and two ventral, that slide axially past one another inside an enclosing sheath.
  A tongue-and-groove profile keeps the valves together as one tube while each strokes
  on its own.
function: It transports eggs along a narrow internal conduit and drives the needle
  deep into dense host tissue. Because only part of the tube moves at a time, the
  organ reaches far into a confined space without buckling and at low overall force.
mechanism: 'Directional friction comes from the motion sequence rather than from surface
  texture: one valve retracts while the other two stay still and grip the egg harder
  than the moving one, and when all three are retracted they advance together, gaining
  one stroke of egg displacement per cycle. Any such force imbalance needs at least
  three sliding members. Robotic versions keep the asymmetry but stroke continuously
  and out of phase, twelve spring-loaded circumferential sliders with grooved caps
  on a rotating cam in OSCAR and nine sliders in three groups in the pipeline robot,
  so one cam input encodes the gait and thrust scales with the retract-to-advance
  time asymmetry independent of speed.'
bio_scale_mm:
- 2.0
- 40.0
print_scale_mm:
- 6.0
- 150.0
fdm_evidence:
- Nine reciprocating ovipositor-inspired flexible sliders, PLA filament, Ultimaker
  3 FDM printer, Atalla 2023
other_print_evidence:
- OSCAR capsule sliders, grooved caps and interchangeable cam profiles, process unstated,
  Atalla 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: reciprocating sliding members
  min: 3
  max: 12
  unit: count
  note: three valves in the wasp, nine sliders in Atalla 2023, twelve in OSCAR; minimum
    three for any force imbalance
- name: members anchored per stroke
  min: 2
  max: 11
  unit: count
  note: stationary count n-1 in the biological gait; OSCAR biases the cycle toward
    more retracting than advancing members
- name: cam motion reversals per revolution
  min: 3
  max: 12
  unit: count
  note: OSCAR built cam profiles differing in number of motion reversals (jumps) to
    change the phase pattern
- name: retract to advance duration ratio
  min: 1
  max: 3
  unit: ratio
  note: OSCAR maximises the retract phase and thrust rises linearly with the asymmetry;
    the numeric values were lost in the cached text, so this range is my print-side
    proposal
- name: device to bore diameter ratio
  min: 0.7
  max: 1.5
  unit: ratio
  note: Atalla 2023 test range; efficiency correlated positively with it (r = 0.6434)
- name: stroke length per cycle
  min: 5
  max: 30
  unit: mm
  note: net advance per cycle equals one stroke; no numeric stroke reported, print-side
    guess of a few member wall thicknesses
references:
- doi: null
  arxiv: '2311.00232'
  title: Mechanically-Inflatable Bio-Inspired Locomotion for Robotic Pipeline Inspection
  year: 2023
  resolved: true
- doi: null
  arxiv: '2602.15309'
  title: 'OSCAR: An Ovipositor-Inspired Self-Propelling Capsule Robot for Colonoscopy'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2602.15608'
  title: 'Grip as Needed, Glide on Demand: Ultrasonic Lubrication for Robotic Locomotion'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2502.04609'
  title: Force interaction, modeling and soft tissue deformation during reciprocating
    insertion of multi-part probe
  year: 2025
  resolved: true
tags:
- reach
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Anisotropic friction by sequencing, so it is a functional sibling of blk_snake_scale
  (pad_scales), which gets directionality from fixed scale texture; both could share
  one finger shell and pad_scales gains a second reference here. No existing brick
  does reciprocating telescopic reach, so this is the seed''s main card. Performance
  anchors from abstracts: 0.85 N mean traction and 3.08 mm/s in ex-vivo porcine colon
  (Atalla 2026), about 70 percent efficiency over diameter ratios 0.7 to 1.5 (Atalla
  2023). Doubt: none of the four sources reports a millimetre size for the organ itself,
  only that it is ultra-thin and exceedingly slender, so bio_scale_mm is my estimate
  for a whole small wasp ovipositor, not a source value. Atalla 2026 also shows the
  two-member version where the moving slider is ultrasonically lubricated while the
  stationary one grips, i.e. fewer sliders if a glide path exists; I did not card
  that separately because it is an EDM-machined stainless resonator with SLA supports,
  no FDM evidence, and piezo drive is excluded by criterion 2.'
provenance:
  query: ovipositor
  seed: s132
  source: arxiv
  worker: s132
  batch: 1
---

# Wasp ovipositor reciprocating three-valve gait

Organism: Parasitic wasps (Hymenoptera; species not named by these sources).

Structure. A slender needle-like tube built from three longitudinal valves, one dorsal and two ventral, that slide axially past one another inside an enclosing sheath. A tongue-and-groove profile keeps the valves together as one tube while each strokes on its own.

Function. It transports eggs along a narrow internal conduit and drives the needle deep into dense host tissue. Because only part of the tube moves at a time, the organ reaches far into a confined space without buckling and at low overall force.

Mechanism. Directional friction comes from the motion sequence rather than from surface texture: one valve retracts while the other two stay still and grip the egg harder than the moving one, and when all three are retracted they advance together, gaining one stroke of egg displacement per cycle. Any such force imbalance needs at least three sliding members. Robotic versions keep the asymmetry but stroke continuously and out of phase, twelve spring-loaded circumferential sliders with grooved caps on a rotating cam in OSCAR and nine sliders in three groups in the pipeline robot, so one cam input encodes the gait and thrust scales with the retract-to-advance time asymmetry independent of speed.

Scale: organism 2 to 40 mm; proposed brick 6 to 150 mm.

FDM evidence:
- Nine reciprocating ovipositor-inspired flexible sliders, PLA filament, Ultimaker 3 FDM printer, Atalla 2023

Other print evidence (not FDM):
- OSCAR capsule sliders, grooved caps and interchangeable cam profiles, process unstated, Atalla 2026

References:
- Mechanically-Inflatable Bio-Inspired Locomotion for Robotic Pipeline Inspection (2023), arXiv:2311.00232
- OSCAR: An Ovipositor-Inspired Self-Propelling Capsule Robot for Colonoscopy (2026), arXiv:2602.15309
- Grip as Needed, Glide on Demand: Ultrasonic Lubrication for Robotic Locomotion (2026), arXiv:2602.15608
- Force interaction, modeling and soft tissue deformation during reciprocating insertion of multi-part probe (2025), arXiv:2502.04609

Notes. Anisotropic friction by sequencing, so it is a functional sibling of blk_snake_scale (pad_scales), which gets directionality from fixed scale texture; both could share one finger shell and pad_scales gains a second reference here. No existing brick does reciprocating telescopic reach, so this is the seed's main card. Performance anchors from abstracts: 0.85 N mean traction and 3.08 mm/s in ex-vivo porcine colon (Atalla 2026), about 70 percent efficiency over diameter ratios 0.7 to 1.5 (Atalla 2023). Doubt: none of the four sources reports a millimetre size for the organ itself, only that it is ultra-thin and exceedingly slender, so bio_scale_mm is my estimate for a whole small wasp ovipositor, not a source value. Atalla 2026 also shows the two-member version where the moving slider is ultrasonically lubricated while the stationary one grips, i.e. fewer sliders if a glide path exists; I did not card that separately because it is an EDM-machined stainless resonator with SLA supports, no FDM evidence, and piezo drive is excluded by criterion 2.
