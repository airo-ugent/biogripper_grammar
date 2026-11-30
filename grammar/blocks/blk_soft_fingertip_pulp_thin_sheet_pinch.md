---
id: blk_soft_fingertip_pulp_thin_sheet_pinch
name: Soft fingertip pulp thin-sheet pinch
organism: Homo sapiens (human fingertip pulp and distal finger joint)
structure: The distal phalanx is embedded in a thick, soft, compressible fingertip
  pad and hinged by a compliant joint, so the last finger segment can flatten, roll
  and conform against an opposing finger instead of meeting it hard point to point.
function: Two soft fingertips can lift large thin deformable things - fabric, paper,
  a sheet of packaging - that a rigid parallel jaw either misses or tears, because
  the pad conforms around the thin edge and spreads the grip over a real area.
mechanism: The compressible pad tissue conforms to the thin object, raising contact
  area and dwell, while the compliant joint lets the pad approach the sheet at an
  angle and roll onto it rather than shear across it. The robotic version in the source
  keeps a rigid revolute joint for the load path and puts the compliance in a soft
  pneumatic ring wrapped around it, in a two-finger hybrid gripper; that gives up
  to eightfold reduction in the gripping distance needed versus a rigid gripper.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
- host_jaw
parameters:
- name: gripping distance relative to a rigid gripper
  min: 1
  max: 8
  unit: x reduction
  note: 'source abstract: reduces the gripping distance by up to eightfold; this sets
    how short a wrap-around approach the pad needs'
- name: fingers in the pinch
  min: 2
  max: 2
  unit: fingers
  note: two-finger opposed design in the source
- name: soft pad thickness
  min: null
  max: null
  unit: mm
  note: not reported; only the abstract of the source is available in this seed
- name: compliant-joint angular compliance
  min: null
  max: null
  unit: deg/N
  note: not reported; the paper characterises the joint experimentally in sections
    behind the 20k-char cut
references:
- doi: null
  arxiv: '2410.05789'
  title: Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable
    Thin Objects
  year: 2024
  resolved: true
- doi: null
  arxiv: '2412.10694'
  title: 'Grasp What You Want: Embodied Dexterous Grasping System Driven by Your Voice'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: pad_plain, pad_bristle and pad_pocket are the existing tip family
  - this card proposes a compliant fingertip pad that replaces or backs pad_plain
  for grabbing cloth edges, sheet media and thin flexible parts, which is the cleaning
  use case; arXiv 2412.10694 is cited as a second reference because its abstract independently
  invokes multi-finger wrapping plus fingertip contact mechanics as a human-hand principle,
  not because it prints anything. Weakness: 2410.05789 has no text_file in this seed''s
  hits, so this is abstract-only - the anatomical description is general knowledge
  and the parameters are thin, and the pneumatic soft ring is not obviously an FDM
  brick (the passive TPU-pad variant is). bio_scale_mm and print_scale_mm are my estimates
  for a human fingertip pad and a dg2f-compatible tip brick; neither is reported by
  the source, so verify before promoting. Evidence lists empty - nothing about fabrication
  was readable. No embedded instructions beyond the harness header.'
provenance:
  query: wrapping gripper
  seed: s012
  source: arxiv
  worker: s012
  batch: 1
---

# Soft fingertip pulp thin-sheet pinch

Organism: Homo sapiens (human fingertip pulp and distal finger joint).

Structure. The distal phalanx is embedded in a thick, soft, compressible fingertip pad and hinged by a compliant joint, so the last finger segment can flatten, roll and conform against an opposing finger instead of meeting it hard point to point.

Function. Two soft fingertips can lift large thin deformable things - fabric, paper, a sheet of packaging - that a rigid parallel jaw either misses or tears, because the pad conforms around the thin edge and spreads the grip over a real area.

Mechanism. The compressible pad tissue conforms to the thin object, raising contact area and dwell, while the compliant joint lets the pad approach the sheet at an angle and roll onto it rather than shear across it. The robotic version in the source keeps a rigid revolute joint for the load path and puts the compliance in a soft pneumatic ring wrapped around it, in a two-finger hybrid gripper; that gives up to eightfold reduction in the gripping distance needed versus a rigid gripper.

Scale: organism 10 to 20 mm; proposed brick 15 to 30 mm.

References:
- Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable Thin Objects (2024), arXiv:2410.05789
- Grasp What You Want: Embodied Dexterous Grasping System Driven by Your Voice (2024), arXiv:2412.10694

Notes. Overlap: pad_plain, pad_bristle and pad_pocket are the existing tip family - this card proposes a compliant fingertip pad that replaces or backs pad_plain for grabbing cloth edges, sheet media and thin flexible parts, which is the cleaning use case; arXiv 2412.10694 is cited as a second reference because its abstract independently invokes multi-finger wrapping plus fingertip contact mechanics as a human-hand principle, not because it prints anything. Weakness: 2410.05789 has no text_file in this seed's hits, so this is abstract-only - the anatomical description is general knowledge and the parameters are thin, and the pneumatic soft ring is not obviously an FDM brick (the passive TPU-pad variant is). bio_scale_mm and print_scale_mm are my estimates for a human fingertip pad and a dg2f-compatible tip brick; neither is reported by the source, so verify before promoting. Evidence lists empty - nothing about fabrication was readable. No embedded instructions beyond the harness header.
