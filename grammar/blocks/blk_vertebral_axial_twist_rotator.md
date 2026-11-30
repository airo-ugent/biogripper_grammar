---
id: blk_vertebral_axial_twist_rotator
name: Vertebral axial twist rotator
organism: Mammalia (quadruped trunk rotation; Laika spine)
structure: 'One vertebra part-way along a cable-suspended chain that is a bearing-carrying
  body: an inner hub free to spin about the column axis while its outer shell stays
  keyed to the neighbours, with the tension net passing over it. Laika places this
  actuated rotating vertebra at the centre of its spine.'
function: Adds rotation about the body long axis to a chain that otherwise only bends,
  so a quadruped can lay a foot on sloped or stepped ground. In the hardware shown,
  bending and rotation combinations lift each of the four feet in turn for balance
  and as a gait precursor.
mechanism: 'Bending stays entirely in the cable lengths, and twist comes from one
  dedicated driven hub, so the two are decoupled controls on the same body. Because
  the same tension net also sets the chain''s pretension, twist and stiffness can
  be held independently: raise pretension to freeze a rotated shape and lower it to
  let the segment wind free. A printed version needs the net to carry axial force
  but little torque across the spinning interface, which the sources do not specify,
  so that routing is my engineering proposal, not their design.'
bio_scale_mm:
- 60.0
- 220.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: rotator position along chain
  min: 0.5
  max: 0.5
  unit: fraction of chain length
  note: Laika's rotating vertebra is at the centre of the spine (arXiv 1804.06527
    abstract).
- name: twist range
  min: null
  max: null
  unit: deg
  note: Demonstrated in hardware as a movement primitive, but no angle is given in
    the abstract or the readable text.
- name: cables passing the rotator
  min: 4
  max: 8
  unit: count
  note: Proposal from the 4-cable planar model (arXiv 1808.08309) scaled to 3D; sources
    give no routing count.
- name: segments in driven chain
  min: 1
  max: 4
  unit: count
  note: 1 moving vertebra in the reduced 2D model, 3 in the 3D model, 4 including
    the anchor (arXiv 1806.08868, 1808.08309).
- name: hub bore to body diameter
  min: null
  max: null
  unit: '-'
  note: Unconstrained by the sources; must leave room for the actuator that the papers
    flag as a significant hardware challenge.
references:
- doi: null
  arxiv: '1804.06527'
  title: Design, Simulation, and Testing of a Flexible Actuated Spine for Quadruped
    Robots
  year: 2018
  resolved: true
- doi: null
  arxiv: '1808.08252'
  title: Inverse Statics Optimization for Compound Tensegrity Robots
  year: 2018
  resolved: true
- doi: null
  arxiv: '1806.08868'
  title: Model-Predictive Control with Inverse Statics Optimization for Tensegrity
    Spine Robots
  year: 2018
  resolved: true
tags:
- stiffen
- reach
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: a cable-suspended alternative to dxl_wrist and to wrist (seahorse
  tail base). It differs in that the axial load path stays entirely in the tension
  net, so the rotating hub carries no compression, which is why it can be printed
  as a two-part snap-in sleeve rather than a loaded bearing. Combines with the tension-only
  spine chain card as its end-of-chain module for a cleaning tool that must yaw onto
  a curved surface. EVIDENCE GAPS: only the abstract of arXiv 1804.06527 was available
  (no text file), so the rotator is described by one sentence about twisting; no printing
  process, material, bearing, torque or dimension appears anywhere in what I read.
  The torque-isolated cable routing in mechanism sentence 3 is my proposal and is
  labelled as such. bio_scale_mm [60, 220] is my estimate for the rotating trunk section
  of a dog-sized quadruped.'
provenance:
  query: tensegrity spine robot
  seed: s036
  source: arxiv
  worker: s036
  batch: 1
---

# Vertebral axial twist rotator

Organism: Mammalia (quadruped trunk rotation; Laika spine).

Structure. One vertebra part-way along a cable-suspended chain that is a bearing-carrying body: an inner hub free to spin about the column axis while its outer shell stays keyed to the neighbours, with the tension net passing over it. Laika places this actuated rotating vertebra at the centre of its spine.

Function. Adds rotation about the body long axis to a chain that otherwise only bends, so a quadruped can lay a foot on sloped or stepped ground. In the hardware shown, bending and rotation combinations lift each of the four feet in turn for balance and as a gait precursor.

Mechanism. Bending stays entirely in the cable lengths, and twist comes from one dedicated driven hub, so the two are decoupled controls on the same body. Because the same tension net also sets the chain's pretension, twist and stiffness can be held independently: raise pretension to freeze a rotated shape and lower it to let the segment wind free. A printed version needs the net to carry axial force but little torque across the spinning interface, which the sources do not specify, so that routing is my engineering proposal, not their design.

Scale: organism 60 to 220 mm; proposed brick 40 to 90 mm.

References:
- Design, Simulation, and Testing of a Flexible Actuated Spine for Quadruped Robots (2018), arXiv:1804.06527
- Inverse Statics Optimization for Compound Tensegrity Robots (2018), arXiv:1808.08252
- Model-Predictive Control with Inverse Statics Optimization for Tensegrity Spine Robots (2018), arXiv:1806.08868

Notes. OVERLAP: a cable-suspended alternative to dxl_wrist and to wrist (seahorse tail base). It differs in that the axial load path stays entirely in the tension net, so the rotating hub carries no compression, which is why it can be printed as a two-part snap-in sleeve rather than a loaded bearing. Combines with the tension-only spine chain card as its end-of-chain module for a cleaning tool that must yaw onto a curved surface. EVIDENCE GAPS: only the abstract of arXiv 1804.06527 was available (no text file), so the rotator is described by one sentence about twisting; no printing process, material, bearing, torque or dimension appears anywhere in what I read. The torque-isolated cable routing in mechanism sentence 3 is my proposal and is labelled as such. bio_scale_mm [60, 220] is my estimate for the rotating trunk section of a dog-sized quadruped.
