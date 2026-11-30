---
id: blk_three_opposing_fingers_on_one_rod_input
name: Three opposing fingers on one rod input
organism: Homo sapiens (tripodal chuck grip; the device itself is engineered and not
  copied from a single animal)
structure: Three identical two-joint fingers fixed on a cylindrical body at the corners
  of an equilateral triangle, all driven by one linear servo rod whose common link
  fans out into one link per finger; a tapered, pitted silicone cap behind the fingers
  completes the envelope.
function: It closes on an object from any of three azimuths without pronating or supinating
  the wrist, and a stick-like object such as a pen or spoon is supported between the
  three fingers and the body cap. A damaged finger is replaced by undoing a single
  screw.
mechanism: Rod extension pushes the three driven links outward about joint1 at the
  same time, so one prismatic input sets a symmetric radial opening and closing; the
  actuator holds its rod position when power is removed or when 460 mA overcurrent
  is detected, so the grip is kept without continuous command. Maximum opening is
  90 mm driven (100 mm with the passive link), and the whole finger set can be rotated
  by hand up to plus or minus 100 degrees about the body axis and stays where it is
  left, so the pose is chosen by the user instead of by a wrist joint.
bio_scale_mm:
- 90.0
- 100.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- three-finger terminal device with ABS links, socket frame and body, printed on a
  Stratasys Fortus 250mc at 0.254 mm layers (paper says 3D printer and ABS resin only),
  Yoshikawa et al. 2022
- three-finger gripper with underactuated fingers and a gear train from an off-the-shelf
  servo, minimal number of 3D-printed parts, material and process unstated, Telegenov
  et al. 2015
actuation:
- servo
- passive
parameters:
- name: number of opposing fingers
  min: 3
  max: 3
  unit: count
  note: equilateral arrangement chosen so any of three directions grasps without wrist
    rotation
- name: angular spacing of fingers
  min: 120
  max: 120
  unit: deg
  note: implied by the equilateral triangle layout
- name: maximum opening
  min: 90
  max: 100
  unit: mm
  note: 90 mm driven by the rod, 100 mm with the passive sprung link
- name: manual azimuth adjustment of finger set
  min: 100
  max: 200
  unit: deg
  note: rotates up to plus or minus 100 deg about the body axis and holds by friction
- name: grasp force
  min: 2.9
  max: 12.8
  unit: N
  note: 12.8 N cylinder, 4.8 N cube, 2.9 N tripod; sized for a 500 g load
- name: body cap taper and pitting
  min: null
  max: null
  unit: mm
  note: tapered, pitted silicone cylinder cap backs the fingers for stick objects;
    dimensions not reported
- name: finger fixing
  min: 1
  max: 1
  unit: screw
  note: one screw per finger for replacement, a swappable-brick interface
- name: socket / mounting width
  min: 67
  max: 67
  unit: mm
  note: socket frame width at 0 deg wrist angle in the 330 g device; the analogue
    of a gripper flange envelope
references:
- doi: 10.1109/tnsre.2022.3223531
  arxiv: null
  title: 'Finch: Prosthetic Arm With Three Opposing Fingers Controlled by a Muscle
    Bulge'
  year: 2022
  resolved: true
- doi: 10.1109/access.2015.2433937
  arxiv: null
  title: A Low-Cost Open-Source 3-D-Printed Three-Finger Gripper Platform for Research
    and Educational Purposes
  year: 2015
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.75
status: verified
restricted: false
notes: 'Distinct from the previous two cards: this is the hub and the single-input
  fan-out, not the per-joint linkage. No existing brick covers a three-opposing-finger
  hub driven by one prismatic input (blk_stemapod_rear_tripod_prop is a leg posture,
  unrelated); blk_equal_displacement_tendon_coupling_slider is the closest tendon
  version of one input shared across fingers. The un-citable Washington University
  report in this hit list (3d Printed Prosthetic Hand, 2017, no doi or arxiv id, so
  not a reference) states the same design driver from the clinic: current printed
  hands give a single fist grip while prosthetists rate the three-finger chuck most
  useful, and it asked for switching between the two plus a lock on the selected grip
  - which is the argument for this brick over a two-jaw finger pair. The Central Washington
  report in the same list (no id) notes a printed gearbox hand holding 5 lb per finger.
  bio_scale_mm is the device''s own 90-100 mm span because no organism measurement
  is reported. print_scale_mm 60-110 mm is the hub plus three fingers, matching a
  cobot two-jaw palm while keeping the tripod. Risk: the hold is a property of the
  commercial linear actuator (brake on power loss), not of the print, so a printed
  version needs its own ratchet or clutch if power-off grasp is required.'
provenance:
  query: linkage-driven prosthetic finger 3D printed servo
  seed: k015
  source: openalex
  worker: k015
  batch: 2
---

# Three opposing fingers on one rod input

Organism: Homo sapiens (tripodal chuck grip; the device itself is engineered and not copied from a single animal).

Structure. Three identical two-joint fingers fixed on a cylindrical body at the corners of an equilateral triangle, all driven by one linear servo rod whose common link fans out into one link per finger; a tapered, pitted silicone cap behind the fingers completes the envelope.

Function. It closes on an object from any of three azimuths without pronating or supinating the wrist, and a stick-like object such as a pen or spoon is supported between the three fingers and the body cap. A damaged finger is replaced by undoing a single screw.

Mechanism. Rod extension pushes the three driven links outward about joint1 at the same time, so one prismatic input sets a symmetric radial opening and closing; the actuator holds its rod position when power is removed or when 460 mA overcurrent is detected, so the grip is kept without continuous command. Maximum opening is 90 mm driven (100 mm with the passive link), and the whole finger set can be rotated by hand up to plus or minus 100 degrees about the body axis and stays where it is left, so the pose is chosen by the user instead of by a wrist joint.

Scale: organism 90 to 100 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- three-finger terminal device with ABS links, socket frame and body, printed on a Stratasys Fortus 250mc at 0.254 mm layers (paper says 3D printer and ABS resin only), Yoshikawa et al. 2022
- three-finger gripper with underactuated fingers and a gear train from an off-the-shelf servo, minimal number of 3D-printed parts, material and process unstated, Telegenov et al. 2015

References:
- Finch: Prosthetic Arm With Three Opposing Fingers Controlled by a Muscle Bulge (2022), doi:10.1109/tnsre.2022.3223531
- A Low-Cost Open-Source 3-D-Printed Three-Finger Gripper Platform for Research and Educational Purposes (2015), doi:10.1109/access.2015.2433937

Notes. Distinct from the previous two cards: this is the hub and the single-input fan-out, not the per-joint linkage. No existing brick covers a three-opposing-finger hub driven by one prismatic input (blk_stemapod_rear_tripod_prop is a leg posture, unrelated); blk_equal_displacement_tendon_coupling_slider is the closest tendon version of one input shared across fingers. The un-citable Washington University report in this hit list (3d Printed Prosthetic Hand, 2017, no doi or arxiv id, so not a reference) states the same design driver from the clinic: current printed hands give a single fist grip while prosthetists rate the three-finger chuck most useful, and it asked for switching between the two plus a lock on the selected grip - which is the argument for this brick over a two-jaw finger pair. The Central Washington report in the same list (no id) notes a printed gearbox hand holding 5 lb per finger. bio_scale_mm is the device's own 90-100 mm span because no organism measurement is reported. print_scale_mm 60-110 mm is the hub plus three fingers, matching a cobot two-jaw palm while keeping the tripod. Risk: the hold is a property of the commercial linear actuator (brake on power loss), not of the print, so a printed version needs its own ratchet or clutch if power-off grasp is required.
