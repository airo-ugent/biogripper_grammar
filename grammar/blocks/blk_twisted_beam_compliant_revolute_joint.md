---
id: blk_twisted_beam_compliant_revolute_joint
name: Twisted-beam compliant revolute joint
organism: None (engineering compliant hinge; bearingless knuckle analog of a finger
  joint)
structure: Two circular bases joined by six slender beams set at an inclination or
  given a twist, printed as one monolithic resin part that forms a gripper finger
  above a compliant wrist pair.
function: 'Provides a one-rotation-of-DOF finger joint for a pneumatic gripper: nearly
  rigid in every direction except torsion about the base axis, with gripping force
  that ramps up gradually with compliance instead of abruptly.'
mechanism: One geometric parameter (beam inclination from 72.25 to 90 degrees, or
  beam twist from 0 to 45 degrees) sets torsional stiffness and maximum rotation angle;
  on low-inclination designs the beams hit a local instability near 0.6 Nm where stiffness
  drops toward zero, then recovers as the beams straighten; stiffness is direction-dependent,
  differing for inward versus outward grip.
bio_scale_mm:
- 15.0
- 40.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Two gripper fingers (angled-beam and twisted-beam joints), photopolymer resin printed
  by stereolithography (chosen to avoid FDM anisotropy), Niedziałek 2023
actuation:
- host_jaw
- pneumatic
- passive
parameters:
- name: beam inclination angle
  min: 72.25
  max: 90
  unit: deg
  note: lower angle gives larger rotation (30.84 deg vs 16.03 deg at 1 Nm)
- name: beam twist angle (twisted variant)
  min: 0
  max: 45
  unit: deg
  note: above 45 deg FEA failed to converge
- name: support offset DS_distance
  min: 0
  max: 8
  unit: mm
  note: the single tunable parameter; above 8 mm beams protrude beyond the base
- name: applied torque
  min: 0.1
  max: 1
  unit: N m
  note: torsion test sweep
- name: maximum rotation angle
  min: 16.03
  max: 30.84
  unit: deg
  note: at 1 Nm across the inclination range
- name: softening (buckling) onset torque
  min: 0.6
  max: 0.6
  unit: N m
  note: stiffness dips near zero then rises again - usable as a gentle-force regime
- name: hanging load in bench tests
  min: 0.2
  max: 1
  unit: kg
  note: 0.2 kg steps, angle read from photographs
references:
- doi: 10.12913/22998624/174109
  arxiv: null
  title: Numerical and Experimental Studies on 3D Printed Compliant Mechanisms in
    Gripper Applications
  year: 2023
  resolved: true
tags:
- conform
- grasp
- stiffen
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: shares ground with brick flexure, blk_corner_fillet_compliant_flexure_hinge,
  blk_hybrid_compliant_revolute_flexure_joint and blk_hinge_type_choice_in_a_compliant_finger;
  its new content is the quantified one-knob stiffness chart (inclination/twist ->
  torsional stiffness and rotation limit), the inward/outward asymmetry, and the post-buckling
  near-zero-stiffness plateau. The source never gives the joint''s absolute footprint,
  so bio_scale_mm [15, 40] is my estimate for a pneumatic-gripper finger joint, not
  a reported number. Printed in resin deliberately because of FDM anisotropy; an FDM
  TPU/PETG version is plausible (confidence 0.8, not higher, because layer anisotropy
  shifts the calibration). Full text read.'
provenance:
  query: TPU 95A printed compliant gripper finger
  seed: t025
  source: s2
  worker: t025
  batch: 2
---

# Twisted-beam compliant revolute joint

Organism: None (engineering compliant hinge; bearingless knuckle analog of a finger joint).

Structure. Two circular bases joined by six slender beams set at an inclination or given a twist, printed as one monolithic resin part that forms a gripper finger above a compliant wrist pair.

Function. Provides a one-rotation-of-DOF finger joint for a pneumatic gripper: nearly rigid in every direction except torsion about the base axis, with gripping force that ramps up gradually with compliance instead of abruptly.

Mechanism. One geometric parameter (beam inclination from 72.25 to 90 degrees, or beam twist from 0 to 45 degrees) sets torsional stiffness and maximum rotation angle; on low-inclination designs the beams hit a local instability near 0.6 Nm where stiffness drops toward zero, then recovers as the beams straighten; stiffness is direction-dependent, differing for inward versus outward grip.

Scale: organism 15 to 40 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Two gripper fingers (angled-beam and twisted-beam joints), photopolymer resin printed by stereolithography (chosen to avoid FDM anisotropy), Niedziałek 2023

References:
- Numerical and Experimental Studies on 3D Printed Compliant Mechanisms in Gripper Applications (2023), doi:10.12913/22998624/174109

Notes. Overlap: shares ground with brick flexure, blk_corner_fillet_compliant_flexure_hinge, blk_hybrid_compliant_revolute_flexure_joint and blk_hinge_type_choice_in_a_compliant_finger; its new content is the quantified one-knob stiffness chart (inclination/twist -> torsional stiffness and rotation limit), the inward/outward asymmetry, and the post-buckling near-zero-stiffness plateau. The source never gives the joint's absolute footprint, so bio_scale_mm [15, 40] is my estimate for a pneumatic-gripper finger joint, not a reported number. Printed in resin deliberately because of FDM anisotropy; an FDM TPU/PETG version is plausible (confidence 0.8, not higher, because layer anisotropy shifts the calibration). Full text read.
