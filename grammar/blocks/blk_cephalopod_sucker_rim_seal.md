---
id: blk_cephalopod_sucker_rim_seal
name: Cephalopod sucker rim seal
organism: Octopoda (octopus sucker)
structure: 'Each sucker is a small two-chambered muscular cup carried on a flexible
  stalk: an outer infundibulum whose circular lip is the soft rim applied to the substrate,
  and an inner acetabulum that lifts away from the cup wall like a piston.'
function: It attaches to wet, rough and strongly curved surfaces for locomotion, prey
  handling and arm exploration. Because the units are small and numerous, each one
  takes up local misalignment on its own, so the arm keeps many contacts where a single
  large pad would peel.
mechanism: Compliance is concentrated in the rim, which flattens and conforms locally
  so the seal line stays closed across surface curvature and texture while the interior
  is pulled to low pressure. The stalk decouples the direction the arm pulls from
  the surface normal, so an oblique load squeezes the lip into the surface instead
  of peeling it off. A thin lip over a deeper chamber gives a soft element with a
  well-defined sealing edge.
bio_scale_mm:
- 1.0
- 15.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
- vacuum
parameters:
- name: rim_inner_diameter
  min: 10
  max: 40
  unit: mm
  note: proposed for a printed cup on small curved cleaning targets
- name: rim_lip_thickness
  min: 0.5
  max: 3
  unit: mm
  note: proposed; the conforming sealing edge, the parameter that decides seal on
    curvature
- name: bellows_depth
  min: 3
  max: 12
  unit: mm
  note: proposed; stroke available for the piston chamber behind the rim
- name: rim_material_hardness
  min: 20
  max: 60
  unit: Shore A
  note: proposed; source treats cup material properties as a perturbation variable
    without values
- name: accommodated_surface_curvature_radius
  min: 50
  max: 500
  unit: mm
  note: proposed; source evaluates prismatic, cylindrical and complex objects but
    states no radii
- name: stalk_offset_from_cup_centre
  min: 0
  max: 15
  unit: mm
  note: proposed; offset that lets an oblique pull press rather than peel the lip
- name: end_effector_pose_perturbation
  min: null
  max: null
  unit: deg
  note: source estimates robustness to end-effector and object pose, material and
    external-wrench perturbations; magnitudes not in the abstract
references:
- doi: null
  arxiv: '1709.06670'
  title: 'Dex-Net 3.0: Computing Robust Robot Vacuum Suction Grasp Targets in Point
    Clouds using a New Analytic Model and Deep Learning'
  year: 2017
  resolved: true
tags:
- adhere
- conform
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Class drift: the seed class is wrists and compliant mounts and this card sits
  closer to conforming pads and skins and to adhesion without vacuum, so the curator
  may re-file or drop it; the only wrist-like element is the sucker stalk taking up
  misalignment between pull direction and surface normal. Overlap: nothing in the
  library covers vacuum, so it duplicates no existing brick, though the rim-conformality
  argument is shared with pad_plain. Abstract only; it supplies a compliant suction
  contact model scoring the seal between a deformable cup and the local target surface,
  plus trials on an ABB YuMi with a pneumatic suction gripper and 98, 82 and 58 percent
  success on basic, typical and adversarial geometry, an engineered analog motivating
  compliance concentrated in the rim. No cup dimensions, material or process stated,
  so both evidence lists are empty. Sucker anatomy is my own general knowledge; confidence
  is moderate because a printed version reproduces only the passive rim and stalk,
  not the muscular actuation.'
provenance:
  query: compliant end effector surface
  seed: s156
  source: arxiv
  worker: s156
  batch: 1
---

# Cephalopod sucker rim seal

Organism: Octopoda (octopus sucker).

Structure. Each sucker is a small two-chambered muscular cup carried on a flexible stalk: an outer infundibulum whose circular lip is the soft rim applied to the substrate, and an inner acetabulum that lifts away from the cup wall like a piston.

Function. It attaches to wet, rough and strongly curved surfaces for locomotion, prey handling and arm exploration. Because the units are small and numerous, each one takes up local misalignment on its own, so the arm keeps many contacts where a single large pad would peel.

Mechanism. Compliance is concentrated in the rim, which flattens and conforms locally so the seal line stays closed across surface curvature and texture while the interior is pulled to low pressure. The stalk decouples the direction the arm pulls from the surface normal, so an oblique load squeezes the lip into the surface instead of peeling it off. A thin lip over a deeper chamber gives a soft element with a well-defined sealing edge.

Scale: organism 1 to 15 mm; proposed brick 15 to 45 mm.

References:
- Dex-Net 3.0: Computing Robust Robot Vacuum Suction Grasp Targets in Point Clouds using a New Analytic Model and Deep Learning (2017), arXiv:1709.06670

Notes. Class drift: the seed class is wrists and compliant mounts and this card sits closer to conforming pads and skins and to adhesion without vacuum, so the curator may re-file or drop it; the only wrist-like element is the sucker stalk taking up misalignment between pull direction and surface normal. Overlap: nothing in the library covers vacuum, so it duplicates no existing brick, though the rim-conformality argument is shared with pad_plain. Abstract only; it supplies a compliant suction contact model scoring the seal between a deformable cup and the local target surface, plus trials on an ABB YuMi with a pneumatic suction gripper and 98, 82 and 58 percent success on basic, typical and adversarial geometry, an engineered analog motivating compliance concentrated in the rim. No cup dimensions, material or process stated, so both evidence lists are empty. Sucker anatomy is my own general knowledge; confidence is moderate because a printed version reproduces only the passive rim and stalk, not the muscular actuation.
