---
id: blk_bistable_twist_lock_joint_segment
name: Bistable twist-lock joint segment
organism: none (additively manufactured bistable rotating element for a morphing wing)
structure: A pair of geometrically nonlinear flexible leaves between two rigid chord
  segments, manufactured as one element, giving a hinge with two stable relative rotation
  angles and a multistable chain version that adds more angles.
function: Steps a structure between discrete shapes and holds each without continuous
  power, so a two-state joint replaces a continuously energised actuator; on a gripper
  this is a wrist or finger joint with positively held discrete angles.
mechanism: 'Bistability comes from geometric nonlinearity: bending energy builds as
  the leaves deflect until a snap-through releases it into a second minimum at a different
  relative rotation. Stiffness and rotation range are tunable geometrically, which
  is what lets one element family serve several designs. Experimental and finite-element
  validation, including wind-tunnel loading, showed the morphed shape held across
  the tested load conditions.'
bio_scale_mm:
- 100.0
- 400.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Bistable rotating elements produced by additive manufacturing for a multistable
  morphing wing, process and material not stated in the abstract, Barri 2025
actuation:
- passive
- other
parameters:
- name: stable_angles
  min: 2
  max: 4
  unit: count
  note: two per element, more when elements are chained multistable
- name: rotation_range
  min: 15
  max: 60
  unit: deg
  note: proposed for a gripper joint; the abstract says degrees of rotation are tunable
    without giving values
- name: leaf_thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed flexure thickness, no value in the abstract
- name: joint_pitch
  min: 30
  max: 70
  unit: mm
  note: proposed brick length to match the library's finger and wrist pitches
- name: stiffness_tuning
  min: null
  max: null
  unit: N/mm
  note: geometric and mechanical tunability is claimed, no measured stiffness given
- name: holding_load
  min: null
  max: null
  unit: N
  note: wind-tunnel aerodynamic loading only; no force in newtons in the abstract
- name: snap_trigger_torque
  min: null
  max: null
  unit: N.mm
  note: not reported in the abstract, must be measured
references:
- doi: 10.1038/s44172-025-00495-2
  arxiv: null
  title: Rotational bistable mechanisms for morphing wings and beyond
  year: 2025
  resolved: true
tags:
- lock
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'Rotational rather than curvature snap-through, which is why it is a separate
  card from the FFF PLA bilayer shell: it latches an ANGLE, not a curvature. Overlap:
  a passive two-angle latch is the missing antagonist-free holding element next to
  dxl_joint (powered joints) and wrist_cross_flexure (continuous flexure), and it
  shares the snap energy idea in tip_bistable but at a revolute joint. It is not one
  of the four snap mechanisms the brief excludes, though it is in that family. Only
  the abstract was available; no material, no process (so other_print_evidence), no
  measured snap torque and no snap time. bio_scale_mm 100-400 mm is my assumption
  for a UAV-scale element, not a reported size; print_scale_mm 30-70 mm chosen to
  match the library''s existing wrist outer diameter range of 52-63 mm and finger
  pitch.'
provenance:
  query: 4D printed bistable shell PLA
  seed: s009
  source: openalex
  worker: s009
  batch: 4
---

# Bistable twist-lock joint segment

Organism: none (additively manufactured bistable rotating element for a morphing wing).

Structure. A pair of geometrically nonlinear flexible leaves between two rigid chord segments, manufactured as one element, giving a hinge with two stable relative rotation angles and a multistable chain version that adds more angles.

Function. Steps a structure between discrete shapes and holds each without continuous power, so a two-state joint replaces a continuously energised actuator; on a gripper this is a wrist or finger joint with positively held discrete angles.

Mechanism. Bistability comes from geometric nonlinearity: bending energy builds as the leaves deflect until a snap-through releases it into a second minimum at a different relative rotation. Stiffness and rotation range are tunable geometrically, which is what lets one element family serve several designs. Experimental and finite-element validation, including wind-tunnel loading, showed the morphed shape held across the tested load conditions.

Scale: organism 100 to 400 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Bistable rotating elements produced by additive manufacturing for a multistable morphing wing, process and material not stated in the abstract, Barri 2025

References:
- Rotational bistable mechanisms for morphing wings and beyond (2025), doi:10.1038/s44172-025-00495-2

Notes. Rotational rather than curvature snap-through, which is why it is a separate card from the FFF PLA bilayer shell: it latches an ANGLE, not a curvature. Overlap: a passive two-angle latch is the missing antagonist-free holding element next to dxl_joint (powered joints) and wrist_cross_flexure (continuous flexure), and it shares the snap energy idea in tip_bistable but at a revolute joint. It is not one of the four snap mechanisms the brief excludes, though it is in that family. Only the abstract was available; no material, no process (so other_print_evidence), no measured snap torque and no snap time. bio_scale_mm 100-400 mm is my assumption for a UAV-scale element, not a reported size; print_scale_mm 30-70 mm chosen to match the library's existing wrist outer diameter range of 52-63 mm and finger pitch.
