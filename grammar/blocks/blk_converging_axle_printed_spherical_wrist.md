---
id: blk_converging_axle_printed_spherical_wrist
name: Converging-axle printed spherical wrist
organism: none surveyed (engineered parallel linkage whose drive axes are canted to
  intersect at one point; a vertebrate ball-and-socket shoulder is my analogy, and
  the source's stated biology is the human hand)
structure: A printed spherical shoulder plate carrying circular motor plates on angled
  axles, the axles canted so that all their axes of rotation meet at the centre point
  of the shoulder plate. A set of radial linkages runs out from those motors and a
  parallel linkage attached to them drives the forearm, all printed in PLA as one
  four-motor arm.
function: Gives a cheap printed arm vertical and lateral translation plus forearm
  pitch about a fixed virtual pivot, so the soft gripper it carries reaches the workspace
  its link lengths were optimised to trace.
mechanism: 'Decoupling is achieved by geometry rather than by a differential: because
  the motor axes intersect at one point, that point behaves as a spherical centre,
  so combined rotations move the forearm about a nearly fixed pivot instead of dragging
  the centre around. Servos therefore stay off the wrist, standing on the plate and
  reaching the joints through linkages, which keeps rotary inertia and actuator mass
  away from the end effector. The parallel linkage closes the loop so several input
  rods define forearm pose, and the source says those link lengths were optimised
  for the desired workspace.'
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence:
- four-motor parallel arm with spherical shoulder plate, angled axles and radial plus
  parallel linkages, PLA, Cianciotto 2021 (no wall count or infill reported)
other_print_evidence: []
actuation:
- servo
parameters:
- name: converging motor axes
  min: 3
  max: 4
  unit: count
  note: source arm has four motors on the shoulder plate driving the motions
- name: axle cant angle from plate axis
  min: 15
  max: 75
  unit: degrees
  note: NOT reported; proposed sweep - the design rule is that the axes must intersect
    the plate centre, the angle is only how you get there
- name: shoulder plate diameter
  min: 60
  max: 130
  unit: mm
  note: NOT reported; proposed span sized so the virtual pivot sits inside the printed
    part
- name: servo axis offset from virtual pivot
  min: 15
  max: 55
  unit: mm
  note: NOT reported; this is the mount parameter, setting how far a servo body can
    stand off the joint and still drive it
- name: radial linkage length ratio
  min: null
  max: null
  unit: ratio
  note: not reported; the source states only that link lengths were optimised (SolidWorks
    FEA) to trace the workspace
references:
- doi: 10.1115/imece2021-69880
  arxiv: null
  title: Design and Development of a Novel Soft Gripper Manipulated by a Robotic Arm
  year: 2021
  resolved: true
tags:
- reach
- grasp
confidence: 0.6
status: rejected
restricted: false
notes: Overlaps existing cards blk_decoupled_parallel_ball_pivot_wrist (bricks.json:1324),
  blk_decoupled_parallel_radiocarpal_wrist (1330) and blk_decoupled_parallel_two_axis_wrist
  (1336), and it is a placement strategy for the dxl_wrist and wrist bricks, keeping
  servos on a printed plate whose canted axes converge on the joint centre so the
  wrist carries no actuator mass. It adds printed evidence (PLA, FEA-sized links)
  but publishes no numbers, so confidence is deliberately low and every dimension
  is my proposal, marked NOT reported. One reference from one abstract; a full-text
  follow-up on this seed would be needed to make it a buildable template.
provenance:
  query: 3D printed gripper Dynamixel XM430 servo mount
  seed: v018
  source: s2
  worker: v018
  batch: 2
---

# Converging-axle printed spherical wrist

Organism: none surveyed (engineered parallel linkage whose drive axes are canted to intersect at one point; a vertebrate ball-and-socket shoulder is my analogy, and the source's stated biology is the human hand).

Structure. A printed spherical shoulder plate carrying circular motor plates on angled axles, the axles canted so that all their axes of rotation meet at the centre point of the shoulder plate. A set of radial linkages runs out from those motors and a parallel linkage attached to them drives the forearm, all printed in PLA as one four-motor arm.

Function. Gives a cheap printed arm vertical and lateral translation plus forearm pitch about a fixed virtual pivot, so the soft gripper it carries reaches the workspace its link lengths were optimised to trace.

Mechanism. Decoupling is achieved by geometry rather than by a differential: because the motor axes intersect at one point, that point behaves as a spherical centre, so combined rotations move the forearm about a nearly fixed pivot instead of dragging the centre around. Servos therefore stay off the wrist, standing on the plate and reaching the joints through linkages, which keeps rotary inertia and actuator mass away from the end effector. The parallel linkage closes the loop so several input rods define forearm pose, and the source says those link lengths were optimised for the desired workspace.

Scale: organism 60 to 120 mm; proposed brick 60 to 120 mm.

FDM evidence:
- four-motor parallel arm with spherical shoulder plate, angled axles and radial plus parallel linkages, PLA, Cianciotto 2021 (no wall count or infill reported)

References:
- Design and Development of a Novel Soft Gripper Manipulated by a Robotic Arm (2021), doi:10.1115/imece2021-69880

Notes. Overlaps existing cards blk_decoupled_parallel_ball_pivot_wrist (bricks.json:1324), blk_decoupled_parallel_radiocarpal_wrist (1330) and blk_decoupled_parallel_two_axis_wrist (1336), and it is a placement strategy for the dxl_wrist and wrist bricks, keeping servos on a printed plate whose canted axes converge on the joint centre so the wrist carries no actuator mass. It adds printed evidence (PLA, FEA-sized links) but publishes no numbers, so confidence is deliberately low and every dimension is my proposal, marked NOT reported. One reference from one abstract; a full-text follow-up on this seed would be needed to make it a buildable template.
