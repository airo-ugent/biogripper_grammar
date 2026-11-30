---
id: blk_tendon_driven_opposed_slider_span
name: Tendon-driven opposed-slider span carriage
organism: None named by the source (robotic width-control gripper of Lee et al. 2024);
  the two-corner hold it imitates is a hands-breadth span, my analogy
structure: Two finger carriages ride a linear guide across the gripper base and are
  pulled by tendons from a single NEMA 17 stepper, and each fingertip is itself a
  small gripper. Each carriage travels 300 mm, so the two tips can touch and work
  as one pinch or spread to roughly 500 mm apart.
function: It sets the distance between the two cloth-holding tips to the size of the
  sheet, so a single arm can take two corners of a towel, hold them, and drag the
  cloth flat. The fingers can also be brought together, which returns an ordinary
  parallel pinch for rigid items.
mechanism: 'One motor and two tendon runs replace the ball screws and linear guides
  of the heavier comparable gripper, and the routing is shaped so the carriages never
  collide while each takes its half of the span. The linear guide keeps carriage motion
  low-friction in both directions and the tendons keep the mass at the base instead
  of the tip. Because the tips are separate grippers, span setting and cloth holding
  are decoupled: the sheet is nipped at two chosen points and tensioned between them.'
bio_scale_mm:
- 100.0
- 500.0
print_scale_mm:
- 100.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Gripper structure described as using a tendon-driven mechanism and 3D-printed components
  to cut dimensions and weight; printing process and material unspecified, Lee et
  al. 2024
actuation:
- tendon
- servo
parameters:
- name: carriage travel per finger
  min: 300
  max: 300
  unit: mm
  note: 'reported: each finger can move within a range of 300 mm'
- name: maximum tip separation
  min: 500
  max: 500
  unit: mm
  note: 'reported: the two tip grippers extend outward to approximately 500 mm'
- name: minimum tip separation
  min: 0
  max: 10
  unit: mm
  note: 'reported only qualitatively: the two fingers can contact each other and act
    as one gripper'
- name: span actuators
  min: 1
  max: 1
  unit: count
  note: 'reported: one stepper motor (NEMA 17) drives both carriages through tendons'
- name: finger carriages
  min: 2
  max: 2
  unit: count
  note: reported; they are independently regulated in span
- name: printed carriage length
  min: 100
  max: 150
  unit: mm
  note: 'proposed: one carriage with its tendon anchor and guide saddle, the printable
    brick rather than the whole 500 mm machine'
- name: tendon pretension
  min: null
  max: null
  unit: N
  note: not reported; needed to keep the opposed runs in tension so the span does
    not drift while the cloth is pulled
- name: carriage-to-tip offset
  min: null
  max: null
  unit: mm
  note: not reported; governs whether the two fingertips still meet when the carriages
    are apart
references:
- doi: null
  arxiv: '2401.10702'
  title: 'G.O.G: A Versatile Gripper-On-Gripper Design for Bimanual Cloth Manipulation
    with a Single Robotic Arm'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2603.10609'
  title: Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via
    Single Robotic Arm
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- wipe
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'SAME PAPER AS AN EXISTING BRICK, DIFFERENT MODULE. arXiv:2401.10702 was mined
  once, by blk_load_switched_roller_and_pad_friction, which took only the variable-friction
  fingertip and recorded the 300 mm and 500 mm figures as one parameter note; grep
  shows the id appears in exactly one block file. The width-control carriage is therefore
  unmined geometry. Overlaps blk_reconfigurable_finger_base_palm_spacing (sliding
  finger bases change the workspace), blk_worm_rack_spring_stop_grasp_respan, blk_dual_slider_crank_servo_aperture,
  blk_equal_displacement_tendon_coupling_slider, blk_backdriven_low_friction_rail_leader_jaw,
  blk_thumb_abduction_pays_out_two_cables and the spool and route families. Its claim
  to be a separate brick is that the two sliders each carry a gripper, so span selects
  which two points of the wiping cloth are held, and that one motor with two tendon
  runs sets the span without any actuator at the tips. Touch G.O.G (arXiv:2603.10609)
  is cited from its abstract only, for the same single-arm bimanual cloth-holding
  problem. No FDM claim is possible: the paper says 3D-printed components without
  naming a process, and names TPU only for the fingertip skid, so the evidence sits
  in other_print_evidence. bio_scale_mm [100,500] carries the machine''s own span
  figures because there is no organism on this card; print_scale_mm is deliberately
  one carriage section, not the 500 mm travel. Confidence 0.7: a PETG or PLA carriage,
  tendon anchors and a guide saddle are routine prints; the stock linear guide is
  the unpurchased risk.'
provenance:
  query: cloth grasping gripper
  seed: m001
  source: arxiv
  worker: m001
  batch: 3
---

# Tendon-driven opposed-slider span carriage

Organism: None named by the source (robotic width-control gripper of Lee et al. 2024); the two-corner hold it imitates is a hands-breadth span, my analogy.

Structure. Two finger carriages ride a linear guide across the gripper base and are pulled by tendons from a single NEMA 17 stepper, and each fingertip is itself a small gripper. Each carriage travels 300 mm, so the two tips can touch and work as one pinch or spread to roughly 500 mm apart.

Function. It sets the distance between the two cloth-holding tips to the size of the sheet, so a single arm can take two corners of a towel, hold them, and drag the cloth flat. The fingers can also be brought together, which returns an ordinary parallel pinch for rigid items.

Mechanism. One motor and two tendon runs replace the ball screws and linear guides of the heavier comparable gripper, and the routing is shaped so the carriages never collide while each takes its half of the span. The linear guide keeps carriage motion low-friction in both directions and the tendons keep the mass at the base instead of the tip. Because the tips are separate grippers, span setting and cloth holding are decoupled: the sheet is nipped at two chosen points and tensioned between them.

Scale: organism 100 to 500 mm; proposed brick 100 to 150 mm.

Other print evidence (not FDM):
- Gripper structure described as using a tendon-driven mechanism and 3D-printed components to cut dimensions and weight; printing process and material unspecified, Lee et al. 2024

References:
- G.O.G: A Versatile Gripper-On-Gripper Design for Bimanual Cloth Manipulation with a Single Robotic Arm (2024), arXiv:2401.10702
- Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm (2026), arXiv:2603.10609

Notes. SAME PAPER AS AN EXISTING BRICK, DIFFERENT MODULE. arXiv:2401.10702 was mined once, by blk_load_switched_roller_and_pad_friction, which took only the variable-friction fingertip and recorded the 300 mm and 500 mm figures as one parameter note; grep shows the id appears in exactly one block file. The width-control carriage is therefore unmined geometry. Overlaps blk_reconfigurable_finger_base_palm_spacing (sliding finger bases change the workspace), blk_worm_rack_spring_stop_grasp_respan, blk_dual_slider_crank_servo_aperture, blk_equal_displacement_tendon_coupling_slider, blk_backdriven_low_friction_rail_leader_jaw, blk_thumb_abduction_pays_out_two_cables and the spool and route families. Its claim to be a separate brick is that the two sliders each carry a gripper, so span selects which two points of the wiping cloth are held, and that one motor with two tendon runs sets the span without any actuator at the tips. Touch G.O.G (arXiv:2603.10609) is cited from its abstract only, for the same single-arm bimanual cloth-holding problem. No FDM claim is possible: the paper says 3D-printed components without naming a process, and names TPU only for the fingertip skid, so the evidence sits in other_print_evidence. bio_scale_mm [100,500] carries the machine's own span figures because there is no organism on this card; print_scale_mm is deliberately one carriage section, not the 500 mm travel. Confidence 0.7: a PETG or PLA carriage, tendon anchors and a guide saddle are routine prints; the stock linear guide is the unpurchased risk.
