---
id: blk_thumb_saddle_cmc_opposition_joint
name: Thumb saddle CMC opposition joint
organism: Homo sapiens (primate thumb ray base)
structure: At the base of the thumb a saddle-shaped trapeziometacarpal joint joins
  the first metacarpal to the wrist, with concave and convex curvatures crossed so
  the ray can swing across the palm and roll about its own long axis. Robot hands
  rebuild the same thing as a thumb root module that reorients the whole ray, not
  just its tip.
function: It puts the thumb pulp opposite the fingertips, which is what makes precision
  grasps, keying tools and twisting a cap possible. In a gripper it is how a thumb
  brick reaches into the workspace of the other fingers.
mechanism: 'Two crossed axes plus axial rotation of the metacarpal itself: small gains
  in roll multiply into large gains in thumb-to-finger contact volume. Cheap hands
  buy it with a dedicated actuator at the ray root - Bauer et al. route two extra
  tendons to thumb adduction/abduction on top of one flexor per finger, RAPID Hand
  proposes an omnidirectional thumb actuation mechanism with an optimised motor layout,
  and DexLink Hand claims biomimetic thumb features for human-like reconfiguration
  and opposition (reporting the maximum Kapandji score). Because the CMC sits well
  away from the fingers, the module prints naturally as a separate ray fastened to
  the palm, which is how Bauer builds the thumb.'
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- Thumb printed as a separate ray and mounted on the hand with four small screws,
  multi-material FDM (Chinchilla 75A and Cheetah 95A TPU, PETG), Bauer 2021
other_print_evidence:
- Omnidirectional thumb actuation mechanism with 3D-printed parts and custom gears
  in a 20-DoA hand, process unstated, Wan 2025
- Tri-finger hand with modular 3D-printed fingers and independent joint motors, process
  unstated, Dong 2025
actuation:
- servo
- tendon
parameters:
- name: extra thumb DoFs beyond flexion
  min: 2
  max: 2
  unit: count
  note: Bauer 2021 gives the thumb two additional tendons for adduction/abduction
- name: tendons in the whole hand
  min: 7
  max: 7
  unit: count
  note: four finger flexors plus three thumb tendons; the lower bound on channels
    a tendon-driven thumb brick needs
- name: separate-ray-to-palm fasteners
  min: 4
  max: 4
  unit: count
  note: screws joining the separately printed thumb ray to the palm (Bauer 2021);
    the same ray-to-hub interface a brick standard should carry
- name: thumb actuation DoFs
  min: null
  max: null
  unit: null
  note: RAPID Hand describes an omnidirectional thumb mechanism but the accessible
    text does not state its DoF count
- name: opposition acceptance test
  min: null
  max: null
  unit: null
  note: DexLink 2026 reports the maximum Kapandji score (thumb-to-finger counting
    test) without publishing geometry; usable as a binary acceptance test for a printed
    thumb brick
references:
- doi: null
  arxiv: '2111.01869'
  title: Towards Very Low-Cost Iterative Prototyping for Fully Printable Dexterous
    Soft Robotic Hands
  year: 2021
  resolved: true
- doi: null
  arxiv: '2510.16931'
  title: 'RAPID Hand Prototype: Design of an Affordable, Fully-Actuated Biomimetic
    Hand for Dexterous Teleoperation'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2606.17418'
  title: 'DexLink Hand: A Compact, Affordable, 16-DOF Linkage-Driven Hand with Human-Like
    Dexterity'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2309.06440'
  title: 'LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning'
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- reach
confidence: 0.6
status: merged
restricted: false
notes: 'Overlap: pairs with bricks dxl_joint (single-axis) and finger_root; the library
  has no ray-root/opposition brick, and finger_root is a fixed mount with no biology.
  Anatomy is my own framing - the sources supply only the robotic analogue and the
  anthropomorphism claim, so bio_scale_mm [20, 45] is an estimate, not a reported
  measurement. print_scale_mm follows the same human-scale convention as card 1. Cheapest
  comparison between printed thumb variants is opposable volume per mm^3 (Shaw 2023
  Table II), computable in CAD before printing. Confidence is mid: the printed evidence
  for a two-axis thumb is FDM-solid in Bauer 2021, but the servo-driven versions (Wan,
  Dong) are abstract-only.'
provenance:
  query: low-cost dexterous hand
  seed: s162
  source: arxiv
  worker: s162
  batch: 1
---

# Thumb saddle CMC opposition joint

Organism: Homo sapiens (primate thumb ray base).

Structure. At the base of the thumb a saddle-shaped trapeziometacarpal joint joins the first metacarpal to the wrist, with concave and convex curvatures crossed so the ray can swing across the palm and roll about its own long axis. Robot hands rebuild the same thing as a thumb root module that reorients the whole ray, not just its tip.

Function. It puts the thumb pulp opposite the fingertips, which is what makes precision grasps, keying tools and twisting a cap possible. In a gripper it is how a thumb brick reaches into the workspace of the other fingers.

Mechanism. Two crossed axes plus axial rotation of the metacarpal itself: small gains in roll multiply into large gains in thumb-to-finger contact volume. Cheap hands buy it with a dedicated actuator at the ray root - Bauer et al. route two extra tendons to thumb adduction/abduction on top of one flexor per finger, RAPID Hand proposes an omnidirectional thumb actuation mechanism with an optimised motor layout, and DexLink Hand claims biomimetic thumb features for human-like reconfiguration and opposition (reporting the maximum Kapandji score). Because the CMC sits well away from the fingers, the module prints naturally as a separate ray fastened to the palm, which is how Bauer builds the thumb.

Scale: organism 20 to 45 mm; proposed brick 30 to 60 mm.

FDM evidence:
- Thumb printed as a separate ray and mounted on the hand with four small screws, multi-material FDM (Chinchilla 75A and Cheetah 95A TPU, PETG), Bauer 2021

Other print evidence (not FDM):
- Omnidirectional thumb actuation mechanism with 3D-printed parts and custom gears in a 20-DoA hand, process unstated, Wan 2025
- Tri-finger hand with modular 3D-printed fingers and independent joint motors, process unstated, Dong 2025

References:
- Towards Very Low-Cost Iterative Prototyping for Fully Printable Dexterous Soft Robotic Hands (2021), arXiv:2111.01869
- RAPID Hand Prototype: Design of an Affordable, Fully-Actuated Biomimetic Hand for Dexterous Teleoperation (2025), arXiv:2510.16931
- DexLink Hand: A Compact, Affordable, 16-DOF Linkage-Driven Hand with Human-Like Dexterity (2026), arXiv:2606.17418
- LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning (2023), arXiv:2309.06440

Notes. Overlap: pairs with bricks dxl_joint (single-axis) and finger_root; the library has no ray-root/opposition brick, and finger_root is a fixed mount with no biology. Anatomy is my own framing - the sources supply only the robotic analogue and the anthropomorphism claim, so bio_scale_mm [20, 45] is an estimate, not a reported measurement. print_scale_mm follows the same human-scale convention as card 1. Cheapest comparison between printed thumb variants is opposable volume per mm^3 (Shaw 2023 Table II), computable in CAD before printing. Confidence is mid: the printed evidence for a two-axis thumb is FDM-solid in Bauer 2021, but the servo-driven versions (Wan, Dong) are abstract-only.
