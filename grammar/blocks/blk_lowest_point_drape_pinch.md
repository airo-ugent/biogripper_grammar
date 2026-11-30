---
id: blk_lowest_point_drape_pinch
name: Lowest-point drape pinch
organism: Homo sapiens (lifting a crumpled garment by its highest point, then grasping
  its lowest)
structure: 'A single-point pinch tip that meets a hanging sheet at its lowest protrusion
  and captures one ply only: a narrow sharp leading lip, with a shoulder behind it
  that limits how deep the jaw enters the drape.'
function: Picks a limp sheet up off nothing and spreads it in the air; iterated, the
  grasp walks to the garment's extremities (hem, sleeve, corner), which is the shortest
  route to the two grasps that unfold it.
mechanism: 'Gravity puts the free drape in tension, so the lowest protrusion is a
  taut single layer a pinch can catch, while slack zones stay limp and fold away;
  one pipeline scores candidate points directly by local cloth flatness and grasping
  direction, and older work reads wrinkle roughness and key-part contours for the
  same purpose. The failure mode is Euclidean closeness of two cloth regions: a deep
  jaw takes both plies and the unfold stalls, so capture depth and layer count, not
  force, decide success. Iterated lowest-point grasping is reported to converge onto
  a discrete set of extremities, which is what makes the simple heuristic enough.'
bio_scale_mm:
- 200.0
- 700.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- tendon
- passive
parameters:
- name: ply count captured per pinch
  min: 1
  max: 2
  unit: plies
  note: competition text lists number of grasped layers among the state variables;
    single-layer is the goal
- name: jaw entry depth into the drape
  min: 1
  max: 10
  unit: mm
  note: proposed depth-stop range; source names grasp depth as critical without numbers
- name: leading lip width
  min: 1
  max: 6
  unit: mm
  note: 'proposed: narrow enough to part a single ply, thick enough for TPU or PETG
    at 0.4 mm nozzle'
- name: unfolding success rate
  min: 0.84
  max: 0.84
  unit: fraction
  note: flatness-based grasp-point selection deployed on a Baxter for clothes grasping
    and unfolding
- name: final stretched coverage
  min: 0.6
  max: 0.6
  unit: fraction of flat area
  note: 'winning ICRA 2024 competition average: single-attempt grasp selection still
    leaves 40% of the sheet unflattened'
references:
- doi: 10.1177/02783649251414885
  arxiv: '2508.16749'
  title: 'A Dataset and Benchmark for Robotic Cloth Unfolding Grasp Selection: The
    ICRA 2024 Cloth Competition'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2305.03259'
  title: Clothes Grasping and Unfolding Based on RGB-D Semantic Segmentation
  year: 2023
  resolved: true
- doi: null
  arxiv: '1706.06694'
  title: Recognition of Grasp Points for Clothes Manipulation under unconstrained
    Conditions
  year: 2017
  resolved: true
- doi: null
  arxiv: '2602.16675'
  title: 'Learning to unfold cloth: Scaling up world models to deformable object manipulation'
  year: 2026
  resolved: true
tags:
- grasp
- capture
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap with blk_point_line_plane_cloth_oppositional, blk_thumb_index_snap_pinch_fabric_cusp_grasp,
  blk_fabric_ply_buckling_limited_layer_catch and blk_substrate_anvil_wedge_grasp_of_limp:
  those cover catching limp sheets against a substrate. The new content is the no-substrate
  case (drape in tension under gravity) and the explicit criterion that single-ply
  capture and local flatness, not grip force, gate success, which argues for a printed
  depth stop rather than a sharper hook. bio_scale_mm 200-700 mm is my estimate for
  a hanging garment''s drape length; sources give 34 garments with no millimetre dimensions.
  print_scale_mm 25-60 mm chosen as a fingertip or tip-insert scale.'
provenance:
  query: cloth unfolding
  seed: m026
  source: arxiv
  worker: m026
  batch: 3
---

# Lowest-point drape pinch

Organism: Homo sapiens (lifting a crumpled garment by its highest point, then grasping its lowest).

Structure. A single-point pinch tip that meets a hanging sheet at its lowest protrusion and captures one ply only: a narrow sharp leading lip, with a shoulder behind it that limits how deep the jaw enters the drape.

Function. Picks a limp sheet up off nothing and spreads it in the air; iterated, the grasp walks to the garment's extremities (hem, sleeve, corner), which is the shortest route to the two grasps that unfold it.

Mechanism. Gravity puts the free drape in tension, so the lowest protrusion is a taut single layer a pinch can catch, while slack zones stay limp and fold away; one pipeline scores candidate points directly by local cloth flatness and grasping direction, and older work reads wrinkle roughness and key-part contours for the same purpose. The failure mode is Euclidean closeness of two cloth regions: a deep jaw takes both plies and the unfold stalls, so capture depth and layer count, not force, decide success. Iterated lowest-point grasping is reported to converge onto a discrete set of extremities, which is what makes the simple heuristic enough.

Scale: organism 200 to 700 mm; proposed brick 25 to 60 mm.

References:
- A Dataset and Benchmark for Robotic Cloth Unfolding Grasp Selection: The ICRA 2024 Cloth Competition (2025), doi:10.1177/02783649251414885
- Clothes Grasping and Unfolding Based on RGB-D Semantic Segmentation (2023), arXiv:2305.03259
- Recognition of Grasp Points for Clothes Manipulation under unconstrained Conditions (2017), arXiv:1706.06694
- Learning to unfold cloth: Scaling up world models to deformable object manipulation (2026), arXiv:2602.16675

Notes. Overlap with blk_point_line_plane_cloth_oppositional, blk_thumb_index_snap_pinch_fabric_cusp_grasp, blk_fabric_ply_buckling_limited_layer_catch and blk_substrate_anvil_wedge_grasp_of_limp: those cover catching limp sheets against a substrate. The new content is the no-substrate case (drape in tension under gravity) and the explicit criterion that single-ply capture and local flatness, not grip force, gate success, which argues for a printed depth stop rather than a sharper hook. bio_scale_mm 200-700 mm is my estimate for a hanging garment's drape length; sources give 34 garments with no millimetre dimensions. print_scale_mm 25-60 mm chosen as a fingertip or tip-insert scale.
