---
id: blk_four_loop_finger_for_straight_line
name: Four-loop finger for straight-line wiping
organism: 'Homo sapiens (finger: one universal MCP plus PIP and DIP revolutes)'
structure: A three-DOF finger whose base is a universal joint and whose distal joint
  is mechanically coupled to the middle joint, driven through four closed link loops
  that span the base to the tip; abduction is direct-driven through miter gears while
  flexion comes from small brushless motors on lead screws.
function: A human fingertip can trace straight runs and arcs across a surface while
  its joints keep reconfiguring, which is what a wiping or scraping stroke over a
  curved panel needs.
mechanism: The four loop-closure equations can be solved systematically, so forward
  kinematics from motor positions to fingertip pose and the Jacobian both have closed
  forms, letting resolved motion rate control turn a Cartesian fingertip error directly
  into three motor velocities. Because the transmission is rigid bars rather than
  a tendon, the motor-to-tip map is deterministic and unaffected by stretch, backlash
  or friction, which is what makes millimetre-level path following reachable; the
  authors step each waypoint until every Cartesian error is under 0.1 mm. Pure joint-space
  control remains available when the path itself does not matter, since the loops
  are always solvable, and the whole finger weighs 105.7 g at a size comparable to
  commercial linkage and tendon fingers.
bio_scale_mm:
- 60.0
- 100.0
print_scale_mm:
- 90.0
- 140.0
fdm_evidence: []
other_print_evidence:
- Finger parts and the calibration jig 3D-printed (assembly quoted as about two hours
  'excluding print times'), process and material not stated, Baiata & Chakraborty
  2025
actuation:
- servo
- other
parameters:
- name: closed link loops
  min: 4
  max: 4
  unit: count
  note: gives the parallel topology that still solves in closed form
- name: finger DOF
  min: 3
  max: 3
  unit: count
  note: 1 universal MCP (flex/ext plus abd/add) and 2 revolutes
- name: actuated DOF
  min: 3
  max: 3
  unit: count
  note: DIP coupled to PIP, so it adds no independent DOF
- name: waypoint tolerance
  min: 0.1
  max: null
  unit: mm
  note: per-Cartesian-axis error before advancing to the next path point
- name: fingertip path accuracy
  min: 1
  max: null
  unit: mm
  note: reported as millimetre-level on squares, circles and step paths
- name: finger mass
  min: 105.7
  max: 105.7
  unit: g
  note: motors embedded in the finger
- name: fingertip marker size
  min: 1
  max: 3
  unit: mm
  note: 3 x 3 x 1 mm prism tracked by silhouette for the measurement
- name: abduction drive
  min: 1
  max: 1
  unit: count
  note: direct-drive miter gears, axis near the palm, replacing the rod-ended linear
    drives of the simulation precursor
references:
- doi: null
  arxiv: '2512.02951'
  title: Experimental Characterization of Fingertip Trajectory following for a 3-DoF
    Series-Parallel Hybrid Robotic Finger
  year: 2025
  resolved: true
tags:
- wipe
- grasp
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_single_dof_four_bar_finger_linkage and the decoupled two-axis
  wrist bricks, but adds a measured result none of them carry: a linkage finger whose
  fingertip can be commanded along straight lines and circles with 0.1 mm waypoint
  tolerance, which is the control argument for choosing a rigid-link brick over a
  tendon brick for wiping and scraping. bio_scale_mm is the human digit envelope (MCP
  to tip); the source sizes its finger against commercial analogues but the figure
  dimensions were lost in extraction. print_scale_mm is the finger as a segment chain,
  kept under 150 mm. Confidence is moderate rather than high: the four loops are printable
  in PETG, but the joint-axis accuracy that gives the closed-form kinematics depends
  on printed pin bearings not drifting, and the original uses three embedded brushless
  motors and lead screws, which no 5-150 mm brick can carry; the brick should be the
  four-loop linkage with the motors off-board. Abstract plus the extracted introduction/method;
  results tables were cut off.'
provenance:
  query: linkage-driven finger
  seed: k001
  source: arxiv
  worker: k001
  batch: 2
---

# Four-loop finger for straight-line wiping

Organism: Homo sapiens (finger: one universal MCP plus PIP and DIP revolutes).

Structure. A three-DOF finger whose base is a universal joint and whose distal joint is mechanically coupled to the middle joint, driven through four closed link loops that span the base to the tip; abduction is direct-driven through miter gears while flexion comes from small brushless motors on lead screws.

Function. A human fingertip can trace straight runs and arcs across a surface while its joints keep reconfiguring, which is what a wiping or scraping stroke over a curved panel needs.

Mechanism. The four loop-closure equations can be solved systematically, so forward kinematics from motor positions to fingertip pose and the Jacobian both have closed forms, letting resolved motion rate control turn a Cartesian fingertip error directly into three motor velocities. Because the transmission is rigid bars rather than a tendon, the motor-to-tip map is deterministic and unaffected by stretch, backlash or friction, which is what makes millimetre-level path following reachable; the authors step each waypoint until every Cartesian error is under 0.1 mm. Pure joint-space control remains available when the path itself does not matter, since the loops are always solvable, and the whole finger weighs 105.7 g at a size comparable to commercial linkage and tendon fingers.

Scale: organism 60 to 100 mm; proposed brick 90 to 140 mm.

Other print evidence (not FDM):
- Finger parts and the calibration jig 3D-printed (assembly quoted as about two hours 'excluding print times'), process and material not stated, Baiata & Chakraborty 2025

References:
- Experimental Characterization of Fingertip Trajectory following for a 3-DoF Series-Parallel Hybrid Robotic Finger (2025), arXiv:2512.02951

Notes. Overlaps blk_single_dof_four_bar_finger_linkage and the decoupled two-axis wrist bricks, but adds a measured result none of them carry: a linkage finger whose fingertip can be commanded along straight lines and circles with 0.1 mm waypoint tolerance, which is the control argument for choosing a rigid-link brick over a tendon brick for wiping and scraping. bio_scale_mm is the human digit envelope (MCP to tip); the source sizes its finger against commercial analogues but the figure dimensions were lost in extraction. print_scale_mm is the finger as a segment chain, kept under 150 mm. Confidence is moderate rather than high: the four loops are printable in PETG, but the joint-axis accuracy that gives the closed-form kinematics depends on printed pin bearings not drifting, and the original uses three embedded brushless motors and lead screws, which no 5-150 mm brick can carry; the brick should be the four-loop linkage with the motors off-board. Abstract plus the extracted introduction/method; results tables were cut off.
