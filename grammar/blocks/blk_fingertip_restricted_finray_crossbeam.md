---
id: blk_fingertip_restricted_finray_crossbeam
name: Fingertip-restricted FinRay crossbeam laminae
organism: Actinopterygii (ray-finned fish fin endoskeleton, lepidotrichia)
structure: Parallel mineralised rays run along the fin, each built as a thin outer
  shell stiffened inside by spaced crossbeams and split sheets, with elastic membranes
  linking neighbouring rays. Beam thickness and spacing change along the ray, so the
  structure is stiff near the body and soft toward the free edge.
function: Gives a thin appendage that carries propulsive and steering loads without
  collapsing while still bending locally, and distributes contact pressure along its
  length rather than at one point.
mechanism: The crossbeams act as spaced shear webs between two shells, so the section
  resists bending by axial shell load yet shears easily where the webs are thin or
  absent. Grading the web spacing places compliance where contact load arrives and
  keeps the root rigid. A printed FinRay replaces shell and web with one continuous
  TPU lattice whose voids let the section collapse predictably against a curved object.
bio_scale_mm:
- 3.0
- 15.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence:
- TPU 95A FinRay fingertip geometry restricted to the fruit-contact region of a two-jaw
  gripper with a rigid PLA body, Bhourji et al. 2026
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: fingertip contact span
  min: 29
  max: 32
  unit: mm
  note: fruit diameter 30.25 +/- 1.30 mm, the curvature the two FinRay fingertips
    must wrap
- name: grip normal force
  min: 3.47
  max: 4.37
  unit: N
  note: measured human grip force that the servo current limit is set to reproduce
- name: peak stress in fin section
  min: 0.24
  max: 0.24
  unit: MPa
  note: FEA von Mises at 3.92 N, used by the authors as the damage-free ceiling
- name: rigid-to-compliant boundary
  min: 0.4
  max: 0.7
  unit: fraction of finger length
  note: the compliant FinRay geometry is restricted to the fruit-contact fingertip
    region and the rest is rigid PLA; the source gives the restriction but not the
    number, so this is my proposed template span
references:
- doi: null
  arxiv: '2610.18160'
  title: Force Sensor-Based Picking Pattern Analysis and Two-Jaw Gripper Design for
    Cherry Tomato Robotic Harvesting in Greenhouse
  year: 2026
  resolved: true
tags:
- conform
- grasp
- wrap
confidence: 0.72
status: verified
restricted: false
notes: 'OVERLAP: the mechanism is already brick fin_ray (status available, source
  blk_fin_ray) and card blk_fish_fin_ray_crossbeam_conforming_finger. New content
  is only (a) FDM evidence, TPU 95A, (b) the fingertip-restricted variant that pairs
  a FinRay tip with a rigid PLA body, i.e. a FinRay that is stiff at its root by construction,
  and (c) an absolute load and stress budget for the section. bio_scale_mm is NOT
  reported by this source (no fish morphometrics in the text); the range is a nominal
  ray-segment scale and must be treated as unverified, or sourced from the existing
  fin_ray card. Doubt: lamina thickness, rib gap, rib count and finger length are
  absent from the retrieved 20,000-character excerpt, which stops before the gripper
  design section, so no geometric FinRay parameters can be quoted from it. Picking
  success is 86.0% in the hits-file abstract and 85.0% in the paper''s own abstract.'
provenance:
  query: Dynamixel gripper
  seed: v001
  source: arxiv
  worker: v001
  batch: 2
---

# Fingertip-restricted FinRay crossbeam laminae

Organism: Actinopterygii (ray-finned fish fin endoskeleton, lepidotrichia).

Structure. Parallel mineralised rays run along the fin, each built as a thin outer shell stiffened inside by spaced crossbeams and split sheets, with elastic membranes linking neighbouring rays. Beam thickness and spacing change along the ray, so the structure is stiff near the body and soft toward the free edge.

Function. Gives a thin appendage that carries propulsive and steering loads without collapsing while still bending locally, and distributes contact pressure along its length rather than at one point.

Mechanism. The crossbeams act as spaced shear webs between two shells, so the section resists bending by axial shell load yet shears easily where the webs are thin or absent. Grading the web spacing places compliance where contact load arrives and keeps the root rigid. A printed FinRay replaces shell and web with one continuous TPU lattice whose voids let the section collapse predictably against a curved object.

Scale: organism 3 to 15 mm; proposed brick 20 to 40 mm.

FDM evidence:
- TPU 95A FinRay fingertip geometry restricted to the fruit-contact region of a two-jaw gripper with a rigid PLA body, Bhourji et al. 2026

References:
- Force Sensor-Based Picking Pattern Analysis and Two-Jaw Gripper Design for Cherry Tomato Robotic Harvesting in Greenhouse (2026), arXiv:2610.18160

Notes. OVERLAP: the mechanism is already brick fin_ray (status available, source blk_fin_ray) and card blk_fish_fin_ray_crossbeam_conforming_finger. New content is only (a) FDM evidence, TPU 95A, (b) the fingertip-restricted variant that pairs a FinRay tip with a rigid PLA body, i.e. a FinRay that is stiff at its root by construction, and (c) an absolute load and stress budget for the section. bio_scale_mm is NOT reported by this source (no fish morphometrics in the text); the range is a nominal ray-segment scale and must be treated as unverified, or sourced from the existing fin_ray card. Doubt: lamina thickness, rib gap, rib count and finger length are absent from the retrieved 20,000-character excerpt, which stops before the gripper design section, so no geometric FinRay parameters can be quoted from it. Picking success is 86.0% in the hits-file abstract and 85.0% in the paper's own abstract.
