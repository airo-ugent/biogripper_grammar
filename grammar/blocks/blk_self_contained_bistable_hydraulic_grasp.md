---
id: blk_self_contained_bistable_hydraulic_grasp
name: Self-contained bistable hydraulic grasp
organism: none (closed liquid circuit of three interconnected bistable chambers; the
  source names no organism)
structure: 'Three moulded silicone chambers on a rigid printed frame, all joined by
  liquid lines: one contact chamber on the sensing face and two gripping chambers
  to the sides, each a 2 mm-walled snap-through shell whose inclined membrane surfaces
  are kept parallel. The module is pre-filled with liquid, so it carries its own supply.'
function: It is a fixed-size, cable-free gripper that closes only on objects inside
  a chosen size window and holds them with no continuous energy input, while the gripping
  pressure adapts to how stiff the object is; the authors pitch it for size-specific
  sampling underwater and in the field.
mechanism: 'When the contact chamber is deformed by touching an object, the liquid
  it displaces is pushed into the gripping chambers and drives them through snap-through
  expansion, so the grasp is completed by the structure''s own instability rather
  than by a pump, and it stays snapped after the trigger. The same closed circuit
  reads stiffness passively: a stiff object arrests the contact chamber sooner and
  a compliant one lets it travel further, which changes the internal pressure the
  gripping chambers receive and so the gripping force. Bistability is designed by
  tuning one parameter, the membrane tilt angle, and is confirmed by two signatures
  in the pressure-volume curves: an enclosed area between the equilibrium path and
  the snap-through path, and a negative-pressure region on the equilibrium path.'
bio_scale_mm:
- 30.0
- 35.0
print_scale_mm:
- 35.0
- 70.0
fdm_evidence:
- rigid clamping fixtures of the gripping module, FDM on a Bambu Lab X1C (filament
  not stated), Qin 2025
other_print_evidence:
- the three snap-through chambers were mould-cast in Smooth-On Dragon Skin 00-30,
  with Ecoflex 00-30 and Sil950 also modelled; Neo-hookean FE sizing in ABAQUS, Qin
  2025
actuation:
- hydraulic
- passive
parameters:
- name: membrane wall thickness
  min: 2
  max: 2
  unit: mm
  note: 'source: fixed at 2 mm for both the contact and the gripping chamber'
- name: membrane tilt angle
  min: null
  max: null
  unit: deg
  note: the source's one controlling parameter for bistability, and it states a threshold
    below which the snap-through tendency and the enclosed P-V area disappear - but
    every numeric value is lost in the extracted text (rendered as equation symbols),
    so sweep it and read the two bistability signatures instead of trusting a number
- name: preset clamp gap (size window)
  min: 4
  max: 10
  unit: mm
  note: 'source: objects grasped with the fixture spacing fixed at 4 mm (narrow window)
    and 10 mm (wider window); larger and smaller objects are filtered out'
- name: contact chamber base dimensions
  min: 12
  max: 35
  unit: mm
  note: 'source: held constant at 35 mm, 20 mm and 12 mm (symbols lost, values in
    the prose)'
- name: gripping chamber dimensions
  min: 7.5
  max: 30
  unit: mm
  note: 'source: held constant at 30, 13, 8.5, 8 and 7.5 mm; upper and lower inclined
    surfaces kept parallel'
- name: liquid link tube bore
  min: 2
  max: 3
  unit: mm
  note: 'source: silicone tube 2 mm inner / 3 mm outer diameter used to feed the chambers
    in characterisation'
- name: trigger-threshold material band
  min: 30
  max: 95
  unit: Shore A
  note: 'source: Dragon Skin 00-30 chosen to balance the threshold, too soft makes
    it twitchy and weak, too stiff makes it hard to fire and crushes the object; modulus
    raises the pressure without changing the qualitative response'
- name: element span (brick scale)
  min: 20
  max: 40
  unit: mm
  note: proposed for an all-TPU printed version of one chamber, which is where a 2
    mm moulded silicone wall becomes 1-2 printed perimeters
references:
- doi: null
  arxiv: '2511.03691'
  title: Source-Free Bistable Fluidic Gripper for Size-Selective and Stiffness-Adaptive
    Grasping
  year: 2025
  resolved: true
tags:
- grasp
- lock
- capture
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Hydraulic actuation fails promotion criterion 2 of the brief, so the card''s
  value is the geometry and the two design signatures, not the liquid circuit: the
  tilt angle controls whether a snap-through shell is bistable at all, and the enclosed
  area between the equilibrium and snap-through paths plus a negative-pressure dip
  is a checkable pass/fail test a template sweep could run on a printed coupon. Size-selective
  capture is a genuinely new capability in the library (nothing else filters by object
  size), close in spirit to blk_beak_gape_gauge_for_media_sizing but mechanical and
  passive; blk_segmental_pressure_latch_behind_the_tip is the pressure-latching cousin,
  blk_bistable_snap_through_dome_foot the dry snap-through cousin, so this is a merge
  into the bistable family plus a parameter-set contribution. The FDM entry covers
  only the rigid fixtures - the chambers are cast - and the filament is unnamed, so
  it is recorded truthfully rather than upgraded to a bistable-body print. An all-TPU
  printed version would have to be liquid-tight with internal channels, which is why
  confidence sits at 0.45. bio_scale_mm [30, 35]: no organism; these are the two longest
  source-stated chamber dimensions, which is the functional unit here. print_scale_mm
  35-70 mm is the two-gripping-chamber pair as a jaw insert on the host pad.'
provenance:
  query: snap-through gripper
  seed: t005
  source: arxiv
  worker: t005
  batch: 2
---

# Self-contained bistable hydraulic grasp

Organism: none (closed liquid circuit of three interconnected bistable chambers; the source names no organism).

Structure. Three moulded silicone chambers on a rigid printed frame, all joined by liquid lines: one contact chamber on the sensing face and two gripping chambers to the sides, each a 2 mm-walled snap-through shell whose inclined membrane surfaces are kept parallel. The module is pre-filled with liquid, so it carries its own supply.

Function. It is a fixed-size, cable-free gripper that closes only on objects inside a chosen size window and holds them with no continuous energy input, while the gripping pressure adapts to how stiff the object is; the authors pitch it for size-specific sampling underwater and in the field.

Mechanism. When the contact chamber is deformed by touching an object, the liquid it displaces is pushed into the gripping chambers and drives them through snap-through expansion, so the grasp is completed by the structure's own instability rather than by a pump, and it stays snapped after the trigger. The same closed circuit reads stiffness passively: a stiff object arrests the contact chamber sooner and a compliant one lets it travel further, which changes the internal pressure the gripping chambers receive and so the gripping force. Bistability is designed by tuning one parameter, the membrane tilt angle, and is confirmed by two signatures in the pressure-volume curves: an enclosed area between the equilibrium path and the snap-through path, and a negative-pressure region on the equilibrium path.

Scale: organism 30 to 35 mm; proposed brick 35 to 70 mm.

FDM evidence:
- rigid clamping fixtures of the gripping module, FDM on a Bambu Lab X1C (filament not stated), Qin 2025

Other print evidence (not FDM):
- the three snap-through chambers were mould-cast in Smooth-On Dragon Skin 00-30, with Ecoflex 00-30 and Sil950 also modelled; Neo-hookean FE sizing in ABAQUS, Qin 2025

References:
- Source-Free Bistable Fluidic Gripper for Size-Selective and Stiffness-Adaptive Grasping (2025), arXiv:2511.03691

Notes. Hydraulic actuation fails promotion criterion 2 of the brief, so the card's value is the geometry and the two design signatures, not the liquid circuit: the tilt angle controls whether a snap-through shell is bistable at all, and the enclosed area between the equilibrium and snap-through paths plus a negative-pressure dip is a checkable pass/fail test a template sweep could run on a printed coupon. Size-selective capture is a genuinely new capability in the library (nothing else filters by object size), close in spirit to blk_beak_gape_gauge_for_media_sizing but mechanical and passive; blk_segmental_pressure_latch_behind_the_tip is the pressure-latching cousin, blk_bistable_snap_through_dome_foot the dry snap-through cousin, so this is a merge into the bistable family plus a parameter-set contribution. The FDM entry covers only the rigid fixtures - the chambers are cast - and the filament is unnamed, so it is recorded truthfully rather than upgraded to a bistable-body print. An all-TPU printed version would have to be liquid-tight with internal channels, which is why confidence sits at 0.45. bio_scale_mm [30, 35]: no organism; these are the two longest source-stated chamber dimensions, which is the functional unit here. print_scale_mm 35-70 mm is the two-gripping-chamber pair as a jaw insert on the host pad.
