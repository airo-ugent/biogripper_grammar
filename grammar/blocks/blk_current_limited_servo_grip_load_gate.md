---
id: blk_current_limited_servo_grip_load_gate
name: Current-limited servo grip load gate
organism: 'None reported (Dynamixel parallel-jaw gripper; the sources give a robot,
  not an organism). Abstracted analogue: Vertebrata muscle-tendon Golgi tendon organs'
structure: Two parallel jaws slide on a rigid carrier and are closed by a smart servomotor
  whose winding current is the only force-setting element. The motor reports its own
  load and position every cycle, and open, closed, speed and torque bounds sit in
  one editable config file.
function: Caps the force applied to a delicate object without any tactile skin, and
  decides within one motion whether the grasp actually took, so a miss is reopened
  before the arm moves on.
mechanism: 'Motor torque is proportional to current, so a current ceiling becomes
  a jaw-force ceiling; a resisting object drives the measured load toward that ceiling
  rather than being overrun. Load rising inside a short time window is read as contact
  and a ceiling reached without the expected load as slip or miss, which triggers
  an abort or a bounded retry. Safety is enforced as software gates on every commanded
  move: workspace bounds, speed and force caps, per-step timeouts and retry limits.'
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: servo protocol
  min: 2
  max: 2
  unit: version
  note: Dynamixel Protocol 2.0, the reason torque and load read-back exist at all
    (arXiv 2510.05547)
- name: force ceiling
  min: 3.47
  max: 4.37
  unit: N
  note: not numeric in 2510.05547; range imported from the 3.92 +/- 0.45 N human grip
    measurement in 2610.18160 as a plausible set point
- name: grasp load threshold
  min: null
  max: null
  unit: load register units
  note: load- and time-based gating is implemented and configurable in gripper_config.yaml;
    the source reports no numeric value
- name: per-step timeout
  min: null
  max: null
  unit: s
  note: timeouts and bounded retries are enforced by the executor; values not reported
- name: jaw travel (open/closed end positions)
  min: null
  max: null
  unit: mm
  note: open and closed positions are config fields; the source gives no numbers,
    so a template should span a 30-100 mm class gape
references:
- doi: null
  arxiv: '2510.05547'
  title: 'ARRC: Advanced Reasoning Robot Control - Knowledge-Driven Autonomous Manipulation
    Using Retrieval-Augmented Generation'
  year: 2025
  resolved: true
tags:
- grasp
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: this is the same idea as cards blk_golgi_tendon_organ_current_based_force
  and blk_golgi_tendon_organ_series_elastic_force, and it sits under bricks dxl_joint,
  host_jaw and blk_backdrivable_low_ratio_joint_module. What it adds is a 2025 working
  implementation on the XL330-M288 and generic MX series showing that the force ceiling
  and the grasp-success test can live in firmware and a YAML config instead of in
  a printed series-elastic element, which is a design decision the library should
  record against the printed-compliance route. Weaknesses: no print evidence at all
  (neither process nor material is stated), no geometry, no numeric torque or load
  values, and part of the mechanism is software rather than form, so confidence is
  held at 0.5; the printable contribution is only the jaw-and-servo carrier. bio_scale_mm
  is the gripper module scale, since no organism is reported.'
provenance:
  query: Dynamixel gripper
  seed: v001
  source: arxiv
  worker: v001
  batch: 2
---

# Current-limited servo grip load gate

Organism: None reported (Dynamixel parallel-jaw gripper; the sources give a robot, not an organism). Abstracted analogue: Vertebrata muscle-tendon Golgi tendon organs.

Structure. Two parallel jaws slide on a rigid carrier and are closed by a smart servomotor whose winding current is the only force-setting element. The motor reports its own load and position every cycle, and open, closed, speed and torque bounds sit in one editable config file.

Function. Caps the force applied to a delicate object without any tactile skin, and decides within one motion whether the grasp actually took, so a miss is reopened before the arm moves on.

Mechanism. Motor torque is proportional to current, so a current ceiling becomes a jaw-force ceiling; a resisting object drives the measured load toward that ceiling rather than being overrun. Load rising inside a short time window is read as contact and a ceiling reached without the expected load as slip or miss, which triggers an abort or a bounded retry. Safety is enforced as software gates on every commanded move: workspace bounds, speed and force caps, per-step timeouts and retry limits.

Scale: organism 40 to 100 mm; proposed brick 40 to 110 mm.

References:
- ARRC: Advanced Reasoning Robot Control - Knowledge-Driven Autonomous Manipulation Using Retrieval-Augmented Generation (2025), arXiv:2510.05547

Notes. OVERLAP: this is the same idea as cards blk_golgi_tendon_organ_current_based_force and blk_golgi_tendon_organ_series_elastic_force, and it sits under bricks dxl_joint, host_jaw and blk_backdrivable_low_ratio_joint_module. What it adds is a 2025 working implementation on the XL330-M288 and generic MX series showing that the force ceiling and the grasp-success test can live in firmware and a YAML config instead of in a printed series-elastic element, which is a design decision the library should record against the printed-compliance route. Weaknesses: no print evidence at all (neither process nor material is stated), no geometry, no numeric torque or load values, and part of the mechanism is software rather than form, so confidence is held at 0.5; the printable contribution is only the jaw-and-servo carrier. bio_scale_mm is the gripper module scale, since no organism is reported.
