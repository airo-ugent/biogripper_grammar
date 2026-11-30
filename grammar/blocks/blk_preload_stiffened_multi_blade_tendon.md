---
id: blk_preload_stiffened_multi_blade_tendon
name: Preload-stiffened multi-blade tendon column
organism: 'None named in the source (a tendon-driven multi-bladed continuum robot
  arm). My analogy only: a pretensioned tension-only vertebral column'
structure: Several thin parallel compliant blades joined into one continuum segment,
  with pull-only tendons routed along their faces and one line taking pure axial preload
  along the whole chain. The blade count is treated as a design parameter rather than
  a fixed choice.
function: One construction spans finger-like curling, planar steering and spatial
  steering, so the same printed segment can reach into a concave surface from different
  directions. Axial preload turns the same segment from compliant to load-bearing
  without adding a second mechanism.
mechanism: Tendons only pull, so bending comes from eccentric tension and the reachable
  set is a curve for one blade, a planar region for two and a spatial surface for
  three; the three-blade set is trilobed rather than circular precisely because actuation
  is pull-only. Blade count governs the compliance as well as the dimensionality of
  that set. Superposing an axial preload on the chain modulates its static stiffness,
  which the model reports as force-displacement response, so a wiping or scraping
  load can be carried by tightening the preload line instead of by stiffer material.
bio_scale_mm:
- 50.0
- 200.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
parameters:
- name: blade count in the segment
  min: 1
  max: 3
  unit: count
  note: source's design parameter; 1 finger-like, 2 planar, 3 spatial reachable set,
    and it governs compliance too
- name: dimensionality of reachable set
  min: 1
  max: 3
  unit: count
  note: curve / planar region / spatial surface, per blade count 1 / 2 / 3; the 3-blade
    set is trilobed, not circular
- name: axial preload, stiffness-modulation range
  min: 0
  max: 30
  unit: N
  note: proposed for a hand-held cobot brick; the abstract states stiffness modulation
    by axial preload but gives no force
- name: blade thickness
  min: 1
  max: 4
  unit: mm
  note: proposed
- name: blade length per segment
  min: 10
  max: 40
  unit: mm
  note: proposed
- name: segment aspect ratio, length to thickness
  min: 5
  max: 25
  unit: dimensionless
  note: proposed; this is what makes bending come from the blade not the joint
- name: pull-only tendon lines per blade
  min: 2
  max: 4
  unit: count
  note: proposed; 3 lines on a spatial blade plus 1 axial preload line
- name: chain shortening at full preload
  min: 0
  max: 10
  unit: '% of length'
  note: proposed design budget for the preload stroke
references:
- doi: 10.3390/robotics15100184
  arxiv: null
  title: 'A Parametric Multi-Bladed Continuum Robot Arm: Design-Family Construction
    and Locking-Free ANCF Static Modeling'
  year: 2026
  resolved: true
tags:
- stiffen
- conform
- reach
- wrap
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: preload stiffening of a tension-only chain is already blk_pretensioned_tension_only_spine_chain
  (Mammalia quadruped vertebral column, ULTRA Spine / Laika) and the segment stacking
  overlaps blk_vertebra, blk_log_spiral and the blk_route tendon family. New content
  is blade count as an explicit dial trading compliance against the dimensionality
  of the reachable set, the trilobed reachable set that pull-only actuation produces,
  and the fact that static stiffness scales with axial preload - none of which the
  spine-chain card states. WEAKNESS: I read only the abstract. It is a modelling paper
  (fully parameterized BE24 ANCF beam, strain-split method to relieve Poisson locking
  in a near-incompressible material); nothing in what I read says the arm was built
  or printed, so both evidence lists are empty and the ''near-incompressible material''
  is a modelling statement, NOT evidence of a printed filament - do not attach TPU
  to this card. Because no dimension, force or blade geometry is reported, every parameter
  except blade count and reachable-set dimensionality is my proposal, and confidence
  is limited by the absence of any fabrication evidence: a print in TPU or PETG of
  a blade column with a preload line is straightforward geometry, but nobody in this
  source has shown it. The paper is 2026 and cited_by 0.'
provenance:
  query: antagonistic tendon preload stiffness modulation printed finger
  seed: j013
  source: s2
  worker: j013
  batch: 3
---

# Preload-stiffened multi-blade tendon column

Organism: None named in the source (a tendon-driven multi-bladed continuum robot arm). My analogy only: a pretensioned tension-only vertebral column.

Structure. Several thin parallel compliant blades joined into one continuum segment, with pull-only tendons routed along their faces and one line taking pure axial preload along the whole chain. The blade count is treated as a design parameter rather than a fixed choice.

Function. One construction spans finger-like curling, planar steering and spatial steering, so the same printed segment can reach into a concave surface from different directions. Axial preload turns the same segment from compliant to load-bearing without adding a second mechanism.

Mechanism. Tendons only pull, so bending comes from eccentric tension and the reachable set is a curve for one blade, a planar region for two and a spatial surface for three; the three-blade set is trilobed rather than circular precisely because actuation is pull-only. Blade count governs the compliance as well as the dimensionality of that set. Superposing an axial preload on the chain modulates its static stiffness, which the model reports as force-displacement response, so a wiping or scraping load can be carried by tightening the preload line instead of by stiffer material.

Scale: organism 50 to 200 mm; proposed brick 60 to 150 mm.

References:
- A Parametric Multi-Bladed Continuum Robot Arm: Design-Family Construction and Locking-Free ANCF Static Modeling (2026), doi:10.3390/robotics15100184

Notes. OVERLAP: preload stiffening of a tension-only chain is already blk_pretensioned_tension_only_spine_chain (Mammalia quadruped vertebral column, ULTRA Spine / Laika) and the segment stacking overlaps blk_vertebra, blk_log_spiral and the blk_route tendon family. New content is blade count as an explicit dial trading compliance against the dimensionality of the reachable set, the trilobed reachable set that pull-only actuation produces, and the fact that static stiffness scales with axial preload - none of which the spine-chain card states. WEAKNESS: I read only the abstract. It is a modelling paper (fully parameterized BE24 ANCF beam, strain-split method to relieve Poisson locking in a near-incompressible material); nothing in what I read says the arm was built or printed, so both evidence lists are empty and the 'near-incompressible material' is a modelling statement, NOT evidence of a printed filament - do not attach TPU to this card. Because no dimension, force or blade geometry is reported, every parameter except blade count and reachable-set dimensionality is my proposal, and confidence is limited by the absence of any fabrication evidence: a print in TPU or PETG of a blade column with a preload line is straightforward geometry, but nobody in this source has shown it. The paper is 2026 and cited_by 0.
