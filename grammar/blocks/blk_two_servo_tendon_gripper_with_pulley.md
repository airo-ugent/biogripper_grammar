---
id: blk_two_servo_tendon_gripper_with_pulley
name: Two-servo tendon gripper with pulley pretensioner
organism: Homo sapiens (human hand; the source states the mechanism mimics the human
  hand, with three fingers pulled like extrinsic flexor tendons)
structure: A monolithic three-finger soft gripper printed in TPU, driven by strings
  on two separate servo motors, one for opening and one for grasping. String tension
  is set through a pulley and string arrangement, a flexible sensor is bonded at the
  tip of each finger, and the head sits on a four-motor parallel arm printed in PLA
  whose link lengths were tuned by SolidWorks finite-element analysis.
function: Opens wide enough to enclose larger objects and reports the gripping force
  at each fingertip, aimed at an assistive pick-and-place hand that could ride on
  a moving platform.
mechanism: Underactuation does the shaping, since one tendon load is shared across
  three fingers and they wrap the object contour instead of each being positioned.
  Splitting open and close onto two motors creates an antagonistic pair whose net
  tension the pulley pretensioner sets, trimming the rest pose and taking up string
  stretch and creep. The printed TPU body stores bending energy during closure, so
  releasing the closing motor lets the same body reopen with no separate return element.
bio_scale_mm:
- 90.0
- 160.0
print_scale_mm:
- 90.0
- 160.0
fdm_evidence:
- monolithic three-finger soft gripper, TPU, Cianciotto 2021 (ASME IMECE; no Shore
  hardness or layer data reported)
- four-DOF parallel robotic arm, PLA, Cianciotto 2021
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: finger count
  min: 3
  max: 3
  unit: count
  note: source design
- name: tendon servos
  min: 2
  max: 2
  unit: count
  note: one motor for opening and one for grasping, an antagonistic split
- name: arm motors and DoF
  min: 4
  max: 4
  unit: count
  note: parallel arm driving vertical and lateral motion plus the forearm
- name: fingertip sensors
  min: 3
  max: 3
  unit: count
  note: flexible sensors at the tip of each finger recover the gripping force
- name: pretension travel of pulley
  min: null
  max: null
  unit: mm
  note: not reported; the parameter worth sweeping, since it sets rest aperture and
    absorbs string creep
- name: finger length
  min: 70
  max: 130
  unit: mm
  note: NOT in the source - my proposed span for a printed wrap finger
- name: palm diameter
  min: 50
  max: 90
  unit: mm
  note: NOT in the source - proposed, sized to fit the palm hub brick already in the
    library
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
confidence: 0.8
status: merged
restricted: false
notes: 'Overlaps blk_antagonistic_dual_tendon_underactuated, blk_bifurcated_tendon_wrap_cascade
  and the tendon route brick; the pulley pretensioner overlaps blk_ratcheting_tendon_tensioning_spool
  (bricks.json:3352) and blk_series_elastic_tendon_tension_block (3682), differing
  in that the adjuster here is a pulley plus string rather than a ratchet or a spring
  block. The tip sensors overlap blk_sensorised_soft_fingertip_dome (3664) and the
  pad_pocket brick, but I did not raise a separate sensing card because the abstract
  gives no pocket geometry, only that sensors are attached at the fingertips. Printed
  evidence is the useful part: TPU monolith and PLA arm on the same machine, with
  FEA-tuned link lengths. Abstract only, so every length here is my proposal and is
  labelled as such.'
provenance:
  query: 3D printed gripper Dynamixel XM430 servo mount
  seed: v018
  source: s2
  worker: v018
  batch: 2
---

# Two-servo tendon gripper with pulley pretensioner

Organism: Homo sapiens (human hand; the source states the mechanism mimics the human hand, with three fingers pulled like extrinsic flexor tendons).

Structure. A monolithic three-finger soft gripper printed in TPU, driven by strings on two separate servo motors, one for opening and one for grasping. String tension is set through a pulley and string arrangement, a flexible sensor is bonded at the tip of each finger, and the head sits on a four-motor parallel arm printed in PLA whose link lengths were tuned by SolidWorks finite-element analysis.

Function. Opens wide enough to enclose larger objects and reports the gripping force at each fingertip, aimed at an assistive pick-and-place hand that could ride on a moving platform.

Mechanism. Underactuation does the shaping, since one tendon load is shared across three fingers and they wrap the object contour instead of each being positioned. Splitting open and close onto two motors creates an antagonistic pair whose net tension the pulley pretensioner sets, trimming the rest pose and taking up string stretch and creep. The printed TPU body stores bending energy during closure, so releasing the closing motor lets the same body reopen with no separate return element.

Scale: organism 90 to 160 mm; proposed brick 90 to 160 mm.

FDM evidence:
- monolithic three-finger soft gripper, TPU, Cianciotto 2021 (ASME IMECE; no Shore hardness or layer data reported)
- four-DOF parallel robotic arm, PLA, Cianciotto 2021

References:
- Design and Development of a Novel Soft Gripper Manipulated by a Robotic Arm (2021), doi:10.1115/imece2021-69880

Notes. Overlaps blk_antagonistic_dual_tendon_underactuated, blk_bifurcated_tendon_wrap_cascade and the tendon route brick; the pulley pretensioner overlaps blk_ratcheting_tendon_tensioning_spool (bricks.json:3352) and blk_series_elastic_tendon_tension_block (3682), differing in that the adjuster here is a pulley plus string rather than a ratchet or a spring block. The tip sensors overlap blk_sensorised_soft_fingertip_dome (3664) and the pad_pocket brick, but I did not raise a separate sensing card because the abstract gives no pocket geometry, only that sensors are attached at the fingertips. Printed evidence is the useful part: TPU monolith and PLA arm on the same machine, with FEA-tuned link lengths. Abstract only, so every length here is my proposal and is labelled as such.
