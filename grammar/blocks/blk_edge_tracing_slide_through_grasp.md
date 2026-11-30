---
id: blk_edge_tracing_slide_through_grasp
name: Edge-tracing slide-through grasp
organism: None reported (robotic parallel-jaw edge tracing and in-gripper cloth sliding)
structure: A pinch that catches the free edge of a cloth ply and then lets the sheet
  feed through the closed fingers while normal force is held. The finger faces are
  smooth and shallow so the cloth slides rather than piles up in front of them.
function: Carries the gripper along a free edge to a corner that is occluded or out
  of view, and renews or redistributes the wiping media without ever opening the jaws,
  which is also how a soiled face of a pad is swapped mid-stroke.
mechanism: 'Held at small, controlled depth, the edge slips through the grip under
  a set normal force, so tangential slip is permitted while in-plane grip is kept;
  the benchmark paper names the two failure modes as starting on a poor edge and losing
  grasp-depth control while tracing. Visuotactile work closes that loop: a tactile
  network confirms whether an edge is held at all (about 90% edge-grasp success) and
  estimates edge pose, and the robot slides to the adjacent corner using that pose
  feedback in real time. A single-arm system reports the same trick as in-gripper
  sliding, which lets one arm do the work of two.'
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: grasp depth behind the jaw line
  min: null
  max: null
  unit: mm
  note: named in the competition survey as the control variable of edge tracing; no
    numeric value given
- name: edge-grasp success rate
  min: 0.9
  max: 0.9
  unit: fraction
  note: visuotactile edge-grasp affordance network, abstract figure
- name: jaw-face lead-in angle
  min: 0
  max: 45
  unit: deg
  note: 'proposed, not in source: chamfer that lets cloth enter the grip without folding
    it'
- name: cloth layers held during slide
  min: 1
  max: 2
  unit: plies
  note: competition text lists number of grasped layers as a driver of the drape state
- name: slide direction control bandwidth
  min: null
  max: null
  unit: Hz
  note: source says real-time tactile control, no rate reported
references:
- doi: 10.1177/02783649251414885
  arxiv: '2508.16749'
  title: 'A Dataset and Benchmark for Robotic Cloth Unfolding Grasp Selection: The
    ICRA 2024 Cloth Competition'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2212.05108'
  title: Visuotactile Affordances for Cloth Manipulation with Local Control
  year: 2022
  resolved: true
- doi: null
  arxiv: '2603.10609'
  title: Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via
    Single Robotic Arm
  year: 2026
  resolved: true
tags:
- wipe
- clean
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Engineering mechanism; the sources give a robot strategy, not an organism,
  and no print process. Closest existing bricks: blk_radular_one_way_cloth_feed_slot
  (a one-way ratcheting feed, whereas this is a bidirectional depth-controlled slide),
  blk_foamed_tpu_stable_friction_wiping_skin (friction face) and pad_bristle family
  for grip-face texture. Value added is the operating point for media handling: constant
  normal force with permitted tangential slip, plus a depth stop as the printable
  feature that keeps grasp depth fixed. bio_scale_mm 30-80 mm is my estimate of a
  robotic fingertip carrying the slide (no dimensions in the abstracts); print_scale_mm
  is the same scale, chosen as a fingertip liner brick.'
provenance:
  query: cloth unfolding
  seed: m026
  source: arxiv
  worker: m026
  batch: 3
---

# Edge-tracing slide-through grasp

Organism: None reported (robotic parallel-jaw edge tracing and in-gripper cloth sliding).

Structure. A pinch that catches the free edge of a cloth ply and then lets the sheet feed through the closed fingers while normal force is held. The finger faces are smooth and shallow so the cloth slides rather than piles up in front of them.

Function. Carries the gripper along a free edge to a corner that is occluded or out of view, and renews or redistributes the wiping media without ever opening the jaws, which is also how a soiled face of a pad is swapped mid-stroke.

Mechanism. Held at small, controlled depth, the edge slips through the grip under a set normal force, so tangential slip is permitted while in-plane grip is kept; the benchmark paper names the two failure modes as starting on a poor edge and losing grasp-depth control while tracing. Visuotactile work closes that loop: a tactile network confirms whether an edge is held at all (about 90% edge-grasp success) and estimates edge pose, and the robot slides to the adjacent corner using that pose feedback in real time. A single-arm system reports the same trick as in-gripper sliding, which lets one arm do the work of two.

Scale: organism 30 to 80 mm; proposed brick 30 to 70 mm.

References:
- A Dataset and Benchmark for Robotic Cloth Unfolding Grasp Selection: The ICRA 2024 Cloth Competition (2025), doi:10.1177/02783649251414885
- Visuotactile Affordances for Cloth Manipulation with Local Control (2022), arXiv:2212.05108
- Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm (2026), arXiv:2603.10609

Notes. Engineering mechanism; the sources give a robot strategy, not an organism, and no print process. Closest existing bricks: blk_radular_one_way_cloth_feed_slot (a one-way ratcheting feed, whereas this is a bidirectional depth-controlled slide), blk_foamed_tpu_stable_friction_wiping_skin (friction face) and pad_bristle family for grip-face texture. Value added is the operating point for media handling: constant normal force with permitted tangential slip, plus a depth stop as the printable feature that keeps grasp depth fixed. bio_scale_mm 30-80 mm is my estimate of a robotic fingertip carrying the slide (no dimensions in the abstracts); print_scale_mm is the same scale, chosen as a fingertip liner brick.
