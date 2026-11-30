---
id: blk_preferred_bending_direction_fin_ray
name: Preferred-bending-direction Fin Ray finger
organism: Actinopterygii (ray-finned fishes, fin ray physiology)
structure: Triangular soft finger bodies with harder crossbeams inside, altered from
  the symmetric Fin Ray layout so the internal beams favour one bending direction;
  built as part of a soft hand in hard and soft materials, with a motor-and-tendon
  unit that attaches in a few steps.
function: The fin bends preferentially one way while staying compliant. In the tele-operated
  assistive gripper the bias means a good wrap needs less closing force, and the hand
  held 560 g, about 40 percent more than the same hand with traditional Fin Ray fingers.
mechanism: Under an off-axis contact load the biased beams buckle easily in one direction
  and resist in the other, so the finger curves into the object rather than being
  pushed away from it. Models gave 15 percent more deformation than traditional fingers
  at the same force. The reported failure mode is out-of-plane twist and bend, which
  sets how thin a printed version can be.
bio_scale_mm:
- 15.0
- 80.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- TIHRA soft robotic hand fingers made of hard and soft materials, print process and
  materials not stated, Crooks 2016
actuation:
- tendon
- servo
- passive
parameters:
- name: finger height
  min: 60
  max: 110
  unit: mm
  note: Crooks 2016 gives no dimension; matched to the 100 mm printed wall of Velasquez
    2026
- name: number of crossbeams
  min: 1
  max: 16
  unit: count
  note: sweep range for the same finger family (Antunes 2025)
- name: crossbeam directional bias
  min: null
  max: null
  unit: null
  note: the offset of the beams is the whole mechanism; magnitude not in the abstract,
    read the full text before templating
- name: back-wall or spine thickness
  min: null
  max: null
  unit: mm
  note: my proposal to fight the reported out-of-plane twisting, not a source value
- name: held mass
  min: 560
  max: 560
  unit: g
  note: performance figure, kept so a printed template can be checked against it
references:
- doi: 10.3389/frobt.2016.00070
  arxiv: null
  title: 'Fin Ray® Effect Inspired Soft Robotic Gripper: From the RoboSoft Grand Challenge
    toward Optimization'
  year: 2016
  resolved: true
- doi: 10.5220/0013944900003982
  arxiv: null
  title: Automated Computational Workflow for the Parametric Design and Optimization
    of a 3D-Printed Fin Ray Effect Soft Robotic Finger
  year: 2025
  resolved: true
- doi: 10.1016/j.ohx.2026.e00806
  arxiv: null
  title: Fin-Ray soft gripper for object manipulation with multi-robot systems
  year: 2026
  resolved: true
tags:
- wrap
- conform
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: a directional variant of blk_fish_fin_ray_crossbeam_conforming_finger;
  nothing else in the library biases a compliant finger toward one bend direction,
  which is what makes this brick useful (a wiping finger that curls only when pushed
  one way). Abstract only, no materials named, so fdm_evidence is empty: the source
  says the gripper can be 3D printed in hard and soft materials but never says FDM
  or filament, so under the no-inference rule the print goes in other_print_evidence.
  print_scale_mm is my choice, anchored to the sibling TPU finger. The idea that a
  spine or thicker back wall cures out-of-plane twist is my inference from the reported
  weakness, not a tested fix.'
provenance:
  query: fin ray gripper servo actuated 3D printed TPU
  seed: v027
  source: s2
  worker: v027
  batch: 2
---

# Preferred-bending-direction Fin Ray finger

Organism: Actinopterygii (ray-finned fishes, fin ray physiology).

Structure. Triangular soft finger bodies with harder crossbeams inside, altered from the symmetric Fin Ray layout so the internal beams favour one bending direction; built as part of a soft hand in hard and soft materials, with a motor-and-tendon unit that attaches in a few steps.

Function. The fin bends preferentially one way while staying compliant. In the tele-operated assistive gripper the bias means a good wrap needs less closing force, and the hand held 560 g, about 40 percent more than the same hand with traditional Fin Ray fingers.

Mechanism. Under an off-axis contact load the biased beams buckle easily in one direction and resist in the other, so the finger curves into the object rather than being pushed away from it. Models gave 15 percent more deformation than traditional fingers at the same force. The reported failure mode is out-of-plane twist and bend, which sets how thin a printed version can be.

Scale: organism 15 to 80 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- TIHRA soft robotic hand fingers made of hard and soft materials, print process and materials not stated, Crooks 2016

References:
- Fin Ray® Effect Inspired Soft Robotic Gripper: From the RoboSoft Grand Challenge toward Optimization (2016), doi:10.3389/frobt.2016.00070
- Automated Computational Workflow for the Parametric Design and Optimization of a 3D-Printed Fin Ray Effect Soft Robotic Finger (2025), doi:10.5220/0013944900003982
- Fin-Ray soft gripper for object manipulation with multi-robot systems (2026), doi:10.1016/j.ohx.2026.e00806

Notes. Overlap: a directional variant of blk_fish_fin_ray_crossbeam_conforming_finger; nothing else in the library biases a compliant finger toward one bend direction, which is what makes this brick useful (a wiping finger that curls only when pushed one way). Abstract only, no materials named, so fdm_evidence is empty: the source says the gripper can be 3D printed in hard and soft materials but never says FDM or filament, so under the no-inference rule the print goes in other_print_evidence. print_scale_mm is my choice, anchored to the sibling TPU finger. The idea that a spine or thicker back wall cures out-of-plane twist is my inference from the reported weakness, not a tested fix.
