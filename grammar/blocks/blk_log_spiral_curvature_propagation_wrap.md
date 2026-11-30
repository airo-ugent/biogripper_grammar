---
id: blk_log_spiral_curvature_propagation_wrap
name: Log-spiral curvature-propagation wrap
organism: Loxodonta africana (African elephant) trunk; comparable in octopus arms
  and prehensile tails
structure: The distal trunk curls into an equiangular spiral whose cross-section and
  bending stiffness shrink in the same proportion along the length, so the tip tucks
  into a self-similar coil. At its very end the trunk carries short finger-like projections
  for small objects, and the spiralling robot mounts a matching nose-tip gripper whose
  two-way open and close is driven by a rotating steering gear.
function: 'Elephants split point-to-point grasping into reaching, prehension, transport
  and release, and build 17 strategies from bending, twisting and extension: the tip
  pinches small items while the distal body wraps anything too large for it. During
  transport curvature propagates from tip toward base to secure the load, and the
  reversed propagation sets it down.'
mechanism: 'Because radius and stiffness follow one spiral law, the curl grows progressively
  inward and contact is picked up continuously along the body, spreading grip force
  over a large area instead of concentrating it at two pads. Cable driving reproduces
  the primitive: one dorsal cable bends the body up, and a symmetric ventral pair
  bends it inward when pulled equally and twists it when pulled differentially, so
  bending and twisting share the same geometric law. Two design rules make the brick
  useful - the tip gripper''s and the body''s grasp ranges must overlap so no object
  size is ungraspable, and section geometry must scale with stiffness so propagation
  needs no per-joint actuation.'
bio_scale_mm:
- 130.0
- 1700.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: spiral_growth_parameter_b
  min: null
  max: null
  unit: '-'
  note: r = a*e^(b*theta); sets how fast the coil widens per turn. The selected optimum
    sits in Section IV, outside the 20k-character excerpt I read
- name: spiral_scale_factor_a
  min: null
  max: null
  unit: mm
  note: sets manipulator length and overall size, fixed by matching the host rigid
    arm (Principle 3)
- name: paired_contour_scale
  min: null
  max: null
  unit: '-'
  note: a second contour spiral is scaled by this factor; the enclosed area is half
    the body of revolution, rotated about one contour to make the manipulator
- name: compactness_parameter
  min: null
  max: null
  unit: '-'
  note: tightness of the resting coil (Fig. 2c); Principle 1 asks the stored shape
    to be compact
- name: discrete_parameter
  min: null
  max: null
  unit: count
  note: number of discrete turns/steps in the built profile (Fig. 2d)
- name: section_stiffness_gradient
  min: null
  max: null
  unit: per unit length
  note: joint geometry and bending stiffness are required to decrease proportionally
    along the manipulator; that proportionality is what makes distal-to-proximal curvature
    propagation happen under uniform cable input
- name: cable_count
  min: 3
  max: 3
  unit: count
  note: one dorsal plus two symmetric ventral cables
- name: tip_to_body_grasp_range_overlap
  min: null
  max: null
  unit: null
  note: 'Principle 2: nose-tip and trunk-body grasping ranges must overlap to eliminate
    ungraspable sizes; the numeric overlap band is not in the excerpt'
references:
- doi: null
  arxiv: '2504.01507'
  title: 'Grasping by Spiraling: Reproducing Elephant Movements with Rigid-Soft Robot
    Synergy'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2607.07622'
  title: 'Continuous and large-scale: ELEANOR, the soft architected arm inspired by
    the elephant trunk'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
- lock
confidence: 0.78
status: verified
restricted: false
notes: 'OVERLAP: direct overlap with blk_log_spiral (log_spiral segment brick, cited
  there to SpiRobs arXiv 2303.09861, which I did not read and therefore do not cite).
  What this card adds beyond it is dynamic, not static: curvature propagation direction
  as the grasp/release switch, the rule that section geometry and bending stiffness
  must scale together, and the tip-versus-body grasp-range overlap rule for a fingertip
  brick paired with a wrapping finger. Nine of the 17 biological strategies were reproduced
  by the hybrid system; the elephant''s own distal ''fingers'' are described in ELEANOR
  only in passing (''excluding the fingers''), so I did not write a separate tip-digit
  card - the tip gripper is captured here plus in the overlap parameter. NO PRINT
  EVIDENCE: the excerpt I read of 2504.01507 states it is a cable-driven soft continuum
  manipulator but never gives the fabrication process or material within the first
  20k characters, so both evidence lists are empty and I did not infer FDM from ''soft
  manipulator''. SCALES: bio pair as inferred in card 1 (distal trunk width to full
  length). Print pair is my choice for a wrapping finger blank 40-120 mm long whose
  section shrinks self-similarly; nothing at that scale is stated in the source. tag
  lock is for the inward-propagation securing action during transport, not for a positive
  latch.'
provenance:
  query: elephant trunk robot
  seed: s004
  source: arxiv
  worker: s004
  batch: 1
---

# Log-spiral curvature-propagation wrap

Organism: Loxodonta africana (African elephant) trunk; comparable in octopus arms and prehensile tails.

Structure. The distal trunk curls into an equiangular spiral whose cross-section and bending stiffness shrink in the same proportion along the length, so the tip tucks into a self-similar coil. At its very end the trunk carries short finger-like projections for small objects, and the spiralling robot mounts a matching nose-tip gripper whose two-way open and close is driven by a rotating steering gear.

Function. Elephants split point-to-point grasping into reaching, prehension, transport and release, and build 17 strategies from bending, twisting and extension: the tip pinches small items while the distal body wraps anything too large for it. During transport curvature propagates from tip toward base to secure the load, and the reversed propagation sets it down.

Mechanism. Because radius and stiffness follow one spiral law, the curl grows progressively inward and contact is picked up continuously along the body, spreading grip force over a large area instead of concentrating it at two pads. Cable driving reproduces the primitive: one dorsal cable bends the body up, and a symmetric ventral pair bends it inward when pulled equally and twists it when pulled differentially, so bending and twisting share the same geometric law. Two design rules make the brick useful - the tip gripper's and the body's grasp ranges must overlap so no object size is ungraspable, and section geometry must scale with stiffness so propagation needs no per-joint actuation.

Scale: organism 130 to 1700 mm; proposed brick 40 to 120 mm.

References:
- Grasping by Spiraling: Reproducing Elephant Movements with Rigid-Soft Robot Synergy (2025), arXiv:2504.01507
- Continuous and large-scale: ELEANOR, the soft architected arm inspired by the elephant trunk (2026), arXiv:2607.07622

Notes. OVERLAP: direct overlap with blk_log_spiral (log_spiral segment brick, cited there to SpiRobs arXiv 2303.09861, which I did not read and therefore do not cite). What this card adds beyond it is dynamic, not static: curvature propagation direction as the grasp/release switch, the rule that section geometry and bending stiffness must scale together, and the tip-versus-body grasp-range overlap rule for a fingertip brick paired with a wrapping finger. Nine of the 17 biological strategies were reproduced by the hybrid system; the elephant's own distal 'fingers' are described in ELEANOR only in passing ('excluding the fingers'), so I did not write a separate tip-digit card - the tip gripper is captured here plus in the overlap parameter. NO PRINT EVIDENCE: the excerpt I read of 2504.01507 states it is a cable-driven soft continuum manipulator but never gives the fabrication process or material within the first 20k characters, so both evidence lists are empty and I did not infer FDM from 'soft manipulator'. SCALES: bio pair as inferred in card 1 (distal trunk width to full length). Print pair is my choice for a wrapping finger blank 40-120 mm long whose section shrinks self-similarly; nothing at that scale is stated in the source. tag lock is for the inward-propagation securing action during transport, not for a positive latch.
