---
id: blk_thermal_morphing_turtle_flipper_limb
name: Thermal morphing turtle-flipper limb
organism: Cheloniidae (sea turtle) flipper and Testudinidae (land tortoise) leg
structure: One limb shell whose cross-section can be set between two morphologies,
  a streamlined flat flipper profile and a stout expanded leg profile, made of a thermally
  responsive variable-stiffness composite with flexible heaters bonded to it and driven
  by a pneumatic actuator, the motors and power sitting in a rigid hull.
function: Sea turtles swim with a low-dap drag flipper and tortoises walk on load-bearing
  struts; the robot limb picks the morphology for the medium it is working in, changing
  both its shape and its load capacity on demand.
mechanism: Electrical input to the bonded heaters softens the variable-stiffness composite,
  the pneumatic actuator sets the limb to leg or flipper geometry, and on cooling
  the composite regains stiffness and holds that shape without any continuing actuator
  force. Stiffness is thus set by temperature and shape by pressure, and the two are
  decoupled.
bio_scale_mm:
- 80.0
- 500.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- other
parameters:
- name: stiffness switching temperature
  min: 50
  max: 90
  unit: degC
  note: proposed near the glass transition of PLA and PETG; the source says a thermally
    responsive composite without naming a temperature
- name: composite wall thickness
  min: 1.5
  max: 4
  unit: mm
  note: proposed
- name: cross-section aspect ratio
  min: 1
  max: 4
  unit: '-'
  note: proposed span between the round leg profile and the flat flipper profile
- name: segment length
  min: 30
  max: 80
  unit: mm
  note: proposed
- name: heater power per segment
  min: null
  max: null
  unit: W
  note: not reported in the abstract
- name: switch time
  min: null
  max: null
  unit: s
  note: not reported; thermal cycle time limits how often a gripper can re-shape
references:
- doi: 10.1109/robosoft.2019.8722772
  arxiv: null
  title: Toward a bio-inspired variable-stiffness morphing limb for amphibious robot
    locomotion
  year: 2019
  resolved: true
tags:
- stiffen
- lock
- reach
- wrap
confidence: 0.4
status: verified
restricted: false
notes: 'Off the literal query but the seed''s only hit where stiffness switching buys
  a change of whole morphology, and it is a reptile mechanism, so it also serves this
  batch''s reptile class. Overlap: blk_joule_heated_pla_stiffness_switching and blk_low_infill_core_under_a_thermal_shell
  already cover heated-filament stiffness switching; the new content here is the two
  named cross-sections and the shape-hold-without-power argument, which is what a
  long-reach wiping wrist needs. Doubts: the abstract names no printing and no dimensions,
  and the composite is not described as a filament, so both evidence lists stay empty
  and confidence is low; bio_scale_mm is a whole flipper or hind limb from general
  knowledge, not from the source. print_scale_mm chosen as a wrist-plus-proximal-segment
  brick (60 to 150 mm) since the source object is a limb, not a fingertip.'
provenance:
  query: fish scale inspired variable stiffness structure printed
  seed: j018
  source: s2
  worker: j018
  batch: 3
---

# Thermal morphing turtle-flipper limb

Organism: Cheloniidae (sea turtle) flipper and Testudinidae (land tortoise) leg.

Structure. One limb shell whose cross-section can be set between two morphologies, a streamlined flat flipper profile and a stout expanded leg profile, made of a thermally responsive variable-stiffness composite with flexible heaters bonded to it and driven by a pneumatic actuator, the motors and power sitting in a rigid hull.

Function. Sea turtles swim with a low-dap drag flipper and tortoises walk on load-bearing struts; the robot limb picks the morphology for the medium it is working in, changing both its shape and its load capacity on demand.

Mechanism. Electrical input to the bonded heaters softens the variable-stiffness composite, the pneumatic actuator sets the limb to leg or flipper geometry, and on cooling the composite regains stiffness and holds that shape without any continuing actuator force. Stiffness is thus set by temperature and shape by pressure, and the two are decoupled.

Scale: organism 80 to 500 mm; proposed brick 60 to 150 mm.

References:
- Toward a bio-inspired variable-stiffness morphing limb for amphibious robot locomotion (2019), doi:10.1109/robosoft.2019.8722772

Notes. Off the literal query but the seed's only hit where stiffness switching buys a change of whole morphology, and it is a reptile mechanism, so it also serves this batch's reptile class. Overlap: blk_joule_heated_pla_stiffness_switching and blk_low_infill_core_under_a_thermal_shell already cover heated-filament stiffness switching; the new content here is the two named cross-sections and the shape-hold-without-power argument, which is what a long-reach wiping wrist needs. Doubts: the abstract names no printing and no dimensions, and the composite is not described as a filament, so both evidence lists stay empty and confidence is low; bio_scale_mm is a whole flipper or hind limb from general knowledge, not from the source. print_scale_mm chosen as a wrist-plus-proximal-segment brick (60 to 150 mm) since the source object is a limb, not a fingertip.
