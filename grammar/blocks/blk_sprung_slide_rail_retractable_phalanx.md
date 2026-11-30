---
id: blk_sprung_slide_rail_retractable_phalanx
name: Sprung slide-rail retractable phalanx
organism: Homo sapiens (finger) - the source's stated inspiration is the way a human
  finger's contact surface changes as it moves and its muscles contract
structure: Each phalanx is a four-bar frame whose inner tie-bar is split into two
  halves riding on a miniature linear rail and carriage, so the bar can shorten only
  along the phalanx axis; three such segments are stacked per finger. Springs fitted
  symmetrically about the rail (tension at the proximal and middle joints, compression
  at the distal) pull the halves back to full length.
function: Lets a rigid finger give up length exactly where it presses on the object,
  so it wraps large volumes instead of bridging them and keeps its fingertip against
  a surface when lifting thin items. Together with the gear set it is what gives this
  gripper five grasp modes from one motor.
mechanism: Under contact the reaction force along the phalanx stretches the symmetric
  spring pair and the carriage slides in, shortening that segment instead of overloading
  the next joint. The reported sequence is proximal segment first, then the middle
  one once it too is loaded, which decouples the distal phalanx so the tip can bend
  further; the distal segment's own compliance mainly keeps the tips pressed onto
  the surface under a thin object. Remove the load and the springs re-extend the linkage
  to its original length.
bio_scale_mm:
- 51.0
- 70.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: linear-rail cross-section
  min: 4.8
  max: 7
  unit: mm
  note: MGN7 rail, 7 mm wide by 4.8 mm high; the printed carriage bore has to hold
    this without bind
- name: carriage block footprint
  min: 17
  max: 22.5
  unit: mm
  note: MGN7C block, 17 x 22.5 x 6.5 mm, one half of the split tie-bar
- name: segment spring rate by joint
  min: 0.55
  max: 1.0
  unit: N/mm
  note: 1.0 N/mm at MCP, 0.8 N/mm at PIP, 0.55 N/mm at DIP; this gradient is what
    fixes which phalanx yields first
- name: springs per segment
  min: 2
  max: 2
  unit: count
  note: mirrored either side of the rail so the resultant is axial and the resultant
    moment is zero
- name: phalanx original contact length
  min: 51
  max: 70
  unit: mm
  note: 'Table III: proximal 70, middle 55, distal 51 mm, 176 mm per finger; bars
    in the frame run 29-85 mm (Table I)'
- name: shortening per segment
  min: 15
  max: 30
  unit: mm
  note: proximal loses 30 mm of contact, middle 29 mm, distal 15 mm; 57 mm of theoretical
    linkage travel, about one third of the original length
- name: retained contact fraction when wrapped
  min: 57.95
  max: 100
  unit: '%'
  note: 102 of 176 mm still touching after 74 mm of total contact-length loss; the
    source treats the lost length as increased friction and wrap
references:
- doi: null
  arxiv: '2403.12502'
  title: Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human
    Finger
  year: 2024
  resolved: true
tags:
- wrap
- grasp
- conform
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: no existing brick shortens a finger segment under load. The nearest
  are blk_metacarpal_condyle_tensioning_cam (a cam that tensions rather than telescopes)
  and blk_gear_shifted_stepped_stiffness_spring (load-dependent stiffness, not load-dependent
  length), so I would template this as a new member of the segment family, a sprung
  variable-length phalanx. Suggested brick: printed bar with an internal dovetail
  and a sprung split tie-bar, so the segment''s stiffness threshold and its travel
  are both template knobs. print_scale_mm 45-90 mm is one printed segment; three of
  them make a 150-270 mm finger, above the brick window, so the brick should be sold
  per segment. bio_scale_mm 51-70 mm is the source''s own per-phalanx contact length,
  not a cadaveric measurement - the paper reports machine dimensions only. Confidence
  0.6 because a printed prismatic pair that takes an eccentric grasp load without
  binding is the risky part; PETG rails on a TPU carriage would be too soft, and the
  source''s solution uses a steel MGN7 rail. No FDM statement anywhere in the fetched
  text (the paper says only that a prototype was built), so both evidence lists are
  empty; springs, rails and the motor are commercial parts. Fetched text read in full
  (first 20k chars, cut off mid section II-C); no embedded instructions beyond the
  harness banner.'
provenance:
  query: single actuator gripper
  seed: k004
  source: arxiv
  worker: k004
  batch: 2
---

# Sprung slide-rail retractable phalanx

Organism: Homo sapiens (finger) - the source's stated inspiration is the way a human finger's contact surface changes as it moves and its muscles contract.

Structure. Each phalanx is a four-bar frame whose inner tie-bar is split into two halves riding on a miniature linear rail and carriage, so the bar can shorten only along the phalanx axis; three such segments are stacked per finger. Springs fitted symmetrically about the rail (tension at the proximal and middle joints, compression at the distal) pull the halves back to full length.

Function. Lets a rigid finger give up length exactly where it presses on the object, so it wraps large volumes instead of bridging them and keeps its fingertip against a surface when lifting thin items. Together with the gear set it is what gives this gripper five grasp modes from one motor.

Mechanism. Under contact the reaction force along the phalanx stretches the symmetric spring pair and the carriage slides in, shortening that segment instead of overloading the next joint. The reported sequence is proximal segment first, then the middle one once it too is loaded, which decouples the distal phalanx so the tip can bend further; the distal segment's own compliance mainly keeps the tips pressed onto the surface under a thin object. Remove the load and the springs re-extend the linkage to its original length.

Scale: organism 51 to 70 mm; proposed brick 45 to 90 mm.

References:
- Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human Finger (2024), arXiv:2403.12502

Notes. OVERLAP: no existing brick shortens a finger segment under load. The nearest are blk_metacarpal_condyle_tensioning_cam (a cam that tensions rather than telescopes) and blk_gear_shifted_stepped_stiffness_spring (load-dependent stiffness, not load-dependent length), so I would template this as a new member of the segment family, a sprung variable-length phalanx. Suggested brick: printed bar with an internal dovetail and a sprung split tie-bar, so the segment's stiffness threshold and its travel are both template knobs. print_scale_mm 45-90 mm is one printed segment; three of them make a 150-270 mm finger, above the brick window, so the brick should be sold per segment. bio_scale_mm 51-70 mm is the source's own per-phalanx contact length, not a cadaveric measurement - the paper reports machine dimensions only. Confidence 0.6 because a printed prismatic pair that takes an eccentric grasp load without binding is the risky part; PETG rails on a TPU carriage would be too soft, and the source's solution uses a steel MGN7 rail. No FDM statement anywhere in the fetched text (the paper says only that a prototype was built), so both evidence lists are empty; springs, rails and the motor are commercial parts. Fetched text read in full (first 20k chars, cut off mid section II-C); no embedded instructions beyond the harness banner.
