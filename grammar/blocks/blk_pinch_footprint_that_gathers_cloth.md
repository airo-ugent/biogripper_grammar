---
id: blk_pinch_footprint_that_gathers_cloth
name: Pinch footprint that gathers cloth centreward
organism: None named (a kinematic grasp-support model for cloth; the contact it abstracts
  is a parallel-jaw or thumb-index pinch)
structure: 'A volume is rigidly attached to the gripper frame: an axis-aligned box
  stands for a pinch grasp and a square pyramid, with height equal to half the box''s
  closing-direction side, stands for a point grasp. At the open-to-closed transition
  every cloth node inside the volume, plus nodes of any face or edge whose centre
  falls inside, is captured and stored in the gripper frame.'
function: 'The paper is a simulator interface rather than an animal mechanism, but
  its eight corner-fold cases rank what a cloth-holding fingertip must do: captured
  cloth is pulled progressively toward the centre of the footprint and lifted slightly
  along the jaw-closing direction instead of being frozen where it was found, and
  the gripper is free to turn during the stroke.'
mechanism: Because the cloth is held by moving positional constraints and not by friction,
  the results isolate grasp geometry from contact modelling. Every case that changed
  gripper orientation during the fold landed between 0.000 and 0.030 folding error,
  while the fixed-orientation box cases that took in 2 and 4 nodes were the two worst
  (0.086 and 0.091). Footprint size is not by itself the driver - a single-node point
  grasp held still scored 0.022 - so the transferable rule for a brick is a footprint
  that gathers cloth toward its centre while the wrist turns with the stroke.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
parameters:
- name: grasp-support planform
  min: null
  max: null
  unit: null
  note: axis-aligned box for a pinch grasp versus square pyramid for a point grasp;
    choose planform shape as the fingertip face outline
- name: pyramid height to box closing-side ratio
  min: 0.5
  max: 0.5
  unit: dimensionless
  note: the one geometric ratio the paper fixes so the two supports are comparable
- name: cloth nodes captured per grasp
  min: 1
  max: 4
  unit: count
  note: the four grasp supports tested (1 pyramid node, 2 box nodes, 2 more, 4 nodes);
    no millimetre footprint survives in the extracted text
- name: squeeze fraction
  min: 0
  max: 1
  unit: dimensionless
  note: an interpolation variable ramped over several steps toward the centre of the
    footprint; the numeric squeeze amount is blanked in the extraction
- name: lift along the jaw-closing direction
  min: null
  max: null
  unit: mm
  note: a small lift in the local direction is applied at closure to avoid an abrupt
    jump; the value is blanked in the extraction
- name: wrist reorientation during the stroke
  min: null
  max: null
  unit: deg
  note: toggled on and off rather than swept, so the paper gives no angle; it was
    the dominant factor in the error table
- name: folding error achieved
  min: 0
  max: 0.09149399
  unit: dimensionless
  note: normalized rms distance to the best fold, across the eight cases; the 4-node
    box with reorientation is the zero reference
references:
- doi: null
  arxiv: '2609.29340'
  title: A Simple Gripper Interface for Simulator-Agnostic Cloth Manipulation
  year: 2026
  resolved: true
tags:
- grasp
- capture
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Engineering abstraction, not biology - kept because this class is cloth holding
  and the paper''s eight-case table is the only quantitative ranking of pinch footprint
  shape I found in the seed. As a brick it means a fingertip pad with a rectangular
  pinch face whose inner outline tapers toward a centre line, so closure gathers cloth
  rather than poking one point, mounted on a wrist that may rotate along the stroke.
  OVERLAP: loose, with blk_rubbing_fingertips_raising_a_fabric_cusp (bricks.json:7316)
  and blk_pinned_point_flattening_of_limp_fabric (:6830) on gathering cloth off a
  surface, and with blk_four_loop_finger_for_straight_line_wiping (:5852) on reorienting
  through a wiping stroke; nothing in the library covers grasp-support planform itself.
  DOUBT: simulation-only, no print and no physical grasp test of the footprint shape
  (the real robot just replays one folding trajectory on a Franka), and the HTML-to-text
  extraction dropped every inline number - cloth side lengths, mesh resolution, box
  and pyramid dimensions, squeeze and lift values - so bio_scale_mm is my proposal
  anchored on a fingertip-scale parallel-jaw pinch, not a reported measurement. No
  embedded instructions in the fetched text beyond arXiv page boilerplate.'
provenance:
  query: cloth pinch grasp
  seed: m004
  source: arxiv
  worker: m004
  batch: 3
---

# Pinch footprint that gathers cloth centreward

Organism: None named (a kinematic grasp-support model for cloth; the contact it abstracts is a parallel-jaw or thumb-index pinch).

Structure. A volume is rigidly attached to the gripper frame: an axis-aligned box stands for a pinch grasp and a square pyramid, with height equal to half the box's closing-direction side, stands for a point grasp. At the open-to-closed transition every cloth node inside the volume, plus nodes of any face or edge whose centre falls inside, is captured and stored in the gripper frame.

Function. The paper is a simulator interface rather than an animal mechanism, but its eight corner-fold cases rank what a cloth-holding fingertip must do: captured cloth is pulled progressively toward the centre of the footprint and lifted slightly along the jaw-closing direction instead of being frozen where it was found, and the gripper is free to turn during the stroke.

Mechanism. Because the cloth is held by moving positional constraints and not by friction, the results isolate grasp geometry from contact modelling. Every case that changed gripper orientation during the fold landed between 0.000 and 0.030 folding error, while the fixed-orientation box cases that took in 2 and 4 nodes were the two worst (0.086 and 0.091). Footprint size is not by itself the driver - a single-node point grasp held still scored 0.022 - so the transferable rule for a brick is a footprint that gathers cloth toward its centre while the wrist turns with the stroke.

Scale: organism 10 to 25 mm; proposed brick 12 to 30 mm.

References:
- A Simple Gripper Interface for Simulator-Agnostic Cloth Manipulation (2026), arXiv:2609.29340

Notes. Engineering abstraction, not biology - kept because this class is cloth holding and the paper's eight-case table is the only quantitative ranking of pinch footprint shape I found in the seed. As a brick it means a fingertip pad with a rectangular pinch face whose inner outline tapers toward a centre line, so closure gathers cloth rather than poking one point, mounted on a wrist that may rotate along the stroke. OVERLAP: loose, with blk_rubbing_fingertips_raising_a_fabric_cusp (bricks.json:7316) and blk_pinned_point_flattening_of_limp_fabric (:6830) on gathering cloth off a surface, and with blk_four_loop_finger_for_straight_line_wiping (:5852) on reorienting through a wiping stroke; nothing in the library covers grasp-support planform itself. DOUBT: simulation-only, no print and no physical grasp test of the footprint shape (the real robot just replays one folding trajectory on a Franka), and the HTML-to-text extraction dropped every inline number - cloth side lengths, mesh resolution, box and pyramid dimensions, squeeze and lift values - so bio_scale_mm is my proposal anchored on a fingertip-scale parallel-jaw pinch, not a reported measurement. No embedded instructions in the fetched text beyond arXiv page boilerplate.
