---
id: blk_blunt_fingertip_edge_for_limp_sheets
name: Blunt fingertip edge for limp sheets
organism: None named in the source (a rigid gripper edge meeting cloth in simulation);
  the rim it copies is the rounded human fingertip pad edge
structure: 'The first-contact rib of a cloth fingertip: a blunted, rounded leading
  edge of finite thickness running along the pinch face, rather than a knife-thin
  scoop lip.'
function: It lets the finger take a slack sheet on the approach without punching through
  it and without shoving it out from under the jaws first.
mechanism: 'A sheet is a membrane with no bending stiffness, so the outcome of the
  approach is set by what the finger edge presents to it: with too little margin the
  edge tunnels through the weave between the jaws, with too much the cloth is repelled
  and displaced before the pinch closes. A rounded intermediate margin dimples the
  sheet locally so the cloth deflects into the grip and both pinch faces meet on it.
  The source team judged the effect large enough to abandon physical grasping in simulation
  and model the hold as anchors instead.'
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: leading-edge radius
  min: 0.8
  max: 3
  unit: mm
  note: proposed; the source separates a low collision margin (tunnelling) from a
    high one (repulsion) without giving numbers
- name: flat land behind the edge
  min: 2
  max: 8
  unit: mm
  note: proposed; gives the pinch faces a second contact line past the dimple
- name: edge hardness
  min: null
  max: null
  unit: Shore A
  note: not in the source; a filaments choice, left open for the template
- name: cloth properties the edge must tolerate
  min: null
  max: null
  unit: null
  note: the source names bending stiffness, in-plane shear resistance and friction
    as the parameters a cloth model must be randomised over - the brick has to keep
    grip across that spread
references:
- doi: null
  arxiv: '1806.07851'
  title: Sim-to-Real Reinforcement Learning for Deformable Object Manipulation
  year: 2018
  resolved: true
tags:
- capture
- grasp
- conform
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP AND TENSION: this is the counter-case to the tip_nail_scoop family
  (blk_nail_backed_slanted_peeling_lip, ''Primate fingernail leading edge'', ''One-way
  compliant fingertip edge''). A thin nail-backed lip is right for a card or a film
  edge and wrong for terry towelling, which it pierces; keep the two as separate template
  variants rather than merging them. EVIDENCE: a modelling failure report read in
  the full text, never tested on a printed finger; no source in this seed printed
  anything, hence empty evidence lists. All mm values here are my proposals from a
  qualitative low/high split, and bio_scale_mm is the human fingertip rim, not a reported
  figure.'
provenance:
  query: towel manipulation
  seed: m003
  source: arxiv
  worker: m003
  batch: 3
---

# Blunt fingertip edge for limp sheets

Organism: None named in the source (a rigid gripper edge meeting cloth in simulation); the rim it copies is the rounded human fingertip pad edge.

Structure. The first-contact rib of a cloth fingertip: a blunted, rounded leading edge of finite thickness running along the pinch face, rather than a knife-thin scoop lip.

Function. It lets the finger take a slack sheet on the approach without punching through it and without shoving it out from under the jaws first.

Mechanism. A sheet is a membrane with no bending stiffness, so the outcome of the approach is set by what the finger edge presents to it: with too little margin the edge tunnels through the weave between the jaws, with too much the cloth is repelled and displaced before the pinch closes. A rounded intermediate margin dimples the sheet locally so the cloth deflects into the grip and both pinch faces meet on it. The source team judged the effect large enough to abandon physical grasping in simulation and model the hold as anchors instead.

Scale: organism 2 to 5 mm; proposed brick 20 to 50 mm.

References:
- Sim-to-Real Reinforcement Learning for Deformable Object Manipulation (2018), arXiv:1806.07851

Notes. OVERLAP AND TENSION: this is the counter-case to the tip_nail_scoop family (blk_nail_backed_slanted_peeling_lip, 'Primate fingernail leading edge', 'One-way compliant fingertip edge'). A thin nail-backed lip is right for a card or a film edge and wrong for terry towelling, which it pierces; keep the two as separate template variants rather than merging them. EVIDENCE: a modelling failure report read in the full text, never tested on a printed finger; no source in this seed printed anything, hence empty evidence lists. All mm values here are my proposals from a qualitative low/high split, and bio_scale_mm is the human fingertip rim, not a reported figure.
