---
id: blk_golgi_tendon_organ_series_elastic_force
name: Golgi tendon organ series-elastic force joint
organism: Mammalia (Golgi tendon organs in the muscle-tendon unit crossing a joint)
structure: Sensory endings woven into a bundle of collagenous tendon fibres that sits
  in series with the contractile tissue, so every newton the muscle makes must stretch
  this element first.
function: Reports joint load rather than limb position, letting the animal feel grip
  force and back off before a joint or tendon is overloaded.
mechanism: 'Force is transduced as strain in a deliberately compliant element in series
  with the power path: relative deflection across the element, read by the encoders
  on either side, is the torque signal. Both low-cost leader designs here reach the
  same information without a series spring: HACTS keeps leader and follower joint
  angles synchronized bilaterally so the leader servos feel the follower''s contact
  load, and KUKAloha instead models and cancels joint friction (static plus viscous
  terms split by a small velocity threshold) and gravity (RNEA inverse dynamics) so
  the remaining torque reading is task load.'
bio_scale_mm:
- 5.0
- 100.0
print_scale_mm:
- 25.0
- 55.0
fdm_evidence: []
other_print_evidence:
- HACTS teleoperation hardware built from 3D-printed components and low-cost off-the-shelf
  motors, process unstated, Xu et al. 2025, arXiv 2503.24070
- GELLO leader links and joint hubs with DYNAMIXEL XL330 encoders, process unstated
  ('3D-printed parts'), Wu et al. 2023, arXiv 2309.13037
actuation:
- servo
- passive
- tendon
parameters:
- name: encoder resolution
  min: 0.088
  max: 0.088
  unit: deg
  note: 12-bit XL330 (GELLO); sets the smallest detectable series deflection
- name: encoder usable range
  min: 0
  max: 270
  unit: deg
  note: Zhongling servo encoder range in U-Arm; behaviour beyond it is unpredictable,
    so the compliant travel must live inside it (arXiv 2509.02437)
- name: series-element wall thickness
  min: 4
  max: 4
  unit: mm
  note: PLA minimum from U-Arm; a compliant web would need a thinner TPU feature instead
- name: backdrive resistance
  min: null
  max: null
  unit: null
  note: GELLO picks the highest gear ratio (XL-330-288T) for the most resistance;
    U-Arm removes the gearbox entirely and damps the joint by tightening the axis
    screws, i.e. resistance is a design knob
- name: friction-model velocity threshold
  min: null
  max: null
  unit: rad/s
  note: KUKAloha separates static from viscous friction with a small velocity threshold;
    value not machine-readable in the fetched text
- name: joint-error threshold before correction
  min: null
  max: null
  unit: deg
  note: KUKAloha applies a restoring torque once leader-follower error exceeds a small
    threshold near soft limits (eq. 6-7)
references:
- doi: 10.1109/iros60139.2025.11247309
  arxiv: '2503.24070'
  title: 'HACTS: a Human-As-Copilot Teleoperation System for Robot Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.20129'
  title: 'KUKAloha: A General, Low-Cost, and Shared-Control based Teleoperation Framework
    for Construction Robot Arm'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2309.13037'
  title: 'GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot
    Manipulators'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2509.02437'
  title: 'U-ARM : Ultra low-cost general teleoperation interface for robot manipulation'
  year: 2025
  resolved: true
tags:
- grasp
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps dxl_joint (biology already ''intersegmental muscle (abstracted)'')
  and pad_pocket (both are sensing-in-the-joint plays); no existing brick puts a compliant
  series element in a joint. Lowest-confidence card here: no source printed a series-elastic
  joint, so the FDM list is empty by rule and everything about the compliant web is
  my proposal, while the sourced part of the mechanism is software-side synchronization
  plus friction/gravity modelling. KUKAloha reports no printing at all (links are
  ''lightweight structural components''), so it is cited for the torque model only.
  bio_scale_mm is my estimate for a muscle-tendon unit crossing a digit or stifle
  joint; no source reports anatomy.'
provenance:
  query: low-cost robot arm teleoperation
  seed: s169
  source: arxiv
  worker: s169
  batch: 1
---

# Golgi tendon organ series-elastic force joint

Organism: Mammalia (Golgi tendon organs in the muscle-tendon unit crossing a joint).

Structure. Sensory endings woven into a bundle of collagenous tendon fibres that sits in series with the contractile tissue, so every newton the muscle makes must stretch this element first.

Function. Reports joint load rather than limb position, letting the animal feel grip force and back off before a joint or tendon is overloaded.

Mechanism. Force is transduced as strain in a deliberately compliant element in series with the power path: relative deflection across the element, read by the encoders on either side, is the torque signal. Both low-cost leader designs here reach the same information without a series spring: HACTS keeps leader and follower joint angles synchronized bilaterally so the leader servos feel the follower's contact load, and KUKAloha instead models and cancels joint friction (static plus viscous terms split by a small velocity threshold) and gravity (RNEA inverse dynamics) so the remaining torque reading is task load.

Scale: organism 5 to 100 mm; proposed brick 25 to 55 mm.

Other print evidence (not FDM):
- HACTS teleoperation hardware built from 3D-printed components and low-cost off-the-shelf motors, process unstated, Xu et al. 2025, arXiv 2503.24070
- GELLO leader links and joint hubs with DYNAMIXEL XL330 encoders, process unstated ('3D-printed parts'), Wu et al. 2023, arXiv 2309.13037

References:
- HACTS: a Human-As-Copilot Teleoperation System for Robot Learning (2025), doi:10.1109/iros60139.2025.11247309
- KUKAloha: A General, Low-Cost, and Shared-Control based Teleoperation Framework for Construction Robot Arm (2026), arXiv:2603.20129
- GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot Manipulators (2023), arXiv:2309.13037
- U-ARM : Ultra low-cost general teleoperation interface for robot manipulation (2025), arXiv:2509.02437

Notes. Overlaps dxl_joint (biology already 'intersegmental muscle (abstracted)') and pad_pocket (both are sensing-in-the-joint plays); no existing brick puts a compliant series element in a joint. Lowest-confidence card here: no source printed a series-elastic joint, so the FDM list is empty by rule and everything about the compliant web is my proposal, while the sourced part of the mechanism is software-side synchronization plus friction/gravity modelling. KUKAloha reports no printing at all (links are 'lightweight structural components'), so it is cited for the torque model only. bio_scale_mm is my estimate for a muscle-tendon unit crossing a digit or stifle joint; no source reports anatomy.
