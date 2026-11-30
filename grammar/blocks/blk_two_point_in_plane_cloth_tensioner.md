---
id: blk_two_point_in_plane_cloth_tensioner
name: Two-point in-plane cloth tensioner
organism: None reported (bimanual stretch primitive in cloth-unfolding benchmarks)
structure: Two pinned grasps that pull the sheet taut along the line between them,
  with the span held at the largest value the cloth survives, and a passive compliance
  at each pin so the taut plane can follow a curved surface.
function: 'Remains the workhorse of unfolding and of holding media flat: in-plane
  tension suppresses buckling, so the wiping contact stays uniform over a curved or
  concave surface instead of folding over itself.'
mechanism: 'Both the fling system and the ICRA benchmark fix the stretch step and
  learn only where to grasp, so a well-placed pair of pin points plus a stretch is
  sufficient to unfold in the air, with gravity removing the rest of the slack; a
  policy-gradient framework makes the same quantity its objective, maximising the
  garment''s projected surface area. Read as a brick, the part that is new is the
  carrier rather than the tension: pins whose spacing and jaw plane stay valid while
  the surface curves away beneath them. The 6-DoF result says the orientation of that
  plane matters as much as the point, since roll, pitch and yaw are regressed jointly
  with the grasp location and then executed as a final stretch.'
bio_scale_mm:
- 300.0
- 1000.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
- passive
parameters:
- name: pin-to-pin span
  min: null
  max: null
  unit: mm
  note: FlingBot bounds grasp width by reach and a minimum safe inter-arm distance;
    no millimetres given
- name: jaw plane roll and pitch at stretch
  min: null
  max: null
  unit: deg
  note: CeDiRNet-6DoF regresses roll, pitch and yaw as sine/cosine pairs; ranges not
    stated in what I read
- name: stretch limit
  min: null
  max: null
  unit: fraction of cloth length
  note: 'source: stretch as much as possible without tearing the cloth; no strain
    value reported'
- name: projected area gained per action
  min: 0.0
  max: 0.6
  unit: fraction
  note: delta-coverage reward in FlingBot and area objective in ClothPPO; competition
    winner reached 0.60 mean coverage
- name: compliance at each pin
  min: 2
  max: 15
  unit: mm
  note: 'proposed, not in source: travel that lets both pins follow curvature while
    tensioning'
references:
- doi: null
  arxiv: '2105.03655'
  title: 'FlingBot: The Unreasonable Effectiveness of Dynamic Manipulation for Cloth
    Unfolding'
  year: 2021
  resolved: true
- doi: 10.1177/02783649251414885
  arxiv: '2508.16749'
  title: 'A Dataset and Benchmark for Robotic Cloth Unfolding Grasp Selection: The
    ICRA 2024 Cloth Competition'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2405.04549'
  title: 'ClothPPO: A Proximal Policy Optimization Enhancing Framework for Robotic
    Cloth Manipulation with Observation-Aligned Action Spaces'
  year: 2024
  resolved: true
- doi: 10.1109/tcyb.2026.3732543
  arxiv: '2609.31452'
  title: Vision-Based 6-DoF Grasp Pose Estimation for Robot Cloth Unfolding
  year: 2026
  resolved: true
tags:
- wrap
- conform
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: Overlap with blk_pivoting_sheet_clamp_grid_for_draping (a clamp grid that drapes
  a sheet), blk_mechanically_coupled_finger_spread_drive and blk_lead_screw_crank_metacarpal_spread_row
  (how to set a spread), blk_passive_self_aligning_wiper_wrist_pad (how to keep the
  plane on the surface). Contribution is evidence that tension plus jaw-plane orientation
  is the controllable variable for flat contact, i.e. the case for a two-pin tension
  head over a continuous pad. bio_scale_mm 300-1000 mm estimated from the garments
  being stretched; no millimetres in the sources. print_scale_mm 60-140 mm as a two-finger
  span or fingertip pair on a cobot gripper.
provenance:
  query: cloth unfolding
  seed: m026
  source: arxiv
  worker: m026
  batch: 3
---

# Two-point in-plane cloth tensioner

Organism: None reported (bimanual stretch primitive in cloth-unfolding benchmarks).

Structure. Two pinned grasps that pull the sheet taut along the line between them, with the span held at the largest value the cloth survives, and a passive compliance at each pin so the taut plane can follow a curved surface.

Function. Remains the workhorse of unfolding and of holding media flat: in-plane tension suppresses buckling, so the wiping contact stays uniform over a curved or concave surface instead of folding over itself.

Mechanism. Both the fling system and the ICRA benchmark fix the stretch step and learn only where to grasp, so a well-placed pair of pin points plus a stretch is sufficient to unfold in the air, with gravity removing the rest of the slack; a policy-gradient framework makes the same quantity its objective, maximising the garment's projected surface area. Read as a brick, the part that is new is the carrier rather than the tension: pins whose spacing and jaw plane stay valid while the surface curves away beneath them. The 6-DoF result says the orientation of that plane matters as much as the point, since roll, pitch and yaw are regressed jointly with the grasp location and then executed as a final stretch.

Scale: organism 300 to 1000 mm; proposed brick 60 to 140 mm.

References:
- FlingBot: The Unreasonable Effectiveness of Dynamic Manipulation for Cloth Unfolding (2021), arXiv:2105.03655
- A Dataset and Benchmark for Robotic Cloth Unfolding Grasp Selection: The ICRA 2024 Cloth Competition (2025), doi:10.1177/02783649251414885
- ClothPPO: A Proximal Policy Optimization Enhancing Framework for Robotic Cloth Manipulation with Observation-Aligned Action Spaces (2024), arXiv:2405.04549
- Vision-Based 6-DoF Grasp Pose Estimation for Robot Cloth Unfolding (2026), doi:10.1109/tcyb.2026.3732543

Notes. Overlap with blk_pivoting_sheet_clamp_grid_for_draping (a clamp grid that drapes a sheet), blk_mechanically_coupled_finger_spread_drive and blk_lead_screw_crank_metacarpal_spread_row (how to set a spread), blk_passive_self_aligning_wiper_wrist_pad (how to keep the plane on the surface). Contribution is evidence that tension plus jaw-plane orientation is the controllable variable for flat contact, i.e. the case for a two-pin tension head over a continuous pad. bio_scale_mm 300-1000 mm estimated from the garments being stretched; no millimetres in the sources. print_scale_mm 60-140 mm as a two-finger span or fingertip pair on a cobot gripper.
