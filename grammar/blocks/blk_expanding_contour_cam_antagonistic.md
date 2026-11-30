---
id: blk_expanding_contour_cam_antagonistic
name: Expanding-contour cam antagonistic spring pair
organism: Homo sapiens (limb-joint flexor-extensor antagonism; the cam-spring set
  is the engineering analogue the source names)
structure: Two opposed seats that each force an ordinary linear spring to travel along
  a nonlinear expanding-contour cam surface, arranged antagonistically about a tendon
  drive. The pair sits in the forearm module rather than in the fingers and drives
  four compliant underactuated fingers through Bowden cables.
function: Gives the prosthetic fingers a stiffness axis independent of their position
  axis, so the same underactuated finger wraps softly around fragile objects and stiffens
  for tasks needing accurate position, with the compliance present physically during
  impacts and while holding a pose without power draw.
mechanism: A linear spring riding on an expanding cam surface extends according to
  the cam profile, so seat force grows roughly quadratically with deflection instead
  of linearly, which is the condition for decoupled stiffness and position control
  of an antagonistic pair under quasi-static loading. Equal pretension in the two
  sides then sets stiffness while the difference between them sets position. Power
  reaches the fingers through Bowden cables so the motors and the nonlinear springs
  can both stay remote from the hand.
bio_scale_mm:
- 76.9
- 197.1
print_scale_mm:
- 35.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: deflection-force law of the elastic seat
  min: null
  max: null
  unit: null
  note: source requires a nonlinear, typically quadratic, characteristic; the cam
    producing it is a 2D profile and so is directly printable
- name: cam surface gradient (expansion rate along travel)
  min: null
  max: null
  unit: null
  note: the cams implement the gradient of the force-deflection law; extracted text
    is cut off before the geometry numbers
- name: spring pretension (baseline antagonistic load)
  min: null
  max: null
  unit: N
  note: sets the zero-position stiffness floor; value not stated in the extract
- name: stiffness levels exposed to the controller
  min: null
  max: null
  unit: discrete levels
  note: conditioned sEMG is discretised into several levels mapped onto the physical
    stiffness range of the VSA; count not given
- name: fingers driven from one antagonistic pair
  min: 4
  max: 4
  unit: fingers
  note: four-finger underactuated hand
- name: module footprint of the paired seats
  min: 35
  max: 70
  unit: mm
  note: proposed by this scout for a palm- or forearm-mounted brick at hand scale
references:
- doi: null
  arxiv: '1910.12569'
  title: Design, Implementation and Evaluation of a Variable Stiffness Transradial
    Hand Prosthesis
  year: 2019
  resolved: true
- doi: null
  arxiv: '2604.20893'
  title: Design, Modelling and Experimental Evaluation of a Tendon-driven Wrist Abduction-Adduction
    Mechanism for an upper limb exoskeleton
  year: 2026
  resolved: true
tags:
- stiffen
- grasp
- wrap
- conform
- lock
confidence: 0.72
status: verified
restricted: false
notes: 'OVERLAP: repeats the mechanism of blk_antagonistic_bowden_cable_stiffness_co,
  blk_antagonistic_tendon_co_contraction and blk_balanced_two_tendon_stiffness_control,
  and sits near blk_gear_shifted_stepped_stiffness_spring and blk_metacarpal_condyle_tensioning_cam.
  What it adds is a stiffness-law element the library lacks: the expanding-contour
  cam as a printed plate whose profile programs the quadratic spring characteristic,
  so one template spans soft-wrap to rigid-scrape by swapping a 2D profile. bio_scale_mm
  is NOT reported by 1910.12569; it is the adult hand breadth-to-length range (76.9
  female / 89.7 male breadth, 179.3 female / 197.1 male length means) taken from the
  companion hit 2604.20893, cited above, used because the prosthesis is anthropomorphic
  and customisable. print_scale_mm 35-70 mm is my proposal for a cam-and-seat plate
  that fits a palm or forearm module. NO PRINT EVIDENCE: the extract (file capped
  at ~20k characters, ends in section III-A.1) says only that the compliant fingers
  are built from polyurethane by a low-cost manufacturing process, with the process
  unstated, so nothing goes in either evidence list. Confidence 0.72 is a printability
  judgement for PLA/PETG cam plates working against metal compression springs, not
  a source claim; residual risk is contact stress, which may need thick walls or printed
  inserts.'
provenance:
  query: antagonistic stiffness tendon
  seed: j005
  source: arxiv
  worker: j005
  batch: 3
---

# Expanding-contour cam antagonistic spring pair

Organism: Homo sapiens (limb-joint flexor-extensor antagonism; the cam-spring set is the engineering analogue the source names).

Structure. Two opposed seats that each force an ordinary linear spring to travel along a nonlinear expanding-contour cam surface, arranged antagonistically about a tendon drive. The pair sits in the forearm module rather than in the fingers and drives four compliant underactuated fingers through Bowden cables.

Function. Gives the prosthetic fingers a stiffness axis independent of their position axis, so the same underactuated finger wraps softly around fragile objects and stiffens for tasks needing accurate position, with the compliance present physically during impacts and while holding a pose without power draw.

Mechanism. A linear spring riding on an expanding cam surface extends according to the cam profile, so seat force grows roughly quadratically with deflection instead of linearly, which is the condition for decoupled stiffness and position control of an antagonistic pair under quasi-static loading. Equal pretension in the two sides then sets stiffness while the difference between them sets position. Power reaches the fingers through Bowden cables so the motors and the nonlinear springs can both stay remote from the hand.

Scale: organism 76.9 to 197.1 mm; proposed brick 35 to 70 mm.

References:
- Design, Implementation and Evaluation of a Variable Stiffness Transradial Hand Prosthesis (2019), arXiv:1910.12569
- Design, Modelling and Experimental Evaluation of a Tendon-driven Wrist Abduction-Adduction Mechanism for an upper limb exoskeleton (2026), arXiv:2604.20893

Notes. OVERLAP: repeats the mechanism of blk_antagonistic_bowden_cable_stiffness_co, blk_antagonistic_tendon_co_contraction and blk_balanced_two_tendon_stiffness_control, and sits near blk_gear_shifted_stepped_stiffness_spring and blk_metacarpal_condyle_tensioning_cam. What it adds is a stiffness-law element the library lacks: the expanding-contour cam as a printed plate whose profile programs the quadratic spring characteristic, so one template spans soft-wrap to rigid-scrape by swapping a 2D profile. bio_scale_mm is NOT reported by 1910.12569; it is the adult hand breadth-to-length range (76.9 female / 89.7 male breadth, 179.3 female / 197.1 male length means) taken from the companion hit 2604.20893, cited above, used because the prosthesis is anthropomorphic and customisable. print_scale_mm 35-70 mm is my proposal for a cam-and-seat plate that fits a palm or forearm module. NO PRINT EVIDENCE: the extract (file capped at ~20k characters, ends in section III-A.1) says only that the compliant fingers are built from polyurethane by a low-cost manufacturing process, with the process unstated, so nothing goes in either evidence list. Confidence 0.72 is a printability judgement for PLA/PETG cam plates working against metal compression springs, not a source claim; residual risk is contact stress, which may need thick walls or printed inserts.
