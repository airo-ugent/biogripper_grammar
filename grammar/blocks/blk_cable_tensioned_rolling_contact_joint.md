---
id: blk_cable_tensioned_rolling_contact_joint
name: Cable-tensioned rolling-contact joint
organism: Homo sapiens (human knee, rolling contact with a migrating centre of rotation)
structure: Two links ending in cylindrical rolling surfaces of equal radius, clamped
  together by a pair of tensioned stiff cables that run between a sheave fixed to
  the link and a sheave on the actuator shaft, with an adjustable pulley tensioner
  pushing the links apart. The motor sits at the proximal end of the limb, not at
  the joint.
function: In the human leg the rolling tibiofemoral contact lets the knee fold far
  past a hinge while the surfaces stay loaded and guided. In the humanoid it bought
  -10 to 175 deg of knee pitch with the motor mass kept off the shin, low backlash,
  high backdrivability and torque transparency; for a finger it is the same trick
  - a full wrap that folds flat with the actuator still in the palm.
mechanism: The rotating sheave rolls around the fixed sheave, so the cable pair enforces
  rolling without slipping and the joint collapses to a clean 1-DoF; slack is removed
  by tensioning the terminations and by the pulley tensioner, which also fixes the
  distance between the links. Because the two rolling radii are identical, the angle
  between the links is twice the rotation of the rolling member (90 deg of knee at
  45 deg proximal), so the joint centre is the contact line and moves through the
  stroke. Nothing is collocated at the joint, and the pivot carries no bearing.
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: rolling_radius_ratio
  min: 1.0
  max: 1.0
  unit: null
  note: equal thigh and shin radii give the 2:1 joint-angle to actuator-angle relation;
    other ratios reprogram the mapping
- name: joint_rom_deg
  min: -10
  max: 175
  unit: deg
  note: knee pitch limits in the robot's generalized coordinates; the hip pitch of
    the same family reached -87 to 30 deg
- name: cable_diameter_mm
  min: 0.5
  max: 1.5
  unit: mm
  note: 1.5 mm stainless steel on the 1.35 m humanoid; the upper end is a scaled-down
    value for a finger brick, chosen by me
- name: actuator_gear_ratio
  min: 9
  max: 16
  unit: null
  note: knee gearbox was upsized from 9:1 to 16:1 without changing the motor's outer
    dimensions, i.e. torque traded against speed inside a fixed shell
- name: peak_joint_torque_Nm
  min: 36
  max: 59
  unit: Nm
  note: knee pitch and hip pitch limits of the humanoid; two orders above XL330/XM430
    stall torque, so only the geometry transfers to a brick
- name: cable_termination
  min: null
  max: null
  unit: null
  note: silver-soldered custom barrel ends plus crimped loop sleeves on vented screws
    at the hip; Estar stopper knots and a deliberately less stiff cord at the knee
- name: link_tensioner_travel_mm
  min: null
  max: null
  unit: mm
  note: adjustable pulley tensioner between the links takes up belt slack and enforces
    constant link spacing; travel not reported
- name: encoder_per_joint
  min: 1
  max: 2
  unit: null
  note: absolute encoder at the pivoting joint of the fixed sheave with its magnet
    on the moving linkage; multiple encoders per joint improved control authority
references:
- doi: 10.3389/frobt.2023.1164660
  arxiv: null
  title: Control and evaluation of a humanoid robot with rolling contact joints on
    its lower body
  year: 2023
  resolved: true
- doi: 10.1109/iros40897.2019.8967826
  arxiv: null
  title: Development of Adjustable Knee Assist Device for Wearable Robot based on
    Linkage and Rolling Joint
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Direct fit for `dxl_joint`/`dxl_wrist` (decision D7 allows a servo proximal
  joint with a tendon-driven distal chain, which is exactly this layout). The useful
  transfer is the equal-radius rolling pair as a built-in transmission ratio: it doubles
  joint angle per unit actuator rotation, which is what let the shin fold flat against
  the thigh - but by energy conservation that is RoM/speed gain at roughly half the
  torque, so against the 0.52-4.1 Nm stall torques in hardware/servos.yaml a printed
  brick probably wants the ratio running the other way; the template should expose
  rolling_radius_ratio in both directions. bio_scale_mm is my estimate (no anatomical
  dimensions reported); print_scale_mm is my proposal for a two-cam segment brick
  that can swallow an XL330 (20 x 34 x 26 mm body) plus a tensioner. No print evidence
  at all - nothing in the retrieved text says 3D printed - hence the empty lists and
  0.6: printed PETG/PLA cams are plausible but the contact needs low friction and
  low wear and the cord must not stretch. The IROS 2019 hit (abstract only) is the
  same joint with a four-bar and a slider between actuator and joint, so its actuator
  and flexion angles differ non-linearly, which is the evidence that the mapping is
  a design variable. The humanoid paper also states rolling-contact joints are already
  used in robotic fingers for large RoM and reduced internal friction, citing Boisclair
  et al. 2021 - I did not retrieve that paper, so it is a lead, not a reference.'
provenance:
  query: rolling contact knee joint robot servo
  seed: s170
  source: s2
  worker: s170
  batch: 1
---

# Cable-tensioned rolling-contact joint

Organism: Homo sapiens (human knee, rolling contact with a migrating centre of rotation).

Structure. Two links ending in cylindrical rolling surfaces of equal radius, clamped together by a pair of tensioned stiff cables that run between a sheave fixed to the link and a sheave on the actuator shaft, with an adjustable pulley tensioner pushing the links apart. The motor sits at the proximal end of the limb, not at the joint.

Function. In the human leg the rolling tibiofemoral contact lets the knee fold far past a hinge while the surfaces stay loaded and guided. In the humanoid it bought -10 to 175 deg of knee pitch with the motor mass kept off the shin, low backlash, high backdrivability and torque transparency; for a finger it is the same trick - a full wrap that folds flat with the actuator still in the palm.

Mechanism. The rotating sheave rolls around the fixed sheave, so the cable pair enforces rolling without slipping and the joint collapses to a clean 1-DoF; slack is removed by tensioning the terminations and by the pulley tensioner, which also fixes the distance between the links. Because the two rolling radii are identical, the angle between the links is twice the rotation of the rolling member (90 deg of knee at 45 deg proximal), so the joint centre is the contact line and moves through the stroke. Nothing is collocated at the joint, and the pivot carries no bearing.

Scale: organism 60 to 120 mm; proposed brick 40 to 90 mm.

References:
- Control and evaluation of a humanoid robot with rolling contact joints on its lower body (2023), doi:10.3389/frobt.2023.1164660
- Development of Adjustable Knee Assist Device for Wearable Robot based on Linkage and Rolling Joint (2019), doi:10.1109/iros40897.2019.8967826

Notes. Direct fit for `dxl_joint`/`dxl_wrist` (decision D7 allows a servo proximal joint with a tendon-driven distal chain, which is exactly this layout). The useful transfer is the equal-radius rolling pair as a built-in transmission ratio: it doubles joint angle per unit actuator rotation, which is what let the shin fold flat against the thigh - but by energy conservation that is RoM/speed gain at roughly half the torque, so against the 0.52-4.1 Nm stall torques in hardware/servos.yaml a printed brick probably wants the ratio running the other way; the template should expose rolling_radius_ratio in both directions. bio_scale_mm is my estimate (no anatomical dimensions reported); print_scale_mm is my proposal for a two-cam segment brick that can swallow an XL330 (20 x 34 x 26 mm body) plus a tensioner. No print evidence at all - nothing in the retrieved text says 3D printed - hence the empty lists and 0.6: printed PETG/PLA cams are plausible but the contact needs low friction and low wear and the cord must not stretch. The IROS 2019 hit (abstract only) is the same joint with a four-bar and a slider between actuator and joint, so its actuator and flexion angles differ non-linearly, which is the evidence that the mapping is a design variable. The humanoid paper also states rolling-contact joints are already used in robotic fingers for large RoM and reduced internal friction, citing Boisclair et al. 2021 - I did not retrieve that paper, so it is a lead, not a reference.
