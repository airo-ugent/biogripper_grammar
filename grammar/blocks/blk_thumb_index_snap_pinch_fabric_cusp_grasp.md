---
id: blk_thumb_index_snap_pinch_fabric_cusp_grasp
name: Thumb-index snap-pinch fabric cusp grasp
organism: Homo sapiens (thumb-index finger pinch)
structure: A pair of semi-rigid, prestressed finger beams that bow outward when held
  open and jump inward along a thumb-to-index path, the snapping gripper of Xiong
  et al.; the beams themselves are the energy store.
function: Sweeps a wide span of limp fabric down into a graspable cusp and pinches
  it in one fast stroke, so cloth grasping no longer has to trade span against closing
  speed.
mechanism: Prestress leaves the open state only metastable, and past a critical deflection
  the beams snap through to the closed state in 46 ms, reported as 2.7 times the span
  and 10.9 times the speed of the reference gripper. The closure energy comes from
  released elastic strain rather than actuator stroke time, and the same instability
  runs backwards to release. The wide 86 degree open state is what lets the digits
  gather fabric into a cusp before the nip.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: fully open included angle
  min: 40
  max: 86
  unit: deg
  note: 86 deg is the reported open state of the gripper
- name: span at full open
  min: 50
  max: 110
  unit: mm
  note: proposed for a fingertip brick; the source gives span only as 2.7x a reference
    gripper, not in mm
- name: beam wall thickness
  min: 1.2
  max: 4
  unit: mm
  note: proposed; sets strain energy available for snap-through in TPU
- name: prestress tip offset
  min: 2
  max: 10
  unit: mm
  note: proposed; distance the free tip sits off the unstressed neutral line once
    assembled
- name: snap travel
  min: 8
  max: 30
  unit: mm
  note: proposed; tip path from the metastable open state to the nip
- name: tip radius of curvature
  min: 2
  max: 6
  unit: mm
  note: proposed; a small radius concentrates the nip on one fabric cusp
references:
- doi: null
  arxiv: '2301.09688'
  title: Rapid grasping of fabric using bionic soft grippers with elastic instability
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract only: this hit had no full text in the batch, and the abstract names
  no material and no printing process, so both evidence lists are empty and every
  mm figure is my proposal for a fingertip-scale brick. Overlaps tip_bistable (Venus
  flytrap bistable leaf): same snap-through physics, different organ (prestressed
  digit pair, not a hinged leaf) and a new duty, a fast wide-span fabric nip, which
  is why it is worth keeping. bio_scale_mm [40,90] is the human thumb-index pinch
  envelope and is not reported by the source. Prototype actuation is not stated in
  the abstract, so only passive/host_jaw are listed.'
provenance:
  query: cloth grasping gripper
  seed: s177
  source: arxiv
  worker: s177
  batch: 1
---

# Thumb-index snap-pinch fabric cusp grasp

Organism: Homo sapiens (thumb-index finger pinch).

Structure. A pair of semi-rigid, prestressed finger beams that bow outward when held open and jump inward along a thumb-to-index path, the snapping gripper of Xiong et al.; the beams themselves are the energy store.

Function. Sweeps a wide span of limp fabric down into a graspable cusp and pinches it in one fast stroke, so cloth grasping no longer has to trade span against closing speed.

Mechanism. Prestress leaves the open state only metastable, and past a critical deflection the beams snap through to the closed state in 46 ms, reported as 2.7 times the span and 10.9 times the speed of the reference gripper. The closure energy comes from released elastic strain rather than actuator stroke time, and the same instability runs backwards to release. The wide 86 degree open state is what lets the digits gather fabric into a cusp before the nip.

Scale: organism 40 to 90 mm; proposed brick 50 to 110 mm.

References:
- Rapid grasping of fabric using bionic soft grippers with elastic instability (2023), arXiv:2301.09688

Notes. Abstract only: this hit had no full text in the batch, and the abstract names no material and no printing process, so both evidence lists are empty and every mm figure is my proposal for a fingertip-scale brick. Overlaps tip_bistable (Venus flytrap bistable leaf): same snap-through physics, different organ (prestressed digit pair, not a hinged leaf) and a new duty, a fast wide-span fabric nip, which is why it is worth keeping. bio_scale_mm [40,90] is the human thumb-index pinch envelope and is not reported by the source. Prototype actuation is not stated in the abstract, so only passive/host_jaw are listed.
