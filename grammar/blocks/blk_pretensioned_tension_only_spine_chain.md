---
id: blk_pretensioned_tension_only_spine_chain
name: Pretensioned tension-only spine chain
organism: Mammalia (quadruped vertebral column; ULTRA Spine / Laika models)
structure: A stack of rigid vertebral bodies that never touch one another, held apart
  and aligned by a lattice of tension members - spinal muscles and ligaments in the
  animal - attaching at several offset nodes on every body. Each inter-vertebral interface
  is carried by a small set of parallel cables running the length of the segment.
function: Bends, extends and twists the back through many degrees of freedom at very
  low mass while still carrying body weight and shoulder loads. Whole-back stiffness
  is graded by co-contracting the antagonistic cable sets instead of locking joints,
  which is how the robot versions lift a forefoot or hold a bent pose.
mechanism: 'Every member is unilateral: it transmits tension only, so a slack cable
  contributes nothing and a taut cable becomes structure. Shortening or pretensioning
  the cables pulls the free-floating bodies into a taut load-carrying lattice whose
  bending stiffness rises with pretension, while releasing them drops the chain into
  a soft slack regime that the control papers treat as a discontinuity to be avoided
  by constraint. The sources implement this as commanded cable rest lengths on a rectified
  spring-damper plus a mandatory minimum-tension bound, and note that building the
  elastic cable set means first solving one equilibrium pose, so each cable is cut
  to the length that yields the chosen pretension at that pose.'
bio_scale_mm:
- 40.0
- 200.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: cables per inter-vertebral interface
  min: 4
  max: 8
  unit: count
  note: 4 cables in the planar single-vertebra model (arXiv 1808.08309, Fig. 5); 3D
    chains add lateral pairs. Upper bound is my proposal.
- name: moving vertebrae per chain
  min: 1
  max: 4
  unit: count
  note: 1 (2D test model), 3 moving vertebrae in the 3D model (arXiv 1806.08868),
    4-vertebra model including the anchored base (arXiv 1808.08309).
- name: nodes per rigid body
  min: 4
  max: 12
  unit: count
  note: nb = 4 in the planar two-vertebra example (arXiv 1808.08252, Fig. 2 / eqn.
    8); more nodes give more cable attachments and moment arms.
- name: minimum cable tension
  min: null
  max: null
  unit: N
  note: Enforced strictly positive to keep the chain out of the slack-cable regime;
    symbolic in all three texts, no numeric value survives extraction.
- name: cable axial stiffness
  min: null
  max: null
  unit: N/mm
  note: Linear elastic cable, force zero in compression, commanded by rest length.
    No value reported.
- name: inter-vertebral gap
  min: null
  max: null
  unit: mm
  note: Anti-collision constraint between adjacent bodies; the tensegrity definition
    requires the rigid bodies never contact. Left to the print.
- name: assembly pretension pose
  min: null
  max: null
  unit: target pose
  note: 'Build rule from arXiv 1808.08252 Sec. V: solve equilibrium tensions for one
    chosen pose first, then set every cable length so that pose is the pretensioned
    rest state.'
references:
- doi: null
  arxiv: '1806.08868'
  title: Model-Predictive Control with Inverse Statics Optimization for Tensegrity
    Spine Robots
  year: 2018
  resolved: true
- doi: null
  arxiv: '1808.08252'
  title: Inverse Statics Optimization for Compound Tensegrity Robots
  year: 2018
  resolved: true
- doi: null
  arxiv: '1808.08309'
  title: Trajectory Tracking Control of a Flexible Spine Robot, With and Without a
    Reference Input
  year: 2018
  resolved: true
- doi: null
  arxiv: '1804.06527'
  title: Design, Simulation, and Testing of a Flexible Actuated Spine for Quadruped
    Robots
  year: 2018
  resolved: true
tags:
- stiffen
- lock
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: pairs with jamming_string - both are stiffness-switching segment
  bricks, but this one switches by cable pretension (taut vs slack) rather than friction
  jamming, so it is rapidly reversible and not load-latched. Overlaps vertebra (brittle-star
  ossicle) on the floating-segment-in-a-tension-net idea, adding the tension-only
  load path and the pretension build rule. Deliberately contrasts with intervertebral,
  which locks by boss-and-recess contact, and relates to route and return_strip (antagonistic
  pretension). EVIDENCE GAPS: no source prints anything, so both evidence lists are
  empty; no source reports any dimension, so bio_scale_mm [40, 200] is my own estimate
  for one lumbar vertebra plus its muscle band in a dog-sized quadruped, not a source
  figure. print_scale_mm [60, 140] chosen as a 3-segment tensegrity wrist/spine that
  stays inside the 5-150 mm band while leaving room for 4+ anchor bosses per segment.
  Bodies print in PETG or nylon with high-modity lacing; the real risk is pretension
  loss, which the sources only ever handle as an inequality constraint, never a measured
  value. arXiv 1808.08252 Sec. V also mentions a design study of pretensioned elastic
  lattices in the quadruped body (a shell version of this brick) but gives it one
  sentence, so it is not carded separately.'
provenance:
  query: tensegrity spine robot
  seed: s036
  source: arxiv
  worker: s036
  batch: 1
---

# Pretensioned tension-only spine chain

Organism: Mammalia (quadruped vertebral column; ULTRA Spine / Laika models).

Structure. A stack of rigid vertebral bodies that never touch one another, held apart and aligned by a lattice of tension members - spinal muscles and ligaments in the animal - attaching at several offset nodes on every body. Each inter-vertebral interface is carried by a small set of parallel cables running the length of the segment.

Function. Bends, extends and twists the back through many degrees of freedom at very low mass while still carrying body weight and shoulder loads. Whole-back stiffness is graded by co-contracting the antagonistic cable sets instead of locking joints, which is how the robot versions lift a forefoot or hold a bent pose.

Mechanism. Every member is unilateral: it transmits tension only, so a slack cable contributes nothing and a taut cable becomes structure. Shortening or pretensioning the cables pulls the free-floating bodies into a taut load-carrying lattice whose bending stiffness rises with pretension, while releasing them drops the chain into a soft slack regime that the control papers treat as a discontinuity to be avoided by constraint. The sources implement this as commanded cable rest lengths on a rectified spring-damper plus a mandatory minimum-tension bound, and note that building the elastic cable set means first solving one equilibrium pose, so each cable is cut to the length that yields the chosen pretension at that pose.

Scale: organism 40 to 200 mm; proposed brick 60 to 140 mm.

References:
- Model-Predictive Control with Inverse Statics Optimization for Tensegrity Spine Robots (2018), arXiv:1806.08868
- Inverse Statics Optimization for Compound Tensegrity Robots (2018), arXiv:1808.08252
- Trajectory Tracking Control of a Flexible Spine Robot, With and Without a Reference Input (2018), arXiv:1808.08309
- Design, Simulation, and Testing of a Flexible Actuated Spine for Quadruped Robots (2018), arXiv:1804.06527

Notes. OVERLAP: pairs with jamming_string - both are stiffness-switching segment bricks, but this one switches by cable pretension (taut vs slack) rather than friction jamming, so it is rapidly reversible and not load-latched. Overlaps vertebra (brittle-star ossicle) on the floating-segment-in-a-tension-net idea, adding the tension-only load path and the pretension build rule. Deliberately contrasts with intervertebral, which locks by boss-and-recess contact, and relates to route and return_strip (antagonistic pretension). EVIDENCE GAPS: no source prints anything, so both evidence lists are empty; no source reports any dimension, so bio_scale_mm [40, 200] is my own estimate for one lumbar vertebra plus its muscle band in a dog-sized quadruped, not a source figure. print_scale_mm [60, 140] chosen as a 3-segment tensegrity wrist/spine that stays inside the 5-150 mm band while leaving room for 4+ anchor bosses per segment. Bodies print in PETG or nylon with high-modity lacing; the real risk is pretension loss, which the sources only ever handle as an inequality constraint, never a measured value. arXiv 1808.08252 Sec. V also mentions a design study of pretensioned elastic lattices in the quadruped body (a shell version of this brick) but gives it one sentence, so it is not carded separately.
