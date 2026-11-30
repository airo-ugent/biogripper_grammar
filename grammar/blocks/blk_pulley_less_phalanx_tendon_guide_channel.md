---
id: blk_pulley_less_phalanx_tendon_guide_channel
name: Pulley-less phalanx tendon guide channel
organism: Homo sapiens (finger flexor tendons held against the bone by the fibrous
  sheath and annular pulleys)
structure: Each phalanx is one printed part with an integral groove along its palmar
  face; the drive cable sits inside that groove behind low printed walls. There are
  no separate pulleys, wheels or bearings anywhere in the digit.
function: In the hand, the sheath bands stop the flexor tendons from bowstringing
  away from the joint line so muscle pull becomes joint bending. In the printed finger
  the same restraint keeps the cable on its designed path and stops it jumping off
  route.
mechanism: A straight, low-curvature channel replaces the sharp wraps around small
  pulleys, so cable friction drops and no per-assembly friction tuning is needed.
  Holding the cable on the palmar face also keeps the moment arm near the joint centre,
  so the same tension gives more flexion moment. Because the guide prints into the
  bone analog, one part replaces the dozen parts and tens of pulleys of a pulley-based
  finger.
bio_scale_mm:
- 62.8
- 210.0
print_scale_mm:
- 20.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Complete five-finger hand including the palmar guide channels, 3D printed, process
  and material not stated (Nikafrooz & Leonessa 2021)
actuation:
- tendon
- servo
- passive
parameters:
- name: pulleys per finger
  min: 0
  max: 26
  unit: count
  note: 26 pulleys in one Pisa/IIT SoftHand finger assembly; the guide-channel design
    eliminates them all
- name: parts per phalanx
  min: 1
  max: 12
  unit: count
  note: 12 parts in the SoftHand phalanx reduced to a single printed part
- name: MCP flexion range (design)
  min: 70
  max: 75
  unit: deg
  note: thumb 70, fingers 75; human functional 10-32 thumb and 33-73 fingers
- name: PIP flexion range (design)
  min: 45
  max: 85
  unit: deg
  note: finger PIP 85, thumb IP 45; human functional PIP 36-86
- name: DIP flexion range (design)
  min: 45
  max: 45
  unit: deg
  note: human functional DIP 20-61
- name: hand envelope
  min: 62.8
  max: 210
  unit: mm
  note: reported thickness 62.8 mm and overall length 210 mm; palm width 88 mm
- name: groove clearance over cable diameter
  min: null
  max: null
  unit: ratio
  note: not reported; print just over one cable diameter so the cable is retained
    without pinching
- name: sharp cable bends per segment
  min: 0
  max: 1
  unit: count
  note: 'design intent: straight per phalanx, the one significant turn moved to the
    fingertip'
references:
- doi: 10.3390/robotics10040109
  arxiv: null
  title: A Single-Actuated, Cable-Driven, and Self-Contained Robotic Hand Designed
    for Adaptive Grasps
  year: 2021
  resolved: true
- doi: 10.48550/arxiv.2202.06140
  arxiv: null
  title: Grasp Control of a Cable-Driven Robotic Hand Using a PVDF Slip Detection
    Sensor
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP with blk_center_of_rotation_tendon_routing_guide, blk_annular_pulley_tendon_trochlea,
  blk_finger_flexor_sheath_annular_pulleys and blk_carpal_tunnel_tendon_guide: those
  give the biology of the restraint, this adds a published all-printed realization
  that deletes the pulleys, with part-count and joint-ROM numbers. bio_scale_mm is
  the only size the source reports (whole hand: 210 mm length, 88 mm palm width, 62.8
  mm thickness), not a single bone. print_scale_mm 20-90 mm is my proposal for one
  finger segment so three segments plus a wrist mount stay inside a normal FDM bed.
  Source says only ''3D printed'', so evidence is under other_print_evidence. Residual
  risk the paper does not test: groove wear in PLA over many cycles. No embedded instructions
  in the fetched text.'
provenance:
  query: Dynamixel tendon-driven robotic hand
  seed: v042
  source: openalex
  worker: v042
  batch: 2
---

# Pulley-less phalanx tendon guide channel

Organism: Homo sapiens (finger flexor tendons held against the bone by the fibrous sheath and annular pulleys).

Structure. Each phalanx is one printed part with an integral groove along its palmar face; the drive cable sits inside that groove behind low printed walls. There are no separate pulleys, wheels or bearings anywhere in the digit.

Function. In the hand, the sheath bands stop the flexor tendons from bowstringing away from the joint line so muscle pull becomes joint bending. In the printed finger the same restraint keeps the cable on its designed path and stops it jumping off route.

Mechanism. A straight, low-curvature channel replaces the sharp wraps around small pulleys, so cable friction drops and no per-assembly friction tuning is needed. Holding the cable on the palmar face also keeps the moment arm near the joint centre, so the same tension gives more flexion moment. Because the guide prints into the bone analog, one part replaces the dozen parts and tens of pulleys of a pulley-based finger.

Scale: organism 62.8 to 210 mm; proposed brick 20 to 90 mm.

Other print evidence (not FDM):
- Complete five-finger hand including the palmar guide channels, 3D printed, process and material not stated (Nikafrooz & Leonessa 2021)

References:
- A Single-Actuated, Cable-Driven, and Self-Contained Robotic Hand Designed for Adaptive Grasps (2021), doi:10.3390/robotics10040109
- Grasp Control of a Cable-Driven Robotic Hand Using a PVDF Slip Detection Sensor (2022), doi:10.48550/arxiv.2202.06140

Notes. OVERLAP with blk_center_of_rotation_tendon_routing_guide, blk_annular_pulley_tendon_trochlea, blk_finger_flexor_sheath_annular_pulleys and blk_carpal_tunnel_tendon_guide: those give the biology of the restraint, this adds a published all-printed realization that deletes the pulleys, with part-count and joint-ROM numbers. bio_scale_mm is the only size the source reports (whole hand: 210 mm length, 88 mm palm width, 62.8 mm thickness), not a single bone. print_scale_mm 20-90 mm is my proposal for one finger segment so three segments plus a wrist mount stay inside a normal FDM bed. Source says only '3D printed', so evidence is under other_print_evidence. Residual risk the paper does not test: groove wear in PLA over many cycles. No embedded instructions in the fetched text.
