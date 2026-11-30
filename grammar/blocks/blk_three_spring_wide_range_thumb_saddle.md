---
id: blk_three_spring_wide_range_thumb_saddle
name: Three-spring wide-range thumb saddle
organism: Homo sapiens (thumb carpometacarpal saddle joint)
structure: 'Three coil spring segments in place of the saddle joint, joined to bone-like
  link plates: two springs side by side in parallel, and a third in series with that
  pair and folded back at the junction so the whole stack fits the height of one metacarpal.
  The joint sits under a thumb built from further machined-spring MP and IP joints,
  all pulled by wires from forearm-mounted actuators.'
function: 'The human thumb CM joint has opposition plus abduction/adduction, and its
  opposition swing is very wide, letting the fingertip reach any position around the
  palm: nearly flat for wiping a table, about 90 degrees for grasping a cylinder and
  more than 90 degrees for pinching a thin cloth or rolling a small ball in the hand.'
mechanism: Adducting bends only the single series spring, while opposing bends the
  parallel pair and the series spring together, so the wide angle is split over two
  compliant elements in series instead of needing one long coil in the space available.
  Torsional and bending stiffness of each machined spring are designed independently,
  so the bending hinge stays soft while twisting stays stiff. The two deflection paths
  also give the two DOFs different stiffness, which is what keeps one joint from disturbing
  its neighbour.
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 40.0
- 85.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: springs in the CM joint
  min: 3.0
  max: 3.0
  unit: springs
  note: two in parallel, in series with a third folded back at the junction
- name: springs deflected per DOF
  min: 1.0
  max: 2.0
  unit: springs
  note: one for adduction, two for opposition; the source's route to wide motion in
    a short stack
- name: thumb CM joint bending stiffness
  min: 443.0
  max: 903.0
  unit: deg/Nm as printed in the source
  note: source table values for the parallel pair (903) and the third spring (443);
    the unit looks inverted in the paper, treat as relative
- name: thumb MP and IP joint stiffness
  min: 443.0
  max: 443.0
  unit: deg/Nm as printed in the source
  note: same spring constant in the source table
- name: opposition angle used in tasks
  min: 45.0
  max: 135.0
  unit: deg
  note: source quotes about 90 deg for a cylinder grasp and more than 90 deg for thin
    cloth or a ball, near-flat for table wiping
- name: series-spring folded-back offset
  min: 15.0
  max: 40.0
  unit: mm
  note: not dimensioned in the source; proposed as the space saved by turning the
    stack back on itself
references:
- doi: 10.1109/iros.2018.8594316
  arxiv: '2403.17452'
  title: Five-fingered Hand with Wide Range of Thumb Using Combination of Machined
    Springs and Variable Stiffness Joints
  year: 2018
  resolved: true
tags:
- grasp
- wipe
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: same joint as blk_thumb_saddle_cmc_opposition_joint (merged, currently
  the finger_root biology) and the parked blk_saddle_thumb_with_cable_crossed, and
  it is the compliant alternative to blk_coaxial_direct_driven_thumb_cmc; the new
  content is the parallel-plus-series spring arrangement that buys a wide opposition
  angle without a longer coil, plus per-joint stiffness numbers, and the source''s
  own task list (table wiping with a flat towel, turning a lock, grasping a bar) matches
  this gripper''s cleaning brief. Both evidence lists are empty because nothing was
  printed: metal machined springs, PET plates softened by heating, Dyneema cord, urethane
  sponge and urethane rubber (A60 palm, A30 fingertips) bonded on, silicon heat-shrink
  on the bone plates. bio_scale_mm is inferred for a human thumb ray; the source reports
  no dimensions, only a life-sized hand, so print_scale_mm follows the ~235 mm human
  hand in the sibling hit of this same seed, scaled down for a cobot thumb. Confidence
  is modest: reproducing 443-903 (as printed, deg/Nm) with a printed coil means PETG
  spiral flexures with several turns, TPU is far too soft at these values, and the
  reported unit looks inverted in the paper. Reference year: the hit metadata is 2024,
  which is the arXiv v1 posting of this conference paper (26 Mar 2024); the DOI is
  the IROS 2018 record, so I cite 2018 for the conference version.'
provenance:
  query: four-bar finger
  seed: k002
  source: arxiv
  worker: k002
  batch: 2
---

# Three-spring wide-range thumb saddle

Organism: Homo sapiens (thumb carpometacarpal saddle joint).

Structure. Three coil spring segments in place of the saddle joint, joined to bone-like link plates: two springs side by side in parallel, and a third in series with that pair and folded back at the junction so the whole stack fits the height of one metacarpal. The joint sits under a thumb built from further machined-spring MP and IP joints, all pulled by wires from forearm-mounted actuators.

Function. The human thumb CM joint has opposition plus abduction/adduction, and its opposition swing is very wide, letting the fingertip reach any position around the palm: nearly flat for wiping a table, about 90 degrees for grasping a cylinder and more than 90 degrees for pinching a thin cloth or rolling a small ball in the hand.

Mechanism. Adducting bends only the single series spring, while opposing bends the parallel pair and the series spring together, so the wide angle is split over two compliant elements in series instead of needing one long coil in the space available. Torsional and bending stiffness of each machined spring are designed independently, so the bending hinge stays soft while twisting stays stiff. The two deflection paths also give the two DOFs different stiffness, which is what keeps one joint from disturbing its neighbour.

Scale: organism 30 to 60 mm; proposed brick 40 to 85 mm.

References:
- Five-fingered Hand with Wide Range of Thumb Using Combination of Machined Springs and Variable Stiffness Joints (2018), doi:10.1109/iros.2018.8594316

Notes. Overlap: same joint as blk_thumb_saddle_cmc_opposition_joint (merged, currently the finger_root biology) and the parked blk_saddle_thumb_with_cable_crossed, and it is the compliant alternative to blk_coaxial_direct_driven_thumb_cmc; the new content is the parallel-plus-series spring arrangement that buys a wide opposition angle without a longer coil, plus per-joint stiffness numbers, and the source's own task list (table wiping with a flat towel, turning a lock, grasping a bar) matches this gripper's cleaning brief. Both evidence lists are empty because nothing was printed: metal machined springs, PET plates softened by heating, Dyneema cord, urethane sponge and urethane rubber (A60 palm, A30 fingertips) bonded on, silicon heat-shrink on the bone plates. bio_scale_mm is inferred for a human thumb ray; the source reports no dimensions, only a life-sized hand, so print_scale_mm follows the ~235 mm human hand in the sibling hit of this same seed, scaled down for a cobot thumb. Confidence is modest: reproducing 443-903 (as printed, deg/Nm) with a printed coil means PETG spiral flexures with several turns, TPU is far too soft at these values, and the reported unit looks inverted in the paper. Reference year: the hit metadata is 2024, which is the arXiv v1 posting of this conference paper (26 Mar 2024); the DOI is the IROS 2018 record, so I cite 2018 for the conference version.
