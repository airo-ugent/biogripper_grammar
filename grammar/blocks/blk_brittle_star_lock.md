---
id: blk_brittle_star_lock
name: Brittle-star intervertebral boss-and-recess lock
organism: Ophiuroidea (brittle stars)
structure: A protrusion on one arm vertebra seats in a matching recess on the next
  as the arm curls, next to the main articulation.
function: Keeps the joints aligned in the bending plane during curling while leaving
  some out-of-plane freedom.
mechanism: Interlocking boss and recess engage only beyond a set rotation, adding
  in-plane shear and torsion stiffness without a full-width hinge; chamfers guide
  the engagement.
bio_scale_mm:
- 0.2
- 3.0
print_scale_mm:
- 3.0
- 20.0
fdm_evidence:
- Nijs P5 (2026), half-round lock on the palmar notch flanks of the monolithic TPU
  95A proximal section, one notch flank a 45 deg chamfer, the other rounded (thesis
  fig. 46C; assets/nijs/p5/finger/stl/assembly V4.stl)
other_print_evidence:
- 'Tomholt et al. 2020: additively manufactured brittle-star vertebra models used
  to study arm kinematics; process not checked here'
actuation:
- passive
- tendon
parameters:
- name: boss_r_mm
  min: 3.0
  max: 8.0
  unit: mm
  note: P5 drawing shows R6.5 and R6.2 features
- name: chamfer_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: P5 enlarged chamfers
- name: engage_deg
  min: 5
  max: 20
  unit: deg
  note: rotation at which the lock seats; fig. 46 labels about -14 and 11 deg
references:
- doi: 10.1016/j.jsb.2020.107481
  arxiv: null
  title: 'The structural origins of brittle star arm kinematics: An integrated tomographic,
    additive manufacturing, and parametric modeling-based approach'
  year: 2020
  resolved: true
tags:
- lock
- grasp
- wrap
confidence: 0.75
status: promoted
restricted: false
notes: 'Cited by brick intervertebral. Design source: Nijs, S. (2026), Design and
  prototyping of a bio-inspired soft gripper that translates brittle star morphology
  into a versatile, gentle, and adaptive grasping mechanism for handling fragile and
  irregular objects, MSc thesis, Ghent University (unpublished), pp. 60-61 and fig.
  46C, which cites Tomholt et al. for the biology. Measured only qualitatively in
  the thesis (p. 67).'
provenance:
  query: Nijs thesis brief section 2B; brittle star arm kinematics vertebra interlocking
  seed: s000
  source: curator
  worker: curator
  batch: 0
---

# Brittle-star intervertebral boss-and-recess lock

Organism: Ophiuroidea (brittle stars).

Structure. A protrusion on one arm vertebra seats in a matching recess on the next as the arm curls, next to the main articulation.

Function. Keeps the joints aligned in the bending plane during curling while leaving some out-of-plane freedom.

Mechanism. Interlocking boss and recess engage only beyond a set rotation, adding in-plane shear and torsion stiffness without a full-width hinge; chamfers guide the engagement.

Scale: organism 0.2 to 3 mm; proposed brick 3 to 20 mm.

FDM evidence:
- Nijs P5 (2026), half-round lock on the palmar notch flanks of the monolithic TPU 95A proximal section, one notch flank a 45 deg chamfer, the other rounded (thesis fig. 46C; assets/nijs/p5/finger/stl/assembly V4.stl)

Other print evidence (not FDM):
- Tomholt et al. 2020: additively manufactured brittle-star vertebra models used to study arm kinematics; process not checked here

References:
- The structural origins of brittle star arm kinematics: An integrated tomographic, additive manufacturing, and parametric modeling-based approach (2020), doi:10.1016/j.jsb.2020.107481

Notes. Cited by brick intervertebral. Design source: Nijs, S. (2026), Design and prototyping of a bio-inspired soft gripper that translates brittle star morphology into a versatile, gentle, and adaptive grasping mechanism for handling fragile and irregular objects, MSc thesis, Ghent University (unpublished), pp. 60-61 and fig. 46C, which cites Tomholt et al. for the biology. Measured only qualitatively in the thesis (p. 67).
