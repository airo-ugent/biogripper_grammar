---
id: blk_ligament_mimetic_crossed_flexure_wrist
name: Ligament-mimetic crossed flexure wrist
organism: 'Homo sapiens (elbow ligament set: collateral and capsular ligaments guiding
  flexion-extension plus pronation-supination)'
structure: Two segments joined by sets of crossed flexural beams instead of discrete
  bearings, the beams standing in for the ligaments. The validated printed version
  is one monolithic joint 87.1 mm long and 160 g, its behaviour set by beam count,
  beam width, beam thickness and reinforcement topology.
function: The ligament set lets the elbow flex and extend and the forearm pronate
  and supinate while restraining slack in both axes, so the limb is aimed without
  the ligaments themselves being driven.
mechanism: Bending is concentrated in thin beams whose bending stiffness rises with
  the cube of thickness, making thickness the dominant tuning knob and giving a nonlinear
  rise in both peak equivalent stress and required actuation force as rotation grows.
  Eighteen layouts were screened per motion mode by finite element analysis, six were
  printed in PETG and tested (best agreement R^2 = 0.924), and a Pareto selection
  minimised stress at low actuation force. The printed joint reached the required
  range of motion but held the 1 kg load only near full extension, not around 90 degrees
  of flexion.
bio_scale_mm:
- 40.0
- 80.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence:
- Crossed-flexural-beam prosthetic elbow joint, six configurations plus an 87.1 mm
  / 160 g prototype, FDM PETG, Sugiharto 2026
other_print_evidence: []
actuation:
- passive
parameters:
- name: number of flexural beam elements
  min: null
  max: null
  unit: count
  note: one of four screened variables; 18 configurations evaluated per motion mode
    (Sugiharto 2026)
- name: beam thickness
  min: null
  max: null
  unit: mm
  note: no value published; dominant stiffness variable because bending stiffness
    scales with thickness cubed
- name: beam width
  min: null
  max: null
  unit: mm
  note: screened as an independent variable; no value published
- name: reinforcement topology
  min: null
  max: null
  unit: null
  note: discrete design variable in the screen; candidate for a stiffening rib on
    the printed brick
- name: joint length
  min: null
  max: 87.1
  unit: mm
  note: length of the printed prototype
- name: joint mass
  min: null
  max: 160
  unit: g
  note: printed prototype mass
- name: payload
  min: 1000
  max: 1000
  unit: g
  note: requirement met in full extension, not near 90 deg flexion
- name: motion modes
  min: 2
  max: 2
  unit: DOF
  note: flexion-extension and pronation-supination from one printed part
references:
- doi: 10.1088/2631-8695/ae95bc
  arxiv: null
  title: Design and experimental validation of ligament-mimetic compliant joints for
    3D-printed prosthetic elbows
  year: 2026
  resolved: true
tags:
- conform
- reach
- stiffen
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: same crossed flexural pivot as blk_cross_axis_flexural_pivot_wrist_joint
  (promoted; brick wrist_cross_flexure) and blk_cross_axis_flexural_pivot_wrist; also
  blk_hybrid_compliant_revolute_flexure_joint and blk_reinforced_hinge_phalange_hybrid_joint
  for the reinforcement topology. Its added value is printed evidence and parameters:
  an FDM PETG build, the cubic thickness-stiffness law confirmed experimentally at
  R^2 = 0.924, and a quantified failure (1 kg held only in extension) that sets a
  minimum beam thickness for a loaded wrist. print_scale_mm 60-110 mm brackets the
  87.1 mm prototype the authors actually printed. bio_scale_mm 40-80 mm is my estimate
  of the human elbow ligament complex, not a source value - the paper reports only
  the printed size. Actuation listed as passive because the source reports required
  actuation force without naming a driver; host_jaw is the library''s own transfer
  option and is not claimed by the paper.'
provenance:
  query: TPU living hinge fatigue fused filament fabrication
  seed: t015
  source: openalex
  worker: t015
  batch: 2
---

# Ligament-mimetic crossed flexure wrist

Organism: Homo sapiens (elbow ligament set: collateral and capsular ligaments guiding flexion-extension plus pronation-supination).

Structure. Two segments joined by sets of crossed flexural beams instead of discrete bearings, the beams standing in for the ligaments. The validated printed version is one monolithic joint 87.1 mm long and 160 g, its behaviour set by beam count, beam width, beam thickness and reinforcement topology.

Function. The ligament set lets the elbow flex and extend and the forearm pronate and supinate while restraining slack in both axes, so the limb is aimed without the ligaments themselves being driven.

Mechanism. Bending is concentrated in thin beams whose bending stiffness rises with the cube of thickness, making thickness the dominant tuning knob and giving a nonlinear rise in both peak equivalent stress and required actuation force as rotation grows. Eighteen layouts were screened per motion mode by finite element analysis, six were printed in PETG and tested (best agreement R^2 = 0.924), and a Pareto selection minimised stress at low actuation force. The printed joint reached the required range of motion but held the 1 kg load only near full extension, not around 90 degrees of flexion.

Scale: organism 40 to 80 mm; proposed brick 60 to 110 mm.

FDM evidence:
- Crossed-flexural-beam prosthetic elbow joint, six configurations plus an 87.1 mm / 160 g prototype, FDM PETG, Sugiharto 2026

References:
- Design and experimental validation of ligament-mimetic compliant joints for 3D-printed prosthetic elbows (2026), doi:10.1088/2631-8695/ae95bc

Notes. Overlap: same crossed flexural pivot as blk_cross_axis_flexural_pivot_wrist_joint (promoted; brick wrist_cross_flexure) and blk_cross_axis_flexural_pivot_wrist; also blk_hybrid_compliant_revolute_flexure_joint and blk_reinforced_hinge_phalange_hybrid_joint for the reinforcement topology. Its added value is printed evidence and parameters: an FDM PETG build, the cubic thickness-stiffness law confirmed experimentally at R^2 = 0.924, and a quantified failure (1 kg held only in extension) that sets a minimum beam thickness for a loaded wrist. print_scale_mm 60-110 mm brackets the 87.1 mm prototype the authors actually printed. bio_scale_mm 40-80 mm is my estimate of the human elbow ligament complex, not a source value - the paper reports only the printed size. Actuation listed as passive because the source reports required actuation force without naming a driver; host_jaw is the library's own transfer option and is not claimed by the paper.
