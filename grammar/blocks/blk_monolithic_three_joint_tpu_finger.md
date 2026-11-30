---
id: blk_monolithic_three_joint_tpu_finger
name: Monolithic three-joint TPU finger
organism: Homo sapiens (three-joint finger; the review also cites bird feet as rigid
  frames with soft joints)
structure: A finger printed as one monolithic TPU piece with three bending joints,
  pulled by tendons from a single servo, in some builds clustered as three radial
  fingers on a PLA printed arm.
function: It conforms to cylindrical, spherical, cubic and irregular objects without
  form-closure control, in these papers for lightweight pick-and-place and assistive
  handling.
mechanism: 'Compliant hinges replace bearings, so backlash and joint friction disappear
  and the finger geometry does the adapting while tendon tension from one servo curls
  the joints in sequence and the TPU''s own elasticity returns it. Several groups
  ran the same recipe with different print splits: TPU gripper with PLA arm and base,
  one lifting to a reported 200 g maximum, and one also tendon-driving two soft arm
  links from three servos so the gripper can reach any point in its workspace at any
  orientation.'
bio_scale_mm:
- 50.0
- 100.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence:
- Monolithic three-joint finger and three-finger gripper, TPU by FDM, one servo through
  fishing-line tendons, Lee et al. 2026
- Single-piece compliant two-finger gripper plus two soft tendon-driven links, TPU,
  Ramirez et al. 2022
- Three-finger monolithic soft gripper, TPU, on a PLA printed 4 DOF arm, Cianciotto
  et al. 2021
- Two-finger monolithic compliant gripper, TPU, on a PLA printed two-link robot, Gutierrez
  et al. 2020
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: Bending joints per finger
  min: 2
  max: 3
  unit: joints
  note: three in Lee 2026 and Cianciotto 2021; two links in Ramirez 2022
- name: Fingers per gripper
  min: 2
  max: 3
  unit: fingers
  note: two-finger opposed or three-finger radial
- name: Servos for the hand
  min: 1
  max: 2
  unit: servos
  note: one servo drives all fingers in Lee 2026; open and close on separate motors
    in Cianciotto 2021
- name: Servos in the whole manipulator
  min: 3
  max: 5
  unit: servos
  note: tendon-driven soft links and base rotation added
- name: Lifted mass
  min: 0
  max: 200
  unit: g
  note: Gutierrez 2020 maximum; best when object width matches gripper width
- name: Print material split
  min: null
  max: null
  unit: null
  note: TPU for the monolithic hand, PLA for arm and base in all four builds
- name: Hinge style
  min: null
  max: null
  unit: null
  note: large-deflection flexible hinges modelled as discrete beam elements in Simscape
    (Ramirez 2022)
references:
- doi: 10.1109/icmre69538.2026.11533947
  arxiv: null
  title: Design and Characterization of a Tendon-Driven Soft Robotic Gripper for Lightweight
    Manipulation
  year: 2026
  resolved: true
- doi: 10.1115/imece2022-95204
  arxiv: null
  title: Development of a Compliant Gripper Driven by 3 DOF Soft Robot
  year: 2022
  resolved: true
- doi: 10.1115/imece2021-69880
  arxiv: null
  title: Design and Development of a Novel Soft Gripper Manipulated by a Robotic Arm
  year: 2021
  resolved: true
- doi: 10.1115/dscc2020-3198
  arxiv: null
  title: Development of Wire Actuated Monolithic Soft Gripper Positioned by Robot
    Manipulator
  year: 2020
  resolved: true
- doi: 10.3390/machines12120887
  arxiv: null
  title: 'Soft Grippers in Robotics: Progress of Last 10 Years'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
confidence: 0.8
status: merged
restricted: false
notes: Direct overlap with blk_monolithic_compliant_jointed_soft_finger (Homo sapiens,
  verified), blk_human_finger_underactuated_tendon and blk_four_phalanx_tendon_finger_with_spine,
  and with blk_single_servo_linkage_coupled_finger on the one-servo-multi-joint point;
  the yield here is four independent FDM TPU prints of the same recipe, including
  a 200 g lift, which makes the monolithic joint count and the servo count into template
  parameters. Only abstracts were available for the three ASME papers and the ICMRE
  paper, so no joint or hinge dimensions could be taken from them; the print and bio
  scales are proxy sizes chosen from the printed fingers of Zhou 2023 (30 mm link
  width, ~70 mm span) since these sources report no human digit measurement. The review
  is cited for the classification of tendon and servo-driven soft grippers and the
  rigid-frame-with-soft-joints framing, not for numbers.
provenance:
  query: servo-actuated soft robotic gripper TPU printed
  seed: v045
  source: openalex
  worker: v045
  batch: 2
---

# Monolithic three-joint TPU finger

Organism: Homo sapiens (three-joint finger; the review also cites bird feet as rigid frames with soft joints).

Structure. A finger printed as one monolithic TPU piece with three bending joints, pulled by tendons from a single servo, in some builds clustered as three radial fingers on a PLA printed arm.

Function. It conforms to cylindrical, spherical, cubic and irregular objects without form-closure control, in these papers for lightweight pick-and-place and assistive handling.

Mechanism. Compliant hinges replace bearings, so backlash and joint friction disappear and the finger geometry does the adapting while tendon tension from one servo curls the joints in sequence and the TPU's own elasticity returns it. Several groups ran the same recipe with different print splits: TPU gripper with PLA arm and base, one lifting to a reported 200 g maximum, and one also tendon-driving two soft arm links from three servos so the gripper can reach any point in its workspace at any orientation.

Scale: organism 50 to 100 mm; proposed brick 50 to 100 mm.

FDM evidence:
- Monolithic three-joint finger and three-finger gripper, TPU by FDM, one servo through fishing-line tendons, Lee et al. 2026
- Single-piece compliant two-finger gripper plus two soft tendon-driven links, TPU, Ramirez et al. 2022
- Three-finger monolithic soft gripper, TPU, on a PLA printed 4 DOF arm, Cianciotto et al. 2021
- Two-finger monolithic compliant gripper, TPU, on a PLA printed two-link robot, Gutierrez et al. 2020

References:
- Design and Characterization of a Tendon-Driven Soft Robotic Gripper for Lightweight Manipulation (2026), doi:10.1109/icmre69538.2026.11533947
- Development of a Compliant Gripper Driven by 3 DOF Soft Robot (2022), doi:10.1115/imece2022-95204
- Design and Development of a Novel Soft Gripper Manipulated by a Robotic Arm (2021), doi:10.1115/imece2021-69880
- Development of Wire Actuated Monolithic Soft Gripper Positioned by Robot Manipulator (2020), doi:10.1115/dscc2020-3198
- Soft Grippers in Robotics: Progress of Last 10 Years (2024), doi:10.3390/machines12120887

Notes. Direct overlap with blk_monolithic_compliant_jointed_soft_finger (Homo sapiens, verified), blk_human_finger_underactuated_tendon and blk_four_phalanx_tendon_finger_with_spine, and with blk_single_servo_linkage_coupled_finger on the one-servo-multi-joint point; the yield here is four independent FDM TPU prints of the same recipe, including a 200 g lift, which makes the monolithic joint count and the servo count into template parameters. Only abstracts were available for the three ASME papers and the ICMRE paper, so no joint or hinge dimensions could be taken from them; the print and bio scales are proxy sizes chosen from the printed fingers of Zhou 2023 (30 mm link width, ~70 mm span) since these sources report no human digit measurement. The review is cited for the classification of tendon and servo-driven soft grippers and the rigid-frame-with-soft-joints framing, not for numbers.
