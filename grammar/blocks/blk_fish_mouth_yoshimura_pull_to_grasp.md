---
id: blk_fish_mouth_yoshimura_pull_to_grasp
name: Fish-mouth Yoshimura pull-to-grasp funnel
organism: Actinopterygii (ray-finned fish) mouth, abstracted into a folding funnel
structure: 'A bell/funnel-shaped body whose wall is a Yoshimura crease pattern: a
  circumferential ring of rhombic facets made of valley creases running around the
  mouth and inclined mountain creases between them, with the two lips forming the
  open rim. The facets stay rigid and only the creases bend.'
function: It turns one uniaxial pull of a line into a full opening-and-closing gripping
  motion, so a single actuator yields pinch, power grasp, simultaneous grasping of
  several objects, and scooping up from the seabed. The source validates it on soft,
  irregular and slippery marine animals (jellyfish, crabs, abalone) in flowing water.
mechanism: The pattern's kinematics map axial displacement onto circumferential diameter
  change with almost no facet stretching, so pulling along the mouth axis inflates
  or collapses the funnel. Compliance is built into the geometry (underactuated crease
  rotation), which lets the rim match an unknown object shape instead of forcing it,
  and the same wall resists water currents because the load path is faceted rather
  than membrane-like.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: grasping modes from one geometry
  min: 4
  max: 4
  unit: count
  note: pinch, power grasp, simultaneous multi-object grasp, seabed scoop (arXiv 2503.11049
    abstract)
- name: actuated degrees of freedom
  min: 1
  max: 1
  unit: count
  note: one uniaxial pulling motion drives every grasp type
- name: rhombi around the mouth ring (n)
  min: 3
  max: null
  unit: count
  note: n>=3; the n=3 closed-form case is in arXiv 2405.18558, the fish gripper abstract
    does not give its n
- name: mouth diameter
  min: 60
  max: 120
  unit: mm
  note: my proposal for a cobot fingertip scoop; the abstract reports no dimensions
- name: pull-line stroke as a fraction of deployed funnel height
  min: null
  max: null
  unit: fraction
  note: not reported in the fetched abstract
- name: wall thickness
  min: 1.6
  max: 4
  unit: mm
  note: 'my proposal: thin enough for crease rotation in TPU, thick enough to survive
    scraping loads'
references:
- doi: null
  arxiv: '2503.11049'
  title: Fish Mouth Inspired Origami Gripper for Robust Multi-Type Underwater Grasping
  year: 2025
  resolved: true
- doi: null
  arxiv: '2405.18558'
  title: '"Golden Ratio Yoshimura" for Meta-Stable and Massively Reconfigurable Deployment'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Only the abstract was available for this hit (no text_file), so organism size,
  gripper size, materials and fabrication are unknown: bio_scale_mm is an unsourced
  estimate for a small fish gape and print_scale_mm is my own brick proposal. Both
  evidence lists are empty because no fetched text states a printing process. Best
  used as a tip/finger-replacement scoop on a wrist mount, not as a pad. Overlap:
  no existing brick is a one-DOF folding wrap-funnel; the closest functional relatives
  are log_spiral (continuous backbone) and the pad_* tips (contact surface only),
  so this adds a new grasp-and-wrap entry to the library. Doubt: the underwater motivation
  (currents, low-friction objects) may not transfer to dry cleaning tasks, though
  the 1-DOF-to-multi-mode grasp mapping does. No embedded instructions found in any
  fetched text.'
provenance:
  query: Yoshimura origami robot
  seed: s195
  source: arxiv
  worker: s195
  batch: 1
---

# Fish-mouth Yoshimura pull-to-grasp funnel

Organism: Actinopterygii (ray-finned fish) mouth, abstracted into a folding funnel.

Structure. A bell/funnel-shaped body whose wall is a Yoshimura crease pattern: a circumferential ring of rhombic facets made of valley creases running around the mouth and inclined mountain creases between them, with the two lips forming the open rim. The facets stay rigid and only the creases bend.

Function. It turns one uniaxial pull of a line into a full opening-and-closing gripping motion, so a single actuator yields pinch, power grasp, simultaneous grasping of several objects, and scooping up from the seabed. The source validates it on soft, irregular and slippery marine animals (jellyfish, crabs, abalone) in flowing water.

Mechanism. The pattern's kinematics map axial displacement onto circumferential diameter change with almost no facet stretching, so pulling along the mouth axis inflates or collapses the funnel. Compliance is built into the geometry (underactuated crease rotation), which lets the rim match an unknown object shape instead of forcing it, and the same wall resists water currents because the load path is faceted rather than membrane-like.

Scale: organism 20 to 80 mm; proposed brick 60 to 120 mm.

References:
- Fish Mouth Inspired Origami Gripper for Robust Multi-Type Underwater Grasping (2025), arXiv:2503.11049
- "Golden Ratio Yoshimura" for Meta-Stable and Massively Reconfigurable Deployment (2024), arXiv:2405.18558

Notes. Only the abstract was available for this hit (no text_file), so organism size, gripper size, materials and fabrication are unknown: bio_scale_mm is an unsourced estimate for a small fish gape and print_scale_mm is my own brick proposal. Both evidence lists are empty because no fetched text states a printing process. Best used as a tip/finger-replacement scoop on a wrist mount, not as a pad. Overlap: no existing brick is a one-DOF folding wrap-funnel; the closest functional relatives are log_spiral (continuous backbone) and the pad_* tips (contact surface only), so this adds a new grasp-and-wrap entry to the library. Doubt: the underwater motivation (currents, low-friction objects) may not transfer to dry cleaning tasks, though the 1-DOF-to-multi-mode grasp mapping does. No embedded instructions found in any fetched text.
