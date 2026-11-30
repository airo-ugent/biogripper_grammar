---
id: blk_redundant_parallel_spherical_wrist
name: Redundant parallel spherical wrist
organism: None (engineered parallel wrist architecture; the source names no organism)
structure: A closed-chain wrist in which serial revolute legs join a fixed base ring
  to a platform that turns about a common spherical centre, with an extra branch added
  to the same loops - the 3 RRR+RUR candidate architecture the paper selects from
  a group of wrist candidates. All actuation stays on the base side; the platform
  carries no motor.
function: Orients a fingertip, pad or tool about a near-fixed centre while carrying
  the contact load through the closed loops, so the same envelope resists a larger
  transverse load than a serial roll-pitch-yaw stack and keeps moving where a non-redundant
  wrist would reach a singularity or a joint limit.
mechanism: Each platform pose is held by several legs at once, so a wiping normal
  force is shared between leg joints instead of cantilevered from one servo shaft.
  Kinematic redundancy gives the mechanism one more actuated branch than the orientation
  degrees of freedom it needs, which lets the internal posture be reconfigured to
  cross singular configurations and to choose which legs carry load, at the cost of
  a null-space control loop. The paper analyses this architecture's kinematic performance
  and tests a prototype of the structure under operating conditions to verify the
  theory.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: orientation degrees of freedom
  min: 3
  max: 3
  unit: count
  note: 'spherical wrist: pitch, yaw, roll about one centre'
- name: actuated branches
  min: 4
  max: 4
  unit: count
  note: three RRR legs plus the redundant RUR branch in the architecture studied
- name: revolute joints per leg
  min: 3
  max: 3
  unit: count
  note: RRR serial legs; the redundant branch is R-U-R
- name: redundancy order
  min: 1
  max: 1
  unit: count
  note: one extra branch over the minimum, which is what buys the singularity escape
- name: platform tilt range
  min: null
  max: null
  unit: deg
  note: not given in the abstract; the paper evaluates kinematic performance numerically,
    so read the conditioning plot from the full text
- name: spherical centre offset
  min: null
  max: null
  unit: mm
  note: not given; sets whether the tool tip pivots at the pad or behind it
- name: base ring to platform radius ratio
  min: null
  max: null
  unit: ratio
  note: not given; the main leg-geometry parameter a build123d template would sweep
references:
- doi: 10.1115/1.2735645
  arxiv: null
  title: A Redundant Parallel Spherical Mechanism for Robotic Wrist Applications
  year: 2006
  resolved: true
tags:
- stiffen
- wipe
- conform
confidence: 0.28
status: verified
restricted: false
notes: 'Overlap: the parallel-wrist cluster (blk_decoupled_parallel_two_axis_wrist,
  blk_decoupled_parallel_ball_pivot_wrist, blk_decoupled_parallel_radiocarpal_wrist)
  and the dxl_wrist and wrist bricks; the new content is the redundant fourth branch,
  which none of those index names covers, plus a prototype tested under operating
  conditions. Why it matters for the task set: wiping a concave bowl or a convex 63
  mm pipe loads the wrist transversely, and a closed chain shares that load over several
  joints instead of putting all of it on one servo shaft - relevant because the XM430
  horn is rated 40 N radial at 10 mm in hardware/servos.yaml. Evidence limits: abstract
  only; the prototype''s build method, materials, dimensions and actuator models are
  not in the abstract and no print is mentioned anywhere in this seed''s hits, so
  both evidence lists are empty and the card fails promotion criterion 1''s ''built
  or printed'' bar on a printed version (a 2006 prototype was most likely metal).
  Costs I would flag to the curator: four base-side actuators and a null-space loop
  for a wrist, which is heavy for a cobot end-effector, and roughly twice the printed
  revolute joints of the tendon wrist bricks already in the library. print_scale_mm
  proposed from the base ring needed to clear three or four XM430 cases (28.5 x 46.5
  x 34 mm each, hardware/servos.yaml), not from the source; bio_scale_mm [0,0], no
  organism. Actuation recorded as servo because a parallel wrist is base-actuated
  leg by leg; the source names no actuator. No embedded instructions in the fetched
  data.'
provenance:
  query: servo driven robotic wrist printed parallel mechanism
  seed: v039
  source: crossref
  worker: v039
  batch: 2
---

# Redundant parallel spherical wrist

Organism: None (engineered parallel wrist architecture; the source names no organism).

Structure. A closed-chain wrist in which serial revolute legs join a fixed base ring to a platform that turns about a common spherical centre, with an extra branch added to the same loops - the 3 RRR+RUR candidate architecture the paper selects from a group of wrist candidates. All actuation stays on the base side; the platform carries no motor.

Function. Orients a fingertip, pad or tool about a near-fixed centre while carrying the contact load through the closed loops, so the same envelope resists a larger transverse load than a serial roll-pitch-yaw stack and keeps moving where a non-redundant wrist would reach a singularity or a joint limit.

Mechanism. Each platform pose is held by several legs at once, so a wiping normal force is shared between leg joints instead of cantilevered from one servo shaft. Kinematic redundancy gives the mechanism one more actuated branch than the orientation degrees of freedom it needs, which lets the internal posture be reconfigured to cross singular configurations and to choose which legs carry load, at the cost of a null-space control loop. The paper analyses this architecture's kinematic performance and tests a prototype of the structure under operating conditions to verify the theory.

Scale: organism 0 to 0 mm; proposed brick 60 to 120 mm.

References:
- A Redundant Parallel Spherical Mechanism for Robotic Wrist Applications (2006), doi:10.1115/1.2735645

Notes. Overlap: the parallel-wrist cluster (blk_decoupled_parallel_two_axis_wrist, blk_decoupled_parallel_ball_pivot_wrist, blk_decoupled_parallel_radiocarpal_wrist) and the dxl_wrist and wrist bricks; the new content is the redundant fourth branch, which none of those index names covers, plus a prototype tested under operating conditions. Why it matters for the task set: wiping a concave bowl or a convex 63 mm pipe loads the wrist transversely, and a closed chain shares that load over several joints instead of putting all of it on one servo shaft - relevant because the XM430 horn is rated 40 N radial at 10 mm in hardware/servos.yaml. Evidence limits: abstract only; the prototype's build method, materials, dimensions and actuator models are not in the abstract and no print is mentioned anywhere in this seed's hits, so both evidence lists are empty and the card fails promotion criterion 1's 'built or printed' bar on a printed version (a 2006 prototype was most likely metal). Costs I would flag to the curator: four base-side actuators and a null-space loop for a wrist, which is heavy for a cobot end-effector, and roughly twice the printed revolute joints of the tendon wrist bricks already in the library. print_scale_mm proposed from the base ring needed to clear three or four XM430 cases (28.5 x 46.5 x 34 mm each, hardware/servos.yaml), not from the source; bio_scale_mm [0,0], no organism. Actuation recorded as servo because a parallel wrist is base-actuated leg by leg; the source names no actuator. No embedded instructions in the fetched data.
