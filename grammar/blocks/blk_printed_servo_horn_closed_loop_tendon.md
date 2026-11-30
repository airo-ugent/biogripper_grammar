---
id: blk_printed_servo_horn_closed_loop_tendon
name: Printed servo-horn closed-loop tendon
organism: None surveyed (engineered capstan; nearest analogue is a tendon wrapping
  around an annular pulley over a phalanx)
structure: One tendon wrapped into a closed loop around a custom 3D-printed servo
  horn, the two strands running to the finger instead of a single pull line with a
  spring return.
function: Drives both closing and opening of a finger from one servo, so the finger
  needs no elastic cord, no extension spring and no second actuator.
mechanism: Rotating the horn one way takes up tendon on one strand and closes the
  finger; rotating back pays it out on the other strand and opens the finger, so the
  loop is never slack and the wrap transmits force in either direction. Take-up per
  degree of horn rotation is set by the wrap radius and wrap angle on the horn, and
  the loop only holds if the horn keeps the tendon from slipping off its shoulder.
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence:
- custom 3D-printed servo horn used as the tendon wrap of a closed-loop finger drive,
  PLA (ABS printed parts reported elsewhere in the same paper), Desai 2022
other_print_evidence:
- 3D-printed phalanges driven by a network of SG90 servos through a mechanical tendon
  system, process not stated, Kanani 2026
actuation:
- servo
- tendon
parameters:
- name: servo horn angular range
  min: 90
  max: 180
  unit: deg
  note: standard hobby servos are quoted as reaching a maximum of +/-90 deg, which
    caps tendon take-up
- name: servos wired to individual fingers
  min: 3
  max: 5
  unit: count
  note: thumb, index and middle on individual servos; ring and little tied together
    (Desai 2022)
- name: tendon diameter
  min: 0.8
  max: 0.8
  unit: mm
  note: nylon monofilament of the comparable FDM hands, Llop-Harillo 2020
- name: tendon ultimate tensile strength
  min: 220.5
  max: 220.5
  unit: N
  note: 0.8 mm fishing line as used in all four hands tested, Llop-Harillo 2020
- name: strands per finger loop
  min: 2
  max: 2
  unit: count
  note: closed loop, replacing the elastic return used in single-strand hands
references:
- doi: 10.22214/ijraset.2022.40870
  arxiv: null
  title: Low Cost Design of 3D Printed Prosthetic Hand with IR Sensor
  year: 2022
  resolved: true
- doi: 10.3389/fnbot.2020.00057
  arxiv: null
  title: Grasping Ability and Motion Synergies in Affordable Tendon-Driven Prosthetic
    Hands Controlled by Able-Bodied Subjects
  year: 2020
  resolved: true
- doi: 10.69968/ijisem.2026v5i2260-268
  arxiv: null
  title: Design and Development of a 3D-Printed Gesture Controlled Robotic Hand Using
    EMG Signals
  year: 2026
  resolved: true
tags:
- grasp
- wrap
confidence: 0.7
status: merged
restricted: false
notes: 'Overlap: the library already has an actuator brick ''spool'' (biology none)
  plus ''Ratcheting tendon tensioning spool'', ''Series-elastic tendon tension block''
  and ''Bidirectional antagonistic tendon routing''; this card is the simplest printable
  horn-capstan version of that idea and is worth keeping only for the closed-loop-without-spring
  claim. Doubt: no torque, wrap angle or take-up measurement is published for the
  printed horn, and its engagement is described only qualitatively; the servo-horn
  bore and spline fit must be measured against the actual MG996R/SG90 horn by whoever
  draws the brick. bio_scale_mm is an estimate for the pulley-and-joint unit of the
  analogue (no biological dimension is given in these sources); print_scale_mm 15-35
  mm is a printed horn sized to a hobby-servo spline.'
provenance:
  query: InMoov hand MG996R servo tendon printed
  seed: v024
  source: s2
  worker: v024
  batch: 2
---

# Printed servo-horn closed-loop tendon

Organism: None surveyed (engineered capstan; nearest analogue is a tendon wrapping around an annular pulley over a phalanx).

Structure. One tendon wrapped into a closed loop around a custom 3D-printed servo horn, the two strands running to the finger instead of a single pull line with a spring return.

Function. Drives both closing and opening of a finger from one servo, so the finger needs no elastic cord, no extension spring and no second actuator.

Mechanism. Rotating the horn one way takes up tendon on one strand and closes the finger; rotating back pays it out on the other strand and opens the finger, so the loop is never slack and the wrap transmits force in either direction. Take-up per degree of horn rotation is set by the wrap radius and wrap angle on the horn, and the loop only holds if the horn keeps the tendon from slipping off its shoulder.

Scale: organism 15 to 25 mm; proposed brick 15 to 35 mm.

FDM evidence:
- custom 3D-printed servo horn used as the tendon wrap of a closed-loop finger drive, PLA (ABS printed parts reported elsewhere in the same paper), Desai 2022

Other print evidence (not FDM):
- 3D-printed phalanges driven by a network of SG90 servos through a mechanical tendon system, process not stated, Kanani 2026

References:
- Low Cost Design of 3D Printed Prosthetic Hand with IR Sensor (2022), doi:10.22214/ijraset.2022.40870
- Grasping Ability and Motion Synergies in Affordable Tendon-Driven Prosthetic Hands Controlled by Able-Bodied Subjects (2020), doi:10.3389/fnbot.2020.00057
- Design and Development of a 3D-Printed Gesture Controlled Robotic Hand Using EMG Signals (2026), doi:10.69968/ijisem.2026v5i2260-268

Notes. Overlap: the library already has an actuator brick 'spool' (biology none) plus 'Ratcheting tendon tensioning spool', 'Series-elastic tendon tension block' and 'Bidirectional antagonistic tendon routing'; this card is the simplest printable horn-capstan version of that idea and is worth keeping only for the closed-loop-without-spring claim. Doubt: no torque, wrap angle or take-up measurement is published for the printed horn, and its engagement is described only qualitatively; the servo-horn bore and spline fit must be measured against the actual MG996R/SG90 horn by whoever draws the brick. bio_scale_mm is an estimate for the pulley-and-joint unit of the analogue (no biological dimension is given in these sources); print_scale_mm 15-35 mm is a printed horn sized to a hobby-servo spline.
