---
id: blk_differential_two_joint_finger_drive
name: Differential two-joint finger drive
organism: Homo sapiens finger (MCP + PIP pair with shared extrinsic muscles, abstracted)
structure: 'Two hinge joints in one anthropomorphic finger 105.31 mm long, driven
  by two brushless motors fixed in the palm base: a 2.57:1 belt stage from each motor
  into a differential gearbox at the first joint, with a bevel-gear stage at the second
  joint. The published hand has four DOF over two such fingers, a 133 x 120 mm base,
  about 1250 g and about 400 USD.'
function: Replaces one motor per joint with one motor pair per finger, so a two-finger
  hand can wrap an object in force closure and form closure and turn it in the fingertips,
  which a parallel-jaw squeeze cannot do. Keeping both motors in the base keeps the
  moving finger light.
mechanism: The proximal joint takes the sum of the two motor torques and the distal
  joint their difference, so equal commands bend both joints while opposing commands
  co-contract and raise finger stiffness. Because total reduction stays in the quasi-direct-drive
  band (below 10:1, low friction, backdrivable), field-oriented-control phase current
  is the torque signal and no force sensor is needed. Unexpected contact deflects
  the finger instead of overloading it, giving 8.2 N measured at the fingertip.
bio_scale_mm:
- 105.31
- 105.31
print_scale_mm:
- 40.0
- 105.0
fdm_evidence: []
other_print_evidence:
- Two-finger quasi-direct-drive hand, majority 3D-printed assembly including finger
  links and palm base, process and filament not stated, Best & Fakhari 2024 (arXiv:2405.18730)
- Same hand as a thesis build, majority 3D-printed, process not stated, Best 2023
  (arXiv:2308.10409)
actuation:
- servo
- passive
parameters:
- name: finger_length_mm
  min: 40
  max: 105.31
  unit: mm
  note: printed two-joint finger; our dxl_joint pitch 20-50 mm gives 40-100 mm over
    two segments
- name: joints_per_finger
  min: 2
  max: 2
  unit: null
  note: the differential needs two joints
- name: belt_stage_ratio
  min: 2.57
  max: 2.57
  unit: :1
  note: motor-to-differential belt stage stated in the design section
- name: total_reduction_ratio
  min: 2.57
  max: 9
  unit: :1
  note: 2.57:1 here; 4:1 and 9:1 quoted as prior QDD designs
- name: qdd_reduction_ceiling_ratio
  min: 10
  max: 10
  unit: :1
  note: 'both papers: current-based torque needs under 10:1 with negligible friction'
- name: motors_per_finger
  min: 2
  max: 2
  unit: null
  note: both in the base, none in the finger
references:
- doi: null
  arxiv: '2405.18730'
  title: Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robotic Hand
  year: 2024
  resolved: true
- doi: null
  arxiv: '2308.10409'
  title: Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robot Hand
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'Candidate source card for dxl_joint (registry gap, no source card). No FDM
  evidence: the paper says 3D printed without naming process or filament, so both
  builds sit in other_print_evidence. bio_scale_mm carries the source''s own anthropomorphic
  finger length because no anatomical dimensions appear in these four hits; the biarticular/antagonistic
  framing is an abstraction, as in blk_beaded_string. Two cautions: the bevel reduction
  value was lost in text extraction (read Eq. 1 and Fig. 5 in the PDF before fixing
  parameters), and our Dynamixels are 288.4-353.5:1 and not backdrivable, so a dxl
  version keeps the routing but loses current-as-torque sensing unless compliance
  is printed.'
provenance:
  query: quasi-direct drive gripper
  seed: s172
  source: arxiv
  worker: s172
  batch: 1
---

# Differential two-joint finger drive

Organism: Homo sapiens finger (MCP + PIP pair with shared extrinsic muscles, abstracted).

Structure. Two hinge joints in one anthropomorphic finger 105.31 mm long, driven by two brushless motors fixed in the palm base: a 2.57:1 belt stage from each motor into a differential gearbox at the first joint, with a bevel-gear stage at the second joint. The published hand has four DOF over two such fingers, a 133 x 120 mm base, about 1250 g and about 400 USD.

Function. Replaces one motor per joint with one motor pair per finger, so a two-finger hand can wrap an object in force closure and form closure and turn it in the fingertips, which a parallel-jaw squeeze cannot do. Keeping both motors in the base keeps the moving finger light.

Mechanism. The proximal joint takes the sum of the two motor torques and the distal joint their difference, so equal commands bend both joints while opposing commands co-contract and raise finger stiffness. Because total reduction stays in the quasi-direct-drive band (below 10:1, low friction, backdrivable), field-oriented-control phase current is the torque signal and no force sensor is needed. Unexpected contact deflects the finger instead of overloading it, giving 8.2 N measured at the fingertip.

Scale: organism 105.31 to 105.31 mm; proposed brick 40 to 105 mm.

Other print evidence (not FDM):
- Two-finger quasi-direct-drive hand, majority 3D-printed assembly including finger links and palm base, process and filament not stated, Best & Fakhari 2024 (arXiv:2405.18730)
- Same hand as a thesis build, majority 3D-printed, process not stated, Best 2023 (arXiv:2308.10409)

References:
- Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robotic Hand (2024), arXiv:2405.18730
- Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robot Hand (2023), arXiv:2308.10409

Notes. Candidate source card for dxl_joint (registry gap, no source card). No FDM evidence: the paper says 3D printed without naming process or filament, so both builds sit in other_print_evidence. bio_scale_mm carries the source's own anthropomorphic finger length because no anatomical dimensions appear in these four hits; the biarticular/antagonistic framing is an abstraction, as in blk_beaded_string. Two cautions: the bevel reduction value was lost in text extraction (read Eq. 1 and Fig. 5 in the PDF before fixing parameters), and our Dynamixels are 288.4-353.5:1 and not backdrivable, so a dxl version keeps the routing but loses current-as-torque sensing unless compliance is printed.
