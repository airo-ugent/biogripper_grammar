---
id: blk_moment_actuated_buckled_strip_contact
name: Moment-actuated buckled strip contact latch
organism: none (pre-compressed buckled strip beam, snapped by end moments)
structure: A straight beam shortened between two pinned, moment-transmitting end hinges
  until it column-buckles into an arc, with an actuator spring (in the source, shape-memory
  alloy coils) pushing on the hinges through a moment arm, and a rigid block parked
  in the arc's snap path. The post-buckled shape is modelled as a superposition of
  the first and third buckling modes, which is what keeps the snap symmetric.
function: 'Not biological: it closes or opens solid contact between two parts on demand,
  and the source uses it to pass heat one way and block it the other, reaching a rectification
  ratio above 900 (about 936 measured). For a gripper brick the same element is a
  bistable latch that presses a pad or scraper edge against a curved surface and holds
  it there without continuous power.'
mechanism: 'The trigger is an end rotation, not an end shortening: spring force times
  the moment arm applies bending moments at pinned ends, tilting the buckled strip
  through snap-through into its mirror configuration, where it lands on the block.
  Because the strip is already pre-compressed, the load path is force-controlled at
  the hinge and the deflection jumps once the moment passes the critical value. The
  transition must complete before the actuator saturates, otherwise the strip settles
  in an intermediate configuration and the contact never closes; assembly misalignment
  and uneven actuation bias the initial and final shapes in opposite directions.'
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- servo
- passive
parameters:
- name: compression_ratio
  min: null
  max: null
  unit: dimensionless
  note: r = (L0 - L)/L0, straight length over pre-compressed span; one of the two
    axes of the source's snap-temperature phase map - increasing it raises the required
    spring extension; numerals are graphical
- name: moment_arm_offset_mm
  min: null
  max: null
  unit: mm
  note: spring offset d, the distance from hinge centre to the spring line of action;
    the second phase-map axis; source numerals not in the extracted text
- name: strip_thickness_mm
  min: null
  max: null
  unit: mm
  note: the source maps maximum deflection against strip thickness and geometry; no
    values given in the extracted portion
- name: post_snap_deflection_mm
  min: null
  max: null
  unit: mm
  note: w_max must exceed the contact gap or the latch stays open; treat as the travel
    budget of the printed brick
- name: snap_onset_temperature_C
  min: 44
  max: 46
  unit: degC
  note: 'measured: the hinge rotation drops sharply near 44 C, matching the SMA austenite
    start at 46 C, with the transformation complete near 50 C'
- name: actuation_window_C
  min: 46
  max: 64
  unit: degC
  note: measured SMA transformation range the snap must fall inside; for a printed
    latch this is the equivalent 'trigger must saturate before the intermediate state'
    budget
- name: hinge_end_rotation_deg
  min: null
  max: null
  unit: deg
  note: theta, the rotation driving the snap; reported as a curve only
- name: rectification_ratio
  min: 900
  max: 936
  unit: '-'
  note: not mechanical, but the source's headline measured performance and the reason
    the contact-closing snap matters
references:
- doi: null
  arxiv: '2506.23489'
  title: Snap-Through Thermomechanical Metamaterials for High-Performance Thermal
    Rectification
  year: 2025
  resolved: true
tags:
- lock
- conform
- stiffen
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Carded for one transferable feature the ribbon cards lack: snap-through triggered
  by end moment under pinned-pinned boundary conditions (the source deliberately rejects
  the fixed-fixed model of earlier work for this reason), plus the intermediate-state
  stalling failure mode. OVERLAP: not one of the four excluded snap mechanisms and
  not tip_bistable (that brick is pressure/shape driven, this is rotation driven);
  its anchor detail overlaps flexure and wrist_cross_flexure, whose blades are also
  printed as rotation-transmitting hinges, and the contact-pressing action is the
  same job pad_core''s conformal liners do. MEASURED VALUES the source reports: rectification
  ratio exceeding 900, about 936; forward/backward temperatures T_I = 333 K and T_II
  = 318 K; thermal contact resistance parameter 1.7e-3 m2 K/W; effective emissivity
  0.055; copper conductivity 400 W/m K; rotation drop near 44 C with SMA start 46
  C, finish near 50 C, design window 46-64 C. NO snap force in N and NO snap time
  in ms anywhere in the accessible text (the moment-deflection response is Fig. 3a
  only), so the class brief''s force/time requirement is unmet by this seed. FDM EVIDENCE:
  none - machined copper strips with SMA springs, assembled by hand, nothing printed,
  so both evidence lists are empty. PRINT SCALE CHOICE: 30-80 mm, smaller than the
  ribbon cards because a moment-latched arc needs a short thick span to survive repeated
  impacts; PLA or PETG only - TPU would creep open. DOUBT: this is a thermal-management
  application paper; the gripper value is the latch geometry and its stalling rule,
  not the heat numbers, and printed PETG/PLA has far less fatigue margin than copper,
  so confidence is low.'
provenance:
  query: bistable strip snapping
  seed: s001
  source: arxiv
  worker: s001
  batch: 4
---

# Moment-actuated buckled strip contact latch

Organism: none (pre-compressed buckled strip beam, snapped by end moments).

Structure. A straight beam shortened between two pinned, moment-transmitting end hinges until it column-buckles into an arc, with an actuator spring (in the source, shape-memory alloy coils) pushing on the hinges through a moment arm, and a rigid block parked in the arc's snap path. The post-buckled shape is modelled as a superposition of the first and third buckling modes, which is what keeps the snap symmetric.

Function. Not biological: it closes or opens solid contact between two parts on demand, and the source uses it to pass heat one way and block it the other, reaching a rectification ratio above 900 (about 936 measured). For a gripper brick the same element is a bistable latch that presses a pad or scraper edge against a curved surface and holds it there without continuous power.

Mechanism. The trigger is an end rotation, not an end shortening: spring force times the moment arm applies bending moments at pinned ends, tilting the buckled strip through snap-through into its mirror configuration, where it lands on the block. Because the strip is already pre-compressed, the load path is force-controlled at the hinge and the deflection jumps once the moment passes the critical value. The transition must complete before the actuator saturates, otherwise the strip settles in an intermediate configuration and the contact never closes; assembly misalignment and uneven actuation bias the initial and final shapes in opposite directions.

Scale: organism 20 to 100 mm; proposed brick 30 to 80 mm.

References:
- Snap-Through Thermomechanical Metamaterials for High-Performance Thermal Rectification (2025), arXiv:2506.23489

Notes. Carded for one transferable feature the ribbon cards lack: snap-through triggered by end moment under pinned-pinned boundary conditions (the source deliberately rejects the fixed-fixed model of earlier work for this reason), plus the intermediate-state stalling failure mode. OVERLAP: not one of the four excluded snap mechanisms and not tip_bistable (that brick is pressure/shape driven, this is rotation driven); its anchor detail overlaps flexure and wrist_cross_flexure, whose blades are also printed as rotation-transmitting hinges, and the contact-pressing action is the same job pad_core's conformal liners do. MEASURED VALUES the source reports: rectification ratio exceeding 900, about 936; forward/backward temperatures T_I = 333 K and T_II = 318 K; thermal contact resistance parameter 1.7e-3 m2 K/W; effective emissivity 0.055; copper conductivity 400 W/m K; rotation drop near 44 C with SMA start 46 C, finish near 50 C, design window 46-64 C. NO snap force in N and NO snap time in ms anywhere in the accessible text (the moment-deflection response is Fig. 3a only), so the class brief's force/time requirement is unmet by this seed. FDM EVIDENCE: none - machined copper strips with SMA springs, assembled by hand, nothing printed, so both evidence lists are empty. PRINT SCALE CHOICE: 30-80 mm, smaller than the ribbon cards because a moment-latched arc needs a short thick span to survive repeated impacts; PLA or PETG only - TPU would creep open. DOUBT: this is a thermal-management application paper; the gripper value is the latch geometry and its stalling rule, not the heat numbers, and printed PETG/PLA has far less fatigue margin than copper, so confidence is low.
