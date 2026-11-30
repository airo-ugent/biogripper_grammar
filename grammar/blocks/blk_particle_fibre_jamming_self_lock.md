---
id: blk_particle_fibre_jamming_self_lock
name: Particle-fibre jamming self-lock
organism: Homo sapiens (human hand), cited by Zhao et al. 2019 as the inspiration
  for continuous finger-stiffness change
structure: The biological reference in the source is the human hand, whose fingers
  change stiffness continuously rather than switching between fixed states while grasping
  masses that differ. The engineered analogue is a soft continuum body whose interior
  packs spherical particles together with fibres, the two media mixed in one body.
function: Lets one hand/grasper conform to an unknown shape on approach and then carry
  the load without re-planning, so objects of very different mass and geometry are
  held by the same appendage. In the robot version the same body both bends and locks.
mechanism: The particles give fluidity when loose and rigidity when pressed together,
  while the fibres add inter-fibre friction, low elasticity and high toughness, so
  the locked state carries far more than particles alone. Once jammed the bent body
  self-locks, with a self-locking deflection of about 0.17 rad under external force.
  Measured stiffness reached 1223.58 N/m and the unjammed body bent up to 108 degrees;
  a granular-plus-layer variant of the same idea reports a 6.25x end-stiffness rise
  on evacuation.
bio_scale_mm:
- 45.0
- 110.0
print_scale_mm:
- 80.0
- 160.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- pneumatic
- passive
parameters:
- name: self-locking deflection angle
  min: 0.17
  max: 0.17
  unit: rad
  note: bent state that locks under external force (Zhao 2019, model + experiment)
- name: locked-state stiffness
  min: 1223.58
  max: 1223.58
  unit: N/m
  note: prototype ceiling set by available materials, not by the jamming model
- name: free-state maximum bending angle
  min: 108
  max: 108
  unit: deg
  note: adaptability experiment, unjammed
- name: stiffness contrast (unjammed to jammed)
  min: 6.25
  max: 6.25
  unit: x
  note: from the granular-plus-layer hybrid, Wei 2023
- name: single-finger maximum load
  min: 4.96
  max: 4.96
  unit: N
  note: Wei 2023, vacuumed
- name: gripper maximum load
  min: 12.47
  max: 12.47
  unit: N
  note: Wei 2023
- name: fibre fraction in granular fill
  min: null
  max: null
  unit: '%'
  note: not reported; the template must sweep it, it is the whole point of adding
    fibre to granules
- name: particle diameter
  min: null
  max: null
  unit: mm
  note: 'not reported; printable surrogate: chopped FDM filament or printed granules'
references:
- doi: 10.1088/1748-3190/ab3d1b
  arxiv: null
  title: A soft continuum robot, with a large variable-stiffness range, based on jamming
  year: 2019
  resolved: true
- doi: 10.23919/ccc58697.2023.10240386
  arxiv: null
  title: Design and Experiment of Soft Grasping Robot with Variable Stiffness Based
    on Jamming Principles of Layer and Particle
  year: 2023
  resolved: true
tags:
- stiffen
- lock
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: no existing brick mixes granular and fibrous jamming; the closest
  are jamming_string (beads on a tendon) and the lock-family bricks ratchet/intervertebral.
  Its real contribution is the self-locking state, i.e. holding a bent shape without
  continuous pumping, which is what a sustained wiping or scraping press needs. SCALING:
  bio_scale_mm is a human finger (proximal phalanx to whole finger) and is NOT reported
  by the source, which gives no anatomical dimension; print_scale_mm is chosen as
  a cobot finger long enough to wrap a 60-120 mm cleaning target while still housing
  a granular cavity. DOUBTS: neither abstract states the fabrication process, so both
  evidence lists are empty; 10.1088/1748-3190/ab3d1b does not state how jamming is
  applied (vacuum inferred from field convention and from the paired hybrid study)
  and has no open-access full text in this batch, so the fibre content, particle size
  and chamber are unreported; the claim that theoretical stiffness ''can be increased
  infinitely'' is model talk, not a design target. INSTRUCTIONS IN TEXT: none - abstract
  only.'
provenance:
  query: fibre jamming variable stiffness finger
  seed: s034
  source: s2
  worker: s034
  batch: 1
---

# Particle-fibre jamming self-lock

Organism: Homo sapiens (human hand), cited by Zhao et al. 2019 as the inspiration for continuous finger-stiffness change.

Structure. The biological reference in the source is the human hand, whose fingers change stiffness continuously rather than switching between fixed states while grasping masses that differ. The engineered analogue is a soft continuum body whose interior packs spherical particles together with fibres, the two media mixed in one body.

Function. Lets one hand/grasper conform to an unknown shape on approach and then carry the load without re-planning, so objects of very different mass and geometry are held by the same appendage. In the robot version the same body both bends and locks.

Mechanism. The particles give fluidity when loose and rigidity when pressed together, while the fibres add inter-fibre friction, low elasticity and high toughness, so the locked state carries far more than particles alone. Once jammed the bent body self-locks, with a self-locking deflection of about 0.17 rad under external force. Measured stiffness reached 1223.58 N/m and the unjammed body bent up to 108 degrees; a granular-plus-layer variant of the same idea reports a 6.25x end-stiffness rise on evacuation.

Scale: organism 45 to 110 mm; proposed brick 80 to 160 mm.

References:
- A soft continuum robot, with a large variable-stiffness range, based on jamming (2019), doi:10.1088/1748-3190/ab3d1b
- Design and Experiment of Soft Grasping Robot with Variable Stiffness Based on Jamming Principles of Layer and Particle (2023), doi:10.23919/ccc58697.2023.10240386

Notes. OVERLAP: no existing brick mixes granular and fibrous jamming; the closest are jamming_string (beads on a tendon) and the lock-family bricks ratchet/intervertebral. Its real contribution is the self-locking state, i.e. holding a bent shape without continuous pumping, which is what a sustained wiping or scraping press needs. SCALING: bio_scale_mm is a human finger (proximal phalanx to whole finger) and is NOT reported by the source, which gives no anatomical dimension; print_scale_mm is chosen as a cobot finger long enough to wrap a 60-120 mm cleaning target while still housing a granular cavity. DOUBTS: neither abstract states the fabrication process, so both evidence lists are empty; 10.1088/1748-3190/ab3d1b does not state how jamming is applied (vacuum inferred from field convention and from the paired hybrid study) and has no open-access full text in this batch, so the fibre content, particle size and chamber are unreported; the claim that theoretical stiffness 'can be increased infinitely' is model talk, not a design target. INSTRUCTIONS IN TEXT: none - abstract only.
