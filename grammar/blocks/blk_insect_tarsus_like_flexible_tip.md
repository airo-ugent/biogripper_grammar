---
id: blk_insect_tarsus_like_flexible_tip
name: Insect tarsus-like flexible tip
organism: Formicidae / Insecta walking leg - tarsomere and pretarsus (no intrinsic
  muscle in the tarsus)
structure: A single short segment at the end of a slim leg, curved and tapering in
  cross-section, protruding at an angle to the gripping surface and made of one compliant
  material. Insects drive the real tarsus only by tendon from above, with joint spring-elasticity
  in some species.
function: It lets a nearly blind animal or a blind gripper explore an object's contour
  before the grasp, survive impact against the object and the bin floor, and push
  between crowded items without damaging them.
mechanism: Elastic bending of the one segment absorbs contact and returns the tip
  to shape, so it stays a pushing element and a feeler at once. The decreasing cross-section
  and the curved outline stop a pressure peak building up where the tip hits a surface.
  Under grasp force it deflects, which is what finally lets the friction pad behind
  it reach the object.
bio_scale_mm:
- 0.5
- 2.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Single-segment tarsus-like tips printed in TPU as part of the four-leg gripper;
  process not stated, Sorour & Webb 2026
actuation:
- passive
- host_jaw
parameters:
- name: tip_length
  min: null
  max: null
  unit: mm
  note: source shows it in the CAD figure only; use 10-30 mm for a gripper fingertip
- name: protrusion_angle
  min: null
  max: null
  unit: deg
  note: set at an arbitrary angle to the grasping surface in the source
- name: cross_section_taper
  min: null
  max: null
  unit: null
  note: monotonically decreasing towards the tip, no numbers given
- name: clearance_to_resting_surface
  min: 10
  max: 10
  unit: mm
  note: gap allowed between the rigid leg end and the table, taken up by the flexible
    tip
- name: rigid_leg_length
  min: 150
  max: 150
  unit: mm
  note: parent leg the tip continues
- name: moment_arm_length
  min: 50
  max: 145
  unit: mm
  note: load arm from object height, 15-120 mm objects
- name: nominal_grasp_force
  min: 16.7
  max: 50
  unit: N
  note: 50 N shared over three legs in the design example
- name: tip_material
  min: null
  max: null
  unit: null
  note: 'TPU: rigid enough to push between objects, flexible enough to survive surface
    contact and keep its shape'
references:
- doi: null
  arxiv: '2602.00935'
  title: Minimal Footprint Grasping Inspired by Ants
  year: 2026
  resolved: true
tags:
- grasp
- conform
- reach
- capture
confidence: 0.8
status: parked
restricted: false
notes: 'Overlap: blk_compliant_insect_tarsal_wrist, blk_tarsal_chain_with_torsion_spring_return,
  blk_claw_seta_hybrid_tarsal_tip, blk_paired_elastically_connected_pretarsal, and
  the tip_nail_scoop family for a sacrificial compliant tip. Difference from those:
  one segment, no claw, no tarsal chain - the compliance is bought entirely by the
  printed TPU geometry, so it is a cheap fingertip brick. New parameter is the design
  rule that the tip must taper and be set at an angle so impact does not build pressure,
  plus the 10 mm clearance budget that a printed finger needs between its rigid core
  and the table. Companion card to ''Ant tarsal pad with hair standoff'' from the
  same paper and device - split because the pad and the tip are different structures
  and different brick families. No process stated, so no FDM evidence; a monolithic
  TPU print of the tip is straightforward, hence the high confidence. bio_scale_mm
  is my estimate; the source gives no measurement for an insect tarsus.'
provenance:
  query: insect gripper
  seed: b012
  source: arxiv
  worker: b012
  batch: 3
---

# Insect tarsus-like flexible tip

Organism: Formicidae / Insecta walking leg - tarsomere and pretarsus (no intrinsic muscle in the tarsus).

Structure. A single short segment at the end of a slim leg, curved and tapering in cross-section, protruding at an angle to the gripping surface and made of one compliant material. Insects drive the real tarsus only by tendon from above, with joint spring-elasticity in some species.

Function. It lets a nearly blind animal or a blind gripper explore an object's contour before the grasp, survive impact against the object and the bin floor, and push between crowded items without damaging them.

Mechanism. Elastic bending of the one segment absorbs contact and returns the tip to shape, so it stays a pushing element and a feeler at once. The decreasing cross-section and the curved outline stop a pressure peak building up where the tip hits a surface. Under grasp force it deflects, which is what finally lets the friction pad behind it reach the object.

Scale: organism 0.5 to 2 mm; proposed brick 10 to 30 mm.

Other print evidence (not FDM):
- Single-segment tarsus-like tips printed in TPU as part of the four-leg gripper; process not stated, Sorour & Webb 2026

References:
- Minimal Footprint Grasping Inspired by Ants (2026), arXiv:2602.00935

Notes. Overlap: blk_compliant_insect_tarsal_wrist, blk_tarsal_chain_with_torsion_spring_return, blk_claw_seta_hybrid_tarsal_tip, blk_paired_elastically_connected_pretarsal, and the tip_nail_scoop family for a sacrificial compliant tip. Difference from those: one segment, no claw, no tarsal chain - the compliance is bought entirely by the printed TPU geometry, so it is a cheap fingertip brick. New parameter is the design rule that the tip must taper and be set at an angle so impact does not build pressure, plus the 10 mm clearance budget that a printed finger needs between its rigid core and the table. Companion card to 'Ant tarsal pad with hair standoff' from the same paper and device - split because the pad and the tip are different structures and different brick families. No process stated, so no FDM evidence; a monolithic TPU print of the tip is straightforward, hence the high confidence. bio_scale_mm is my estimate; the source gives no measurement for an insect tarsus.
