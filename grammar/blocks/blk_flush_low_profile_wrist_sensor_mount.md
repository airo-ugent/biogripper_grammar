---
id: blk_flush_low_profile_wrist_sensor_mount
name: Flush low-profile wrist sensor mount
organism: None reported in this seed (ALOHA 2 printed camera mounts; a robot-derived
  card). A sensory appendage tucked into a groove to keep it clear of the working
  edge is an analogy proposed by this scout and is not evidenced by the sources read.
structure: A short printed shroud holding a stereo camera on the wrist of each follower
  arm, set lower and further back than the consumer webcams it replaced, with the
  overhead and worms-eye views on the frame instead of on the hands.
function: It keeps a wrist view for fine bimanual work while staying out of the way
  when the two hands come into contact or enter a confined space. The team credits
  the lower profile with fewer collision states and easier teleoperation on tasks
  needing close contact between the arms or navigation through tight spaces.
mechanism: Sensing is moved inside the arm's swept silhouette rather than bolted ahead
  of it, so the gripper can be presented edge-first into a gap and the two hands can
  touch. Where viewpoint matters more than profile, AV-ALOHA instead spends a whole
  extra 7-DoF arm to carry one stereo pair and keep the manipulators' envelope clean;
  the trade in both designs is silhouette against viewpoint.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- custom 3D-printed camera mounts for the wrist, overhead and worms-eye RealSense
  D405 cameras, material and process unstated (ALOHA 2 Team, 2024)
actuation:
- passive
parameters:
- name: mount protrusion beyond the wrist outline
  min: 0
  max: 15
  unit: mm
  note: proposed; 'lower profile' is reported without a number
- name: sensor standoff behind the fingertip
  min: 30
  max: 80
  unit: mm
  note: proposed; no geometry given
- name: number of viewpoints carried
  min: 4
  max: 4
  unit: cameras
  note: two wrist, one overhead, one worms-eye, all 848 x 480
- name: profile reduction vs the superseded mount
  min: null
  max: null
  unit: null
  note: stated only as a lower profile
- name: collision-state reduction
  min: null
  max: null
  unit: null
  note: qualitative claim; not measured in the source
references:
- doi: null
  arxiv: '2405.02292'
  title: 'ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2409.17435'
  title: 'Active Vision Might Be All You Need: Exploring Active Vision in Bimanual
    Robotic Manipulation'
  year: 2024
  resolved: true
tags:
- reach
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: a design rule for the mount-family bricks (iso50, rm49, rq85_finger,
  dg2f_tip) and for brick wrist / dxl_wrist rather than a new mechanism - anything
  carried on the wrist must sit inside the finger silhouette for two-handed work on
  concave surfaces. AV-ALOHA is cited from its abstract only (a dedicated 7-DoF arm
  carrying a stereo head streamed to a VR headset); it supplies the opposite solution
  to the same silhouette problem and is not evidence for any dimension here. Doubt:
  the benefit is a qualitative statement in a hardware report, never measured, so
  all mm brackets are proposals and the card is a mounting constraint rather than
  a mechanism. No FDM entry: ''3D-printed'' is stated without process or filament.'
provenance:
  query: ALOHA teleoperation
  seed: v006
  source: arxiv
  worker: v006
  batch: 2
---

# Flush low-profile wrist sensor mount

Organism: None reported in this seed (ALOHA 2 printed camera mounts; a robot-derived card). A sensory appendage tucked into a groove to keep it clear of the working edge is an analogy proposed by this scout and is not evidenced by the sources read..

Structure. A short printed shroud holding a stereo camera on the wrist of each follower arm, set lower and further back than the consumer webcams it replaced, with the overhead and worms-eye views on the frame instead of on the hands.

Function. It keeps a wrist view for fine bimanual work while staying out of the way when the two hands come into contact or enter a confined space. The team credits the lower profile with fewer collision states and easier teleoperation on tasks needing close contact between the arms or navigation through tight spaces.

Mechanism. Sensing is moved inside the arm's swept silhouette rather than bolted ahead of it, so the gripper can be presented edge-first into a gap and the two hands can touch. Where viewpoint matters more than profile, AV-ALOHA instead spends a whole extra 7-DoF arm to carry one stereo pair and keep the manipulators' envelope clean; the trade in both designs is silhouette against viewpoint.

Scale: organism 40 to 90 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- custom 3D-printed camera mounts for the wrist, overhead and worms-eye RealSense D405 cameras, material and process unstated (ALOHA 2 Team, 2024)

References:
- ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation (2024), arXiv:2405.02292
- Active Vision Might Be All You Need: Exploring Active Vision in Bimanual Robotic Manipulation (2024), arXiv:2409.17435

Notes. Overlap: a design rule for the mount-family bricks (iso50, rm49, rq85_finger, dg2f_tip) and for brick wrist / dxl_wrist rather than a new mechanism - anything carried on the wrist must sit inside the finger silhouette for two-handed work on concave surfaces. AV-ALOHA is cited from its abstract only (a dedicated 7-DoF arm carrying a stereo head streamed to a VR headset); it supplies the opposite solution to the same silhouette problem and is not evidence for any dimension here. Doubt: the benefit is a qualitative statement in a hardware report, never measured, so all mm brackets are proposals and the card is a mounting constraint rather than a mechanism. No FDM entry: '3D-printed' is stated without process or filament.
