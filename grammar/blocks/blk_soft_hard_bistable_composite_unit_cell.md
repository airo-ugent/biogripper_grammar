---
id: blk_soft_hard_bistable_composite_unit_cell
name: Soft-hard bistable composite unit cell
organism: none (engineered soft/hard cell; the paper lists earwig wings, mantis shrimp
  dactyl heels and Venus flytrap leaves as the natural bistables)
structure: A single unit cell that pairs a soft phase (TPU, or TPE) with a rigid printed
  phase (PLA chosen, with PETG and ABS also specified) so one element holds both a
  compliant and a rigid stable configuration.
function: Absorbs shock and conforms while unloaded, then latches into a high-stiffness
  state that carries load with no continuous energy input; the paper proposes it for
  joints that must go rigid under load.
mechanism: In stable state 1 the elastomer dominates and the cell flexes; driving
  the load up rotates the cell until the rigid phase takes the force and the geometry
  post-buckles into stable state 2, a rigid configuration that resists further deformation.
  Because the transition is bistable rather than plastic, the cell switches back without
  material degradation, and the soft-to-hard proportion sets where the transition
  lands and how much energy it absorbs. COMSOL unit-cell simulations and compression
  prototypes were tested from 1 N up to 80 N.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- bistable soft/hard composite unit-cell prototypes, '3D-printed' with the process
  not stated for the authors' own parts, Zouhri 2024
actuation:
- passive
- host_jaw
parameters:
- name: hard to soft phase ratio
  min: 30
  max: 70
  unit: '%'
  note: proposed; the paper says the stiffness and strength are tuned by optimising
    the proportion of soft and hard material
- name: unit cell edge
  min: 20
  max: 60
  unit: mm
  note: proposed gripper-segment size; the paper gives no cell dimensions in the supplied
    text
- name: soft wall thickness
  min: 1
  max: 4
  unit: mm
  note: proposed for a dual-extrusion TPU wall
- name: soft phase modulus
  min: 10
  max: 100
  unit: MPa
  note: reported for TPU in the paper's material survey (TPE 10-50 MPa)
- name: rigid phase modulus
  min: 2000
  max: 2300
  unit: MPa
  note: reported for PETG in the paper's material survey (PLA given as 2.7-16 GPa,
    ABS 1.1-2.7 GPa)
- name: rigid phase elongation at break
  min: 300
  max: 300
  unit: '%'
  note: reported for PETG, with 50-60 MPa tensile strength; the basis for choosing
    PETG over PLA for a snap element
- name: test load range
  min: 1
  max: 80
  unit: N
  note: reported ramp on the universal testing machine
references:
- doi: 10.3390/ma17174280
  arxiv: null
  title: 'Innovative Bistable Composites for Aerospace and High-Stress Applications:
    Integrating Soft and Hard Materials in Experimental, Modeling, and Simulation
    Studies'
  year: 2024
  resolved: true
tags:
- stiffen
- lock
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'The supplied full text is the first 20k characters and stops inside the model
  description, so the print process, printer and specimen dimensions of the authors''
  own prototypes are not quotable; that is why the print evidence sits in other_print_evidence
  and confidence is capped. The material table is the paper''s own literature survey
  rather than measurements, but it is one of the few sources in this seed that names
  PETG numbers (2-2.3 GPa, 300 % elongation, 50-60 MPa) next to TPU, so it supports
  a dual-material brick spec. Overlap: blk_bistable_snap_through_wrist_orientation,
  blk_series_bistable_arches_with_negative_stiffness and blk_engage_disengage_bistable_arch_lock
  are single-material bistables; blk_impact_latched_bistable_arch_gripper shares the
  zero-power latch. The new angle is a compliant-to-rigid transition set by the soft/hard
  ratio inside one cell, relevant to stiffness switching for a pad that must conform
  to a convex pipe and then stay rigid while wiping. No organism: the paper''s only
  biological statement is that earwig wings, a mantis shrimp dactyl heel and the Venus
  flytrap leaf are natural bistables, recorded above without extending the analogy.
  The paper calls its meshing method finite difference, which reads as a slip for
  a tetrahedral-mesh finite-element model; a small reliability flag.'
provenance:
  query: 3D printed bistable beam snap-through PETG
  seed: t019
  source: openalex
  worker: t019
  batch: 2
---

# Soft-hard bistable composite unit cell

Organism: none (engineered soft/hard cell; the paper lists earwig wings, mantis shrimp dactyl heels and Venus flytrap leaves as the natural bistables).

Structure. A single unit cell that pairs a soft phase (TPU, or TPE) with a rigid printed phase (PLA chosen, with PETG and ABS also specified) so one element holds both a compliant and a rigid stable configuration.

Function. Absorbs shock and conforms while unloaded, then latches into a high-stiffness state that carries load with no continuous energy input; the paper proposes it for joints that must go rigid under load.

Mechanism. In stable state 1 the elastomer dominates and the cell flexes; driving the load up rotates the cell until the rigid phase takes the force and the geometry post-buckles into stable state 2, a rigid configuration that resists further deformation. Because the transition is bistable rather than plastic, the cell switches back without material degradation, and the soft-to-hard proportion sets where the transition lands and how much energy it absorbs. COMSOL unit-cell simulations and compression prototypes were tested from 1 N up to 80 N.

Scale: organism 20 to 60 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- bistable soft/hard composite unit-cell prototypes, '3D-printed' with the process not stated for the authors' own parts, Zouhri 2024

References:
- Innovative Bistable Composites for Aerospace and High-Stress Applications: Integrating Soft and Hard Materials in Experimental, Modeling, and Simulation Studies (2024), doi:10.3390/ma17174280

Notes. The supplied full text is the first 20k characters and stops inside the model description, so the print process, printer and specimen dimensions of the authors' own prototypes are not quotable; that is why the print evidence sits in other_print_evidence and confidence is capped. The material table is the paper's own literature survey rather than measurements, but it is one of the few sources in this seed that names PETG numbers (2-2.3 GPa, 300 % elongation, 50-60 MPa) next to TPU, so it supports a dual-material brick spec. Overlap: blk_bistable_snap_through_wrist_orientation, blk_series_bistable_arches_with_negative_stiffness and blk_engage_disengage_bistable_arch_lock are single-material bistables; blk_impact_latched_bistable_arch_gripper shares the zero-power latch. The new angle is a compliant-to-rigid transition set by the soft/hard ratio inside one cell, relevant to stiffness switching for a pad that must conform to a convex pipe and then stay rigid while wiping. No organism: the paper's only biological statement is that earwig wings, a mantis shrimp dactyl heel and the Venus flytrap leaf are natural bistables, recorded above without extending the analogy. The paper calls its meshing method finite difference, which reads as a slip for a tetrahedral-mesh finite-element model; a small reliability flag.
