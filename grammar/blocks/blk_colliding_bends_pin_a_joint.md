---
id: blk_colliding_bends_pin_a_joint
name: Colliding bends pin a joint
organism: Octopus (O. vulgaris, O. rubescens) arms
structure: 'Two bend fronts travelling toward each other along one continuous muscle
  hydrostat, leaving a short straight stretch between them: the kinematic joint seen
  in planar fetching, where the arm works as two stiff legs hinged at a chosen point.'
function: It turns a travelling wave into a held, stationary fold, so the animal can
  lever against an object or enclose it with an elbow placed exactly where it is wanted
  while the rest of the arm stays soft.
mechanism: Two waves of longitudinal contraction arriving from opposite directions
  cancel as travelling motion, but their strains add into a fixed curvature. The fold
  persists only while activation persists, and releasing either wave erases the joint.
  Nothing in the structure localises the crease, so its position along the arm is
  commanded rather than built in, which is how Tekinalp 2023 read EMG-style activation
  templates (travelling and colliding waves) in fetching arms.
bio_scale_mm:
- 24.0
- 200.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: colliding wave fronts per joint
  min: 2
  max: 2
  unit: count
  note: Two travelling bends meeting; stated in the muscle-activation-template account
    of joint formation.
- name: arm regions where bending dominates
  min: 2
  max: 3
  unit: arm thirds (medial, distal)
  note: 'Lane Kennedy 2020: 5489 of 7775 medial and distal deformations are bends,
    while the proximal third prefers shortening and elongation, so place the fold
    distal of mid-length.'
- name: bend directions available
  min: 4
  max: 4
  unit: count
  note: Oral, aboral, inward, outward; all four observed in every arm and region.
- name: oral-bend share of all bends
  min: 12
  max: 12
  unit: percent
  note: 1347 of 11074 bends. Bending toward the sucker face is the rare case, so a
    printed finger should default to the other three directions.
- name: fold position along the element
  min: null
  max: null
  unit: fraction of length
  note: No numerical fold position in the sources read; the point is that it is selectable
    rather than fixed.
- name: held fold angle
  min: null
  max: null
  unit: deg
  note: Not quantified; Lane Kennedy 2020 state their video method could not measure
    bending angles.
- name: tendon pre-tension margin against slack in compression
  min: null
  max: null
  unit: N
  note: 'Not an octopus source: Yeshmukhametov 2019 documents the failure mode (a
    wire loses tension while pushing) and a passive sliding-disc pre-tension fix,
    which a two-wave tendon finger needs badly.'
references:
- doi: 10.48550/arxiv.2304.08413
  arxiv: null
  title: Topology, dynamics, and control of an octopus-analog muscular hydrostat
  year: 2023
  resolved: true
- doi: 10.1038/s41598-020-77873-7
  arxiv: null
  title: Octopus arms exhibit exceptional flexibility
  year: 2020
  resolved: true
- doi: 10.1038/s44182-025-00066-9
  arxiv: null
  title: Underwater soft arm grasping with simplified control using octopus-inspired
    bending propagation
  year: 2026
  resolved: true
- doi: 10.3390/robotics8030051
  arxiv: null
  title: 'A Novel Discrete Wire-Driven Continuum Robot Arm with Passive Sliding Disc:
    Design, Kinematics and Passive Tension Control'
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- lock
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: sits against the flexure brick, which is a fixed hinge at a fixed
  place; the value here is a hinge whose position is commanded, so the brick is a
  uniform compliant segment with evenly spaced tendon channels. Weak overlap with
  the lock family (ratchet from blk_bird_tendon_lock, intervertebral from blk_brittle_star_lock):
  those hold passively by geometry, this one holds only while actuated, so pair it
  with return_strip or with jamming_string (blk_beaded_string) if the fold must survive
  power loss. Yeshmukhametov 2019 is engineering, not biology, and is cited for the
  tendon-slack problem only; do not read its disc as a bio-block. Print scale: one
  40 mm two-channel segment, sized so two of them plus tip hardware stay inside a
  70 mm envelope; the biological figure of a 200 mm arm with a fold is one order too
  large for a gripper finger. Doubt: the wave-collision account is second-hand in
  these texts (Tekinalp summarising earlier EMG studies) and no source measures fold
  angle, which is why two parameters are null.'
provenance:
  query: octopus arm bending wrapping kinematics
  seed: s002
  source: openalex
  worker: s002
  batch: 1
---

# Colliding bends pin a joint

Organism: Octopus (O. vulgaris, O. rubescens) arms.

Structure. Two bend fronts travelling toward each other along one continuous muscle hydrostat, leaving a short straight stretch between them: the kinematic joint seen in planar fetching, where the arm works as two stiff legs hinged at a chosen point.

Function. It turns a travelling wave into a held, stationary fold, so the animal can lever against an object or enclose it with an elbow placed exactly where it is wanted while the rest of the arm stays soft.

Mechanism. Two waves of longitudinal contraction arriving from opposite directions cancel as travelling motion, but their strains add into a fixed curvature. The fold persists only while activation persists, and releasing either wave erases the joint. Nothing in the structure localises the crease, so its position along the arm is commanded rather than built in, which is how Tekinalp 2023 read EMG-style activation templates (travelling and colliding waves) in fetching arms.

Scale: organism 24 to 200 mm; proposed brick 30 to 70 mm.

References:
- Topology, dynamics, and control of an octopus-analog muscular hydrostat (2023), doi:10.48550/arxiv.2304.08413
- Octopus arms exhibit exceptional flexibility (2020), doi:10.1038/s41598-020-77873-7
- Underwater soft arm grasping with simplified control using octopus-inspired bending propagation (2026), doi:10.1038/s44182-025-00066-9
- A Novel Discrete Wire-Driven Continuum Robot Arm with Passive Sliding Disc: Design, Kinematics and Passive Tension Control (2019), doi:10.3390/robotics8030051

Notes. OVERLAP: sits against the flexure brick, which is a fixed hinge at a fixed place; the value here is a hinge whose position is commanded, so the brick is a uniform compliant segment with evenly spaced tendon channels. Weak overlap with the lock family (ratchet from blk_bird_tendon_lock, intervertebral from blk_brittle_star_lock): those hold passively by geometry, this one holds only while actuated, so pair it with return_strip or with jamming_string (blk_beaded_string) if the fold must survive power loss. Yeshmukhametov 2019 is engineering, not biology, and is cited for the tendon-slack problem only; do not read its disc as a bio-block. Print scale: one 40 mm two-channel segment, sized so two of them plus tip hardware stay inside a 70 mm envelope; the biological figure of a 200 mm arm with a fold is one order too large for a gripper finger. Doubt: the wave-collision account is second-hand in these texts (Tekinalp summarising earlier EMG studies) and no source measures fold angle, which is why two parameters are null.
