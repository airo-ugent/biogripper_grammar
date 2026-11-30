---
id: blk_topology_optimised_quad_constant_force
name: Topology-optimised quad constant-force mount
organism: none (engineered compliant mechanism; the source names no organism)
structure: A monolithic compliant constant-force mechanism synthesised directly from
  the desired boundary conditions by topology optimisation rather than by combining
  known positive- and negative-stiffness cells, then 3D printed; four identical cells
  are arrayed to build up the end effector that carries the tool plate (Liu 2024,
  abstract).
function: Deforms under load while returning an almost unchanged output force as the
  input displacement changes, so a tool on the plate keeps pressing at the same force
  across an irregular and uneven surface. The same flat force-displacement behaviour
  gives overload protection to the arm.
mechanism: Material is distributed so elastic stiffening is cancelled by geometric
  softening over the working stroke, leaving a near-zero-stiffness region; force regulation
  is entirely elastic, so the design needs no force sensor and no controller. Four
  cells in parallel share the plate load and let the plate settle onto an irregular
  contour, which is what holds the force flat when the surface height changes under
  the tool.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 80.0
- 140.0
fdm_evidence: []
other_print_evidence:
- compliant constant-force mechanism and the four-cell end effector built from four
  of them (material and process both unstated, '3D printing'), Liu et al. 2024
actuation:
- passive
parameters:
- name: cells per mount
  min: 4
  max: 4
  unit: count
  note: four identical CCFMs combined to form the compliant constant-force end effector
- name: plateau output force
  min: null
  max: null
  unit: N
  note: set by the optimised topology; no number at abstract level
- name: constant-force stroke
  min: null
  max: null
  unit: mm
  note: the working travel over which the output force stays flat; not in the abstract
- name: force variation across the stroke
  min: null
  max: null
  unit: N
  note: the optimisation objective (minimised force variation); value not reported
    at abstract level
- name: cell footprint
  min: null
  max: null
  unit: mm
  note: not reported; the mount is the four cells plus the plate they carry
- name: cell spacing on the plate
  min: null
  max: null
  unit: mm
  note: not reported; governs how far the plate can tilt before one cell leaves its
    plateau
references:
- doi: 10.1115/1.4065119
  arxiv: null
  title: Topology Optimization of a Compliant Constant-Force End Effector for Robotic
    Operations over Uneven Surfaces
  year: 2024
  resolved: true
tags:
- conform
- wipe
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: same job as blk_constant_force_tapered_waterbomb_panel and as card
  1 of this seed (a passive constant-force mount), and its value there is as a second,
  independent printed reference for the family rather than a new brick - the curator
  may want it merged into the waterbomb card as evidence. What it adds beyond card
  1: the topology-optimisation synthesis route (no positive/negative stiffness bookkeeping
  by hand) and the four-cells-in-parallel mounting pattern the abstract states outright,
  which is a practical way to spread a wiping plate over an uneven surface. SCALES:
  the abstract gives no dimension at all, so bio_scale_mm [40, 120] mm is the scout''s
  estimate for one cell up to the four-cell plate and must not be read as source-reported;
  print_scale_mm [80, 140] mm is chosen so four cells fit around a gripper flange
  with the tool plate on top. TASK FIT: aimed at wiping over surfaces whose height
  varies - bowl interior, pipe crown, tile field - and at soft landing without an
  F/T sensor. DOUBTS: abstract-level only, so no force, stroke or material number
  is available; both print-evidence entries say ''process unstated'' because the abstract
  says only ''3D printing''. Recommend a full-text follow-up before promotion.'
provenance:
  query: compliant end effector wiping force surface
  seed: r152
  source: s2
  worker: r152
  batch: 2
---

# Topology-optimised quad constant-force mount

Organism: none (engineered compliant mechanism; the source names no organism).

Structure. A monolithic compliant constant-force mechanism synthesised directly from the desired boundary conditions by topology optimisation rather than by combining known positive- and negative-stiffness cells, then 3D printed; four identical cells are arrayed to build up the end effector that carries the tool plate (Liu 2024, abstract).

Function. Deforms under load while returning an almost unchanged output force as the input displacement changes, so a tool on the plate keeps pressing at the same force across an irregular and uneven surface. The same flat force-displacement behaviour gives overload protection to the arm.

Mechanism. Material is distributed so elastic stiffening is cancelled by geometric softening over the working stroke, leaving a near-zero-stiffness region; force regulation is entirely elastic, so the design needs no force sensor and no controller. Four cells in parallel share the plate load and let the plate settle onto an irregular contour, which is what holds the force flat when the surface height changes under the tool.

Scale: organism 40 to 120 mm; proposed brick 80 to 140 mm.

Other print evidence (not FDM):
- compliant constant-force mechanism and the four-cell end effector built from four of them (material and process both unstated, '3D printing'), Liu et al. 2024

References:
- Topology Optimization of a Compliant Constant-Force End Effector for Robotic Operations over Uneven Surfaces (2024), doi:10.1115/1.4065119

Notes. OVERLAP: same job as blk_constant_force_tapered_waterbomb_panel and as card 1 of this seed (a passive constant-force mount), and its value there is as a second, independent printed reference for the family rather than a new brick - the curator may want it merged into the waterbomb card as evidence. What it adds beyond card 1: the topology-optimisation synthesis route (no positive/negative stiffness bookkeeping by hand) and the four-cells-in-parallel mounting pattern the abstract states outright, which is a practical way to spread a wiping plate over an uneven surface. SCALES: the abstract gives no dimension at all, so bio_scale_mm [40, 120] mm is the scout's estimate for one cell up to the four-cell plate and must not be read as source-reported; print_scale_mm [80, 140] mm is chosen so four cells fit around a gripper flange with the tool plate on top. TASK FIT: aimed at wiping over surfaces whose height varies - bowl interior, pipe crown, tile field - and at soft landing without an F/T sensor. DOUBTS: abstract-level only, so no force, stroke or material number is available; both print-evidence entries say 'process unstated' because the abstract says only '3D printing'. Recommend a full-text follow-up before promotion.
