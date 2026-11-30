---
id: blk_seven_axis_anthropomorphic_arm
name: Seven-axis anthropomorphic arm sequencing
organism: Homo sapiens / Primates (shoulder-elbow-wrist joint axis arrangement)
structure: 'A serial limb: several near-orthogonal axes that intersect close together
  at the proximal end, one hinge in the middle, and a short cross-axis pair at the
  far end before the hand.'
function: Gives the hand any reachable pose plus one redundant axis, so the elbow
  can be repositioned out of the way, or around an obstacle, without changing what
  the hand is doing.
mechanism: It is the ordering and orientation of the axes, not their lengths, that
  makes the limb map onto another limb. U-Arm shows commercial arms follow only three
  standardized joint-sequencing patterns (two 6-DoF and one 7-DoF, the latter anthropomorphic
  and the 6-DoF ones satisfying Pieper's criterion), covering more than 95% of commercial
  arms with three printed leaders, and states that a fixed leader-to-follower length
  ratio is unnecessary as long as the axis sequence matches, because the operator
  watches the follower. GELLO keeps an explicit DH-derived length scale factor for
  comfort; U-Arm found only the proximal geometry matters, and that swapping the order
  of joints 5 and 6 in one config improved operator comfort since those robots use
  a cross-axis wrist with very short links between joints 4 and 6 and the mapping
  can simply be inverted in software.
bio_scale_mm:
- 250.0
- 700.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- PLA links and joint carriers of the three leader configurations (two 6-DoF, one
  7-DoF), PLA, U-Arm (Zou et al.) 2025, arXiv 2509.02437
other_print_evidence:
- GELLO scaled replicas of UR5, xArm7 and Franka built from 3D-printed parts at BOM
  under $300 each, process unstated, Wu et al. 2023, arXiv 2309.13037
actuation:
- servo
- tendon
parameters:
- name: degrees of freedom per chain
  min: 6
  max: 7
  unit: count
  note: the two families U-Arm and GELLO reproduce (arXiv 2509.02437, 2309.13037)
- name: standard joint-sequencing patterns covered
  min: 3
  max: 3
  unit: count
  note: U-Arm's three configs claim compatibility with over 95% of commercial arms
- name: leader-to-follower link length scale factor
  min: null
  max: null
  unit: null
  note: GELLO scales target-arm DH lengths by a factor chosen for comfort and KUKAloha
    builds a downscaled leader; both numeric values were stripped from the fetched
    text, so treat this as a free template parameter
- name: cross-axis wrist link length
  min: 5
  max: 25
  unit: mm
  note: U-Arm notes these links are 'very short' between joints 4-6; my mm range keeps
    a printed wrist pair co-planar enough to invert in software
- name: adjacent-axis swap allowed
  min: 0
  max: 1
  unit: count
  note: swapping joints 5 and 6 in Config 2 improved comfort, with the mapping inverted
    in the teleoperation code
- name: cost per complete printed chain
  min: 50.5
  max: 270
  unit: USD
  note: U-Arm 6-DoF BOM vs the GELLO Dynamixel-based BOM it replaces (both open-sourced
    CAD)
references:
- doi: null
  arxiv: '2509.02437'
  title: 'U-ARM : Ultra low-cost general teleoperation interface for robot manipulation'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2309.13037'
  title: 'GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot
    Manipulators'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2603.20129'
  title: 'KUKAloha: A General, Low-Cost, and Shared-Control based Teleoperation Framework
    for Construction Robot Arm'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2606.19240'
  title: 'Seeing Through Occlusion: Deterministic Arm Kinematic Correction for Robot
    Teleoperation'
  year: 2026
  resolved: true
tags:
- reach
- grasp
confidence: 0.75
status: verified
restricted: false
notes: 'Directly overlaps dxl_joint, dxl_wrist, wrist and finger_root: this is the
  rule for how many of those bricks go in a chain and which axes may be reordered,
  and the human limb is already the library''s implicit reference for dxl_wrist (biology
  ''seahorse tail base, vertebrate wrist''). AKC (arXiv 2606.19240) is cited because
  it exploits the same biological fact in reverse: bone segments are constant length,
  so wrist depth plus fixed segment lengths recovers an occluded elbow by Pythagoras,
  which argues for printed links with inextensible fixed lengths rather than tunable
  ones. bio_scale_mm is a whole human upper limb, my estimate; no source gives anatomy.
  print_scale_mm is one printed two-axis wrist carrier or segment, chosen from the
  tabletop 6/7-DoF leaders; the chain as a whole is 150-400 mm of assembled bricks.'
provenance:
  query: low-cost robot arm teleoperation
  seed: s169
  source: arxiv
  worker: s169
  batch: 1
---

# Seven-axis anthropomorphic arm sequencing

Organism: Homo sapiens / Primates (shoulder-elbow-wrist joint axis arrangement).

Structure. A serial limb: several near-orthogonal axes that intersect close together at the proximal end, one hinge in the middle, and a short cross-axis pair at the far end before the hand.

Function. Gives the hand any reachable pose plus one redundant axis, so the elbow can be repositioned out of the way, or around an obstacle, without changing what the hand is doing.

Mechanism. It is the ordering and orientation of the axes, not their lengths, that makes the limb map onto another limb. U-Arm shows commercial arms follow only three standardized joint-sequencing patterns (two 6-DoF and one 7-DoF, the latter anthropomorphic and the 6-DoF ones satisfying Pieper's criterion), covering more than 95% of commercial arms with three printed leaders, and states that a fixed leader-to-follower length ratio is unnecessary as long as the axis sequence matches, because the operator watches the follower. GELLO keeps an explicit DH-derived length scale factor for comfort; U-Arm found only the proximal geometry matters, and that swapping the order of joints 5 and 6 in one config improved operator comfort since those robots use a cross-axis wrist with very short links between joints 4 and 6 and the mapping can simply be inverted in software.

Scale: organism 250 to 700 mm; proposed brick 40 to 120 mm.

FDM evidence:
- PLA links and joint carriers of the three leader configurations (two 6-DoF, one 7-DoF), PLA, U-Arm (Zou et al.) 2025, arXiv 2509.02437

Other print evidence (not FDM):
- GELLO scaled replicas of UR5, xArm7 and Franka built from 3D-printed parts at BOM under $300 each, process unstated, Wu et al. 2023, arXiv 2309.13037

References:
- U-ARM : Ultra low-cost general teleoperation interface for robot manipulation (2025), arXiv:2509.02437
- GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot Manipulators (2023), arXiv:2309.13037
- KUKAloha: A General, Low-Cost, and Shared-Control based Teleoperation Framework for Construction Robot Arm (2026), arXiv:2603.20129
- Seeing Through Occlusion: Deterministic Arm Kinematic Correction for Robot Teleoperation (2026), arXiv:2606.19240

Notes. Directly overlaps dxl_joint, dxl_wrist, wrist and finger_root: this is the rule for how many of those bricks go in a chain and which axes may be reordered, and the human limb is already the library's implicit reference for dxl_wrist (biology 'seahorse tail base, vertebrate wrist'). AKC (arXiv 2606.19240) is cited because it exploits the same biological fact in reverse: bone segments are constant length, so wrist depth plus fixed segment lengths recovers an occluded elbow by Pythagoras, which argues for printed links with inextensible fixed lengths rather than tunable ones. bio_scale_mm is a whole human upper limb, my estimate; no source gives anatomy. print_scale_mm is one printed two-axis wrist carrier or segment, chosen from the tabletop 6/7-DoF leaders; the chain as a whole is 150-400 mm of assembled bricks.
