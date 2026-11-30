---
id: blk_two_motor_pretensioned_tpu_finger
name: Two-motor pretensioned TPU finger
organism: Homo sapiens (human hand, stated as the mimicry target; no anatomical structure
  named)
structure: A monolithic three-finger gripper printed in one elastomer piece, with
  a tendon line through each finger and a separate line on the opening side, plus
  a printed pulley take-up that sets string pretension; two servo motors drive close
  and open.
function: For the robot it lets two motors cover both a deliberately wide open posture
  and a firm grasp, and keeps the curl of an elastomer finger repeatable as the TPU
  takes a set.
mechanism: Turning the take-up pulley changes the working length of the tendon, preloading
  the elastomer before any servo motion; with slack removed, servo torque maps to
  a repeatable finger curvature and the antagonist line unloads the fingers to reset
  the wide opening. Pretension is set mechanically at the pulley, so motor current
  only does grasp work, and tip force is read from flexible sensors at the fingertips.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 45.0
- 95.0
fdm_evidence:
- Monolithic three-finger soft gripper, TPU, Cianciotto 2021
- Four-DOF parallel robotic arm links and spherical shoulder plate, PLA, Cianciotto
  2021
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: finger_count
  min: 3
  max: 3
  unit: fingers
  note: source
- name: servo_count
  min: 2
  max: 2
  unit: motors
  note: 'source: one motor for opening, one for grasping'
- name: finger_length
  min: 40
  max: 90
  unit: mm
  note: proposed for a cobot gripper; source reports no mm
- name: monolith_wall_thickness
  min: 2
  max: 6
  unit: mm
  note: proposed TPU skin thickness of the one-piece finger
- name: take_up_travel
  min: 2
  max: 12
  unit: mm
  note: proposed cable displacement the pulley take-up must supply to remove slack
    and preload
- name: gape
  min: 60
  max: 140
  unit: mm
  note: proposed; source only claims a wide opening that lets larger objects be grasped
references:
- doi: 10.1115/imece2021-69880
  arxiv: null
  title: Design and Development of a Novel Soft Gripper Manipulated by a Robotic Arm
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- conform
- clean
confidence: 0.85
status: merged
restricted: false
notes: 'Overlaps blk_tendon_slack_take_up_strain_stiffening, blk_ratcheting_tendon_tensioning_spool
  and blk_series_elastic_tendon_tension_block; the addition is a printed take-up pulley
  used as a serviceable pretension adjuster on an FDM TPU monolith with the two-motor
  open/close split - the cheapest servo-integrated version of that idea and the only
  hit in this seed that names filament materials outright. fdm_evidence caveat: the
  source says 3D printed in TPU and in PLA but never the words FDM or filament, so
  the process rests on the materials alone. The gripper mounts on a printed parallel
  arm rather than a compliant wrist.'
provenance:
  query: tendon-driven hand Dynamixel spool pulley 3D printed
  seed: v023
  source: s2
  worker: v023
  batch: 2
---

# Two-motor pretensioned TPU finger

Organism: Homo sapiens (human hand, stated as the mimicry target; no anatomical structure named).

Structure. A monolithic three-finger gripper printed in one elastomer piece, with a tendon line through each finger and a separate line on the opening side, plus a printed pulley take-up that sets string pretension; two servo motors drive close and open.

Function. For the robot it lets two motors cover both a deliberately wide open posture and a firm grasp, and keeps the curl of an elastomer finger repeatable as the TPU takes a set.

Mechanism. Turning the take-up pulley changes the working length of the tendon, preloading the elastomer before any servo motion; with slack removed, servo torque maps to a repeatable finger curvature and the antagonist line unloads the fingers to reset the wide opening. Pretension is set mechanically at the pulley, so motor current only does grasp work, and tip force is read from flexible sensors at the fingertips.

Scale: organism 40 to 90 mm; proposed brick 45 to 95 mm.

FDM evidence:
- Monolithic three-finger soft gripper, TPU, Cianciotto 2021
- Four-DOF parallel robotic arm links and spherical shoulder plate, PLA, Cianciotto 2021

References:
- Design and Development of a Novel Soft Gripper Manipulated by a Robotic Arm (2021), doi:10.1115/imece2021-69880

Notes. Overlaps blk_tendon_slack_take_up_strain_stiffening, blk_ratcheting_tendon_tensioning_spool and blk_series_elastic_tendon_tension_block; the addition is a printed take-up pulley used as a serviceable pretension adjuster on an FDM TPU monolith with the two-motor open/close split - the cheapest servo-integrated version of that idea and the only hit in this seed that names filament materials outright. fdm_evidence caveat: the source says 3D printed in TPU and in PLA but never the words FDM or filament, so the process rests on the materials alone. The gripper mounts on a printed parallel arm rather than a compliant wrist.
