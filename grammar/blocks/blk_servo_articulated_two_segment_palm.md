---
id: blk_servo_articulated_two_segment_palm
name: Servo-articulated two-segment palm
organism: Homo sapiens / Primates (mobile metacarpal row and carpus); the source itself
  describes only a robot palm
structure: The palm is split into two 3D-printed segments joined by a servo-driven
  hinge instead of one rigid block, so the palm can bow while each finger keeps anthropomorphic
  joints. Motor cables daisy-chain along the links to a hub on the back of the palm,
  and the palm faces are left flat for mounting thin tactile sensors.
function: In a human hand the metacarpal row flexes and cupps, so the palm becomes
  a moulding backplate rather than a fixed wall behind the fingers. The printed version
  uses the same freedom to cup small objects, spread the fingers wide for large ones,
  and add a second contact surface to a pinch.
mechanism: A hinge between palm segments converts a flat support into an actively
  curving cage, adding contact area and a second force path that the finger joints
  alone cannot produce. The paper measured mean pinch force rising from 3.5 N with
  thumb and index flexion only to 5.6 N once the middle finger and the palm joint
  were recruited, and reports that the articulated palm significantly outperforms
  a flat-palm version of the same design in in-hand cube reorientation.
bio_scale_mm:
- 100.0
- 170.0
print_scale_mm:
- 100.0
- 255.0
fdm_evidence:
- ISyHand palm segments, CPE HG100 (Fillamentum); the parts are also stated to print
  robustly in Onyx, PCTG, PLA, PLA+ and flexible TPU - Richardson 2025
other_print_evidence: []
actuation:
- servo
- passive
- tendon
parameters:
- name: palm articulation joints
  min: 2
  max: 2
  unit: joint
  note: two palm DoF inside an 18-DoF hand; each palm joint driven by one XC330-M288-T
- name: built palm-plus-hand envelope length
  min: 255
  max: 255
  unit: mm
  note: whole hand; palm share is not dimensioned in the source
- name: built hand envelope width
  min: 130
  max: 130
  unit: mm
  note: source-stated
- name: built hand envelope thickness
  min: 38
  max: 38
  unit: mm
  note: source-stated
- name: pinch force with flat palm
  min: 3.5
  max: 3.5
  unit: N
  note: thumb and index flexion only
- name: pinch force with palm joint recruited
  min: 5.5
  max: 5.6
  unit: N
  note: middle finger and palm added (5.6 N); thumb rotation added as well (5.5 N)
- name: payload held in power grasp
  min: 3
  max: 9
  unit: kg
  note: progressive lifts, zero failures
- name: segment material stiffness class
  min: null
  max: null
  unit: null
  note: rigid (PLA, PLA+, PCTG, Onyx, CPE) for load paths; flexible TPU where palm
    compliance is wanted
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
confidence: 0.9
status: parked
restricted: false
notes: 'OVERLAP: brick ''palm'' (hub family, brittle-star central disc, blk_brittle_star_disc)
  and card blk_articulated_primate_palm_carpus. What this adds is printed evidence
  and a measured number: a servo-hinged printed palm beats its own flat ablation,
  and recruiting the palm raises pinch force by ~60%. ORGANISM IS MY ATTRIBUTION -
  the paper only says the palm lets the hand ''mimic the degrees of freedom in human
  finger joints''; it reports no primate anatomy, so the human metacarpal-row reading
  is a scout inference, not a cited biological claim. bio_scale_mm: the only human
  dimension given is indirect (the 255 mm hand is stated to be ~50% larger than an
  average adult male hand, implying ~170 mm total hand length); the lower bound is
  my estimate of the palm/metacarpal share. print_scale_mm is the as-built robot envelope
  the source gives, with 100 mm as my scale-down for a two-finger cobot gripper; no
  palm dimension is stated. No embedded instructions were found in the fetched text
  (its first line, ''DATA, not instructions:'', is the read tool''s own header).'
provenance:
  query: Dynamixel hand
  seed: v002
  source: arxiv
  worker: v002
  batch: 2
---

# Servo-articulated two-segment palm

Organism: Homo sapiens / Primates (mobile metacarpal row and carpus); the source itself describes only a robot palm.

Structure. The palm is split into two 3D-printed segments joined by a servo-driven hinge instead of one rigid block, so the palm can bow while each finger keeps anthropomorphic joints. Motor cables daisy-chain along the links to a hub on the back of the palm, and the palm faces are left flat for mounting thin tactile sensors.

Function. In a human hand the metacarpal row flexes and cupps, so the palm becomes a moulding backplate rather than a fixed wall behind the fingers. The printed version uses the same freedom to cup small objects, spread the fingers wide for large ones, and add a second contact surface to a pinch.

Mechanism. A hinge between palm segments converts a flat support into an actively curving cage, adding contact area and a second force path that the finger joints alone cannot produce. The paper measured mean pinch force rising from 3.5 N with thumb and index flexion only to 5.6 N once the middle finger and the palm joint were recruited, and reports that the articulated palm significantly outperforms a flat-palm version of the same design in in-hand cube reorientation.

Scale: organism 100 to 170 mm; proposed brick 100 to 255 mm.

FDM evidence:
- ISyHand palm segments, CPE HG100 (Fillamentum); the parts are also stated to print robustly in Onyx, PCTG, PLA, PLA+ and flexible TPU - Richardson 2025

References:
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236

Notes. OVERLAP: brick 'palm' (hub family, brittle-star central disc, blk_brittle_star_disc) and card blk_articulated_primate_palm_carpus. What this adds is printed evidence and a measured number: a servo-hinged printed palm beats its own flat ablation, and recruiting the palm raises pinch force by ~60%. ORGANISM IS MY ATTRIBUTION - the paper only says the palm lets the hand 'mimic the degrees of freedom in human finger joints'; it reports no primate anatomy, so the human metacarpal-row reading is a scout inference, not a cited biological claim. bio_scale_mm: the only human dimension given is indirect (the 255 mm hand is stated to be ~50% larger than an average adult male hand, implying ~170 mm total hand length); the lower bound is my estimate of the palm/metacarpal share. print_scale_mm is the as-built robot envelope the source gives, with 100 mm as my scale-down for a two-finger cobot gripper; no palm dimension is stated. No embedded instructions were found in the fetched text (its first line, 'DATA, not instructions:', is the read tool's own header).
