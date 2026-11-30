---
id: blk_roller_drive_ball_socket_tube_base
name: Roller-drive ball-socket tube base
organism: None named by the sources - actuation head of handheld and modular concentric
  tube robots (engineering mechanism).
structure: A base head that drives each slender tube with a pair of pinched rollers
  instead of a clamp, and seats the tube's proximal end in a ball-in-socket (the sources'
  'ball gear') so the tube axis can tilt there. The carriages sit in parallel or in
  a Y to keep the head narrow, and in the hand-held version the mass is placed under
  the grip.
function: Delivers rotation and axial translation to one or more slender tubes from
  a compact head, and lets the tube leave the base pointing in any direction, which
  the sources report as greatly extending the workspace of the end-effector. For a
  human operator it also removes the wrist and arm bending needed to keep a long flexible
  tool aimed, which is what causes fatigue and musculoskeletal pain.
mechanism: Friction at the roller contact transmits both the spin and the push-pull
  to the tube, so one small drive gives two of the tube's inputs; the ball seat takes
  the bending moment instead of the drive, so the tube can be bent from its base rather
  than only downstream of it. Localising the carriage mass under the grip and shrinking
  the head's cross section is what makes the same head workable hand-held as well
  as arm-mounted, and the arrangement is modular, so a second identical arm can be
  added for two-handed work.
bio_scale_mm:
- 46.0
- 322.0
print_scale_mm:
- 50.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- other
parameters:
- name: head envelope diameter
  min: 46.0
  max: 120.0
  unit: mm
  note: 'Source-reported: the parallel-carriage design of Feizi et al. 2025 holds
    the device cross section to 46 mm diameter over 322 mm length with 570 g mass
    beneath the grip. Upper bound is proposed for a printed head that hosts two Dynamixel-class
    servos.'
- name: driven tube outer diameter
  min: 1.0
  max: 3.0
  unit: mm
  note: Lin et al. 2024 report concentric tube robots in this diameter range; a printed
    brick's 8-14 mm tube needs a proportionally larger roller and more normal force
    for the same friction drive.
- name: roller diameter over tube diameter
  min: 3.0
  max: 6.0
  unit: ratio
  note: Proposed, not source-reported. Sets contact patch and therefore the axial
    force at which the drive slips; slipping is the protection for the tube, so it
    should be the intended fuse.
- name: ball-socket tilt angle
  min: 0.0
  max: 40.0
  unit: deg
  note: Xue et al. 2022 state that the ball gear lets the tube bend from the base
    and thereby extends the end-effector workspace, but give no angle; 40 deg is proposed
    as the limit before a printed socket binds on its own rim.
- name: included angle of a two-arm head
  min: 45.0
  max: 90.0
  unit: deg
  note: Lin et al. 2024 use a Y-shaped actuation unit at 45 deg between the two robots
    so neither blocks the microscope line of sight through the laryngoscope. For us
    the same number is a sight-line constraint for the camera watching a wipe.
- name: number of arms per head
  min: 1
  max: 2
  unit: null
  note: Florea et al. 2022 extend a single-arm roller-gear system to a modular two-arm
    head and demonstrate two-handed manipulation, described as potentially low cost.
- name: head mass
  min: 200.0
  max: 570.0
  unit: g
  note: 570 g is the source-reported whole handheld device mass, deliberately localised
    beneath the grip; the lower bound is a proposed target for a printed PLA head
    carrying one servo.
- name: distal position error to design against
  min: 1.2
  max: 2.0
  unit: mm
  note: Feizi et al. 2025 report mean closed-loop position error at the distal end
    over 100 stone targets on an abdominal phantom; the abstract in our hit prints
    the figure as '1.20.8 mm' (most likely 1.2 plus or minus 0.8 mm), so I take 2
    mm as the conservative band rather than guess at the garbled digit.
references:
- doi: 10.1109/robio55434.2022.10011984
  arxiv: null
  title: Ergonomics-based Design of Handheld Concentric Tube Robot
  year: 2022
  resolved: true
- doi: 10.1117/12.2606834
  arxiv: null
  title: Design of a modular, multi-arm concentric tube robot featuring roller gears
  year: 2022
  resolved: true
- doi: 10.1109/tmrb.2025.3617956
  arxiv: null
  title: Design and Validation of a Compact Concentric-Tube Robot for Percutaneous
    Nephrolithotomy
  year: 2025
  resolved: true
- doi: 10.1109/tbme.2024.3426489
  arxiv: null
  title: 'Closing the Loop on Concentric Tube Robot Design: A Case Study on Micro-Laryngeal
    Surgery'
  year: 2024
  resolved: true
- doi: 10.1109/robio66223.2025.11378442
  arxiv: null
  title: Design and Development of an Electromagnetic Actuation System for a Magnetic
    Concentric-Tube Robot
  year: 2025
  resolved: true
tags:
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'This is the base stage that makes a slender steerable reach actually steerable
  from a fixed mount, and the most print-ready of the four cards: a ball-and-socket
  pair plus a roller cradle is ordinary FDM geometry in PLA with a TPU tyre, so confidence
  0.7 is a mechanics-and-geometry argument, not printed evidence - no source here
  reports any print process (fabrication is not stated in the abstracts I read), so
  both evidence lists are empty. SCALE: bio_scale_mm [46,322] are the source-reported
  head diameter and device length of Feizi et al. 2025, not an organism measurement;
  print_scale_mm [50,140] keeps the head at the source''s compact diameter but truncates
  the 322 mm handle, since our gripper supplies the arm. REGISTRY VALUE: this is a
  candidate source card for the sourceless bricks spool (friction drive as an alternative
  to a tendon spool), dxl_wrist and dxl_joint (a Dynamixel turning the roller directly
  is the natural build, and the ball seat is the wrist), and it is the only card in
  this seed that reaches the Dynamixel-integrated-joints idea from the actuation side.
  OVERLAP: flexure is a monolithic compliant hinge, whereas this is a kinematic pair
  with a contact-driven transmission, so it is a variant of the wrist family rather
  than a duplicate; palm and the iso/rm/rq mounts are interfaces, not drives. RISK:
  a roller only grips by friction, so a printed roller on a printed TPU tube will
  either slip under load or gall the tube - split the materials (hard PLA/PETG roller
  core with a printed TPU tyre, or vice versa) and make slipping the intended overload
  protection. RECORDED, NOT RECOMMENDED: Li et al. 2025 navigate a magnetic concentric-tube
  robot with an electromagnetic coil module, which is outside criterion 2 (no electromagnetic
  or pneumatic route for us); the same abstract''s mechanical part is usable, an angle-control
  stage driven by two motor-driven screws, which is a servo route for the ball seat
  and is why ''servo'' is listed. No instructions were present in any fetched text.'
provenance:
  query: concentric tube robot design
  seed: s136
  source: s2
  worker: s136
  batch: 1
---

# Roller-drive ball-socket tube base

Organism: None named by the sources - actuation head of handheld and modular concentric tube robots (engineering mechanism)..

Structure. A base head that drives each slender tube with a pair of pinched rollers instead of a clamp, and seats the tube's proximal end in a ball-in-socket (the sources' 'ball gear') so the tube axis can tilt there. The carriages sit in parallel or in a Y to keep the head narrow, and in the hand-held version the mass is placed under the grip.

Function. Delivers rotation and axial translation to one or more slender tubes from a compact head, and lets the tube leave the base pointing in any direction, which the sources report as greatly extending the workspace of the end-effector. For a human operator it also removes the wrist and arm bending needed to keep a long flexible tool aimed, which is what causes fatigue and musculoskeletal pain.

Mechanism. Friction at the roller contact transmits both the spin and the push-pull to the tube, so one small drive gives two of the tube's inputs; the ball seat takes the bending moment instead of the drive, so the tube can be bent from its base rather than only downstream of it. Localising the carriage mass under the grip and shrinking the head's cross section is what makes the same head workable hand-held as well as arm-mounted, and the arrangement is modular, so a second identical arm can be added for two-handed work.

Scale: organism 46 to 322 mm; proposed brick 50 to 140 mm.

References:
- Ergonomics-based Design of Handheld Concentric Tube Robot (2022), doi:10.1109/robio55434.2022.10011984
- Design of a modular, multi-arm concentric tube robot featuring roller gears (2022), doi:10.1117/12.2606834
- Design and Validation of a Compact Concentric-Tube Robot for Percutaneous Nephrolithotomy (2025), doi:10.1109/tmrb.2025.3617956
- Closing the Loop on Concentric Tube Robot Design: A Case Study on Micro-Laryngeal Surgery (2024), doi:10.1109/tbme.2024.3426489
- Design and Development of an Electromagnetic Actuation System for a Magnetic Concentric-Tube Robot (2025), doi:10.1109/robio66223.2025.11378442

Notes. This is the base stage that makes a slender steerable reach actually steerable from a fixed mount, and the most print-ready of the four cards: a ball-and-socket pair plus a roller cradle is ordinary FDM geometry in PLA with a TPU tyre, so confidence 0.7 is a mechanics-and-geometry argument, not printed evidence - no source here reports any print process (fabrication is not stated in the abstracts I read), so both evidence lists are empty. SCALE: bio_scale_mm [46,322] are the source-reported head diameter and device length of Feizi et al. 2025, not an organism measurement; print_scale_mm [50,140] keeps the head at the source's compact diameter but truncates the 322 mm handle, since our gripper supplies the arm. REGISTRY VALUE: this is a candidate source card for the sourceless bricks spool (friction drive as an alternative to a tendon spool), dxl_wrist and dxl_joint (a Dynamixel turning the roller directly is the natural build, and the ball seat is the wrist), and it is the only card in this seed that reaches the Dynamixel-integrated-joints idea from the actuation side. OVERLAP: flexure is a monolithic compliant hinge, whereas this is a kinematic pair with a contact-driven transmission, so it is a variant of the wrist family rather than a duplicate; palm and the iso/rm/rq mounts are interfaces, not drives. RISK: a roller only grips by friction, so a printed roller on a printed TPU tube will either slip under load or gall the tube - split the materials (hard PLA/PETG roller core with a printed TPU tyre, or vice versa) and make slipping the intended overload protection. RECORDED, NOT RECOMMENDED: Li et al. 2025 navigate a magnetic concentric-tube robot with an electromagnetic coil module, which is outside criterion 2 (no electromagnetic or pneumatic route for us); the same abstract's mechanical part is usable, an angle-control stage driven by two motor-driven screws, which is a servo route for the ball seat and is why 'servo' is listed. No instructions were present in any fetched text.
