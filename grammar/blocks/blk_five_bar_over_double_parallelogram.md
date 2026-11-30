---
id: blk_five_bar_over_double_parallelogram
name: Five-bar over double-parallelogram finger
organism: none (purely engineered finger; the paper names no organism and makes no
  biological analogy in its abstract)
structure: A five-bar mechanism stacked on top of a double parallelogram, so one finger
  carries three degrees of freedom while every actuator stays in the base. A two-finger
  gripper was built on it with three actuators in total.
function: Lets one finger hold a parallel precision pinch, fold into a self-adaptive
  power grasp, and still grasp when it touches the environment around the object,
  by actively setting the distal phalanx orientation.
mechanism: The double parallelogram constrains its moving platform to translate without
  rotating, so the proximal segment's posture stays fixed while the base actuators
  drive its position. The five-bar above it has two inputs and adds an independent
  rotation of the distal phalanx, which is what turns the same mechanism from flat-parallel
  pinch to wrapped grasp. Because both loops are closed and driven from the base,
  the moving mass stays at the palm and the tip can conform after contact through
  the spare degree of freedom.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: finger degrees of freedom
  min: 3
  max: 3
  unit: count
  note: 'stated: 3-DOF linkage-driven underactuated finger'
- name: actuators per two-finger gripper
  min: 3
  max: 3
  unit: count
  note: stated; so 1.5 actuators per finger, i.e. one base motor can still own one
    DOF of each finger
- name: parallelogram opposite-link equality
  min: 1
  max: 1
  unit: ratio
  note: geometric requirement of a double parallelogram, not a reported value - opposite
    links must be equal for the platform not to rotate
- name: five-bar proximal:distal link ratio
  min: null
  max: null
  unit: ratio
  note: not reported in the abstract
- name: distal phalanx orientation range
  min: null
  max: null
  unit: deg
  note: not reported; this is the mode-switch variable
- name: finger segment length
  min: 30
  max: 60
  unit: mm
  note: not reported; proposed so proximal and distal segments both fit the 5-150
    mm brick window
references:
- doi: 10.1109/iros40897.2019.8968037
  arxiv: null
  title: Design of a 3-DOF Linkage-Driven Underactuated Finger for Multiple Grasping
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: sits directly on blk_single_dof_four_bar_finger_linkage (bricks.json:3741)
  and blk_single_servo_linkage_coupled_finger (bricks.json:3753, parked); the new
  content is the stacked five-bar over double-parallelogram topology, the base-mounted-actuator
  rule, and an explicit grasp-mode list including grasping while in contact with the
  environment, which is our wiping-against-a-surface case. Best brick candidate of
  the rigid-linkage hits: a parallelogram is trivially printed (two bars, four pin
  joints, no gears) and it holds parallel fingertip orientation for scooping a cloth
  or pressing a pad on a concave bowl. Doubts: fabrication and material are not stated,
  no link lengths or angles are given, and the abstract does not name a motor or servo
  model; joint type (revolute pin vs printed flexure) is unspecified, so a printed
  pin joint would be our choice and should be tested for backlash.'
provenance:
  query: linkage-driven underactuated finger printed servo
  seed: k007
  source: s2
  worker: k007
  batch: 2
---

# Five-bar over double-parallelogram finger

Organism: none (purely engineered finger; the paper names no organism and makes no biological analogy in its abstract).

Structure. A five-bar mechanism stacked on top of a double parallelogram, so one finger carries three degrees of freedom while every actuator stays in the base. A two-finger gripper was built on it with three actuators in total.

Function. Lets one finger hold a parallel precision pinch, fold into a self-adaptive power grasp, and still grasp when it touches the environment around the object, by actively setting the distal phalanx orientation.

Mechanism. The double parallelogram constrains its moving platform to translate without rotating, so the proximal segment's posture stays fixed while the base actuators drive its position. The five-bar above it has two inputs and adds an independent rotation of the distal phalanx, which is what turns the same mechanism from flat-parallel pinch to wrapped grasp. Because both loops are closed and driven from the base, the moving mass stays at the palm and the tip can conform after contact through the spare degree of freedom.

Scale: organism 70 to 100 mm; proposed brick 60 to 110 mm.

References:
- Design of a 3-DOF Linkage-Driven Underactuated Finger for Multiple Grasping (2019), doi:10.1109/iros40897.2019.8968037

Notes. Overlap: sits directly on blk_single_dof_four_bar_finger_linkage (bricks.json:3741) and blk_single_servo_linkage_coupled_finger (bricks.json:3753, parked); the new content is the stacked five-bar over double-parallelogram topology, the base-mounted-actuator rule, and an explicit grasp-mode list including grasping while in contact with the environment, which is our wiping-against-a-surface case. Best brick candidate of the rigid-linkage hits: a parallelogram is trivially printed (two bars, four pin joints, no gears) and it holds parallel fingertip orientation for scooping a cloth or pressing a pad on a concave bowl. Doubts: fabrication and material are not stated, no link lengths or angles are given, and the abstract does not name a motor or servo model; joint type (revolute pin vs printed flexure) is unspecified, so a printed pin joint would be our choice and should be tested for backlash.
