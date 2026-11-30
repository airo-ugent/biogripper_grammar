---
id: blk_thermally_released_bistable_fin_strip
name: Thermally released bistable fin strip
organism: none (bistable element driving the fin of an untethered soft swimming robot)
structure: An untethered soft swimmer made in one print, whose fins are driven by
  a bistable snap-through element held in its loaded state by shape-memory-polymer
  muscles. No battery and no onboard electronics; the program is the polymer transition
  temperature plus the element geometry.
function: 'Converts slow environmental heat uptake into one fast directional fin stroke,
  and the demonstrator delivers a cargo and returns to its deployment point with no
  stored power. As a brick it is a latch-and-release snap ribbon: hold a deformation
  indefinitely at zero power, then give it all back on a temperature command.'
mechanism: Elastic energy sits in the bistable element while stiff shape-memory polymer
  holds it beyond its own stability limit; heating past the transition collapses the
  polymer modulus, the constraint vanishes, and the element snaps through to its second
  stable state, producing the large displacement that beats the fin. Net directionality
  comes from asymmetry between the snapping and recovery strokes rather than from
  control. Bistable structure plus stimuli-responsive material is the general design
  principle the review cites for electronics-free actuation with a single input.
bio_scale_mm:
- 50.0
- 200.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- soft swimming robot body including its bistable fin drive, process unstated beyond
  'a commercially available 3D printer in a single print', Chen 2018
actuation:
- other
- passive
parameters:
- name: smp_transition_temp_C
  min: 30
  max: 70
  unit: C
  note: proposed; the source programs release by transition temperature but the abstract
    gives no value
- name: bistable_span_mm
  min: 30
  max: 90
  unit: mm
  note: proposed for a gripper-scale latch
- name: bistable_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed
- name: fin_stroke_angle_deg
  min: 20
  max: 90
  unit: deg
  note: proposed; set by the two stable states
- name: latch_hold_load_N
  min: null
  max: null
  unit: N
  note: the release force of interest; not reported in the abstract
references:
- doi: 10.1073/pnas.1800386115
  arxiv: null
  title: Harnessing bistability for directional propulsion of soft, untethered robots
  year: 2018
  resolved: true
- doi: 10.1002/adma.202110384
  arxiv: null
  title: 'Bistable and Multistable Actuators for Soft Robots: Structures, Materials,
    and Functionalities'
  year: 2022
  resolved: true
tags:
- lock
- grasp
- reach
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: the only source here that latches a snap ribbon with a stimulus instead
  of a jaw, so it adds a release handle absent from tip_bistable. NO FDM EVIDENCE:
  the abstract says only ''a commercially available 3D printer in a single print''
  and names no filament or extrusion process, so per the brief it goes in other_print_evidence
  with the process left unstated rather than inferred. Abstract only; no snap force,
  snap time, stroke angle or transition temperature reported. Actuation enum has no
  shape-memory-polymer entry; ''sma'' was deliberately not used to avoid implying
  an alloy, so ''other'' covers thermal release. bio_scale_mm is my estimate of a
  palm-to-hand-length swimmer. Confidence 0.4: the bistable strip prints fine in PLA/PETG,
  the SMP latch does not, so a first brick would substitute a TPU hinge plus external
  heat or a fusible link.'
provenance:
  query: snap-through time bistable strip dynamics
  seed: s012
  source: openalex
  worker: s012
  batch: 4
---

# Thermally released bistable fin strip

Organism: none (bistable element driving the fin of an untethered soft swimming robot).

Structure. An untethered soft swimmer made in one print, whose fins are driven by a bistable snap-through element held in its loaded state by shape-memory-polymer muscles. No battery and no onboard electronics; the program is the polymer transition temperature plus the element geometry.

Function. Converts slow environmental heat uptake into one fast directional fin stroke, and the demonstrator delivers a cargo and returns to its deployment point with no stored power. As a brick it is a latch-and-release snap ribbon: hold a deformation indefinitely at zero power, then give it all back on a temperature command.

Mechanism. Elastic energy sits in the bistable element while stiff shape-memory polymer holds it beyond its own stability limit; heating past the transition collapses the polymer modulus, the constraint vanishes, and the element snaps through to its second stable state, producing the large displacement that beats the fin. Net directionality comes from asymmetry between the snapping and recovery strokes rather than from control. Bistable structure plus stimuli-responsive material is the general design principle the review cites for electronics-free actuation with a single input.

Scale: organism 50 to 200 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- soft swimming robot body including its bistable fin drive, process unstated beyond 'a commercially available 3D printer in a single print', Chen 2018

References:
- Harnessing bistability for directional propulsion of soft, untethered robots (2018), doi:10.1073/pnas.1800386115
- Bistable and Multistable Actuators for Soft Robots: Structures, Materials, and Functionalities (2022), doi:10.1002/adma.202110384

Notes. OVERLAP: the only source here that latches a snap ribbon with a stimulus instead of a jaw, so it adds a release handle absent from tip_bistable. NO FDM EVIDENCE: the abstract says only 'a commercially available 3D printer in a single print' and names no filament or extrusion process, so per the brief it goes in other_print_evidence with the process left unstated rather than inferred. Abstract only; no snap force, snap time, stroke angle or transition temperature reported. Actuation enum has no shape-memory-polymer entry; 'sma' was deliberately not used to avoid implying an alloy, so 'other' covers thermal release. bio_scale_mm is my estimate of a palm-to-hand-length swimmer. Confidence 0.4: the bistable strip prints fine in PLA/PETG, the SMP latch does not, so a first brick would substitute a TPU hinge plus external heat or a fusible link.
