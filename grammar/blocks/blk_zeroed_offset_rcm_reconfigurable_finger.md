---
id: blk_zeroed_offset_rcm_reconfigurable_finger
name: Zeroed-offset RCM reconfigurable finger
organism: none (parallelogram remote-centre-of-motion linkage applied to a fingered-suction
  module)
structure: 'Each finger of a combined finger-and-suction end-effector is carried on
  a parallelogram remote-centre-of-motion mechanism, so the finger translates along
  its own axis relative to the suction plate: an offset working pose, a stowed pose
  where finger and suction face sit flush, and a supporting-finger pose.'
function: It lets one tool pick from bins and from tight shelf slots, where a finger
  standing proud of the suction cup collides with the wall or bridges the package
  so the cup cannot seat; the source reports higher grasping stability than existing
  grippers.
mechanism: The parallelogram holds the finger's orientation and its motion centre
  fixed while the linkage slides the whole finger in and out, so the zeroed-offset
  function removes the residual gap between the finger and the suction gripper instead
  of leaving a slot the package catches on. The same travel puts the finger behind
  a package as a support, which is where the added stability comes from. Reach and
  caging therefore change without an actuator per finger.
bio_scale_mm:
- 60.0
- 110.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- host_jaw
parameters:
- name: finger_offset_travel_mm
  min: 0
  max: 25
  unit: mm
  note: proposed; the source states a zeroed-offset function that closes the finger-to-suction
    gap and a deployed supporting-finger offset, but gives no stroke in the abstract
- name: rcm_long_link_mm
  min: 40
  max: 80
  unit: mm
  note: proposed; the two equal long bars that set the translation while keeping the
    tip pose
- name: rcm_short_link_mm
  min: 15
  max: 40
  unit: mm
  note: proposed; equal to its partner in the parallelogram pair, shorter than the
    long link
- name: finger_width_mm
  min: 8
  max: 18
  unit: mm
  note: proposed; the module's point is a slim envelope for shelf gaps, so keep the
    stowed profile under about 20 mm
- name: task_performance_gain_pct
  min: 32.912
  max: 32.912
  unit: '%'
  note: 'source: reported improvement over existing grippers in representative order-picking
    tasks; a performance figure, not a geometric parameter'
references:
- doi: 10.1109/lra.2023.3330051
  arxiv: null
  title: 'ReC-Gripper: A Reconfigurable Combined Suction and Fingered Gripper for
    Various Logistics Picking and Stowing Tasks'
  year: 2024
  resolved: true
tags:
- reach
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap with the batch-1 card blk_zero_gap_overlapping_mortise_fingertips
  (verified, not yet a brick): both kill a residual gap at the gripping face, but
  that one does it by crossing two wedge fingertips over the centreline, this one
  by reconfiguring a whole finger''s offset with an RCM parallelogram, so it is a
  different brick (a linkage finger, not a tip pair). Closest existing brick is flexure
  or dxl_joint for the printed parallelogram; the library has no remote-centre brick
  at all, which is the gap this card fills for the corner-reach class. Doubt: abstract
  only, I could not read a full text (no text_file supplied for this hit), so no print
  evidence and no real link lengths; the 32.912% figure is the one hard number available.
  print_scale_mm is a printed finger-plus-parallelogram module for a cobot gripper;
  bio_scale_mm repeats it, no organism.'
provenance:
  query: bin picking gripper narrow gap slender fingers
  seed: c023
  source: s2
  worker: c023
  batch: 2
---

# Zeroed-offset RCM reconfigurable finger

Organism: none (parallelogram remote-centre-of-motion linkage applied to a fingered-suction module).

Structure. Each finger of a combined finger-and-suction end-effector is carried on a parallelogram remote-centre-of-motion mechanism, so the finger translates along its own axis relative to the suction plate: an offset working pose, a stowed pose where finger and suction face sit flush, and a supporting-finger pose.

Function. It lets one tool pick from bins and from tight shelf slots, where a finger standing proud of the suction cup collides with the wall or bridges the package so the cup cannot seat; the source reports higher grasping stability than existing grippers.

Mechanism. The parallelogram holds the finger's orientation and its motion centre fixed while the linkage slides the whole finger in and out, so the zeroed-offset function removes the residual gap between the finger and the suction gripper instead of leaving a slot the package catches on. The same travel puts the finger behind a package as a support, which is where the added stability comes from. Reach and caging therefore change without an actuator per finger.

Scale: organism 60 to 110 mm; proposed brick 50 to 100 mm.

References:
- ReC-Gripper: A Reconfigurable Combined Suction and Fingered Gripper for Various Logistics Picking and Stowing Tasks (2024), doi:10.1109/lra.2023.3330051

Notes. Overlap with the batch-1 card blk_zero_gap_overlapping_mortise_fingertips (verified, not yet a brick): both kill a residual gap at the gripping face, but that one does it by crossing two wedge fingertips over the centreline, this one by reconfiguring a whole finger's offset with an RCM parallelogram, so it is a different brick (a linkage finger, not a tip pair). Closest existing brick is flexure or dxl_joint for the printed parallelogram; the library has no remote-centre brick at all, which is the gap this card fills for the corner-reach class. Doubt: abstract only, I could not read a full text (no text_file supplied for this hit), so no print evidence and no real link lengths; the 32.912% figure is the one hard number available. print_scale_mm is a printed finger-plus-parallelogram module for a cobot gripper; bio_scale_mm repeats it, no organism.
