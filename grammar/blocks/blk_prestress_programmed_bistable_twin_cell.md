---
id: blk_prestress_programmed_bistable_twin_cell
name: Prestress-programmed bistable twin-cell array
organism: Felis catus (domestic cat), tongue barbs, named in the source as the inspiration
  for the pre-stress programming element; the load-bearing model is a tensegrity cell
structure: A metamaterial cell built as a tensegrity, with flexible members held in
  compression by internal tension so the cell can be dialled to any of several pre-stress
  levels during integrated rigid-flexible fabrication. Cells are paired into a twin
  unit and assembled into a nine-cell array.
function: One printed array switches in service between a monostable self-returning
  response and a bistable snapping latching response, with several distinct critical
  forces at which each state gives way. For a gripper this is a fingertip or wrist
  block whose snap threshold and collapse depth are set at print time and reset by
  re-tensioning rather than reprinting.
mechanism: Pre-stress shifts the cell's force-displacement curve so its post-buckling
  energy well appears or disappears, and above a threshold the cell turns bistable
  and snaps. Because pre-stress is programmed per cell, each snap has its own critical
  force, so a nine-cell array spans a wide stiffness range with soft-to-rigid transitions
  and controlled collapse ratios under one indentation. The array is reported isotropic
  with Poisson ratio minus one, so it dilates away from the indenter and resists penetration
  without a tool.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- other
parameters:
- name: array_cells
  min: 2
  max: 9
  unit: count
  note: the twin-cell unit demonstrates the monostable-to-bistable switch; the nine-cell
    array demonstrates stiffness range and indentation resistance
- name: prestress_levels
  min: null
  max: null
  unit: count
  note: abstract says multilevel pre-stress control for each cell but gives neither
    a number of levels nor tension values; this is the parameter a template must sweep
- name: critical_force_levels
  min: null
  max: null
  unit: N
  note: abstract reports multilevel critical-force functions for the bistable states
    with no newton values; the batch's snap-force gap sits here
- name: poisson_ratio
  min: -1
  max: -1
  unit: ratio
  note: nu = -1 reported for the isotropic nine-cell array
- name: collapse_ratio
  min: null
  max: null
  unit: ratio
  note: controlled collapse ratios stated through stiffness control, values not given
- name: stiffness_range
  min: null
  max: null
  unit: N/mm
  note: a wide range of adjustable stiffness levels with varied force-displacement
    shapes and no additional tools; no numbers in the accessible abstract
references:
- doi: 10.1002/adfm.202420892
  arxiv: null
  title: Tensegrity‐Inspired Pre‐Stress Control for Programmable Multistability and
    Stiffness in Mechanical Metamaterials
  year: 2024
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'Abstract-only: no cached full text for this hit and the publisher PDF was
  not reachable from a scout seat, so nothing below the abstract is verified. bio_scale_mm
  [0, 0] is an explicit not-reported marker, not a size: the source gives no dimension
  for the cat barb and none for its cells. print_scale_mm [25, 45] is my proposal
  for a 3x3 cell array sized as a fingertip pad, taking the cell count from the nine-cell
  array. NO PRINT EVIDENCE RECORDED: the abstract says only a rigid-flexible fabrication
  process and integrated fabrication, never FDM, fused filament or a printer, so by
  the batch rule both evidence lists are empty and confidence is held at 0.4. The
  cat is a shape inspiration for the pre-stress element only, so this does not restate
  the bristle mechanism of pad_bristle (whose cat source is blk_cat_tongue_cavo_papillae_comb).
  Real overlap is with tip_bistable, which gains a post-print snap threshold here
  rather than a geometry-only one, and with wrist_buckle_ring for the bimodal soft/stiff
  response; it also speaks to return_strip, since a monostable cell is exactly a printed
  antagonist return. Worth a follow-up query for its measured critical forces.'
provenance:
  query: multistable mechanical metamaterial fused deposition modeling
  seed: s013
  source: openalex
  worker: s013
  batch: 4
---

# Prestress-programmed bistable twin-cell array

Organism: Felis catus (domestic cat), tongue barbs, named in the source as the inspiration for the pre-stress programming element; the load-bearing model is a tensegrity cell.

Structure. A metamaterial cell built as a tensegrity, with flexible members held in compression by internal tension so the cell can be dialled to any of several pre-stress levels during integrated rigid-flexible fabrication. Cells are paired into a twin unit and assembled into a nine-cell array.

Function. One printed array switches in service between a monostable self-returning response and a bistable snapping latching response, with several distinct critical forces at which each state gives way. For a gripper this is a fingertip or wrist block whose snap threshold and collapse depth are set at print time and reset by re-tensioning rather than reprinting.

Mechanism. Pre-stress shifts the cell's force-displacement curve so its post-buckling energy well appears or disappears, and above a threshold the cell turns bistable and snaps. Because pre-stress is programmed per cell, each snap has its own critical force, so a nine-cell array spans a wide stiffness range with soft-to-rigid transitions and controlled collapse ratios under one indentation. The array is reported isotropic with Poisson ratio minus one, so it dilates away from the indenter and resists penetration without a tool.

Scale: organism 0 to 0 mm; proposed brick 25 to 45 mm.

References:
- Tensegrity‐Inspired Pre‐Stress Control for Programmable Multistability and Stiffness in Mechanical Metamaterials (2024), doi:10.1002/adfm.202420892

Notes. Abstract-only: no cached full text for this hit and the publisher PDF was not reachable from a scout seat, so nothing below the abstract is verified. bio_scale_mm [0, 0] is an explicit not-reported marker, not a size: the source gives no dimension for the cat barb and none for its cells. print_scale_mm [25, 45] is my proposal for a 3x3 cell array sized as a fingertip pad, taking the cell count from the nine-cell array. NO PRINT EVIDENCE RECORDED: the abstract says only a rigid-flexible fabrication process and integrated fabrication, never FDM, fused filament or a printer, so by the batch rule both evidence lists are empty and confidence is held at 0.4. The cat is a shape inspiration for the pre-stress element only, so this does not restate the bristle mechanism of pad_bristle (whose cat source is blk_cat_tongue_cavo_papillae_comb). Real overlap is with tip_bistable, which gains a post-print snap threshold here rather than a geometry-only one, and with wrist_buckle_ring for the bimodal soft/stiff response; it also speaks to return_strip, since a monostable cell is exactly a printed antagonist return. Worth a follow-up query for its measured critical forces.
