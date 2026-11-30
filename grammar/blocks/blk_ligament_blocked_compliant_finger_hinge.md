---
id: blk_ligament_blocked_compliant_finger_hinge
name: Ligament-blocked compliant finger hinge
organism: Homo sapiens (finger joint collateral ligaments, volar plate and flexor
  sheath)
structure: A machined coil spring as the hinge between bone-like link plates, with
  three springs per finger, plus short stiff plates laid across the joint and pre-tensioned
  cord loops running along it, and sheath-like connectors that hold the tendon line
  off the spring. The tendon of each joint pair is guided by ring connectors that
  imitate the flexor sheath.
function: A human finger joint has to bend in one plane under load, so collateral
  ligaments and the volar plate stop the joint stretching apart, buckling shorter
  or rotating out of plane while the flexor pull is converted into clean flexion.
mechanism: The spring carries all the bending compliance and is designed with torsional
  stiffness far above bending stiffness, so the joint does not twist under side load.
  The plates take compression, blocking shrinkage, and the tensioned cords take tension,
  blocking elongation - each constraint group is inextensible in exactly one direction,
  and cord length is trimmed by twisting a wire. Together the two groups cancel the
  spring's other three DOF and leave a single-axis hinge that still absorbs impact
  and stores return energy.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 70.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: springs in series per finger
  min: 3.0
  max: 3.0
  unit: springs
  note: MP, PIP and DIP each one coil, joined by tendon-sheath-like connectors
- name: MP joint bending stiffness
  min: 664.0
  max: 664.0
  unit: deg/Nm as printed in the source
  note: source table
- name: PIP joint bending stiffness
  min: 863.0
  max: 863.0
  unit: deg/Nm as printed in the source
  note: stiffest joint of the chain in the source table
- name: DIP joint bending stiffness
  min: 443.0
  max: 443.0
  unit: deg/Nm as printed in the source
  note: softest tip joint; the same value as the thumb MP and IP
- name: torsional-to-bending stiffness ratio
  min: null
  max: null
  unit: ratio
  note: source states only that torsional stiffness was designed much larger than
    bending and flexion was the only DOF considered
- name: constraint cords per joint
  min: 2.0
  max: 4.0
  unit: cords
  note: one tension-only ligament set plus one compression-only plate set; count proposed
    from the collateral/volar-plate analogue
- name: exterior durometer over the joint
  min: 30.0
  max: 60.0
  unit: Shore A
  note: urethane rubber, A30 on fingertip plates and A60 on the palm sponge, silicon
    heat-shrink on the bone plates
- name: load the hinge chain held
  min: 400.0
  max: 400.0
  unit: N
  note: bar-hanging test; failure was at a knot, not in a spring
references:
- doi: 10.1109/iros.2018.8594316
  arxiv: '2403.17452'
  title: Five-fingered Hand with Wide Range of Thumb Using Combination of Machined
    Springs and Variable Stiffness Joints
  year: 2018
  resolved: true
tags:
- grasp
- wrap
- stiffen
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: the same ligament idea as blk_phalangeal_collateral_ligament_joint
  (verified) and the same tendon-routing idea as blk_annular_pulley_tendon_trochlea,
  sitting in the flexure/dxl_joint family (blk_mammalian_digit_condylar_hinge_joint,
  blk_muscle_tendon_series_elastic_joint); the new content is the two-sided blocking
  scheme (compression plates one way, tension cords the other) applied to one compliant
  hinge, plus a published per-joint stiffness ladder MP 664 / PIP 863 / DIP 443 that
  a graded finger template can be scaled from. Print_scale_mm 70-130 mm is a whole
  three-joint finger brick for a cobot gripper, chosen from the human finger share
  of the ~235 mm hand in the sibling hit of this seed; bio_scale_mm is the same span
  for a human finger, inferred rather than reported. Both evidence lists are empty
  - the source''s joints are machined metal, PET plates shaped in an oven, Dyneema
  cord tensioned by twisting wire. Confidence 0.7 because the printed analogue is
  straightforward (PETG spiral or crossed-flexure hinges, printed bone plates, Dyneema
  through printed eyelets) but the stiffness ladder was built in metal, so a printed
  finger needs more turns or thicker walls and will creep. No instruction found in
  the fetched text beyond arXiv page boilerplate.'
provenance:
  query: four-bar finger
  seed: k002
  source: arxiv
  worker: k002
  batch: 2
---

# Ligament-blocked compliant finger hinge

Organism: Homo sapiens (finger joint collateral ligaments, volar plate and flexor sheath).

Structure. A machined coil spring as the hinge between bone-like link plates, with three springs per finger, plus short stiff plates laid across the joint and pre-tensioned cord loops running along it, and sheath-like connectors that hold the tendon line off the spring. The tendon of each joint pair is guided by ring connectors that imitate the flexor sheath.

Function. A human finger joint has to bend in one plane under load, so collateral ligaments and the volar plate stop the joint stretching apart, buckling shorter or rotating out of plane while the flexor pull is converted into clean flexion.

Mechanism. The spring carries all the bending compliance and is designed with torsional stiffness far above bending stiffness, so the joint does not twist under side load. The plates take compression, blocking shrinkage, and the tensioned cords take tension, blocking elongation - each constraint group is inextensible in exactly one direction, and cord length is trimmed by twisting a wire. Together the two groups cancel the spring's other three DOF and leave a single-axis hinge that still absorbs impact and stores return energy.

Scale: organism 40 to 100 mm; proposed brick 70 to 130 mm.

References:
- Five-fingered Hand with Wide Range of Thumb Using Combination of Machined Springs and Variable Stiffness Joints (2018), doi:10.1109/iros.2018.8594316

Notes. Overlap: the same ligament idea as blk_phalangeal_collateral_ligament_joint (verified) and the same tendon-routing idea as blk_annular_pulley_tendon_trochlea, sitting in the flexure/dxl_joint family (blk_mammalian_digit_condylar_hinge_joint, blk_muscle_tendon_series_elastic_joint); the new content is the two-sided blocking scheme (compression plates one way, tension cords the other) applied to one compliant hinge, plus a published per-joint stiffness ladder MP 664 / PIP 863 / DIP 443 that a graded finger template can be scaled from. Print_scale_mm 70-130 mm is a whole three-joint finger brick for a cobot gripper, chosen from the human finger share of the ~235 mm hand in the sibling hit of this seed; bio_scale_mm is the same span for a human finger, inferred rather than reported. Both evidence lists are empty - the source's joints are machined metal, PET plates shaped in an oven, Dyneema cord tensioned by twisting wire. Confidence 0.7 because the printed analogue is straightforward (PETG spiral or crossed-flexure hinges, printed bone plates, Dyneema through printed eyelets) but the stiffness ladder was built in metal, so a printed finger needs more turns or thicker walls and will creep. No instruction found in the fetched text beyond arXiv page boilerplate.
