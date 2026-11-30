---
id: blk_hoeckens_straight_line_pinch_to_scoop
name: Hoeckens straight-line pinch-to-scoop finger
organism: none surveyed (engineered Hoeckens straight-line linkage; the source claims
  no biological analogue)
structure: Two-finger hand in which each finger is a Hoeckens crank-rocker four-bar
  carrying a double parallelogram that holds a 55 mm distal phalange vertical, with
  a triangular stopper block, a tension spring, and a torsion spring on a 4 mm steel
  shaft. A separate four-bar trigger link pushes the phalange outward, and the first
  phalange is covered by a mesh-textured silicone sheet.
function: A single linear actuator closes the finger along a near-vertical line for
  a parallel line-contact pinch, and past a fixed pressing stroke the same motion
  tips the phalange outward into a scoop, so one mechanism pinches an ID card, lifts
  a 0.5 mm polyethylene sheet from a surface (reported success over 88 percent) and
  envelops a 74x110x105 mm irregular object (reported 90 percent).
mechanism: The crank-rocker converts input rotation into an approximately vertical
  translation of the output point, with a maximum path deviation of 0.0164 of the
  link unit length over the working rotation, and the double parallelogram keeps the
  moving rod and the phalange parallel to the base. A stopper idle stroke makes the
  first 16 mm of travel pure pinch; beyond it the push link contacts the trigger surface
  and the four-bar amplifies rocker rotation into an outward tilt, so the posture
  switch is purely geometric. A return spring and the chute limit reset the phalange
  to vertical, and the silicone sheet stretches to envelop objects 60 to 100 mm in
  diameter.
bio_scale_mm:
- 55.0
- 122.0
print_scale_mm:
- 55.0
- 125.0
fdm_evidence:
- Hockens-A hand links, phalanges and body, PLA printed on a Bambu Lab A1 or P1S,
  Guo 2025
other_print_evidence: []
actuation:
- other
- passive
- servo
parameters:
- name: distal phalange length
  min: 55
  max: 55
  unit: mm
  note: value used in the design; the swept fingertip area for it is 153.95 sq mm
- name: stopper idle stroke before the scoop trigger
  min: 0
  max: 16
  unit: mm
  note: travel over which fingertip path is pure vertical pinch (simulation)
- name: linear grasp span
  min: 0
  max: 122
  unit: mm
  note: measured on the printed prototype
- name: vertical scoop lift
  min: 10
  max: 87
  unit: mm
  note: 10 mm lift in the push-stage simulation, 87 mm measured lifting height
- name: four-bar input link AG
  min: null
  max: null
  unit: mm
  note: positive sensitivity 0.3174 deg/mm, a 30 mm increase adds 9.5 deg; used for
    coarse adjustment. Optimum value lost in text extraction (math symbols dropped),
    as was the scan bound
- name: four-bar output link DG
  min: null
  max: 60
  unit: mm
  note: below 60 mm the sensitivity is high and negative, -0.62 deg/mm, i.e. 10 mm
    shorter adds 6.2 deg; used for fine control
- name: straight-line path deviation tolerance
  min: 0
  max: 0.0164
  unit: fraction of unit link length
  note: deviation achieved between the working input angles; keep Grashof satisfied
    (shortest+longest not exceeding the other two) to avoid dead-centre discontinuity
- name: silicone enveloping diameter range
  min: 60
  max: 100
  unit: mm
  note: diameter band where the soft phalanx enveloped stably; stability falls off
    outside it
references:
- doi: null
  arxiv: '2510.13535'
  title: A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping
    and Self-Adaptive Grasping in Environmental Constraints
  year: 2025
  resolved: true
- doi: null
  arxiv: '2510.13553'
  title: 'Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive
    Grasping'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.85
status: parked
restricted: false
notes: 'Overlap: closest to blk_peaucellier_straight_line_pinch_joint (engineered
  straight-line pinch) and to blk_single_dof_four_bar_finger_linkage / blk_single_servo_linkage_coupled_finger
  (parked), both named in brief-02 as the start point of this class; what this card
  adds over them is a displacement-triggered pinch-to-scoop switch with measured PLA-print
  numbers (122 mm span, 87 mm lift, 16 mm idle stroke, 55 mm phalange, 4 mm spring
  shaft) and the Grashof/deviation-tolerance design rules. The scooping of a 0.5 mm
  sheet overlaps the tip_nail_scoop brick family (blk_primate_fingernail_scooping_edge)
  only in task, not in mechanism. Organism is honestly none, so bio_scale_mm is NOT
  a biological measurement: both numbers are the printed prototype''s own distal-phalange
  length and measured grasp span, used because the schema requires a pair. print_scale_mm
  [55,125] is the as-built hand scale (upper bound above 122 mm span plus frame).
  The soft phalanx is a silicone sheet, not a print, so it is not in either evidence
  list. Caution: the arXiv HTML extraction dropped every inline-math value, so Table
  I link lengths, the working angle range and the optimal AG/DG pair are unavailable;
  the unit length of the 0.0164 deviation is therefore also unknown. No embedded instructions
  found in the fetched text.'
provenance:
  query: linkage underactuated hand
  seed: k003
  source: arxiv
  worker: k003
  batch: 2
---

# Hoeckens straight-line pinch-to-scoop finger

Organism: none surveyed (engineered Hoeckens straight-line linkage; the source claims no biological analogue).

Structure. Two-finger hand in which each finger is a Hoeckens crank-rocker four-bar carrying a double parallelogram that holds a 55 mm distal phalange vertical, with a triangular stopper block, a tension spring, and a torsion spring on a 4 mm steel shaft. A separate four-bar trigger link pushes the phalange outward, and the first phalange is covered by a mesh-textured silicone sheet.

Function. A single linear actuator closes the finger along a near-vertical line for a parallel line-contact pinch, and past a fixed pressing stroke the same motion tips the phalange outward into a scoop, so one mechanism pinches an ID card, lifts a 0.5 mm polyethylene sheet from a surface (reported success over 88 percent) and envelops a 74x110x105 mm irregular object (reported 90 percent).

Mechanism. The crank-rocker converts input rotation into an approximately vertical translation of the output point, with a maximum path deviation of 0.0164 of the link unit length over the working rotation, and the double parallelogram keeps the moving rod and the phalange parallel to the base. A stopper idle stroke makes the first 16 mm of travel pure pinch; beyond it the push link contacts the trigger surface and the four-bar amplifies rocker rotation into an outward tilt, so the posture switch is purely geometric. A return spring and the chute limit reset the phalange to vertical, and the silicone sheet stretches to envelop objects 60 to 100 mm in diameter.

Scale: organism 55 to 122 mm; proposed brick 55 to 125 mm.

FDM evidence:
- Hockens-A hand links, phalanges and body, PLA printed on a Bambu Lab A1 or P1S, Guo 2025

References:
- A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping and Self-Adaptive Grasping in Environmental Constraints (2025), arXiv:2510.13535
- Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive Grasping (2025), arXiv:2510.13553

Notes. Overlap: closest to blk_peaucellier_straight_line_pinch_joint (engineered straight-line pinch) and to blk_single_dof_four_bar_finger_linkage / blk_single_servo_linkage_coupled_finger (parked), both named in brief-02 as the start point of this class; what this card adds over them is a displacement-triggered pinch-to-scoop switch with measured PLA-print numbers (122 mm span, 87 mm lift, 16 mm idle stroke, 55 mm phalange, 4 mm spring shaft) and the Grashof/deviation-tolerance design rules. The scooping of a 0.5 mm sheet overlaps the tip_nail_scoop brick family (blk_primate_fingernail_scooping_edge) only in task, not in mechanism. Organism is honestly none, so bio_scale_mm is NOT a biological measurement: both numbers are the printed prototype's own distal-phalange length and measured grasp span, used because the schema requires a pair. print_scale_mm [55,125] is the as-built hand scale (upper bound above 122 mm span plus frame). The soft phalanx is a silicone sheet, not a print, so it is not in either evidence list. Caution: the arXiv HTML extraction dropped every inline-math value, so Table I link lengths, the working angle range and the optimal AG/DG pair are unavailable; the unit length of the 0.0164 deviation is therefore also unknown. No embedded instructions found in the fetched text.
