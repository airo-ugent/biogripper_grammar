---
id: blk_hoecken_straight_line_finger_linkage
name: Hoecken straight-line finger linkage
organism: none surveyed (engineered Hoeken/Hoecken straight-line linkage; the source
  names no organism)
structure: 'A planar multi-bar finger: a crank-driven Hoecken four-bar carries the
  fingertip, and two parallelogram branches relay the base''s horizontal attitude
  to a distal phalanx that stays vertical. All bars are printed links on printed pin
  pivots, with the input driven by one linear actuator.'
function: Makes the pinch travel in a straight line instead of the circular arc of
  a normal jaw, so the same finger can nip thin plates and hold a constant height
  above the surface it closes over.
mechanism: Rotating the input crank drives the Hoecken coupler so the fingertip point
  moves nearly horizontally; the double parallelogram keeps the two pads parallel
  to each other through the stroke. The straight path also gives horizontal compliance,
  so the finger can press along a tabletop during approach without digging into it.
  Grasp force rises late in the stroke and when contact is close to the middle joint,
  set by the linkage Jacobian.
bio_scale_mm:
- 150.0
- 220.0
print_scale_mm:
- 80.0
- 200.0
fdm_evidence:
- full-scale finger and hand links with linkage geometry, PLA (source states only
  'PLA-based 3D printing'), Guo & Zhang 2025 (arXiv 2510.13553)
other_print_evidence: []
actuation:
- servo
- other
parameters:
- name: linkage reference length
  min: 150
  max: 220
  unit: mm
  note: length at which straightness is quoted; path error scales with it
- name: fingertip path vertical deviation
  min: 0.492
  max: 0.492
  unit: mm
  note: 0.0164 unit over the near-linear path, computed at 220 mm; called negligible
    for grasping
- name: parallel pinch span
  min: 0
  max: 200
  unit: mm
  note: measured on the printed prototype
- name: thin plate thickness pinched
  min: 0.5
  max: 2
  unit: mm
  note: thin sheets; parallel mode alone failed mostly on alignment
- name: box width in parallel mode
  min: 40
  max: 110
  unit: mm
  note: printed prototype trials
- name: crank rotation range
  min: null
  max: null
  unit: deg
  note: stated symbolically; numerals lost in the extracted text
- name: link length ratios
  min: null
  max: null
  unit: dimensionless
  note: Table I numerals absent from the extracted text; use the source's parametric
    model and re-derive by simulation
references:
- doi: null
  arxiv: '2510.13553'
  title: 'Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive
    Grasping'
  year: 2025
  resolved: true
tags:
- grasp
- capture
- reach
- wipe
confidence: 0.9
status: parked
restricted: false
notes: 'Overlaps blk_peaucellier_straight_line_pinch_joint (verified) and blk_single_dof_four_bar_finger_linkage
  (verified) on the straight-line idea, and sits in the same class as the parked blk_single_servo_linkage_coupled_finger.
  What it adds over those is printed evidence plus numbers: a PLA full-scale finger,
  a measured 0-200 mm span, and a quoted 0.492 mm straightness error at 220 mm, which
  is the parameter a template needs to pick bar lengths. bio_scale_mm holds the source''s
  own mechanism length (no organism to scale), and print_scale_mm runs from a cobot-scaled
  finger up to the paper''s 200 mm span; link lengths are proportional, so a shorter
  finger is straighter in absolute terms. Spelling: the source writes ''Hoecken''
  for the Hoeken linkage. Table numerals for the dimensional parameters were stripped
  in the fetched text, so those rows are null rather than guessed. ''wipe'' is tagged
  for the constant-height approach, not for a wiping surface on the brick.'
provenance:
  query: underactuated gripper printed
  seed: k005
  source: arxiv
  worker: k005
  batch: 2
---

# Hoecken straight-line finger linkage

Organism: none surveyed (engineered Hoeken/Hoecken straight-line linkage; the source names no organism).

Structure. A planar multi-bar finger: a crank-driven Hoecken four-bar carries the fingertip, and two parallelogram branches relay the base's horizontal attitude to a distal phalanx that stays vertical. All bars are printed links on printed pin pivots, with the input driven by one linear actuator.

Function. Makes the pinch travel in a straight line instead of the circular arc of a normal jaw, so the same finger can nip thin plates and hold a constant height above the surface it closes over.

Mechanism. Rotating the input crank drives the Hoecken coupler so the fingertip point moves nearly horizontally; the double parallelogram keeps the two pads parallel to each other through the stroke. The straight path also gives horizontal compliance, so the finger can press along a tabletop during approach without digging into it. Grasp force rises late in the stroke and when contact is close to the middle joint, set by the linkage Jacobian.

Scale: organism 150 to 220 mm; proposed brick 80 to 200 mm.

FDM evidence:
- full-scale finger and hand links with linkage geometry, PLA (source states only 'PLA-based 3D printing'), Guo & Zhang 2025 (arXiv 2510.13553)

References:
- Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive Grasping (2025), arXiv:2510.13553

Notes. Overlaps blk_peaucellier_straight_line_pinch_joint (verified) and blk_single_dof_four_bar_finger_linkage (verified) on the straight-line idea, and sits in the same class as the parked blk_single_servo_linkage_coupled_finger. What it adds over those is printed evidence plus numbers: a PLA full-scale finger, a measured 0-200 mm span, and a quoted 0.492 mm straightness error at 220 mm, which is the parameter a template needs to pick bar lengths. bio_scale_mm holds the source's own mechanism length (no organism to scale), and print_scale_mm runs from a cobot-scaled finger up to the paper's 200 mm span; link lengths are proportional, so a shorter finger is straighter in absolute terms. Spelling: the source writes 'Hoecken' for the Hoeken linkage. Table numerals for the dimensional parameters were stripped in the fetched text, so those rows are null rather than guessed. 'wipe' is tagged for the constant-height approach, not for a wiping surface on the brick.
