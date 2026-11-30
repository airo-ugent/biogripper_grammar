---
id: blk_intertendinous_coupling_of_finger
name: Intertendinous coupling of finger synergies
organism: Homo sapiens (human hand)
structure: 'The hand has 19 articulations, 31 muscles and more than 25 degrees of
  freedom, and a single muscle does not connect a single articulation: multi-tendon
  muscles bridge several joints and adjacent fingers'' tendons are interconnected.'
function: Digits do not move in isolation even when a task nominally requires one,
  so a small number of motor commands generate the correlated joint patterns behind
  power and precision grasps over a wide range of object sizes and shapes.
mechanism: Connective links share one actuator's excursion across neighbouring joints,
  so joint angles correlate and the whole movement space collapses onto a few principal
  components. Coupling strength differs between task families while the routing topology
  stays fixed, which is what lets one muscle set cover a 33-grasp taxonomy; printed
  as an underactuated group, a single tendon with side links into the adjacent finger's
  routing reproduces that size-insensitive closure.
bio_scale_mm:
- 60.0
- 100.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: joints_per_tendon
  min: 2
  max: 3
  unit: null
  note: 'multi-articular routing: one tendon spanning MCP, PIP and DIP equivalents'
- name: digits_coupled
  min: 2
  max: 4
  unit: null
  note: adjacent fingers cross-linked by the connective element
- name: crosslink_spacing_mm
  min: 6.0
  max: 20.0
  unit: mm
  note: design range; no anatomical dimension is reported in the source
- name: crosslink_stiffness_ratio
  min: 0.2
  max: 1.0
  unit: null
  note: link stiffness relative to the main tendon; sets how much excursion is shared;
    design value
- name: synergy_count
  min: 2
  max: 5
  unit: null
  note: the source states a small number of principal components account for most
    variance in 16 joint-angle channels; the count is not in the text available to
    me
references:
- doi: 10.1371/journal.pone.0146193
  arxiv: null
  title: Biomechanical Characteristics of Hand Coordination in Grasping Activities
    of Daily Living
  year: 2016
  resolved: true
tags:
- grasp
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'Evidence is kinematic only (CyberGlove, 30 right-handed subjects, 33 Feix
  grasp types, PCA plus correlation clustering); the anatomical connective architecture
  is argued from literature, not measured, and nothing was printed. Seed s006 of this
  batch (underactuated tendon finger, arXiv) should reach the robotic version with
  print evidence, so expect a merge there and a possible demotion of this card. Value
  as it stands: the DOF-collapse numbers (19 joints, 31 muscles, over 25 DOF) and
  the claim that routing topology rather than controller count gives a broad grasp
  set - candidate source card for bricks route and return_strip. confidence 0.60:
  the cross-linked tendon group is printable in TPU/PETG, but no source here shows
  a printed version of this specific coupling element. bio_scale_mm 60-100 mm is my
  estimate of the digit chain the coupling works on; no size is reported, and print_scale_mm
  8-30 mm is the coupling block itself. The paper frames the architecture as ''the
  proper design by the Creator''; that is rhetoric, not a usable claim, and carries
  no instruction.'
provenance:
  query: prehensile tail biomechanics grasping
  seed: s001
  source: openalex
  worker: s001
  batch: 1
---

# Intertendinous coupling of finger synergies

Organism: Homo sapiens (human hand).

Structure. The hand has 19 articulations, 31 muscles and more than 25 degrees of freedom, and a single muscle does not connect a single articulation: multi-tendon muscles bridge several joints and adjacent fingers' tendons are interconnected.

Function. Digits do not move in isolation even when a task nominally requires one, so a small number of motor commands generate the correlated joint patterns behind power and precision grasps over a wide range of object sizes and shapes.

Mechanism. Connective links share one actuator's excursion across neighbouring joints, so joint angles correlate and the whole movement space collapses onto a few principal components. Coupling strength differs between task families while the routing topology stays fixed, which is what lets one muscle set cover a 33-grasp taxonomy; printed as an underactuated group, a single tendon with side links into the adjacent finger's routing reproduces that size-insensitive closure.

Scale: organism 60 to 100 mm; proposed brick 8 to 30 mm.

References:
- Biomechanical Characteristics of Hand Coordination in Grasping Activities of Daily Living (2016), doi:10.1371/journal.pone.0146193

Notes. Evidence is kinematic only (CyberGlove, 30 right-handed subjects, 33 Feix grasp types, PCA plus correlation clustering); the anatomical connective architecture is argued from literature, not measured, and nothing was printed. Seed s006 of this batch (underactuated tendon finger, arXiv) should reach the robotic version with print evidence, so expect a merge there and a possible demotion of this card. Value as it stands: the DOF-collapse numbers (19 joints, 31 muscles, over 25 DOF) and the claim that routing topology rather than controller count gives a broad grasp set - candidate source card for bricks route and return_strip. confidence 0.60: the cross-linked tendon group is printable in TPU/PETG, but no source here shows a printed version of this specific coupling element. bio_scale_mm 60-100 mm is my estimate of the digit chain the coupling works on; no size is reported, and print_scale_mm 8-30 mm is the coupling block itself. The paper frames the architecture as 'the proper design by the Creator'; that is rhetoric, not a usable claim, and carries no instruction.
