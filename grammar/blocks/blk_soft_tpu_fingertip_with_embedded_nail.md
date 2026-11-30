---
id: blk_soft_tpu_fingertip_with_embedded_nail
name: Soft TPU fingertip with embedded nail
organism: Primates incl. Homo sapiens (nail-backed fingertip pad used for precision
  pinch)
structure: A separate fingertip cap printed in soft 60A filament and fitted onto the
  last phalanx, with a stiff fingernail plate moulded into its back so the soft pad
  is supported at the edge.
function: The deformable tip conforms to edges and small parts for a precision pinch,
  and the nail behind the pad keeps the tip from rolling off the object when it presses
  on a rim or a thin sheet. For a cleaning head this is the tip that catches a corner
  or draws a flap.
mechanism: Under pinch load the soft shell flattens over the contact, raising real
  area of contact and friction, while the stiffer nail fixes the tip's rear profile
  so the deformation is spent at the pad and not on buckling the whole phalanx. Because
  the tip is a print in its own material, its hardness is chosen independently of
  the structural links.
bio_scale_mm:
- 15.0
- 23.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence:
- Fingertips printed in Filaflex 60A filament with embedded fingernails, deformable
  for object manipulation, on a hand whose links print in CPE HG100, Richardson 2025
- Robotic hand skeleton printed in TPU and compared with a PLA print of the same open-source
  anatomical model; the users (n=47) rated the TPU print higher for tactile realism,
  grip satisfaction and responsiveness (p<0.05), Choi 2026
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: fingertip filament hardness
  min: 60
  max: 60
  unit: Shore A
  note: Filaflex 60A as printed
- name: fingertip width
  min: 15
  max: 20
  unit: mm
  note: taken from the printed finger's reported 20 mm width
- name: fingertip height
  min: 20
  max: 23
  unit: mm
  note: from the printed finger's reported 23 mm height
- name: nail
  min: null
  max: null
  unit: null
  note: embedded fingernail in the printed tip, used for precision pinching grasps
- name: structural filament for the carrier link
  min: null
  max: null
  unit: null
  note: CPE HG100 used; parts also specified in Onyx, PCTG, PLA, PLA+, TPU
- name: pinch force through the printed tips
  min: 3.5
  max: 5.6
  unit: N
  note: thumb-index only, up to with middle finger and palm added
- name: gesture repeatability of the TPU build
  min: null
  max: null
  unit: null
  note: reported qualitatively as high repeatability and consistency of repeated gestures;
    no figure in the abstract
- name: actuator class carried by the tip
  min: null
  max: null
  unit: null
  note: AX-12A and MG90S hobby servos in the TPU hand; XL330/XC330 Dynamixel in the
    nail-tip hand
references:
- doi: 10.1109/humanoids65713.2025.11203015
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-Finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
- doi: 10.3390/electronics15020262
  arxiv: null
  title: 'A TPU-Based 3D Printed Robotic Hand: Design and Its Impact on Human–Robot
    Interaction'
  year: 2026
  resolved: true
tags:
- grasp
- scrape
- conform
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: the mechanism is tip_nail_scoop and blk_fingernail_plate_behind_the_pad;
  this card''s value is printed evidence (a 60A TPU-family tip with the nail already
  in the print) and a material result arguing for a soft filament contact surface
  over PLA at human-contact loads. Choi 2026 names TPU and PLA prints but never spells
  out the process (the title only says 3D printed), so I list it under fdm_evidence
  because the rule itself gives TPU and PLA as fused-filament examples, and flag the
  inference here. No primate pad is measured in either source, so bio_scale_mm reuses
  the printed finger''s 20 x 23 mm section; print_scale_mm 15-30 mm is a cobot fingertip
  cap, chosen so it stays replaceable and can carry a 60-95A shell over a rigid nail
  insert.'
provenance:
  query: open-source robot hand Dynamixel XC330 3D printed
  seed: v019
  source: s2
  worker: v019
  batch: 2
---

# Soft TPU fingertip with embedded nail

Organism: Primates incl. Homo sapiens (nail-backed fingertip pad used for precision pinch).

Structure. A separate fingertip cap printed in soft 60A filament and fitted onto the last phalanx, with a stiff fingernail plate moulded into its back so the soft pad is supported at the edge.

Function. The deformable tip conforms to edges and small parts for a precision pinch, and the nail behind the pad keeps the tip from rolling off the object when it presses on a rim or a thin sheet. For a cleaning head this is the tip that catches a corner or draws a flap.

Mechanism. Under pinch load the soft shell flattens over the contact, raising real area of contact and friction, while the stiffer nail fixes the tip's rear profile so the deformation is spent at the pad and not on buckling the whole phalanx. Because the tip is a print in its own material, its hardness is chosen independently of the structural links.

Scale: organism 15 to 23 mm; proposed brick 15 to 30 mm.

FDM evidence:
- Fingertips printed in Filaflex 60A filament with embedded fingernails, deformable for object manipulation, on a hand whose links print in CPE HG100, Richardson 2025
- Robotic hand skeleton printed in TPU and compared with a PLA print of the same open-source anatomical model; the users (n=47) rated the TPU print higher for tactile realism, grip satisfaction and responsiveness (p<0.05), Choi 2026

References:
- ISyHand: A Dexterous Multi-Finger Robot Hand with an Articulated Palm (2025), doi:10.1109/humanoids65713.2025.11203015
- A TPU-Based 3D Printed Robotic Hand: Design and Its Impact on Human–Robot Interaction (2026), doi:10.3390/electronics15020262

Notes. Overlap: the mechanism is tip_nail_scoop and blk_fingernail_plate_behind_the_pad; this card's value is printed evidence (a 60A TPU-family tip with the nail already in the print) and a material result arguing for a soft filament contact surface over PLA at human-contact loads. Choi 2026 names TPU and PLA prints but never spells out the process (the title only says 3D printed), so I list it under fdm_evidence because the rule itself gives TPU and PLA as fused-filament examples, and flag the inference here. No primate pad is measured in either source, so bio_scale_mm reuses the printed finger's 20 x 23 mm section; print_scale_mm 15-30 mm is a cobot fingertip cap, chosen so it stays replaceable and can carry a 60-95A shell over a rigid nail insert.
