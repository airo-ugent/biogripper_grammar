---
id: blk_preload_tuned_buckling_beam_constant
name: Preload-tuned buckling-beam constant-force mount
organism: none (engineered compliant mount; the source names no organism)
structure: 'A passive constant-force mechanism: four tilted curved beams in parallel
  forming the negative-stiffness part, several straight beams in series or parallel
  forming the positive-stiffness part, with the tool on a central moving plate and
  one terminal of the positive-stiffness set pushed by a linear stage. The passive
  part was produced as one 3D-printed ABS piece (Wu 2025).'
function: 'Holds a set pressing force against a continually changing surface with
  no force sensor and no force loop: inside its plateau the contact force stays nearly
  constant while the surface height moves, and a sudden normal jerk is taken up as
  elastic deformation. Changing the preload shifts the whole force-deformation curve,
  so one printed part covers a range of forces instead of one fixed force.'
mechanism: The straight beams give a linear positive stiffness; the curved beams buckle
  and return negative stiffness over part of their travel, and superimposing the two
  in parallel flattens the combined curve to a near-zero-stiffness plateau. Curved
  beams were chosen over straight ones because their larger usable deformation lengthens
  that plateau. Pushing the positive-stiffness terminal up or down re-levels the plateau
  force, and that same terminal plus an inclination sensor also absorbs the gravity
  term when the wrist is not vertical.
bio_scale_mm:
- 14.0
- 18.0
print_scale_mm:
- 70.0
- 120.0
fdm_evidence: []
other_print_evidence:
- passive constant-force mechanism (ABS, '3D printing', process unstated), Wu et al.
  2025
actuation:
- passive
- servo
parameters:
- name: negative-stiffness curved beam count
  min: 4
  max: 4
  unit: count
  note: four parallel-connected tilted curve beams
- name: positive-stiffness straight beam count
  min: null
  max: null
  unit: count
  note: '''several straight beams connected in series or parallel''; the number is
    not given in the fetched text'
- name: preload displacement tuning window
  min: -14
  max: 4
  unit: mm
  note: window used in the paper; the maximum window that keeps the safety factor
    above 1.0 is -18 to 9 mm
- name: minimum safety factor over the tuning window
  min: 1.0
  max: 1.4
  unit: '-'
  note: simulation floor of 1.0 to avoid material failure; 1.4 at the chosen -14 to
    4 mm window
- name: constant-force plateau stroke
  min: null
  max: null
  unit: mm
  note: set by the curved-beam buckling travel; the length is in the optimised table,
    not in the fetched text
- name: plateau contact force
  min: null
  max: null
  unit: N
  note: shifted by the preload terminal; value reported past the fetched window
- name: integrated strain-gauge displacement read
  min: 0.35
  max: 0.4
  unit: mm
  note: 0.02 V gauge resolution maps to 0.35 mm on the deformation read and 0.40 mm
    on the preload read
- name: curved beam tilt and curvature
  min: null
  max: null
  unit: deg
  note: genetic-algorithm optimised for minimum force variation; values in the supplementary
    table
references:
- doi: 10.34133/cbsystems.0251
  arxiv: null
  title: Robotic Ultrasound Scanning End-Effector with Adjustable Constant Contact
    Force
  year: 2025
  resolved: true
tags:
- conform
- wipe
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: blk_constant_force_tapered_waterbomb_panel (promoted, brick wrist_waterbomb)
  also gives a zero-stiffness plateau, but there the level is fixed by the crease
  geometry of a thin shell; this card''s contribution is a bulk-flexure route whose
  plateau force is retuned in situ by a preload terminal, which is what a wiping brick
  needs when the cloth is loaded or the media changes. Also overlaps blk_series_bistable_arches_with_negative
  (combination in series there, parallel here, and no snap-through latch) and blk_shear_loaded_elastomer_pad_rcc_mount
  (parked; shear compliance with no plateau at all). SCALES: bio_scale_mm [14, 18]
  mm are not an organism size - the source reports no footprint, so the pair carries
  the two magnitudes of the reported preload-displacement window (4 mm and 14 mm used,
  18 mm at the safety-factor limit); flag for the curator. print_scale_mm [70, 120]
  mm is a wrist plate that sits between an ISO-50/RM49 flange and a wiping pad so
  the tool axis stays on one point while the plateau works; no printed size is reported
  by the source. TASK FIT: the plateau is the direct answer to holding a held cloth
  at constant normal force over a concave bowl, a 63 mm convex pipe and an inside
  corner without force control, and it buffers the sudden load spike when the pad
  drops into a gap. DOUBTS: the source''s application is ultrasound on skin, not cleaning;
  the ABS print process is unstated, so no FDM evidence is claimed; the active half
  of the paper (two step-motor stages, strain gauges, MPU6050) is optional - the passive
  part regulates open loop, and the preload could be a printed jackscrew or a set
  of shim stacks rather than a servo stage.'
provenance:
  query: compliant end effector wiping force surface
  seed: r152
  source: s2
  worker: r152
  batch: 2
---

# Preload-tuned buckling-beam constant-force mount

Organism: none (engineered compliant mount; the source names no organism).

Structure. A passive constant-force mechanism: four tilted curved beams in parallel forming the negative-stiffness part, several straight beams in series or parallel forming the positive-stiffness part, with the tool on a central moving plate and one terminal of the positive-stiffness set pushed by a linear stage. The passive part was produced as one 3D-printed ABS piece (Wu 2025).

Function. Holds a set pressing force against a continually changing surface with no force sensor and no force loop: inside its plateau the contact force stays nearly constant while the surface height moves, and a sudden normal jerk is taken up as elastic deformation. Changing the preload shifts the whole force-deformation curve, so one printed part covers a range of forces instead of one fixed force.

Mechanism. The straight beams give a linear positive stiffness; the curved beams buckle and return negative stiffness over part of their travel, and superimposing the two in parallel flattens the combined curve to a near-zero-stiffness plateau. Curved beams were chosen over straight ones because their larger usable deformation lengthens that plateau. Pushing the positive-stiffness terminal up or down re-levels the plateau force, and that same terminal plus an inclination sensor also absorbs the gravity term when the wrist is not vertical.

Scale: organism 14 to 18 mm; proposed brick 70 to 120 mm.

Other print evidence (not FDM):
- passive constant-force mechanism (ABS, '3D printing', process unstated), Wu et al. 2025

References:
- Robotic Ultrasound Scanning End-Effector with Adjustable Constant Contact Force (2025), doi:10.34133/cbsystems.0251

Notes. OVERLAP: blk_constant_force_tapered_waterbomb_panel (promoted, brick wrist_waterbomb) also gives a zero-stiffness plateau, but there the level is fixed by the crease geometry of a thin shell; this card's contribution is a bulk-flexure route whose plateau force is retuned in situ by a preload terminal, which is what a wiping brick needs when the cloth is loaded or the media changes. Also overlaps blk_series_bistable_arches_with_negative (combination in series there, parallel here, and no snap-through latch) and blk_shear_loaded_elastomer_pad_rcc_mount (parked; shear compliance with no plateau at all). SCALES: bio_scale_mm [14, 18] mm are not an organism size - the source reports no footprint, so the pair carries the two magnitudes of the reported preload-displacement window (4 mm and 14 mm used, 18 mm at the safety-factor limit); flag for the curator. print_scale_mm [70, 120] mm is a wrist plate that sits between an ISO-50/RM49 flange and a wiping pad so the tool axis stays on one point while the plateau works; no printed size is reported by the source. TASK FIT: the plateau is the direct answer to holding a held cloth at constant normal force over a concave bowl, a 63 mm convex pipe and an inside corner without force control, and it buffers the sudden load spike when the pad drops into a gap. DOUBTS: the source's application is ultrasound on skin, not cleaning; the ABS print process is unstated, so no FDM evidence is claimed; the active half of the paper (two step-motor stages, strain gauges, MPU6050) is optional - the passive part regulates open loop, and the preload could be a printed jackscrew or a set of shim stacks rather than a servo stage.
