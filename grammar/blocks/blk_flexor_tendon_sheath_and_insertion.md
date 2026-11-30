---
id: blk_flexor_tendon_sheath_and_insertion
name: Flexor tendon sheath and insertion anchor
organism: Homo sapiens (finger flexor tendon, sheath and distal insertion)
structure: A flexor tendon that runs tight against the inner side of the phalanges
  inside a fibrous sheath, and terminates by inserting on the terminal phalanx. The
  printed equivalent is a tube left as a void through the finger's lattice, ending
  in a T-shaped head in the fingertip that the cable is pinned to.
function: The sheath keeps the tendon on the shortest straight line to the joints
  so pull becomes flexion instead of bowstringing away from the bone, and the insertion
  hands that pull to the terminal skeleton. In the robot one cable flexes every joint
  of a compliant finger with no per-joint actuator.
mechanism: The cable lies along the concave side of the pre-flexed finger, so tensioning
  it closes each joint in turn and the finger's own elasticity returns it. The tube
  walls keep the cable clear of the load-carrying struts and give it a sliding path,
  and the T-head is pulled into its own seat by cable tension, so the anchor resists
  pull-out with geometry alone and needs no clamp or potting. Because the channel
  is just another void in the same voxel grid, the tendon routing and the stiffness
  gradient are set in one design pass.
bio_scale_mm:
- 15.0
- 90.0
print_scale_mm:
- 45.0
- 95.0
fdm_evidence: []
other_print_evidence:
- Cable-driven soft finger with an internal tube and a pinned T-shaped tip anchor,
  printed in BioMed Elastic 50A resin (Formlabs) and driven by a Dynamixel XM430-W210-R
  through a pulley, Schouten et al. 2025
actuation:
- tendon
- servo
- passive
parameters:
- name: tendon_channel
  min: null
  max: null
  unit: null
  note: a tube voided through the lattice along the inner side of the finger; dimensions
    not stated, it is set by the same voxel grid as the stiffness lattice
- name: cable_anchor_head
  min: null
  max: null
  unit: null
  note: T-shape in the fingertip; the cable is fixed through the stem with a pin
- name: voxel_size
  min: 2.5
  max: 4.0
  unit: mm
  note: channel wall struts cannot go below the 0.2 mm fusing gap at these voxel sizes
- name: min_strut_thickness
  min: 0.2
  max: 0.2
  unit: mm
  note: print-proven floor for struts beside the channel
- name: drive
  min: null
  max: null
  unit: null
  note: single cable over a pulley on a Dynamixel XM430-W210-R; cable fixated during
    stiffness tests
- name: tested_flexion
  min: 15
  max: 50
  unit: deg
  note: fingertip force from a Futek LSB200 load cell against deflection from an optoNCDT1302
    laser sensor
references:
- doi: 10.1109/robosoft63089.2025.11020868
  arxiv: '2501.03763'
  title: 3D Printable Gradient Lattice Design for Multi-Stiffness Robotic Fingers
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Deliberate split from the previous card: same paper, different mechanism (routing
  and termination rather than the stiffness field). This is the missing source card
  for `route` (tendon family, listed with no source card) and it also touches `dxl_joint`/`dxl_wrist`
  because the tendon is pulled by a Dynamixel XM430-W210-R on a pulley, and for `lock`
  because the T-head is a geometric pull-out anchor. Confidence is higher than the
  gradient card because a tendon tube plus a T-anchor prints comfortably in TPU or
  PETG at gripper scale; the real FDM risk is bridging the channel void inside a lattice
  without support, which the source sidesteps by printing supportless in resin. Neither
  the 90 mm finger nor the channel size is a biological measurement - bio_scale_mm
  is the same disclosed-as-partially-unsourced pair as the gradient card (source reports
  90 mm total finger length only).'
provenance:
  query: lattice finger soft
  seed: s206
  source: arxiv
  worker: s206
  batch: 1
---

# Flexor tendon sheath and insertion anchor

Organism: Homo sapiens (finger flexor tendon, sheath and distal insertion).

Structure. A flexor tendon that runs tight against the inner side of the phalanges inside a fibrous sheath, and terminates by inserting on the terminal phalanx. The printed equivalent is a tube left as a void through the finger's lattice, ending in a T-shaped head in the fingertip that the cable is pinned to.

Function. The sheath keeps the tendon on the shortest straight line to the joints so pull becomes flexion instead of bowstringing away from the bone, and the insertion hands that pull to the terminal skeleton. In the robot one cable flexes every joint of a compliant finger with no per-joint actuator.

Mechanism. The cable lies along the concave side of the pre-flexed finger, so tensioning it closes each joint in turn and the finger's own elasticity returns it. The tube walls keep the cable clear of the load-carrying struts and give it a sliding path, and the T-head is pulled into its own seat by cable tension, so the anchor resists pull-out with geometry alone and needs no clamp or potting. Because the channel is just another void in the same voxel grid, the tendon routing and the stiffness gradient are set in one design pass.

Scale: organism 15 to 90 mm; proposed brick 45 to 95 mm.

Other print evidence (not FDM):
- Cable-driven soft finger with an internal tube and a pinned T-shaped tip anchor, printed in BioMed Elastic 50A resin (Formlabs) and driven by a Dynamixel XM430-W210-R through a pulley, Schouten et al. 2025

References:
- 3D Printable Gradient Lattice Design for Multi-Stiffness Robotic Fingers (2025), doi:10.1109/robosoft63089.2025.11020868

Notes. Deliberate split from the previous card: same paper, different mechanism (routing and termination rather than the stiffness field). This is the missing source card for `route` (tendon family, listed with no source card) and it also touches `dxl_joint`/`dxl_wrist` because the tendon is pulled by a Dynamixel XM430-W210-R on a pulley, and for `lock` because the T-head is a geometric pull-out anchor. Confidence is higher than the gradient card because a tendon tube plus a T-anchor prints comfortably in TPU or PETG at gripper scale; the real FDM risk is bridging the channel void inside a lattice without support, which the source sidesteps by printing supportless in resin. Neither the 90 mm finger nor the channel size is a biological measurement - bio_scale_mm is the same disclosed-as-partially-unsourced pair as the gradient card (source reports 90 mm total finger length only).
