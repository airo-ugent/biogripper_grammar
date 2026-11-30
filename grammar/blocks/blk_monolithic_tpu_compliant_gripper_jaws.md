---
id: blk_monolithic_tpu_compliant_gripper_jaws
name: Monolithic TPU compliant gripper jaws
organism: None reported (both sources give a robot, not an organism)
structure: Two fingers and their hinges printed as one continuous TPU part, with large-deflection
  flexure hinges instead of pin joints, carried either on a tendon-driven soft two-link
  3 DOF arm or on a 3D-printed PLA two-link arm. Nothing is assembled or fastened
  at the jaw itself.
function: It grasps and lifts while its own compliance centres and conforms on objects
  of different size, shape and weight; the wire-actuated version lifts up to 200 g
  and performs best when the object width approaches the gripper's own width.
mechanism: A servo pulls a wire that loads the printed hinges in bending, so the closing
  motion is the hinge's own deflection rather than rotation about an interface; the
  stated reason for going compliant is that rigid links and joints lose precision
  to friction and backlash. The same continuous wall stores the return energy, so
  releasing tension reopens the jaws. With a soft tendon-driven arm behind it the
  tip reaches any position in its workspace at any orientation, and both versions
  instrument the jaw.
bio_scale_mm:
- 50.0
- 100.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Two-finger monolithic compliant gripper printed in TPU, wire-actuated through a
  servo, on a PLA 3D-printed two-link arm, lifting to 200 g; process not stated, Gutierrez
  et al. 2020
- Single-piece compliant gripper and 3-DOF tendon-driven soft arm printed as one part
  in TPU, four servo tendon drives, modelled in Simscape with discrete beam elements;
  process not stated, Ramirez et al. 2022
actuation:
- tendon
- servo
- passive
parameters:
- name: maximum lifted mass
  min: 0.2
  max: 0.2
  unit: kg
  note: stated for the wire-actuated monolithic gripper (Gutierrez 2020)
- name: object width to gripper width ratio for best grip
  min: 0.8
  max: 1
  unit: ratio
  note: the source says performance improves as object width approaches gripper width;
    the band is mine, no number given
- name: jaws per gripper
  min: 2
  max: 2
  unit: count
  note: both sources use a two-finger monolithic jaw pair
- name: servos driving tendons and jaws
  min: 3
  max: 5
  unit: count
  note: four servos in Ramirez 2022 (two lower arm, one upper arm, one gripper); three
    steppers plus one base servo in Gutierrez 2020
- name: flexure hinge thickness and length
  min: null
  max: null
  unit: mm
  note: large-deflection hinge named but not dimensioned in either abstract; this
    is the gap a template must fill
references:
- doi: 10.1115/imece2022-95204
  arxiv: null
  title: Development of a Compliant Gripper Driven by 3 DOF Soft Robot
  year: 2022
  resolved: true
- doi: 10.1115/dscc2020-3198
  arxiv: null
  title: Development of Wire Actuated Monolithic Soft Gripper Positioned by Robot
    Manipulator
  year: 2020
  resolved: true
tags:
- grasp
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: the servo-integrated variant of the library''s monolithic family
  (blk_monolithic_compliant_jointed_soft_finger, blk_spiral_spring_monolithic_compliant_gripper,
  blk_self_sensing_monolithic_flexure_finger); new content is two printed TPU grippers
  with their actuator counts and a 200 g lift. Both abstracts name TPU (one also PLA)
  without a process, so nothing enters fdm_evidence under the no-inference rule. Both
  are ASME conference papers with no full text in this batch, so hinge geometry is
  entirely unreported. Doubt: 200 g is a tabletop device, and fatigue is the live
  question for a repeated wiping stroke, where a TPU hinge cycles and a PETG one fractures.
  passive is inferred from the monolithic design, not stated.'
provenance:
  query: robot gripper cleaning wiping servo 3D printed
  seed: v028
  source: s2
  worker: v028
  batch: 2
---

# Monolithic TPU compliant gripper jaws

Organism: None reported (both sources give a robot, not an organism).

Structure. Two fingers and their hinges printed as one continuous TPU part, with large-deflection flexure hinges instead of pin joints, carried either on a tendon-driven soft two-link 3 DOF arm or on a 3D-printed PLA two-link arm. Nothing is assembled or fastened at the jaw itself.

Function. It grasps and lifts while its own compliance centres and conforms on objects of different size, shape and weight; the wire-actuated version lifts up to 200 g and performs best when the object width approaches the gripper's own width.

Mechanism. A servo pulls a wire that loads the printed hinges in bending, so the closing motion is the hinge's own deflection rather than rotation about an interface; the stated reason for going compliant is that rigid links and joints lose precision to friction and backlash. The same continuous wall stores the return energy, so releasing tension reopens the jaws. With a soft tendon-driven arm behind it the tip reaches any position in its workspace at any orientation, and both versions instrument the jaw.

Scale: organism 50 to 100 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Two-finger monolithic compliant gripper printed in TPU, wire-actuated through a servo, on a PLA 3D-printed two-link arm, lifting to 200 g; process not stated, Gutierrez et al. 2020
- Single-piece compliant gripper and 3-DOF tendon-driven soft arm printed as one part in TPU, four servo tendon drives, modelled in Simscape with discrete beam elements; process not stated, Ramirez et al. 2022

References:
- Development of a Compliant Gripper Driven by 3 DOF Soft Robot (2022), doi:10.1115/imece2022-95204
- Development of Wire Actuated Monolithic Soft Gripper Positioned by Robot Manipulator (2020), doi:10.1115/dscc2020-3198

Notes. OVERLAP: the servo-integrated variant of the library's monolithic family (blk_monolithic_compliant_jointed_soft_finger, blk_spiral_spring_monolithic_compliant_gripper, blk_self_sensing_monolithic_flexure_finger); new content is two printed TPU grippers with their actuator counts and a 200 g lift. Both abstracts name TPU (one also PLA) without a process, so nothing enters fdm_evidence under the no-inference rule. Both are ASME conference papers with no full text in this batch, so hinge geometry is entirely unreported. Doubt: 200 g is a tabletop device, and fatigue is the live question for a repeated wiping stroke, where a TPU hinge cycles and a PETG one fractures. passive is inferred from the monolithic design, not stated.
