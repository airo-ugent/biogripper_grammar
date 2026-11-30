---
id: blk_v_cleft_circumvertical_grasp_wrap
name: V-cleft circumvertical grasp wrap
organism: Arboreal primates (cleft between opposing digits, e.g. Cebidae)
structure: Two opposing digits separated by a deep V-shaped cleft, each carrying a
  soft concavely curved pad, close around a branch or stem. Habibi's printed equivalent
  is a 135 deg V-shaped fingertip profile driven by a four-bar linkage that keeps
  the two faces parallel.
function: Arboreal animals hang and climb by dropping their digit cleft over a cylindrical
  branch and squeezing, which converts a simple closing force into a large wrapped
  contact arc that resists slipping along the branch.
mechanism: The V cleft meets a cylinder along two lines that open into finite contact
  patches as the jaw closes, so geometry locates the object before friction has to.
  A four-bar linkage holds the two pads parallel through the whole stroke, keeping
  contact surface-on-surface instead of edge-on. Habibi's rigid PLA version reaches
  80 percent grasp success on bottles, cups and bags but degrades on thin films, which
  is where a compliant pad would have to take over.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 35.0
- 75.0
fdm_evidence: []
other_print_evidence:
- Two-finger gripper with 135 deg V-shaped fingertip profile and four-bar parallel
  jaw, PLA printed on a desktop 3D printer with off-the-shelf servomotors, deposition
  process not named, Habibi 2025
actuation:
- servo
- host_jaw
- passive
parameters:
- name: cleft_angle
  min: 135
  max: 135
  unit: deg
  note: V-shaped fingertip profile used by Habibi
- name: max_opening
  min: 71.5
  max: 71.5
  unit: mm
  note: Habibi; stated to accommodate common cylindrical objects
- name: design_load
  min: 0.6
  max: 0.6
  unit: kg
  note: Load of Habibi's FEA case, giving safety factor 3.5 and peak von Mises stress
    12.75 MPa in PLA
- name: safety_factor
  min: 3.5
  max: 3.5
  unit: '-'
  note: Habibi FEA under 0.6 kg
- name: peak_stress
  min: 12.75
  max: 12.75
  unit: MPa
  note: Von Mises peak reported by Habibi, below PLA yield
- name: grasp_success
  min: 0.8
  max: 0.8
  unit: fraction
  note: Best reported rate for typical lightweight waste items
- name: print_time
  min: 10
  max: 10
  unit: h
  note: Whole gripper, Habibi; useful budget for a two-finger wrap end-effector
references:
- doi: 10.3390/robotics14070087
  arxiv: null
  title: Design and Experimental Validation of a 3D-Printed Two-Finger Gripper with
    a V-Shaped Profile for Lightweight Waste Collection
  year: 2025
  resolved: true
- doi: 10.1109/compsystech65493.2025.11136903
  arxiv: null
  title: Controlling Finger Movements of a 3D Printed Humanoid Hand to Grasp Cylindrical
    and Spherical Objects
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'Not in the existing library as a mechanism: `pad_plain`, `pad_pocket` and
  `finger_root` provide flat or pocketed tips and a jaw mount, but nothing encodes
  the V cleft geometry that makes a two-finger wrap self-centring on a cylinder, and
  Naydenov''s contact-point taxonomy for cylindrical versus spherical objects is the
  second reason to have it. The circumvertical-grasp attribution is mine: no hit in
  this seed is a zoology paper, the sources document only the printed 135 deg profile
  and the grasp strategies. Habibi names PLA and a desktop printer but never fused
  deposition modelling, so the print entry stays in other_print_evidence despite being
  almost certainly filament. bio_scale_mm [20,60] is the digit-cleft span across a
  graspable branch and is not source-reported; print_scale_mm [35,75] follows the
  71.5 mm opening envelope.'
provenance:
  query: rolling contact joint finger 3D printed
  seed: s007
  source: s2
  worker: s007
  batch: 1
---

# V-cleft circumvertical grasp wrap

Organism: Arboreal primates (cleft between opposing digits, e.g. Cebidae).

Structure. Two opposing digits separated by a deep V-shaped cleft, each carrying a soft concavely curved pad, close around a branch or stem. Habibi's printed equivalent is a 135 deg V-shaped fingertip profile driven by a four-bar linkage that keeps the two faces parallel.

Function. Arboreal animals hang and climb by dropping their digit cleft over a cylindrical branch and squeezing, which converts a simple closing force into a large wrapped contact arc that resists slipping along the branch.

Mechanism. The V cleft meets a cylinder along two lines that open into finite contact patches as the jaw closes, so geometry locates the object before friction has to. A four-bar linkage holds the two pads parallel through the whole stroke, keeping contact surface-on-surface instead of edge-on. Habibi's rigid PLA version reaches 80 percent grasp success on bottles, cups and bags but degrades on thin films, which is where a compliant pad would have to take over.

Scale: organism 20 to 60 mm; proposed brick 35 to 75 mm.

Other print evidence (not FDM):
- Two-finger gripper with 135 deg V-shaped fingertip profile and four-bar parallel jaw, PLA printed on a desktop 3D printer with off-the-shelf servomotors, deposition process not named, Habibi 2025

References:
- Design and Experimental Validation of a 3D-Printed Two-Finger Gripper with a V-Shaped Profile for Lightweight Waste Collection (2025), doi:10.3390/robotics14070087
- Controlling Finger Movements of a 3D Printed Humanoid Hand to Grasp Cylindrical and Spherical Objects (2025), doi:10.1109/compsystech65493.2025.11136903

Notes. Not in the existing library as a mechanism: `pad_plain`, `pad_pocket` and `finger_root` provide flat or pocketed tips and a jaw mount, but nothing encodes the V cleft geometry that makes a two-finger wrap self-centring on a cylinder, and Naydenov's contact-point taxonomy for cylindrical versus spherical objects is the second reason to have it. The circumvertical-grasp attribution is mine: no hit in this seed is a zoology paper, the sources document only the printed 135 deg profile and the grasp strategies. Habibi names PLA and a desktop printer but never fused deposition modelling, so the print entry stays in other_print_evidence despite being almost certainly filament. bio_scale_mm [20,60] is the digit-cleft span across a graspable branch and is not source-reported; print_scale_mm [35,75] follows the 71.5 mm opening envelope.
