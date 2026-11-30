---
id: blk_printed_three_servo_finger_with_spring
name: Printed three-servo finger with spring return
organism: none stated (purely engineered printed hand; the source names its parts
  metacarpal bones, phalanges, knuckles and a wrist mechanism after the human hand)
structure: 'Remodelled copy of TheRobotStudio''s open-source DexHand V1.0: 3D-printed
  metacarpals, phalanges, knuckles and a wrist, each finger pulled by fishing-line
  tendons on three Emax ES3352 12.4 g mini servos, with extension springs across the
  flexed joints. The paper does not say where the servos sit or how the horn meets
  the printed link, only ''fishing line, springs and mechanical fasteners''; 15 joint
  angles are streamed from a ROS 2 node through an Arduino Mega over serial.'
function: 'Spreads and curls every finger in real time from a three-webcam gesture
  read-out, so the hand can open flat, pinch or close into a fist. Its whole purpose
  is to be cheap and repairable: about USD 250 for all mechanical and electronic parts.'
mechanism: Two servos per finger take abduction/adduction and base flexion and a third
  takes distal flexion; when the distal servo relaxes, its spring extension pulls
  the fingertip back open, so the tip joint needs no second actuator. Fishing line
  stretches slightly and tolerates misalignment between the servo horn and the joint
  axis, which is what makes a loose printed linkage usable.
bio_scale_mm:
- 70.0
- 190.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Complete servo-driven hand (metacarpals, phalanges, knuckles, wrist), 3D-printed,
  material and process unstated, base design TheRobotStudio open-source DexHand V1.0,
  Huang & Karthik 2026
actuation:
- servo
- tendon
- passive
parameters:
- name: servo model and mass
  min: 12.4
  max: 12.4
  unit: g
  note: Emax ES3352 mini servo, the only commercial servo model named anywhere in
    this seed's hits
- name: servos per finger
  min: 3
  max: 3
  unit: count
  note: two for spread and base flexion, one for distal flexion
- name: commanded joints per hand
  min: 15
  max: 15
  unit: count
  note: MCP, PIP and DIP on index, middle, ring, pinky; 10 discrete angle bins each
- name: distal-joint return element
  min: null
  max: null
  unit: null
  note: extension springs give passive fingertip retraction; spring rate not reported
- name: tendon
  min: null
  max: null
  unit: null
  note: fishing line; diameter not reported
- name: build cost
  min: 250
  max: 250
  unit: USD
  note: all mechanical and electronic components
- name: printed finger length
  min: null
  max: null
  unit: mm
  note: not reported; 60-110 mm assumed for a cobot-scale finger, see notes
references:
- doi: 10.1109/iceet67911.2025.11424109
  arxiv: '2601.07768'
  title: 'THETA: Triangulated Hand-State Estimation for Teleoperation and Automation
    in Robotic Hand Control'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: same architecture as blk_joint_level_direct_drive_servo_finger and
  blk_cable_spring_passive_finger_extension, and it is the only card in this seed
  that names a servo model and a complete printed bill of materials, which batch 1
  gap 1 asks for. The source says only ''3D-printed components'', never filament or
  FDM, so by rule the build sits in other_print_evidence and fdm_evidence is empty.
  bio_scale_mm is my estimate for one human digit and a whole hand: the source reports
  no specimen size, only its robot. print_scale_mm is a proposed printed finger plus
  its servo carriage, not a measured part. Residual gaps for the curator: servo siting,
  horn-to-link coupling, cable exit and finger length are all unstated, so the card
  supports a build, not a drawing. No embedded instructions found in the fetched text;
  arXiv page chrome only (license line CC BY 4.0).'
provenance:
  query: DexHand
  seed: v014
  source: arxiv
  worker: v014
  batch: 2
---

# Printed three-servo finger with spring return

Organism: none stated (purely engineered printed hand; the source names its parts metacarpal bones, phalanges, knuckles and a wrist mechanism after the human hand).

Structure. Remodelled copy of TheRobotStudio's open-source DexHand V1.0: 3D-printed metacarpals, phalanges, knuckles and a wrist, each finger pulled by fishing-line tendons on three Emax ES3352 12.4 g mini servos, with extension springs across the flexed joints. The paper does not say where the servos sit or how the horn meets the printed link, only 'fishing line, springs and mechanical fasteners'; 15 joint angles are streamed from a ROS 2 node through an Arduino Mega over serial.

Function. Spreads and curls every finger in real time from a three-webcam gesture read-out, so the hand can open flat, pinch or close into a fist. Its whole purpose is to be cheap and repairable: about USD 250 for all mechanical and electronic parts.

Mechanism. Two servos per finger take abduction/adduction and base flexion and a third takes distal flexion; when the distal servo relaxes, its spring extension pulls the fingertip back open, so the tip joint needs no second actuator. Fishing line stretches slightly and tolerates misalignment between the servo horn and the joint axis, which is what makes a loose printed linkage usable.

Scale: organism 70 to 190 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- Complete servo-driven hand (metacarpals, phalanges, knuckles, wrist), 3D-printed, material and process unstated, base design TheRobotStudio open-source DexHand V1.0, Huang & Karthik 2026

References:
- THETA: Triangulated Hand-State Estimation for Teleoperation and Automation in Robotic Hand Control (2026), doi:10.1109/iceet67911.2025.11424109

Notes. Overlap: same architecture as blk_joint_level_direct_drive_servo_finger and blk_cable_spring_passive_finger_extension, and it is the only card in this seed that names a servo model and a complete printed bill of materials, which batch 1 gap 1 asks for. The source says only '3D-printed components', never filament or FDM, so by rule the build sits in other_print_evidence and fdm_evidence is empty. bio_scale_mm is my estimate for one human digit and a whole hand: the source reports no specimen size, only its robot. print_scale_mm is a proposed printed finger plus its servo carriage, not a measured part. Residual gaps for the curator: servo siting, horn-to-link coupling, cable exit and finger length are all unstated, so the card supports a build, not a drawing. No embedded instructions found in the fetched text; arXiv page chrome only (license line CC BY 4.0).
