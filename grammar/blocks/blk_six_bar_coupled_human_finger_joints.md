---
id: blk_six_bar_coupled_human_finger_joints
name: Six-bar coupled human finger joints
organism: 'Homo sapiens (human index finger: proximal, middle and distal phalanges)'
structure: Three hollow printed phalanges stacked in a chain, with a planar six-bar
  linkage plus an extra constraint bar running down both sides of the finger and a
  torsion spring bridging the distal joint. The phalange shells house the pads and
  the linkage pivots on shoulder screws.
function: In a real finger the two interphalangeal joints curl in a near-fixed ratio,
  so one flexor pull closes the whole digit around an object instead of needing separate
  control of each joint.
mechanism: Seven links and eight revolute joints give two joint DOF by Kutzbach's
  equation, yet only one actuated bar is driven (by a DYNAMIXEL through a four-bar
  parallel input), so a single motor curls both IP joints. Link lengths were tuned
  in a planar simulator to keep transmission angles inside 37-143 deg (limit relaxed
  to 35-145 deg because forces and speeds are low), which suppresses motion error
  and torque ripple while giving 90 deg of travel at each joint. A torsion spring
  at the distal joint adds passive compliance, so the tip conforms and the finger
  adapts to irregular shapes under open-loop torque control.
bio_scale_mm:
- 15.0
- 100.0
print_scale_mm:
- 55.0
- 110.0
fdm_evidence:
- Proximal, intermediate and distal phalange shells in PLA printed on a Prusa MK3S+
  filament printer, Ma/Zhao/Adelson 2024
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: linkage transmission angle, design limit
  min: 35
  max: 145
  unit: deg
  note: relaxed because transmitted force is low and speed is slow
- name: transmission angle after optimisation
  min: 37
  max: 143
  unit: deg
  note: keeps finger-position error and torque fluctuation low
- name: interphalangeal range of motion
  min: 90
  max: 90
  unit: deg
  note: achieved at both IP joints
- name: number of links
  min: 7
  max: 7
  unit: count
  note: six-bar loop plus one constraint bar
- name: number of revolute joints
  min: 8
  max: 8
  unit: count
  note: Kutzbach DOF = 2
- name: joints actuated per motor
  min: 2
  max: 2
  unit: count
  note: three phalanges, two joints, one motor
- name: linkage bar thickness
  min: null
  max: null
  unit: mm
  note: source machined 6061 aluminium bars; printed PETG/PLA equivalent must match
    stiffness, value not reported
- name: phalanx length
  min: null
  max: null
  unit: mm
  note: set from human index-finger anthropometrics in the source, but the numeric
    lengths render as blanks in the extracted text
references:
- doi: null
  arxiv: '2403.14887'
  title: 'GelLink: A Compact Multi-phalanx Finger with Vision-based Tactile Sensing
    and Proprioception'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: parked
restricted: false
notes: 'Overlaps blk_single_dof_four_bar_finger_linkage, blk_four_bar_knuckle_with_tendon_phalanges
  and blk_interphalangeal_tendon_coupled_hinge, but adds the two things those cards
  lack: a printed (PLA, Prusa MK3S+) three-phalanx demonstration and hard linkage-optimisation
  numbers (transmission angle 37-143 deg, 90 deg per joint, 7 links / 8 joints / 2
  DOF). bio_scale_mm is my anthropometric reading of the human digit (distal segment
  to whole finger): the source sizes its phalanges from human index-finger studies
  but the values were lost in text extraction. print_scale_mm is the whole three-phalanx
  finger as a fingertip-to-knuckle brick, chosen from the same human-scale envelope
  the paper targets (its own phalange numbers unavailable). The proprioception half
  of this paper needs gel pads, mirrors and a camera and is NOT part of the brick;
  only the single-motor coupled linkage and the spring-compliant distal joint are.
  I treated the printed PLA as FDM because the paper names a filament machine (Prusa
  MK3S+), even though it never uses the word FDM.'
provenance:
  query: linkage-driven finger
  seed: k001
  source: arxiv
  worker: k001
  batch: 2
---

# Six-bar coupled human finger joints

Organism: Homo sapiens (human index finger: proximal, middle and distal phalanges).

Structure. Three hollow printed phalanges stacked in a chain, with a planar six-bar linkage plus an extra constraint bar running down both sides of the finger and a torsion spring bridging the distal joint. The phalange shells house the pads and the linkage pivots on shoulder screws.

Function. In a real finger the two interphalangeal joints curl in a near-fixed ratio, so one flexor pull closes the whole digit around an object instead of needing separate control of each joint.

Mechanism. Seven links and eight revolute joints give two joint DOF by Kutzbach's equation, yet only one actuated bar is driven (by a DYNAMIXEL through a four-bar parallel input), so a single motor curls both IP joints. Link lengths were tuned in a planar simulator to keep transmission angles inside 37-143 deg (limit relaxed to 35-145 deg because forces and speeds are low), which suppresses motion error and torque ripple while giving 90 deg of travel at each joint. A torsion spring at the distal joint adds passive compliance, so the tip conforms and the finger adapts to irregular shapes under open-loop torque control.

Scale: organism 15 to 100 mm; proposed brick 55 to 110 mm.

FDM evidence:
- Proximal, intermediate and distal phalange shells in PLA printed on a Prusa MK3S+ filament printer, Ma/Zhao/Adelson 2024

References:
- GelLink: A Compact Multi-phalanx Finger with Vision-based Tactile Sensing and Proprioception (2024), arXiv:2403.14887

Notes. Overlaps blk_single_dof_four_bar_finger_linkage, blk_four_bar_knuckle_with_tendon_phalanges and blk_interphalangeal_tendon_coupled_hinge, but adds the two things those cards lack: a printed (PLA, Prusa MK3S+) three-phalanx demonstration and hard linkage-optimisation numbers (transmission angle 37-143 deg, 90 deg per joint, 7 links / 8 joints / 2 DOF). bio_scale_mm is my anthropometric reading of the human digit (distal segment to whole finger): the source sizes its phalanges from human index-finger studies but the values were lost in text extraction. print_scale_mm is the whole three-phalanx finger as a fingertip-to-knuckle brick, chosen from the same human-scale envelope the paper targets (its own phalange numbers unavailable). The proprioception half of this paper needs gel pads, mirrors and a camera and is NOT part of the brick; only the single-motor coupled linkage and the spring-compliant distal joint are. I treated the printed PLA as FDM because the paper names a filament machine (Prusa MK3S+), even though it never uses the word FDM.
