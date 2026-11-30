---
id: blk_human_mcp_joint_lateral_compliant_finger
name: Human MCP joint lateral-compliant finger base
organism: Homo sapiens (metacarpophalangeal joint)
structure: 'A finger root joint that is not a single fixed hinge: rigid linkages carry
  the load path while soft pneumatic bellows act as several independent muscles around
  it, leaving the joint free to yield sideways.'
function: Lets the digit conform its approach to an object, hold a heavy load, and
  walk an object across the hand without a second arm.
mechanism: Eight independently pressurised muscle units pull on the rigid skeleton
  from different sides, so the same joint can bend, spread and roll, and it also passesively
  deflects laterally when the object is off-axis. That lateral compliance is what
  makes an off-centre grasp succeed instead of pushing the object away, and combined
  with the extra directions of freedom it lets one gripper reorient a held item in
  hand. Because the load path runs through the rigid parts, a light bellows can hold
  a payload many times the gripper's own weight.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 40.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: independent muscle units per gripper
  min: 8
  max: 8
  unit: '-'
  note: the antagonistic set that the abstract credits for the MCP-like behaviour
- name: payload-to-gripper-weight ratio
  min: 25
  max: 25
  unit: '-'
  note: with lightweight pneumatic bellows, held while laterally compliant
- name: lateral passive yield angle
  min: null
  max: null
  unit: deg
  note: not quantified in the abstract; the parameter a printed flexure version would
    need
- name: bellows chamber cross-section
  min: null
  max: null
  unit: mm
  note: not in the abstract; scales the muscle force
references:
- doi: null
  arxiv: '2110.10035'
  title: A Soft-Rigid Hybrid Gripper with Lateral Compliance and Dexterous In-hand
    Manipulation
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Abstract only. Kept because the paper''s own demonstration is media handling
  in the sense this library needs: a soft towel is passed between two grippers by
  in-hand manipulation, which is the same skill as moving a wipe from one face of
  the tool to another. bio_scale_mm is the human proximal-phalanx/MCP region, not
  a dimension the source reports. print_scale_mm 40-60 mm is a printed finger-root
  segment. OVERLAP: overlaps dxl_joint (joint segment) and route plus return_strip
  (antagonistic routing), and competes with finger_root as the root brick; its distinct
  contribution is a root joint with a deliberate second, passively compliant rotation.
  A printable version is a hybrid: PETG/PLA rigid link plus a TPU bellows or flexure,
  so the confidence is bounded by needing two materials rather than one. No fabrication
  process is stated in the abstract, so both print-evidence lists are empty rather
  than guessed.'
provenance:
  query: fabric gripper
  seed: s178
  source: arxiv
  worker: s178
  batch: 1
---

# Human MCP joint lateral-compliant finger base

Organism: Homo sapiens (metacarpophalangeal joint).

Structure. A finger root joint that is not a single fixed hinge: rigid linkages carry the load path while soft pneumatic bellows act as several independent muscles around it, leaving the joint free to yield sideways.

Function. Lets the digit conform its approach to an object, hold a heavy load, and walk an object across the hand without a second arm.

Mechanism. Eight independently pressurised muscle units pull on the rigid skeleton from different sides, so the same joint can bend, spread and roll, and it also passesively deflects laterally when the object is off-axis. That lateral compliance is what makes an off-centre grasp succeed instead of pushing the object away, and combined with the extra directions of freedom it lets one gripper reorient a held item in hand. Because the load path runs through the rigid parts, a light bellows can hold a payload many times the gripper's own weight.

Scale: organism 70 to 100 mm; proposed brick 40 to 60 mm.

References:
- A Soft-Rigid Hybrid Gripper with Lateral Compliance and Dexterous In-hand Manipulation (2021), arXiv:2110.10035

Notes. Abstract only. Kept because the paper's own demonstration is media handling in the sense this library needs: a soft towel is passed between two grippers by in-hand manipulation, which is the same skill as moving a wipe from one face of the tool to another. bio_scale_mm is the human proximal-phalanx/MCP region, not a dimension the source reports. print_scale_mm 40-60 mm is a printed finger-root segment. OVERLAP: overlaps dxl_joint (joint segment) and route plus return_strip (antagonistic routing), and competes with finger_root as the root brick; its distinct contribution is a root joint with a deliberate second, passively compliant rotation. A printable version is a hybrid: PETG/PLA rigid link plus a TPU bellows or flexure, so the confidence is bounded by needing two materials rather than one. No fabrication process is stated in the abstract, so both print-evidence lists are empty rather than guessed.
