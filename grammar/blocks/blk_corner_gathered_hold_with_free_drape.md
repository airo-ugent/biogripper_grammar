---
id: blk_corner_gathered_hold_with_free_drape
name: Corner-gathered hold with free drape
organism: None named in the source (two robot grippers pinching cloth corners); the
  grip it imitates is a thumb-index point pinch on a gathered sheet corner
structure: Two small nips, each taking only the gathered corner of a sheet, with the
  whole remaining area left free to hang between and below them.
function: It lets one fingertip brick lift, span and drape a sheet over a curved form,
  which is the holding half of wiping a concave surface with a cloth face that must
  conform. Because the area between the nips hangs free, the same hold keeps presenting
  fresh dry cloth as the wipe proceeds.
mechanism: Grasping at a free corner, where the sheet outline has its highest curvature,
  means the jaws only clamp a small gathered bundle, and the weight of the sheet goes
  into membrane tension between the contacts rather than into a bending stiffness
  the cloth does not have. Because the hold is a fraction of the sheet rather than
  an absolute size, scaling the sheet scales the tension path with it and the grip
  geometry does not have to change - the physical content behind the transfer that
  a scale-equivariant policy shows, from a folded kitchen towel to a comforter.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: contact patch as fraction of sheet edge
  min: 2
  max: 8
  unit: '%'
  note: proposed from the scale-invariance argument; neither paper states an absolute
    cloth or gripper size in the text read
- name: cloth scale range the hold must span
  min: 1
  max: 4
  unit: x scale
  note: the source policy is built to generalise across object scale (kitchen towel
    to beach towel framing); the sim-to-real paper randomises cloth size too
- name: held corners per sheet
  min: 1
  max: 2
  unit: count
  note: two grippers, one corner each, in the folding and covering tasks of both papers
- name: nip depth for a gathered corner bundle
  min: 5
  max: 15
  unit: mm
  note: proposed; the thickness of folded terry taken between the jaws
- name: free hanging length below the nip
  min: null
  max: null
  unit: mm
  note: set by the sheet, not the brick; the ~50 mm droop measured from a single anchor
    is the same effect
references:
- doi: null
  arxiv: '2310.16050'
  title: 'EquivAct: SIM(3)-Equivariant Visuomotor Policies beyond Rigid Object Manipulation'
  year: 2023
  resolved: true
- doi: null
  arxiv: '1806.07851'
  title: Sim-to-Real Reinforcement Learning for Deformable Object Manipulation
  year: 2018
  resolved: true
- doi: null
  arxiv: '1707.02920'
  title: Vision-Based Multi-Task Manipulation for Inexpensive Robots Using End-To-End
    Learning from Demonstration
  year: 2017
  resolved: true
tags:
- grasp
- wrap
- wipe
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: closest is blk_pivoting_sheet_clamp_grid_for_draping (a sheet clamp
  for draping, woven-fabric ply, no organism) and blk_point_line_plane_cloth_oppositional;
  this card is the corner-only, scale-free version of the same hold, and it is the
  only place in the current library where the scale-invariance argument is attached
  to a cloth grip. The wiping reading - a held towel as a consumable face that must
  stay registered while it slides over the fingers - is from the towel pick-up / wipe-the-object
  / deposit task set in 1707.02920, whose full text I read only as far as its method
  section, so it carries no end-effector geometry. EVIDENCE: no printed or fabricated
  version in any of these three papers; 1707.02920 runs a sub-USD500 arm with no proprioception,
  so it presumes a grip repeatable without force sensing, which is the design requirement
  this brick has to meet. Values marked proposed are mine.'
provenance:
  query: towel manipulation
  seed: m003
  source: arxiv
  worker: m003
  batch: 3
---

# Corner-gathered hold with free drape

Organism: None named in the source (two robot grippers pinching cloth corners); the grip it imitates is a thumb-index point pinch on a gathered sheet corner.

Structure. Two small nips, each taking only the gathered corner of a sheet, with the whole remaining area left free to hang between and below them.

Function. It lets one fingertip brick lift, span and drape a sheet over a curved form, which is the holding half of wiping a concave surface with a cloth face that must conform. Because the area between the nips hangs free, the same hold keeps presenting fresh dry cloth as the wipe proceeds.

Mechanism. Grasping at a free corner, where the sheet outline has its highest curvature, means the jaws only clamp a small gathered bundle, and the weight of the sheet goes into membrane tension between the contacts rather than into a bending stiffness the cloth does not have. Because the hold is a fraction of the sheet rather than an absolute size, scaling the sheet scales the tension path with it and the grip geometry does not have to change - the physical content behind the transfer that a scale-equivariant policy shows, from a folded kitchen towel to a comforter.

Scale: organism 10 to 25 mm; proposed brick 15 to 40 mm.

References:
- EquivAct: SIM(3)-Equivariant Visuomotor Policies beyond Rigid Object Manipulation (2023), arXiv:2310.16050
- Sim-to-Real Reinforcement Learning for Deformable Object Manipulation (2018), arXiv:1806.07851
- Vision-Based Multi-Task Manipulation for Inexpensive Robots Using End-To-End Learning from Demonstration (2017), arXiv:1707.02920

Notes. OVERLAP: closest is blk_pivoting_sheet_clamp_grid_for_draping (a sheet clamp for draping, woven-fabric ply, no organism) and blk_point_line_plane_cloth_oppositional; this card is the corner-only, scale-free version of the same hold, and it is the only place in the current library where the scale-invariance argument is attached to a cloth grip. The wiping reading - a held towel as a consumable face that must stay registered while it slides over the fingers - is from the towel pick-up / wipe-the-object / deposit task set in 1707.02920, whose full text I read only as far as its method section, so it carries no end-effector geometry. EVIDENCE: no printed or fabricated version in any of these three papers; 1707.02920 runs a sub-USD500 arm with no proprioception, so it presumes a grip repeatable without force sensing, which is the design requirement this brick has to meet. Values marked proposed are mine.
