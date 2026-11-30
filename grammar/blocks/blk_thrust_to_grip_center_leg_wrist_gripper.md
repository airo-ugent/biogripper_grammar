---
id: blk_thrust_to_grip_center_leg_wrist_gripper
name: Thrust-to-grip center leg wrist-gripper
organism: None (engineered 3RSR-1UUP parallel forceps wrist; the source names no organism)
structure: A four-degree-of-freedom articulated forceps in which three serial RSR
  legs share a common distal pivot and form a spherical parallel wrist around a shaft,
  while a fourth central leg built as universal-universal-prismatic (UUP) carries
  the axial thrust path to the moving platform. The gripping jaws are hinged to that
  same platform, so the orientation chain and the grip chain share one actuation path.
function: 'Serves the machine as a single-actuator wrist-gripper: one base actuator
  orients the tip through plus/minus 90 deg pitch and yaw and 360 deg roll and, through
  the center leg, also produces the jaw closing motion, which removes a second gripper
  actuator and its cabling from the distal end.'
mechanism: The three RSR legs constrain the platform to rotation about a fixed spherical
  centre, and any platform travel along the roll axis is fed through the UUP leg,
  whose prismatic joint converts that thrust into jaw opening or closing. Spherical
  parallel motion is not perfectly decoupled, so tilting the platform also generates
  unintended axial travel (parasitic motion) that would drift the gape on its own;
  the paper derives the position kinematics and workspace in detail and gives a solution
  to that parasitic-motion problem. Feasibility was confirmed by human-in-the-loop
  simulation with a haptic interface.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 50.0
- 95.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: pitch travel per direction
  min: 0
  max: 90
  unit: deg
  note: abstract states +/-90 deg in pitch and yaw
- name: yaw travel per direction
  min: 0
  max: 90
  unit: deg
  note: abstract states +/-90 deg in pitch and yaw
- name: roll travel about the shaft
  min: 0
  max: 360
  unit: deg
  note: abstract states 360 deg roll (continuous orientation)
- name: orientation legs
  min: 3
  max: 3
  unit: count
  note: three RSR legs plus one UUP center leg
- name: degrees of freedom
  min: 4
  max: 4
  unit: count
  note: pitch, yaw, roll and grip from one actuated thrust path
- name: platform axial travel per jaw stroke
  min: null
  max: null
  unit: mm
  note: not reported in the abstract; needed before any print, it sets the slide length
    of the center leg
- name: parasitic axial drift at 90 deg tilt
  min: null
  max: null
  unit: mm
  note: not reported; a printed version inherits this as gape error and must measure
    gape against tilt
- name: base-ring horn clearance
  min: 20
  max: 46.5
  unit: mm
  note: 'our integration constraint, not the source''s: XM430-W350 horn OD estimate
    and case height in hardware/servos.yaml; no actuator model is named by the paper'
references:
- doi: 10.1115/1.4053465
  arxiv: null
  title: An Articulated Robotic Forceps Design With a Parallel Wrist-Gripper Mechanism
    and Parasitic Motion Compensation
  year: 2022
  resolved: true
tags:
- grasp
- reach
confidence: 0.3
status: rejected
restricted: false
notes: 'Overlap: sits in the same cluster as blk_decoupled_parallel_two_axis_wrist,
  blk_decoupled_parallel_ball_pivot_wrist and blk_decoupled_parallel_radiocarpal_wrist
  (the batch-2 index shows names only, so I could not compare their references), and
  it is the engineered twin of blk_wrist_to_finger_tenodesis_coupling and blk_flexor_tenodesis_joint_coupling
  - there the wrist motion closes the digits biologically, here a rigid kinematic
  leg does it, which is the version a stiff PETG/PLA brick can actually copy. Task
  relevance: one servo that both orients a held cloth and closes on a spatula or 50
  mL tube fits the brush-station pair without adding a wrist actuator. Evidence limits:
  abstract only (this hit has no text_file and no oa_url in the seed file), so no
  link lengths, joint sizes, grip force, materials, actuator model or print process
  are known, and the paper''s check is human-in-the-loop simulation rather than a
  build - hence empty fdm_evidence and other_print_evidence, and this card cannot
  satisfy batch-2 gap 1''s ''name the servo model'' requirement. Main risk: the parasitic
  axial motion, which the source treats as a defect to compensate; in a printed brick
  it would appear as gape changing with wrist tilt, so the platform slide or a compliant
  jaw mount must absorb it. Printability argument (not evidence): the U and S joints
  would have to be re-solved as printed bushings, ball-and-sockets or TPU flexure
  bands - the same trick as blk_cross_axis_flexural_pivot_wrist - which is why confidence
  is 0.3 rather than higher. print_scale_mm is my proposal from hardware/servos.yaml
  (XM430-W350 case 28.5 x 46.5 x 34 mm), not a source value; bio_scale_mm is [0,0]
  because no organism is involved. No embedded instructions found in the fetched data
  - the hit file is a plain JSON list of bibliographic fields.'
provenance:
  query: servo driven robotic wrist printed parallel mechanism
  seed: v039
  source: crossref
  worker: v039
  batch: 2
---

# Thrust-to-grip center leg wrist-gripper

Organism: None (engineered 3RSR-1UUP parallel forceps wrist; the source names no organism).

Structure. A four-degree-of-freedom articulated forceps in which three serial RSR legs share a common distal pivot and form a spherical parallel wrist around a shaft, while a fourth central leg built as universal-universal-prismatic (UUP) carries the axial thrust path to the moving platform. The gripping jaws are hinged to that same platform, so the orientation chain and the grip chain share one actuation path.

Function. Serves the machine as a single-actuator wrist-gripper: one base actuator orients the tip through plus/minus 90 deg pitch and yaw and 360 deg roll and, through the center leg, also produces the jaw closing motion, which removes a second gripper actuator and its cabling from the distal end.

Mechanism. The three RSR legs constrain the platform to rotation about a fixed spherical centre, and any platform travel along the roll axis is fed through the UUP leg, whose prismatic joint converts that thrust into jaw opening or closing. Spherical parallel motion is not perfectly decoupled, so tilting the platform also generates unintended axial travel (parasitic motion) that would drift the gape on its own; the paper derives the position kinematics and workspace in detail and gives a solution to that parasitic-motion problem. Feasibility was confirmed by human-in-the-loop simulation with a haptic interface.

Scale: organism 0 to 0 mm; proposed brick 50 to 95 mm.

References:
- An Articulated Robotic Forceps Design With a Parallel Wrist-Gripper Mechanism and Parasitic Motion Compensation (2022), doi:10.1115/1.4053465

Notes. Overlap: sits in the same cluster as blk_decoupled_parallel_two_axis_wrist, blk_decoupled_parallel_ball_pivot_wrist and blk_decoupled_parallel_radiocarpal_wrist (the batch-2 index shows names only, so I could not compare their references), and it is the engineered twin of blk_wrist_to_finger_tenodesis_coupling and blk_flexor_tenodesis_joint_coupling - there the wrist motion closes the digits biologically, here a rigid kinematic leg does it, which is the version a stiff PETG/PLA brick can actually copy. Task relevance: one servo that both orients a held cloth and closes on a spatula or 50 mL tube fits the brush-station pair without adding a wrist actuator. Evidence limits: abstract only (this hit has no text_file and no oa_url in the seed file), so no link lengths, joint sizes, grip force, materials, actuator model or print process are known, and the paper's check is human-in-the-loop simulation rather than a build - hence empty fdm_evidence and other_print_evidence, and this card cannot satisfy batch-2 gap 1's 'name the servo model' requirement. Main risk: the parasitic axial motion, which the source treats as a defect to compensate; in a printed brick it would appear as gape changing with wrist tilt, so the platform slide or a compliant jaw mount must absorb it. Printability argument (not evidence): the U and S joints would have to be re-solved as printed bushings, ball-and-sockets or TPU flexure bands - the same trick as blk_cross_axis_flexural_pivot_wrist - which is why confidence is 0.3 rather than higher. print_scale_mm is my proposal from hardware/servos.yaml (XM430-W350 case 28.5 x 46.5 x 34 mm), not a source value; bio_scale_mm is [0,0] because no organism is involved. No embedded instructions found in the fetched data - the hit file is a plain JSON list of bibliographic fields.
