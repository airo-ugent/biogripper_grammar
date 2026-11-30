---
id: blk_rotary_thumb_root_tendons_off_axis
name: Rotary thumb root, tendons off-axis
organism: Homo sapiens (thumb; the source names its joints CMP, CMR, MPP, PIP and
  DIP and designs the thumb independently of the fingers)
structure: 'The thumb is its own module: one DC motor with a worm gear rotates the
  whole ray about the metacarpal rotation axis, while two further worm-gear motors
  pull the tendons that flex the carpometacarpal-planar and metacarpal-proximal joints,
  routed so they never touch the rotation axis. Those two tendon runs drive four joints,
  the distal pair coupled by an underactuated linkage with the same -9 degree tip
  preset, and the distal phalanx again carries a nail structure.'
function: 'Gives an opposable thumb that can re-aim its pulp at any finger from only
  three motors, which is what the precision pinches need: the source states that thumb,
  index and middle alone cover 29 of the 33 common grasping tasks.'
mechanism: Because the flexor tendons stay clear of the rotating axis, the rotator
  only turns the module and never winds or unwinds cable, so the tendon spool is not
  coupled to thumb rotation; the worm stage then holds the rotated posture with no
  power. Curl is added independently by the two tendon runs, and the underactuated
  linkage lets the tip conform on contact.
bio_scale_mm:
- 60.0
- 200.0
print_scale_mm:
- 40.0
- 85.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: motors in thumb module
  min: 3
  max: 3
  unit: count
  note: one for rotation, two for the tendon runs
- name: joints driven
  min: 4
  max: 4
  unit: count
  note: CMP, MPP, PIP and underactuated DIP through the CMP axis
- name: rotary drive
  min: null
  max: null
  unit: null
  note: worm gear, chosen to hold the rotated thumb without power and to keep tendons
    off the axis
- name: DIP rest angle
  min: -9
  max: -9
  unit: deg
  note: shared with the four fingers
- name: thumb DoFs
  min: 5
  max: 5
  unit: count
  note: yaw, roll, pitch, flexor and DIP in the DexHand v2 model; other digits have
    4
- name: thumb fingertip accuracy
  min: 0.0519
  max: 0.0519
  unit: m
  note: vs 0.0267-0.0283 m for the plain fingers under the same IK controller
- name: thumb movement efficiency
  min: 0.879
  max: 0.879
  unit: ratio
  note: vs 0.966-0.996 for the non-thumb digits
references:
- doi: null
  arxiv: '2511.03481'
  title: Development of the Bioinspired Tendon-Driven DexHand 021 with Proprioceptive
    Compliance Control
  year: 2025
  resolved: true
- doi: 10.1109/icmre64970.2025.10976278
  arxiv: '2503.19171'
  title: Contact-based Grasp Control and Inverse Kinematics for a Five-fingered Robotic
    Hand
  year: 2025
  resolved: true
tags:
- grasp
- conform
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: same joint as blk_thumb_saddle_cmc_opposition_joint, blk_coaxial_direct_driven_thumb_cmc
  (already the source of the dxl_wrist brick) and blk_saddle_thumb_with_cable_crossed;
  what it adds is the routing rule (tendon runs kept clear of the rotating axis, one
  worm gear holding rotation) and the motor count. Second reference is a simulation
  paper on a DexHand v2 model in PyBullet; I include it only for the measured point
  that the extra thumb DoFs are the accuracy and efficiency bottleneck (0.0519 m and
  0.879 vs 0.0267-0.0283 m and 0.966-0.996), which argues for a mechanically simple
  printed thumb root. Nothing printed by any source here, so both evidence lists are
  empty; the printable part is the rotary socket, the off-axis tendon guide and the
  tip stop. bio_scale_mm is my estimate of a human thumb ray; no specimen size in
  the source.'
provenance:
  query: DexHand
  seed: v014
  source: arxiv
  worker: v014
  batch: 2
---

# Rotary thumb root, tendons off-axis

Organism: Homo sapiens (thumb; the source names its joints CMP, CMR, MPP, PIP and DIP and designs the thumb independently of the fingers).

Structure. The thumb is its own module: one DC motor with a worm gear rotates the whole ray about the metacarpal rotation axis, while two further worm-gear motors pull the tendons that flex the carpometacarpal-planar and metacarpal-proximal joints, routed so they never touch the rotation axis. Those two tendon runs drive four joints, the distal pair coupled by an underactuated linkage with the same -9 degree tip preset, and the distal phalanx again carries a nail structure.

Function. Gives an opposable thumb that can re-aim its pulp at any finger from only three motors, which is what the precision pinches need: the source states that thumb, index and middle alone cover 29 of the 33 common grasping tasks.

Mechanism. Because the flexor tendons stay clear of the rotating axis, the rotator only turns the module and never winds or unwinds cable, so the tendon spool is not coupled to thumb rotation; the worm stage then holds the rotated posture with no power. Curl is added independently by the two tendon runs, and the underactuated linkage lets the tip conform on contact.

Scale: organism 60 to 200 mm; proposed brick 40 to 85 mm.

References:
- Development of the Bioinspired Tendon-Driven DexHand 021 with Proprioceptive Compliance Control (2025), arXiv:2511.03481
- Contact-based Grasp Control and Inverse Kinematics for a Five-fingered Robotic Hand (2025), doi:10.1109/icmre64970.2025.10976278

Notes. Overlap: same joint as blk_thumb_saddle_cmc_opposition_joint, blk_coaxial_direct_driven_thumb_cmc (already the source of the dxl_wrist brick) and blk_saddle_thumb_with_cable_crossed; what it adds is the routing rule (tendon runs kept clear of the rotating axis, one worm gear holding rotation) and the motor count. Second reference is a simulation paper on a DexHand v2 model in PyBullet; I include it only for the measured point that the extra thumb DoFs are the accuracy and efficiency bottleneck (0.0519 m and 0.879 vs 0.0267-0.0283 m and 0.966-0.996), which argues for a mechanically simple printed thumb root. Nothing printed by any source here, so both evidence lists are empty; the printable part is the rotary socket, the off-axis tendon guide and the tip stop. bio_scale_mm is my estimate of a human thumb ray; no specimen size in the source.
