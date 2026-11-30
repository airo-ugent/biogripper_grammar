---
id: blk_offset_tendon_nodes_on_a_vertebra
name: Offset tendon nodes on a vertebra
organism: Mammalia (vertebral processes carrying spinal muscle bands)
structure: Cable attachment points placed away from the centre of a free-floating
  vertebral body - the dorsal and ventral processes of a real vertebra - so a pair
  of them on opposite faces turns one member into a couple across the segment. The
  body is a single rigid compound of several short bars, not a pin-jointed node.
function: Lets muscles that only ever pull flex, extend and laterally bend the back,
  and simultaneously squeeze the intervening discs so the column still carries axial
  load. In the robot spine the same offsets are what make a bending pose reachable
  from cable lengths alone.
mechanism: 'Tension applied at an offset node loads a free body with a moment as well
  as a force, so the cable rotates the vertebra instead of merely translating it.
  The sources formalise exactly this: classical force-density statics fails because
  moments must exist at nodes where bars rigidly join, so they add a per-body moment
  balance (arXiv 1808.08252, eqn. 13-17) and solve the resulting tension set as a
  quadratic program. Pretensioning both members of an offset pair makes the segment
  resist bending one way while staying soft the other, giving direction-dependent
  stiffness in a chain with no joints at all.'
bio_scale_mm:
- 25.0
- 90.0
print_scale_mm:
- 20.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: node offset as fraction of body half-width
  min: 0.3
  max: 0.9
  unit: '-'
  note: Proposal. 0 gives pure axial pull with no moment; near 1 maximises moment
    per unit tension but wastes cable travel. Sources keep node positions symbolic.
- name: cable nodes per printed body
  min: 4
  max: 12
  unit: count
  note: nb = 4 in the worked planar example (arXiv 1808.08252); 3D bodies carry more.
- name: members per moment pair
  min: 2
  max: 4
  unit: count
  note: A pair on opposite faces gives a couple; my proposal, not a source count.
- name: angular spacing of paired nodes
  min: 60
  max: 180
  unit: deg
  note: 180 = pure couple. Proposal; the sources specify node coordinates, not spacings.
- name: bars compounded per rigid body
  min: 2
  max: 8
  unit: count
  note: 'The defining feature of a compound tensegrity: rigidly joined slender bars
    replacing the single pin-jointed bar of Class-1 models (arXiv 1808.08252 Sec.
    II).'
- name: vertebra anti-collision distance
  min: null
  max: null
  unit: mm
  note: One of only five tuning constants in the MPC controller (arXiv 1806.08868
    Sec. I) but its value is symbolic in the accessible text.
references:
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
- doi: null
  arxiv: '1808.08309'
  title: Trajectory Tracking Control of a Flexible Spine Robot, With and Without a
    Reference Input
  year: 2018
  resolved: true
tags:
- stiffen
- conform
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: this is the attachment-geometry half of the tension-only spine chain
  card, kept separate because a template can vary node offsets on one printed segment
  without rebuilding a whole chain. Overlaps route (tendon routing, intersegmental
  muscle bands) by adding a moment-arm node pattern to its routing channels, and return_strip
  (antagonistic pretension) in the paired-member idea. Contrasts with flexure: direction-dependent
  stiffness here comes from cable offsets, not from a material hinge. Useful for a
  finger that curls under one-sided tension yet stays soft in the reverse direction
  when wiping a concave surface. EVIDENCE GAPS: no printing stated by any source and
  no numeric geometry - the min/max on the first four parameters are my proposals
  flagged as such, and bio_scale_mm [25, 90] is my estimate for a mid-size quadruped
  vertebra with its processes.'
provenance:
  query: tensegrity spine robot
  seed: s036
  source: arxiv
  worker: s036
  batch: 1
---

# Offset tendon nodes on a vertebra

Organism: Mammalia (vertebral processes carrying spinal muscle bands).

Structure. Cable attachment points placed away from the centre of a free-floating vertebral body - the dorsal and ventral processes of a real vertebra - so a pair of them on opposite faces turns one member into a couple across the segment. The body is a single rigid compound of several short bars, not a pin-jointed node.

Function. Lets muscles that only ever pull flex, extend and laterally bend the back, and simultaneously squeeze the intervening discs so the column still carries axial load. In the robot spine the same offsets are what make a bending pose reachable from cable lengths alone.

Mechanism. Tension applied at an offset node loads a free body with a moment as well as a force, so the cable rotates the vertebra instead of merely translating it. The sources formalise exactly this: classical force-density statics fails because moments must exist at nodes where bars rigidly join, so they add a per-body moment balance (arXiv 1808.08252, eqn. 13-17) and solve the resulting tension set as a quadratic program. Pretensioning both members of an offset pair makes the segment resist bending one way while staying soft the other, giving direction-dependent stiffness in a chain with no joints at all.

Scale: organism 25 to 90 mm; proposed brick 20 to 55 mm.

References:
- Inverse Statics Optimization for Compound Tensegrity Robots (2018), arXiv:1808.08252
- Model-Predictive Control with Inverse Statics Optimization for Tensegrity Spine Robots (2018), arXiv:1806.08868
- Trajectory Tracking Control of a Flexible Spine Robot, With and Without a Reference Input (2018), arXiv:1808.08309

Notes. OVERLAP: this is the attachment-geometry half of the tension-only spine chain card, kept separate because a template can vary node offsets on one printed segment without rebuilding a whole chain. Overlaps route (tendon routing, intersegmental muscle bands) by adding a moment-arm node pattern to its routing channels, and return_strip (antagonistic pretension) in the paired-member idea. Contrasts with flexure: direction-dependent stiffness here comes from cable offsets, not from a material hinge. Useful for a finger that curls under one-sided tension yet stays soft in the reverse direction when wiping a concave surface. EVIDENCE GAPS: no printing stated by any source and no numeric geometry - the min/max on the first four parameters are my proposals flagged as such, and bio_scale_mm [25, 90] is my estimate for a mid-size quadruped vertebra with its processes.
