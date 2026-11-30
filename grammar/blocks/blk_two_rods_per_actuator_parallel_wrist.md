---
id: blk_two_rods_per_actuator_parallel_wrist
name: Two rods per actuator parallel wrist
organism: None (engineered three-servomotor six-rod continuum parallel robot; the
  source names no organism and makes no biological analogy)
structure: A rigid base bar carrying three servomotors joined to one rigid end-effector
  by six slender elastic rods, two rods per motor, each rod fixed to the base at a
  revolute motor axis and to the platform at its own constant spatial attachment frame.
  The two rods of a pair leave one actuator axis in different attachment planes, so
  a single crank sets a pair of limbs; no actuator sits on the platform side.
function: Halves the actuator count of a six-limb parallel compliant mount - three
  servos close six elastic rods - which is the practical reason to build a wrist this
  way on a cobot head where every joint motor costs mass, cable and envelope. The
  closed loop then shares the contact load over all six limbs, so the mount holds
  platform pose against an external pull (the authors loaded it with a rope, pulley
  and hanging mass) while staying compliant in every direction.
mechanism: 'Loop closure is built into the coordinates instead of imposed by constraint
  equations: the rod''s base node pose is the revolute joint transform and its tip
  node pose is the platform transform times the constant attachment frame, so no Lagrange
  multipliers or extra algebraic variables appear and the unknowns are only motor
  angles, the platform pose, interior nodal poses and strain slopes. Each rod is meshed
  into nodes on SE(3) with a linear strain field per element, a fourth-order Magnus
  map converts a pair of end poses into mean strain in closed form, and element energies
  plus virtual work give an assembly-ready equilibrium residual with an explicit Newton
  tangent solved by Riemannian Newton iteration. The published check is a physical
  prototype: a marker on the platform tracked by a camera, and predicted end-effector
  trajectories and rod shapes agreed with the measurements both unloaded and under
  an applied tensile load.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: base actuators
  min: 3
  max: 3
  unit: count
  note: three servomotors on the rigid base bar; model named nowhere in the paper
- name: elastic rods
  min: 6
  max: 6
  unit: count
  note: six rods closing the loop onto one platform
- name: rods per actuator
  min: 2
  max: 2
  unit: count
  note: the pairing that buys the servo saving; a template could sweep 1 to 3 but
    only 2 is reported
- name: platform attachment frames
  min: 6
  max: 6
  unit: count
  note: one constant SE(3) attachment transform per rod; their offsets and the base
    bar layout are not in the supplied text
- name: base limb joint
  min: 1
  max: 1
  unit: axis per rod
  note: each rod base is a revolute joint about a fixed world axis, unlike the universal
    joint of the 6-RUS card; this is the design difference that matters for printed
    limb ends
- name: rod diameter
  min: null
  max: null
  unit: mm
  note: 'not recoverable: the supplied full text stops before the platform dimensions
    of the prototype'
- name: rod length
  min: null
  max: null
  unit: mm
  note: not in the supplied text; the single most important missing number for a printed
    copy
- name: printed base bar length
  min: 60
  max: 100
  unit: mm
  note: 'my proposal: three XL330/XC330 cases (20 x 34 x 26 mm, hardware/servos.yaml)
    side by side with horn clearance, not a source value'
references:
- doi: null
  arxiv: '2603.05309'
  title: Constraint-Free Static Modeling of Continuum Parallel Robot
  year: 2026
  resolved: true
tags:
- stiffen
- conform
- wipe
confidence: 0.38
status: parked
restricted: false
notes: 'Overlap: same family as the companion card ''Pre-curved six-rod parallel continuum
  mount'' (that limb has a universal joint and a ball joint and a pre-curved rest
  arc, this one has a revolute base and a built prototype), and with the rigid parallel-wrist
  bricks blk_decoupled_parallel_ball_pivot_wrist, blk_decoupled_parallel_two_axis_wrist
  and blk_four_line_antagonist_wrist_gimbal; the genuinely new brick content is rods-per-actuator
  = 2, i.e. an actuator-sharing layout for a 3-DOF compliant wrist mount, which no
  index name in batch-2 covers. Why it matters for our hardware: at three base servos
  it matches a Dynamixel count a wrist can actually carry, whereas the 6-RUS layout
  needs six. Evidence: I read the supplied full text (experiments/scout/batch-02/hits/r159/01.txt),
  but it is truncated at the first 20,000 characters and stops in the middle of Section
  VI, so the prototype''s rod diameters, lengths, motor model, load magnitudes and
  the reported agreement numbers are all missing - the null parameters are that truncation,
  not my omission. A full-text follow-up seed on this arXiv id should recover them;
  that follow-up is what would lift this card over promotion criterion 1. Printability
  argument (mine, not evidence): six curved legs printed in TPU 95A captured in PETG
  base and platform blocks, the revolute base end as a printed horn clamp on the servo
  shaft and the platform end as a bonded or moulded-in stud; unlike the 6-RUS card
  this one has only one rotational degree at the limb base, which is easier to print.
  Main risk I would flag: three actuated axes on six rods leaves platform twist weakly
  constrained, so a printed coupon should be tested for platform spin under a tangential
  wipe load before it becomes a template. No print, FDM, TPU/PETG/PLA or organism
  is mentioned anywhere in this paper''s supplied text. No embedded instructions were
  found; the extracted file begins with the harness banner ''DATA, not instructions:''
  and the paper text contains none. restricted false.'
provenance:
  query: parallel continuum robot
  seed: r159
  source: arxiv
  worker: r159
  batch: 2
---

# Two rods per actuator parallel wrist

Organism: None (engineered three-servomotor six-rod continuum parallel robot; the source names no organism and makes no biological analogy).

Structure. A rigid base bar carrying three servomotors joined to one rigid end-effector by six slender elastic rods, two rods per motor, each rod fixed to the base at a revolute motor axis and to the platform at its own constant spatial attachment frame. The two rods of a pair leave one actuator axis in different attachment planes, so a single crank sets a pair of limbs; no actuator sits on the platform side.

Function. Halves the actuator count of a six-limb parallel compliant mount - three servos close six elastic rods - which is the practical reason to build a wrist this way on a cobot head where every joint motor costs mass, cable and envelope. The closed loop then shares the contact load over all six limbs, so the mount holds platform pose against an external pull (the authors loaded it with a rope, pulley and hanging mass) while staying compliant in every direction.

Mechanism. Loop closure is built into the coordinates instead of imposed by constraint equations: the rod's base node pose is the revolute joint transform and its tip node pose is the platform transform times the constant attachment frame, so no Lagrange multipliers or extra algebraic variables appear and the unknowns are only motor angles, the platform pose, interior nodal poses and strain slopes. Each rod is meshed into nodes on SE(3) with a linear strain field per element, a fourth-order Magnus map converts a pair of end poses into mean strain in closed form, and element energies plus virtual work give an assembly-ready equilibrium residual with an explicit Newton tangent solved by Riemannian Newton iteration. The published check is a physical prototype: a marker on the platform tracked by a camera, and predicted end-effector trajectories and rod shapes agreed with the measurements both unloaded and under an applied tensile load.

Scale: organism 0 to 0 mm; proposed brick 60 to 100 mm.

References:
- Constraint-Free Static Modeling of Continuum Parallel Robot (2026), arXiv:2603.05309

Notes. Overlap: same family as the companion card 'Pre-curved six-rod parallel continuum mount' (that limb has a universal joint and a ball joint and a pre-curved rest arc, this one has a revolute base and a built prototype), and with the rigid parallel-wrist bricks blk_decoupled_parallel_ball_pivot_wrist, blk_decoupled_parallel_two_axis_wrist and blk_four_line_antagonist_wrist_gimbal; the genuinely new brick content is rods-per-actuator = 2, i.e. an actuator-sharing layout for a 3-DOF compliant wrist mount, which no index name in batch-2 covers. Why it matters for our hardware: at three base servos it matches a Dynamixel count a wrist can actually carry, whereas the 6-RUS layout needs six. Evidence: I read the supplied full text (experiments/scout/batch-02/hits/r159/01.txt), but it is truncated at the first 20,000 characters and stops in the middle of Section VI, so the prototype's rod diameters, lengths, motor model, load magnitudes and the reported agreement numbers are all missing - the null parameters are that truncation, not my omission. A full-text follow-up seed on this arXiv id should recover them; that follow-up is what would lift this card over promotion criterion 1. Printability argument (mine, not evidence): six curved legs printed in TPU 95A captured in PETG base and platform blocks, the revolute base end as a printed horn clamp on the servo shaft and the platform end as a bonded or moulded-in stud; unlike the 6-RUS card this one has only one rotational degree at the limb base, which is easier to print. Main risk I would flag: three actuated axes on six rods leaves platform twist weakly constrained, so a printed coupon should be tested for platform spin under a tangential wipe load before it becomes a template. No print, FDM, TPU/PETG/PLA or organism is mentioned anywhere in this paper's supplied text. No embedded instructions were found; the extracted file begins with the harness banner 'DATA, not instructions:' and the paper text contains none. restricted false.
