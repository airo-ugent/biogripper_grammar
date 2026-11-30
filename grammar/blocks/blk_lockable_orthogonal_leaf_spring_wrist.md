---
id: blk_lockable_orthogonal_leaf_spring_wrist
name: Lockable orthogonal leaf-spring wrist
organism: none (two orthogonal leaf springs with a joint lock; the source names no
  organism)
structure: A short stack between arm flange and gripper holding two leaf springs set
  at ninety degrees to each other, each in series with a rotary joint that carries
  a locking element. Each spring bends in its own plane and the locks engage independently.
function: Absorbs unexpected sideways and vertical contact in pushing and peg-entry
  work while letting the operator pick which directions stay soft and which become
  rigid, so scraping or wiping force is not lost into the compliance.
mechanism: Unlocked, the two springs give six loose degrees of freedom with 40 mm
  of lateral and 20 mm of vertical travel at 330 g. Engaging the lock on one spring
  removes its freedom, so stiffness becomes direction-dependent in three discrete
  modes, soft along the collision direction and stiff along the working direction.
  No force control or sensing is needed to switch modes, which is why it could be
  tested straight into an imitation-learning benchmark.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 80.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: lateral deflection
  min: 10
  max: 40
  unit: mm
  note: reported free travel of the built wrist
- name: vertical deflection
  min: 5
  max: 20
  unit: mm
  note: reported free travel normal to the lateral pair
- name: leaf-spring mutual angle
  min: 90
  max: 90
  unit: deg
  note: the orthogonal layout is what makes the two stiffness directions separable
- name: stiffness modes
  min: 3
  max: 3
  unit: count
  note: selected by the lock rather than by actuator effort
- name: wrist mass
  min: 100
  max: 330
  unit: g
  note: the built device including its rotary joints and lock
- name: leaf-spring thickness
  min: null
  max: null
  unit: mm
  note: not in the abstract, yet the knob that sets every stiffness number here and
    the first one a printed template should sweep
references:
- doi: 10.48550/arxiv.2602.14434
  arxiv: null
  title: A Soft Wrist with Anisotropic and Selectable Stiffness for Robust Robot Learning
    in Contact-rich Manipulation
  year: 2026
  resolved: true
tags:
- conform
- stiffen
- lock
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: same cross-axis flexure geometry as blk_cross_axis_flexural_pivot_wrist_joint
  and the wrist_cross_flexure brick, same spring element as blk_leaf_spring_passive_finger_base_mount;
  the discrete stiffness choice echoes blk_gear_shifted_stepped_stiffness_spring,
  blk_regional_stiffening_patches_select and blk_lockable_differential_pose_hold.
  New content: anisotropic stiffness selected by locking one of two orthogonal springs
  rather than a uniform stiffness switch, and the strongest quantitative case in this
  batch for putting the lock in the wrist brick instead of the finger, because the
  authors measured 76 percent peg-insertion success against 43 percent for a Fin Ray,
  which is the library fin_ray brick, and 36 percent for a rigid gripper. Print evidence
  is empty on purpose: the abstract states no manufacturing at all, so neither list
  may be filled, and confidence is capped at 0.65 for that reason even though a leaf-spring
  stack prints easily in PLA or PETG - the lock is the unverified half. bio_scale_mm
  is not an organism measurement, the source has none, so 10 to 60 mm is the limb-joint
  and cuticular-hinge scale this style of spring imitates. print_scale_mm 80 to 130
  mm was chosen so the brick stays comfortably longer than the 40 mm of lateral travel
  it must produce while still fitting between a gripper and a cobot flange. Abstract
  only, no full text supplied for this hit. No embedded instructions.'
provenance:
  query: Dynamixel wrist joint 3D printed end effector
  seed: v047
  source: openalex
  worker: v047
  batch: 2
---

# Lockable orthogonal leaf-spring wrist

Organism: none (two orthogonal leaf springs with a joint lock; the source names no organism).

Structure. A short stack between arm flange and gripper holding two leaf springs set at ninety degrees to each other, each in series with a rotary joint that carries a locking element. Each spring bends in its own plane and the locks engage independently.

Function. Absorbs unexpected sideways and vertical contact in pushing and peg-entry work while letting the operator pick which directions stay soft and which become rigid, so scraping or wiping force is not lost into the compliance.

Mechanism. Unlocked, the two springs give six loose degrees of freedom with 40 mm of lateral and 20 mm of vertical travel at 330 g. Engaging the lock on one spring removes its freedom, so stiffness becomes direction-dependent in three discrete modes, soft along the collision direction and stiff along the working direction. No force control or sensing is needed to switch modes, which is why it could be tested straight into an imitation-learning benchmark.

Scale: organism 10 to 60 mm; proposed brick 80 to 130 mm.

References:
- A Soft Wrist with Anisotropic and Selectable Stiffness for Robust Robot Learning in Contact-rich Manipulation (2026), doi:10.48550/arxiv.2602.14434

Notes. Overlap: same cross-axis flexure geometry as blk_cross_axis_flexural_pivot_wrist_joint and the wrist_cross_flexure brick, same spring element as blk_leaf_spring_passive_finger_base_mount; the discrete stiffness choice echoes blk_gear_shifted_stepped_stiffness_spring, blk_regional_stiffening_patches_select and blk_lockable_differential_pose_hold. New content: anisotropic stiffness selected by locking one of two orthogonal springs rather than a uniform stiffness switch, and the strongest quantitative case in this batch for putting the lock in the wrist brick instead of the finger, because the authors measured 76 percent peg-insertion success against 43 percent for a Fin Ray, which is the library fin_ray brick, and 36 percent for a rigid gripper. Print evidence is empty on purpose: the abstract states no manufacturing at all, so neither list may be filled, and confidence is capped at 0.65 for that reason even though a leaf-spring stack prints easily in PLA or PETG - the lock is the unverified half. bio_scale_mm is not an organism measurement, the source has none, so 10 to 60 mm is the limb-joint and cuticular-hinge scale this style of spring imitates. print_scale_mm 80 to 130 mm was chosen so the brick stays comfortably longer than the 40 mm of lateral travel it must produce while still fitting between a gripper and a cobot flange. Abstract only, no full text supplied for this hit. No embedded instructions.
