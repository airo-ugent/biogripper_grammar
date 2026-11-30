---
id: blk_compliant_bowl_rim_inside_corner_wedge
name: Compliant bowl-rim inside-corner wedge
organism: none (single-arm mobile toilet-cleaning robot, compliant end-effector for
  bowl surfaces)
structure: A soft wedge whose leading lip seats in the inside corner where the bowl
  rim meets its wall and where the floor meets the wall, on a body free to lean so
  the lip stays closed onto the surface through a sweep.
function: Wipes the top rim surface of the bowl and the floor band in front of it,
  inside a stall too tight for a straight approach.
mechanism: 'Contact compliance carries the normal load against localisation error:
  the trajectory paper feeds the offset between target pose and post-localisation
  pose to a sequence-to-sequence model that regenerates the arm path so a compliant
  end-effector keeps touching the bowl. The wedge cross-section concentrates that
  load onto a line and lets a straight stroke follow a curved corner. The system paper
  fits only the upper part of a bowl model to the point cloud, so the brick only has
  to present its lip in the upper-rim band.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: wedge_included_angle_deg
  min: 25
  max: 60
  unit: deg
  note: proposed; entry angle for a rim-to-wall corner
- name: lip_protrusion_mm
  min: 3
  max: 8
  unit: mm
  note: proposed; past the jaw front, spans the tip_nail_scoop 0.5-6 mm range upward
- name: lip_thickness_mm
  min: 1.0
  max: 2.5
  unit: mm
  note: proposed TPU 95A lip
- name: contact_face_radius_mm
  min: 40
  max: 150
  unit: mm
  note: proposed; must span bowls of different shapes, an explicit future-work item
    in the ToilBot text
- name: lean_compliance_deg
  min: 10
  max: 30
  unit: deg
  note: proposed; the lean the wedge needs to seat through a pose offset
- name: pose_offset_tolerance_mm
  min: 3
  max: 8
  unit: mm
  note: proposed; the trajectory paper uses the offset as its context variable but
    reports no millimetre value
references:
- doi: 10.1299/jsmermd.2020.2a1-g07
  arxiv: null
  title: Toilet Cleaning Service by Mobile Robot Equipped With RGB-D Camera and Single
    Arm
  year: 2020
  resolved: true
- doi: 10.1109/ieeeconf49454.2021.9382714
  arxiv: null
  title: Toilet Cleaning Service by Mobile Robot Equipped With RGB-D Camera and Single
    Arm
  year: 2021
  resolved: true
- doi: 10.1109/ro-man47096.2020.9223341
  arxiv: null
  title: Context Dependent Trajectory Generation using Sequence-to-Sequence Models
    for Robotic Toilet Cleaning
  year: 2020
  resolved: true
tags:
- wipe
- scrape
- conform
- reach
- clean
confidence: 0.5
status: parked
restricted: false
notes: 'This is the seed''s inside-corner wedge class, but the three sources describe
  the task and the controller, never a printed tip, so every value except the reference
  geometry is proposed and flagged as such. Measured outcomes from the 2020 full text
  (Table 1, 10 trials each): bowl recognition 8/10, bowl soil removal 8/10, floor
  soil removal 7/10, paper-tube recognition/grip/bin removal 10/10, mop grip 10/10,
  mop return 6/10. The 2021 IEEE item is the same system in conference form, abstract
  only. Overlaps tip_nail_scoop (nail-backed wedge) with the nail removed and the
  corner added, and pad_core for a conforming liner. No FDM evidence in any of the
  three; the class gate is unmet and confidence is capped at 0.5 for that reason.'
provenance:
  query: toilet cleaning robot
  seed: k014
  source: openalex
  worker: k014
  batch: 4
---

# Compliant bowl-rim inside-corner wedge

Organism: none (single-arm mobile toilet-cleaning robot, compliant end-effector for bowl surfaces).

Structure. A soft wedge whose leading lip seats in the inside corner where the bowl rim meets its wall and where the floor meets the wall, on a body free to lean so the lip stays closed onto the surface through a sweep.

Function. Wipes the top rim surface of the bowl and the floor band in front of it, inside a stall too tight for a straight approach.

Mechanism. Contact compliance carries the normal load against localisation error: the trajectory paper feeds the offset between target pose and post-localisation pose to a sequence-to-sequence model that regenerates the arm path so a compliant end-effector keeps touching the bowl. The wedge cross-section concentrates that load onto a line and lets a straight stroke follow a curved corner. The system paper fits only the upper part of a bowl model to the point cloud, so the brick only has to present its lip in the upper-rim band.

Scale: organism 0 to 0 mm; proposed brick 20 to 50 mm.

References:
- Toilet Cleaning Service by Mobile Robot Equipped With RGB-D Camera and Single Arm (2020), doi:10.1299/jsmermd.2020.2a1-g07
- Toilet Cleaning Service by Mobile Robot Equipped With RGB-D Camera and Single Arm (2021), doi:10.1109/ieeeconf49454.2021.9382714
- Context Dependent Trajectory Generation using Sequence-to-Sequence Models for Robotic Toilet Cleaning (2020), doi:10.1109/ro-man47096.2020.9223341

Notes. This is the seed's inside-corner wedge class, but the three sources describe the task and the controller, never a printed tip, so every value except the reference geometry is proposed and flagged as such. Measured outcomes from the 2020 full text (Table 1, 10 trials each): bowl recognition 8/10, bowl soil removal 8/10, floor soil removal 7/10, paper-tube recognition/grip/bin removal 10/10, mop grip 10/10, mop return 6/10. The 2021 IEEE item is the same system in conference form, abstract only. Overlaps tip_nail_scoop (nail-backed wedge) with the nail removed and the corner added, and pad_core for a conforming liner. No FDM evidence in any of the three; the class gate is unmet and confidence is capped at 0.5 for that reason.
