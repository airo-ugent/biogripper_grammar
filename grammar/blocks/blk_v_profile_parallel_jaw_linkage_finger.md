---
id: blk_v_profile_parallel_jaw_linkage_finger
name: V-profile parallel-jaw linkage finger
organism: None surveyed (engineered two-finger waste-collection gripper; the source
  names no organism)
structure: Two fingers, each driven by an off-the-shelf servo through a four-bar loop
  that holds the tip faces parallel through the whole stroke, with each tip shaped
  to a 135 degree V so the inner flanks bite the rim and shoulder of a cup or bottle.
function: Nothing for an animal - this is a machine geometry. Its job is to lift common
  light waste (bottles, disposable cups, bags) with both tips landing at once so the
  object is squeezed out of the jaw by neither edge nor skew.
mechanism: The four-bar turns servo rotation into near-translation of the tip, so
  the two contact faces stay parallel and the object is met by surface contact rather
  than an edge poke. The 135 degree V then makes line contact on a cylindrical shoulder,
  which self-centres the object between the tips as the jaw closes. Maximum opening
  is 71.5 mm, and a 0.6 kg FEA load gave 12.75 MPa peak von Mises in PLA at safety
  factor 3.5.
bio_scale_mm:
- 50.0
- 71.5
print_scale_mm:
- 70.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Two-finger gripper printed on a desktop 3D printer in PLA, about 10 h print, USD
  20-40 in-house material, Habibi 2025 (process named only as desktop 3D printing
  with PLA)
actuation:
- servo
parameters:
- name: fingertip V-profile angle
  min: 135
  max: 135
  unit: deg
  note: the source's defining tip geometry for rim and shoulder engagement
- name: maximum jaw opening
  min: 71.5
  max: 71.5
  unit: mm
  note: sized to common cylindrical waste
- name: FEA verification load
  min: 0.6
  max: 0.6
  unit: kg
  note: peak von Mises 12.75 MPa in PLA, safety factor 3.5
- name: four-bar loops per finger
  min: 1
  max: 1
  unit: count
  note: one loop per finger gives the parallel-jaw translation
- name: grasp success, rigid and semi-rigid waste
  min: 0
  max: 80
  unit: '%'
  note: '''up to 80 percent'' over bottles, cups and bags; thin films and soft bags
    failed - lower bound is my placeholder, no floor is reported'
- name: link lengths
  min: null
  max: null
  unit: mm
  note: not reported in the abstract, which is all I had
references:
- doi: 10.3390/robotics14070087
  arxiv: null
  title: Design and Fabrication of a 3D-Printed Two-Finger Gripper with a V-Shaped
    Profile for Lightweight Waste Collection
  year: 2025
  resolved: true
tags:
- grasp
- capture
- reach
- lock
confidence: 0.85
status: verified
restricted: false
notes: 'Engineering card with no organism, flagged as such; nearest existing bricks
  are blk_single_servo_linkage_coupled_finger (parked, same single-servo four-bar
  jaw), blk_form_enclosing_finger_boundary_profile and the hook/caging tips. Its transferable
  content is the 135 degree V flank combined with parallel-closing tips: for a cleaning
  gripper that is a rim-engaging geometry for lifting a wipe basin, a bucket lip or
  a carried instrument. bio_scale_mm and print_scale_mm have no biological anchor;
  both are the machine''s own envelope - the reported 71.5 mm maximum opening as the
  upper bound, a 50 mm lower bound and the 70-120 mm printed finger being my estimates
  for a brick that must clear the same cylinders, as disclosed here rather than passed
  off as source data. Abstract only (no text_file for this hit), so link lengths,
  servo size, wall thickness and the actual tip dimensions are unseen, and ''parallel
  jaw motion'' is the authors'' claim, not something I could check.'
provenance:
  query: four-bar linkage robotic finger 3D printed
  seed: k013
  source: openalex
  worker: k013
  batch: 2
---

# V-profile parallel-jaw linkage finger

Organism: None surveyed (engineered two-finger waste-collection gripper; the source names no organism).

Structure. Two fingers, each driven by an off-the-shelf servo through a four-bar loop that holds the tip faces parallel through the whole stroke, with each tip shaped to a 135 degree V so the inner flanks bite the rim and shoulder of a cup or bottle.

Function. Nothing for an animal - this is a machine geometry. Its job is to lift common light waste (bottles, disposable cups, bags) with both tips landing at once so the object is squeezed out of the jaw by neither edge nor skew.

Mechanism. The four-bar turns servo rotation into near-translation of the tip, so the two contact faces stay parallel and the object is met by surface contact rather than an edge poke. The 135 degree V then makes line contact on a cylindrical shoulder, which self-centres the object between the tips as the jaw closes. Maximum opening is 71.5 mm, and a 0.6 kg FEA load gave 12.75 MPa peak von Mises in PLA at safety factor 3.5.

Scale: organism 50 to 71.5 mm; proposed brick 70 to 120 mm.

Other print evidence (not FDM):
- Two-finger gripper printed on a desktop 3D printer in PLA, about 10 h print, USD 20-40 in-house material, Habibi 2025 (process named only as desktop 3D printing with PLA)

References:
- Design and Fabrication of a 3D-Printed Two-Finger Gripper with a V-Shaped Profile for Lightweight Waste Collection (2025), doi:10.3390/robotics14070087

Notes. Engineering card with no organism, flagged as such; nearest existing bricks are blk_single_servo_linkage_coupled_finger (parked, same single-servo four-bar jaw), blk_form_enclosing_finger_boundary_profile and the hook/caging tips. Its transferable content is the 135 degree V flank combined with parallel-closing tips: for a cleaning gripper that is a rim-engaging geometry for lifting a wipe basin, a bucket lip or a carried instrument. bio_scale_mm and print_scale_mm have no biological anchor; both are the machine's own envelope - the reported 71.5 mm maximum opening as the upper bound, a 50 mm lower bound and the 70-120 mm printed finger being my estimates for a brick that must clear the same cylinders, as disclosed here rather than passed off as source data. Abstract only (no text_file for this hit), so link lengths, servo size, wall thickness and the actual tip dimensions are unseen, and 'parallel jaw motion' is the authors' claim, not something I could check.
