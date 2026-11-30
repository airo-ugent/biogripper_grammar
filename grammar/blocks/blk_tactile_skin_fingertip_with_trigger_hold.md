---
id: blk_tactile_skin_fingertip_with_trigger_hold
name: Tactile skin fingertip with trigger hold
organism: None reported (AnySkin magnetic skin on a printed gripper fingertip; the
  analogue is primate finger pulp, which both contacts and senses)
structure: Each fingertip of a printed two-servo linkage gripper carries a replaceable
  magnetic skin, a magnetised elastomer over five three-axis magnetometers read by
  its own microcontroller, so the surface that touches the object is also the surface
  that senses it. The skin is separable from its electronics, so a worn pad is swapped
  without rewiring the gripper, over a commanded aperture of 0-130 mm.
function: It reports the instant of contact during teleoperation and demonstration
  collection, so an operator stops closing on a fragile object (potato chip, paper
  cup, thin-walled bottle) instead of inferring contact visually. Median commanded
  closure after the contact reference was 0.7-2.1 mm with the cue against 13.0-13.9
  mm without it, with tactile onset logged in 60 of 62 segmented grasp intervals.
mechanism: Magnetometer field magnitudes are compared with an empty-gripper baseline
  and a contact flag fires on a 20-unit margin, using the first and last magnetometer
  differences plus the maximum of the three middle ones. That flag makes a servo the
  device already has - the leader's trigger - hold its measured position behind a
  capped output (150 raw units), which the operator feels as resistance, with no force
  ever expressed in newtons. A parallel channel maps changes in follower joint current
  onto leader-servo output limits so the arm commands resistance while lifting, again
  without a dedicated force-torque sensor.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 20.0
- 35.0
fdm_evidence: []
other_print_evidence:
- Two-finger UR3 gripper with printed linkage fingers and a GELLO-style printed six-joint
  leader (process and material unstated), Kim et al. 2026
actuation:
- servo
- passive
parameters:
- name: fingertip pad footprint
  min: 15
  max: 35
  unit: mm
  note: assumed; the source gives aperture, not pad size
- name: magnetometer sensing points per pad
  min: 5
  max: 5
  unit: count
  note: five 3-axis sensors under one skin
- name: gripper commanded aperture
  min: 0
  max: 130
  unit: mm
  note: finger servos' travel range
- name: contact detection margin
  min: 20
  max: 20
  unit: sensor units
  note: baseline deviation, deliberately not newtons
- name: trigger hold output cap
  min: 150
  max: 150
  unit: raw servo units
  note: uncalibrated as torque or override force
- name: commanded closure after contact reference
  min: 0.7
  max: 2.1
  unit: mm
  note: with the cue; 13.0-13.9 mm without it
- name: trigger-to-aperture calibration
  min: 0.234
  max: 0.237
  unit: mm/count
  note: steady-state fits; one session was anomalous at 0.123 mm/count
- name: control interval at the gripper
  min: 16.65
  max: 16.65
  unit: ms
  note: median valid interval, sets how fast the hold can react
references:
- doi: null
  arxiv: '2610.05583'
  title: 'TacGELLO: Tactile Contact Feedback for a 3D-Printed Teleoperation Leader'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2201.12098'
  title: 'Autonomous, Mobile Manipulation in a Wall-building Scenario: Team LARICS
    at MBZIRC 2020'
  year: 2022
  resolved: true
tags:
- grasp
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: the sense-and-grasp-with-one-layer idea is already in pad_pocket
  (Hall taxel pocket), blk_sensorised_soft_fingertip_dome, blk_shear_reading_elastomeric_skin_pad,
  blk_primate_fingertip_rubber_contact_pad, blk_self_sensing_monolithic_flexure_finger
  and blk_monolithic_lattice_envelope_with_sensing. Two things are new for the library:
  a printed pad socket designed to be replaced without disturbing the sensing electronics,
  and rendering the contact event as a capped position hold on a servo the gripper
  already carries, so the brick needs no output stage of its own. The LARICS hit (arXiv
  2201.12098, abstract only) is cited as a second instance of a passively-compliant
  gripper pairing tactile feedback with a non-vacuum holding principle (electromagnetic,
  on a brick''s magnetic patch) - no print evidence or dimensions are reported there.
  CAVEATS from the source itself: the hold''s resisting torque and override force
  were never calibrated, the output-limit readback was not recorded, ferromagnetic
  objects disturb the sensing, and the smaller closure cannot be attributed to the
  tactile cue alone because command dynamics changed between conditions. Scale fields
  are assumptions, as above.'
provenance:
  query: printed gripper servo
  seed: v009
  source: arxiv
  worker: v009
  batch: 2
---

# Tactile skin fingertip with trigger hold

Organism: None reported (AnySkin magnetic skin on a printed gripper fingertip; the analogue is primate finger pulp, which both contacts and senses).

Structure. Each fingertip of a printed two-servo linkage gripper carries a replaceable magnetic skin, a magnetised elastomer over five three-axis magnetometers read by its own microcontroller, so the surface that touches the object is also the surface that senses it. The skin is separable from its electronics, so a worn pad is swapped without rewiring the gripper, over a commanded aperture of 0-130 mm.

Function. It reports the instant of contact during teleoperation and demonstration collection, so an operator stops closing on a fragile object (potato chip, paper cup, thin-walled bottle) instead of inferring contact visually. Median commanded closure after the contact reference was 0.7-2.1 mm with the cue against 13.0-13.9 mm without it, with tactile onset logged in 60 of 62 segmented grasp intervals.

Mechanism. Magnetometer field magnitudes are compared with an empty-gripper baseline and a contact flag fires on a 20-unit margin, using the first and last magnetometer differences plus the maximum of the three middle ones. That flag makes a servo the device already has - the leader's trigger - hold its measured position behind a capped output (150 raw units), which the operator feels as resistance, with no force ever expressed in newtons. A parallel channel maps changes in follower joint current onto leader-servo output limits so the arm commands resistance while lifting, again without a dedicated force-torque sensor.

Scale: organism 15 to 30 mm; proposed brick 20 to 35 mm.

Other print evidence (not FDM):
- Two-finger UR3 gripper with printed linkage fingers and a GELLO-style printed six-joint leader (process and material unstated), Kim et al. 2026

References:
- TacGELLO: Tactile Contact Feedback for a 3D-Printed Teleoperation Leader (2026), arXiv:2610.05583
- Autonomous, Mobile Manipulation in a Wall-building Scenario: Team LARICS at MBZIRC 2020 (2022), arXiv:2201.12098

Notes. OVERLAP: the sense-and-grasp-with-one-layer idea is already in pad_pocket (Hall taxel pocket), blk_sensorised_soft_fingertip_dome, blk_shear_reading_elastomeric_skin_pad, blk_primate_fingertip_rubber_contact_pad, blk_self_sensing_monolithic_flexure_finger and blk_monolithic_lattice_envelope_with_sensing. Two things are new for the library: a printed pad socket designed to be replaced without disturbing the sensing electronics, and rendering the contact event as a capped position hold on a servo the gripper already carries, so the brick needs no output stage of its own. The LARICS hit (arXiv 2201.12098, abstract only) is cited as a second instance of a passively-compliant gripper pairing tactile feedback with a non-vacuum holding principle (electromagnetic, on a brick's magnetic patch) - no print evidence or dimensions are reported there. CAVEATS from the source itself: the hold's resisting torque and override force were never calibrated, the output-limit readback was not recorded, ferromagnetic objects disturb the sensing, and the smaller closure cannot be attributed to the tactile cue alone because command dynamics changed between conditions. Scale fields are assumptions, as above.
