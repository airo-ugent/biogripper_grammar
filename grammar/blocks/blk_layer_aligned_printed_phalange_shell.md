---
id: blk_layer_aligned_printed_phalange_shell
name: Layer-aligned printed phalange shell
organism: none (purely engineered FDM build rule for a load-bearing printed link)
structure: A printed finger or link shell whose wall layout - three perimeter skins
  around a sparse 35% interior - is oriented so the working tension path runs along
  the deposited layers rather than across them.
function: Keeps a thin-walled printed digit from peeling apart at the layer bond under
  repeated gripping, while holding the part mass low enough not to load the wrist
  or socket.
mechanism: Fused-filament parts are weakest in tension normal to the layer plane,
  so aligning the principal stress with the layers moves the load into the filament
  direction instead of the interlayer bond; thick skins plus modest infill carry that
  load at minimum mass. PLA at roughly 50 MPa tensile yield is the source's stated
  material basis.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- Finger phalanx shells, hand, wrist and housing, PLA printed on an Ender 3 at 35%
  infill with three perimeter walls, Ridwan & Solomon 2026
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: infill density
  min: 20
  max: 50
  unit: '%'
  note: 35% adopted by the source; only 35% is actually reported, the rest is a plausible
    template span
- name: perimeter walls
  min: 2
  max: 4
  unit: count
  note: source uses 3
- name: layer alignment to principal stress
  min: 0
  max: 1
  unit: binary
  note: 0 = load across layers (delaminates), 1 = load along layers (the adopted orientation);
    the source gives the rule, not an angle
- name: material tensile yield
  min: 50
  max: 50
  unit: MPa
  note: PLA, as stated in the source
references:
- doi: 10.64388/irev10i3-1723260
  arxiv: null
  title: Design and Performance Evaluation of a Low-Cost Adaptive Myoelectric Prosthetic
    Arm with Multi-Modal Control
  year: 2026
  resolved: true
tags:
- grasp
- stiffen
confidence: 0.72
status: rejected
restricted: false
notes: 'This is a build-rule card, not a mechanism: it does not meet criterion 3 of
  the brief (a parameter set one build123d template spans, since orientation is a
  slicer setting, not geometry), so I propose using it as annotation on existing segment
  bricks (dxl_joint, flexure, vertebra, fin_ray, taper, jamming_string) rather than
  promoting it. It is the only card in this seed that carries an explicit FDM machine
  plus print settings. No duplicate exists in the batch-02 library for layer-direction
  loading; nearest neighbours blk_graded_multi_material_compliant_finger and blk_cross_layer_jamming_finger_body
  are about material grading and jamming, not build orientation. min/max for infill
  span beyond the reported value is flagged here. bio_scale_mm [0,0] is a placeholder
  (no organism).'
provenance:
  query: Feetech STS3215 servo low-cost gripper arm
  seed: v025
  source: s2
  worker: v025
  batch: 2
---

# Layer-aligned printed phalange shell

Organism: none (purely engineered FDM build rule for a load-bearing printed link).

Structure. A printed finger or link shell whose wall layout - three perimeter skins around a sparse 35% interior - is oriented so the working tension path runs along the deposited layers rather than across them.

Function. Keeps a thin-walled printed digit from peeling apart at the layer bond under repeated gripping, while holding the part mass low enough not to load the wrist or socket.

Mechanism. Fused-filament parts are weakest in tension normal to the layer plane, so aligning the principal stress with the layers moves the load into the filament direction instead of the interlayer bond; thick skins plus modest infill carry that load at minimum mass. PLA at roughly 50 MPa tensile yield is the source's stated material basis.

Scale: organism 0 to 0 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Finger phalanx shells, hand, wrist and housing, PLA printed on an Ender 3 at 35% infill with three perimeter walls, Ridwan & Solomon 2026

References:
- Design and Performance Evaluation of a Low-Cost Adaptive Myoelectric Prosthetic Arm with Multi-Modal Control (2026), doi:10.64388/irev10i3-1723260

Notes. This is a build-rule card, not a mechanism: it does not meet criterion 3 of the brief (a parameter set one build123d template spans, since orientation is a slicer setting, not geometry), so I propose using it as annotation on existing segment bricks (dxl_joint, flexure, vertebra, fin_ray, taper, jamming_string) rather than promoting it. It is the only card in this seed that carries an explicit FDM machine plus print settings. No duplicate exists in the batch-02 library for layer-direction loading; nearest neighbours blk_graded_multi_material_compliant_finger and blk_cross_layer_jamming_finger_body are about material grading and jamming, not build orientation. min/max for infill span beyond the reported value is flagged here. bio_scale_mm [0,0] is a placeholder (no organism).
