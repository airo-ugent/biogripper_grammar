---
id: blk_dual_durometer_nail_backed_fingertip_pad
name: Dual-durometer nail-backed fingertip pad
organism: Homo sapiens (thumb-index oblique tip pinch of a coin; the fingertip is
  explicitly anthropomimetic)
structure: A fingertip pad in two silicones - soft Shore E10 at the centre, stiff
  Shore A60 down the sides - with a rigid nail feature that arrests pad deformation
  at the leading edge.
function: It lifts a thin flat object lying flush on a hard surface, with no gap beneath
  it and no re-orienting, by rolling the coin up the pad into a constraint. It widens
  the window of approach and rotation over which a precision pinch succeeds.
mechanism: The nail stops the pad bulging forward, so the pad edge acts as a hard
  geometric boundary; the soft core conforms to the coin's lateral face while the
  stiff flanks keep that boundary from being swallowed by pad bulk as load rises.
  Placing the stiffness step inside the pad, not only behind it, is what extends the
  operating range; the uniform soft pair without a nail failed all 36 conditions of
  Experiment 1-1.
bio_scale_mm:
- 12.0
- 20.0
print_scale_mm:
- 15.0
- 25.0
fdm_evidence: []
other_print_evidence:
- Anthropomimetic fingertips with Shore E10 silicone centre and Shore A60 silicone
  sides, fabrication process not stated in the abstract, Go 2026
actuation:
- passive
- host_jaw
- servo
parameters:
- name: pad core durometer
  min: 10
  max: 10
  unit: Shore E
  note: silicone centre; the soft core does the conforming
- name: pad flank durometer
  min: 60
  max: 60
  unit: Shore A
  note: silicone sides; note the two values sit on different Shore scales
- name: flank width (boundary placement)
  min: null
  max: null
  unit: mm
  note: the paper's design variable - where the stiffness step sits inside the pad;
    no dimension in the abstract
- name: nail presence
  min: null
  max: null
  unit: '-'
  note: binary; nail-free uniform pair failed 36/36, so the nail is load-bearing
- name: horizontal approach distance
  min: null
  max: null
  unit: mm
  note: varied systematically; mixed pair held success over more settings
- name: vertical finger displacement
  min: null
  max: null
  unit: mm
  note: second varied axis of the automated rig
- name: index-finger rotation
  min: null
  max: null
  unit: deg
  note: third varied axis of the oblique rotational tip pinch
- name: object thickness
  min: null
  max: null
  unit: mm
  note: thin flat objects; all six Japanese denominations grasped after per-size tuning
references:
- doi: null
  arxiv: '2608.07887'
  title: A Mixed-Stiffness Anthropomimetic Fingertip Broadens the Operating Range
    for Coin Grasping
  year: 2026
  resolved: true
tags:
- grasp
- conform
- capture
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps blk_human_fingertip_dual_stiffness_pad, blk_dual_stiffness_fingertip_contact_shell,
  blk_stiffness_graded_pad_holding_normal_load and the tip_nail_scoop family (blk_soft_tpu_fingertip_with_embedded_nail,
  blk_primate_fingernail_leading_edge). New: stiffness boundary placement inside the
  pad as an explicit design variable, the durometer pair E10 core / A60 sides, and
  the 0/36 nail-free control that separates nail effect from grading effect. Caveat
  carried from the source: the trade-off is condition-dependent - the uniform soft
  pad beat the mixed pair when coin position along the finger axis was varied. No
  FDM evidence (silicone pads, process unstated); a TPU-core with hard printed flank
  shell is my proposal, hence 0.55. bio_scale_mm is a human pulp allowance and print_scale_mm
  a coin-pinch fingertip pad; the abstract gives neither.'
provenance:
  query: variable stiffness finger
  seed: j002
  source: arxiv
  worker: j002
  batch: 3
---

# Dual-durometer nail-backed fingertip pad

Organism: Homo sapiens (thumb-index oblique tip pinch of a coin; the fingertip is explicitly anthropomimetic).

Structure. A fingertip pad in two silicones - soft Shore E10 at the centre, stiff Shore A60 down the sides - with a rigid nail feature that arrests pad deformation at the leading edge.

Function. It lifts a thin flat object lying flush on a hard surface, with no gap beneath it and no re-orienting, by rolling the coin up the pad into a constraint. It widens the window of approach and rotation over which a precision pinch succeeds.

Mechanism. The nail stops the pad bulging forward, so the pad edge acts as a hard geometric boundary; the soft core conforms to the coin's lateral face while the stiff flanks keep that boundary from being swallowed by pad bulk as load rises. Placing the stiffness step inside the pad, not only behind it, is what extends the operating range; the uniform soft pair without a nail failed all 36 conditions of Experiment 1-1.

Scale: organism 12 to 20 mm; proposed brick 15 to 25 mm.

Other print evidence (not FDM):
- Anthropomimetic fingertips with Shore E10 silicone centre and Shore A60 silicone sides, fabrication process not stated in the abstract, Go 2026

References:
- A Mixed-Stiffness Anthropomimetic Fingertip Broadens the Operating Range for Coin Grasping (2026), arXiv:2608.07887

Notes. Overlaps blk_human_fingertip_dual_stiffness_pad, blk_dual_stiffness_fingertip_contact_shell, blk_stiffness_graded_pad_holding_normal_load and the tip_nail_scoop family (blk_soft_tpu_fingertip_with_embedded_nail, blk_primate_fingernail_leading_edge). New: stiffness boundary placement inside the pad as an explicit design variable, the durometer pair E10 core / A60 sides, and the 0/36 nail-free control that separates nail effect from grading effect. Caveat carried from the source: the trade-off is condition-dependent - the uniform soft pad beat the mixed pair when coin position along the finger axis was varied. No FDM evidence (silicone pads, process unstated); a TPU-core with hard printed flank shell is my proposal, hence 0.55. bio_scale_mm is a human pulp allowance and print_scale_mm a coin-pinch fingertip pad; the abstract gives neither.
