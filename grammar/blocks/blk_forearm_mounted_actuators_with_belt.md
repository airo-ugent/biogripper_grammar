---
id: blk_forearm_mounted_actuators_with_belt
name: Forearm-mounted actuators with belt routing
organism: Primates extrinsic finger flexor and extensor muscle bellies (forearm)
structure: All actuators sit as close to the base as possible, with high-stiffness
  timing belts running through the links to the distal joints (one belt to the elbow,
  two to each wrist joint), floating shafts at the elbow, and a 2:1 bevel stage only
  where an axis must turn. On the published arm the distal lower-arm and wrist assembly
  is 1.1 kg of 13.8 kg total, i.e. 8 percent, while the actuated upper link is 38
  percent.
function: In the animal the muscle bellies sit in the forearm and only tendons cross
  the wrist, keeping the hand light; the same choice raises control bandwidth and
  makes force feedback at the fingers transparent enough for fast teleoperated grasping.
mechanism: Belts transmit torque without adding reduction and with low friction, so
  the linear relation between motor current and fingertip torque survives the transmission.
  Moving mass proximally lowers distal inertia, which is why the arm runs at 500 Hz
  with actuator commands up to 3 kHz and still corrects a grasp in 150 ms. A single
  2:1 bevel stage turns the roll axis instead of a second belt reduction.
bio_scale_mm:
- 200.0
- 960.0
print_scale_mm:
- 40.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: belt_span_mm
  min: 40
  max: 140
  unit: mm
  note: printable channel length in a gripper or wrist brick; the source spans are
    arm-scale
- name: added_reduction_ratio
  min: 1
  max: 1
  unit: :1
  note: the belts add no reduction, deliberately
- name: bevel_stage_ratio
  min: 2
  max: 2
  unit: :1
  note: used only on the roll axis
- name: belts_per_joint
  min: 1
  max: 2
  unit: null
  note: one per plain hinge, two where the joint carries off-axis load
- name: distal_mass_share_pct
  min: 8
  max: 38
  unit: '%'
  note: distal link versus actuated link as a fraction of total mass
- name: motors_per_link
  min: 1
  max: 3
  unit: null
  note: one printed link housed elbow plus both wrist actuators
references:
- doi: null
  arxiv: '2208.04487'
  title: Fast Reflexive Grasping with a Proprioceptive Teleoperation Platform
  year: 2022
  resolved: true
tags:
- grasp
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Best batch-01 evidence for the empty route brick (tendon family, intersegmental
  muscle bands) and for the D7 combination of a servo proximal joint driving a distal
  chain. The gripper is the clean finger-scale analogue: one fixed and one actuated
  finger, frameless R60 motor, 2:1 belt, about 50 N grasp force, 200 mm long, 590
  g, opens to 95 mm. No printing is reported for this platform, so both evidence lists
  are empty and confidence rests on the routine printed-pulley-plus-belt argument.
  bio_scale_mm carries the reported gripper length to arm reach; no anatomical dimensions
  in the source, and the extrinsic-muscle analogy is my framing, not the paper''s.'
provenance:
  query: quasi-direct drive gripper
  seed: s172
  source: arxiv
  worker: s172
  batch: 1
---

# Forearm-mounted actuators with belt routing

Organism: Primates extrinsic finger flexor and extensor muscle bellies (forearm).

Structure. All actuators sit as close to the base as possible, with high-stiffness timing belts running through the links to the distal joints (one belt to the elbow, two to each wrist joint), floating shafts at the elbow, and a 2:1 bevel stage only where an axis must turn. On the published arm the distal lower-arm and wrist assembly is 1.1 kg of 13.8 kg total, i.e. 8 percent, while the actuated upper link is 38 percent.

Function. In the animal the muscle bellies sit in the forearm and only tendons cross the wrist, keeping the hand light; the same choice raises control bandwidth and makes force feedback at the fingers transparent enough for fast teleoperated grasping.

Mechanism. Belts transmit torque without adding reduction and with low friction, so the linear relation between motor current and fingertip torque survives the transmission. Moving mass proximally lowers distal inertia, which is why the arm runs at 500 Hz with actuator commands up to 3 kHz and still corrects a grasp in 150 ms. A single 2:1 bevel stage turns the roll axis instead of a second belt reduction.

Scale: organism 200 to 960 mm; proposed brick 40 to 140 mm.

References:
- Fast Reflexive Grasping with a Proprioceptive Teleoperation Platform (2022), arXiv:2208.04487

Notes. Best batch-01 evidence for the empty route brick (tendon family, intersegmental muscle bands) and for the D7 combination of a servo proximal joint driving a distal chain. The gripper is the clean finger-scale analogue: one fixed and one actuated finger, frameless R60 motor, 2:1 belt, about 50 N grasp force, 200 mm long, 590 g, opens to 95 mm. No printing is reported for this platform, so both evidence lists are empty and confidence rests on the routine printed-pulley-plus-belt argument. bio_scale_mm carries the reported gripper length to arm reach; no anatomical dimensions in the source, and the extrinsic-muscle analogy is my framing, not the paper's.
