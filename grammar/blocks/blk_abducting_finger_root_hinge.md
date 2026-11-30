---
id: blk_abducting_finger_root_hinge
name: Abducting finger root hinge
organism: Homo sapiens (metacarpophalangeal condylar joint, abduction-adduction axis)
structure: Each finger is hinged to the palm through its own revolute joint whose
  axis lies roughly in the palm plane, so the digit swings sideways about its metacarpal
  instead of only curling, driven by one of the larger servos.
function: Ab- and adduction widens the hand to grab large objects and narrows it to
  cup small ones, and lets the finger pads converge on a curved surface rather than
  pressing a fixed spread into it.
mechanism: Because the spread is actuated rather than compliant, the contact positions
  of a whole finger group move under command and combine with the two palm joints
  to reshape the grasp envelope. The paper demonstrates the range with 21 diverse
  GRASP-taxonomy grips, from fingertip pinching of very small objects to wide-spread
  grabbing and tight cupping, and notes finger flexion is bounded by self-contact
  while the ab- and adduction joints show full range.
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 30.0
- 45.0
fdm_evidence:
- ISyHand palm segments and finger-root linkages carrying the ab/adduction hinges,
  Fillamentum CPE HG100 filament, Richardson 2025
other_print_evidence: []
actuation:
- servo
parameters:
- name: ab/adduction DoF
  min: 3
  max: 3
  unit: DoF
  note: 'MY INFERENCE from the counts given: 18 DoF = 12 flexion + 6 large-motor DoF,
    and those 6 split as 3 finger roots + 2 palm + 1 thumb roll; the text only says
    ''each finger is connected to the palm via a revolute joint'''
- name: root joint motor
  min: null
  max: null
  unit: model
  note: XC330-M288-T, the higher-torque of the two Dynamixel models used
- name: hand width across the root joints
  min: 130
  max: 130
  unit: mm
  note: span the root hinges must spread across
- name: self-contact flexion limit
  min: null
  max: null
  unit: deg
  note: finger curl is stopped by the pads meeting the palm; no angle reported, but
    it is a printed-geometry end stop
- name: distinct grips demonstrated
  min: 21
  max: 21
  unit: grasps
  note: subset of the GRASP taxonomy shown with the root and palm joints in play
references:
- doi: null
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: merged
restricted: false
notes: 'OVERLAP: maps to library brick finger_root (whose listed source is blk_thumb_saddle_cmc_opposition_joint)
  and to blk_human_metacarpophalangeal_knuckle_joint, itself a listed source of the
  pending_drawing brick dxl_joint; blk_human_palm_shear_sensing_wipe_pad is the adjacent
  sensing case. Adds: an actuated (not compliant) abduction axis at the root as a
  printed hinge housing, the DoF accounting above, and self-contact as a printed range
  limit instead of a mechanical stop. DOUBT I could not resolve from the text: the
  number of abduction servos is my arithmetic, the paper never tabulates it in the
  fetched portion (the hardware table was beyond the 20,000-character cut of the full
  text), so treat 3 as provisional and re-read the joint table before drawing the
  brick. bio_scale_mm 15-25 mm is a human MCP condyle region, derived from the source''s
  only scale statement; print_scale_mm is the printed root housing.'
provenance:
  query: ISyHand
  seed: v013
  source: arxiv
  worker: v013
  batch: 2
---

# Abducting finger root hinge

Organism: Homo sapiens (metacarpophalangeal condylar joint, abduction-adduction axis).

Structure. Each finger is hinged to the palm through its own revolute joint whose axis lies roughly in the palm plane, so the digit swings sideways about its metacarpal instead of only curling, driven by one of the larger servos.

Function. Ab- and adduction widens the hand to grab large objects and narrows it to cup small ones, and lets the finger pads converge on a curved surface rather than pressing a fixed spread into it.

Mechanism. Because the spread is actuated rather than compliant, the contact positions of a whole finger group move under command and combine with the two palm joints to reshape the grasp envelope. The paper demonstrates the range with 21 diverse GRASP-taxonomy grips, from fingertip pinching of very small objects to wide-spread grabbing and tight cupping, and notes finger flexion is bounded by self-contact while the ab- and adduction joints show full range.

Scale: organism 15 to 25 mm; proposed brick 30 to 45 mm.

FDM evidence:
- ISyHand palm segments and finger-root linkages carrying the ab/adduction hinges, Fillamentum CPE HG100 filament, Richardson 2025

References:
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236

Notes. OVERLAP: maps to library brick finger_root (whose listed source is blk_thumb_saddle_cmc_opposition_joint) and to blk_human_metacarpophalangeal_knuckle_joint, itself a listed source of the pending_drawing brick dxl_joint; blk_human_palm_shear_sensing_wipe_pad is the adjacent sensing case. Adds: an actuated (not compliant) abduction axis at the root as a printed hinge housing, the DoF accounting above, and self-contact as a printed range limit instead of a mechanical stop. DOUBT I could not resolve from the text: the number of abduction servos is my arithmetic, the paper never tabulates it in the fetched portion (the hardware table was beyond the 20,000-character cut of the full text), so treat 3 as provisional and re-read the joint table before drawing the brick. bio_scale_mm 15-25 mm is a human MCP condyle region, derived from the source's only scale statement; print_scale_mm is the printed root housing.
