---
id: blk_vortex_ring_tip_for_breathable_fabric
name: Vortex ring tip for breathable fabric
organism: None (fluidic engineering device; the source names no biological model)
structure: A flat non-contact nozzle with a tangential swirl chamber set at an inclination
  angle, an upper chamber of chosen height ratio, and a central flow deflector around
  12 mm across, held at a small standoff gap above a breathable garment piece.
function: Lifts and moves flexible, porous fabric pieces that porous-jaw vacuum cups
  cannot hold, because the air simply leaks through the weave and no contact is made
  with the surface.
mechanism: The tangential inlet spins a vortex whose low-pressure core, combined with
  a controlled outflow, presses the fabric onto the face and lifts it. Suction force
  rises with inlet flow rate and is non-monotonic in gap height, so there is a standoff
  optimum rather than a 'closer is better' rule. Optimised geometry was a 60 degree
  swirl chamber inclination, an upper chamber height ratio of 0.500 and a 12 mm flow
  deflector, and fabric air permeability turned out to be the dominant factor in grasping
  performance while thickness and grammage had limited influence.
bio_scale_mm:
- 12.0
- 25.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- vacuum
parameters:
- name: swirl chamber inclination angle
  min: 60
  max: 60
  unit: deg
  note: Optimum from the orthogonal experimental design.
- name: upper chamber height ratio
  min: 0.5
  max: 0.5
  unit: dimensionless
  note: Optimum structural configuration reported.
- name: flow deflector diameter
  min: 12
  max: 12
  unit: mm
  note: Optimum reported.
- name: standoff gap height
  min: null
  max: null
  unit: mm
  note: Suction is non-monotonic in gap; the optimum value is not given in the abstract.
- name: inlet flow rate
  min: null
  max: null
  unit: L/min
  note: Suction increases monotonically with flow rate; no numeric range in the abstract.
- name: tested fabric samples
  min: 9
  max: 9
  unit: samples
  note: Nine fabrics of differing physical properties in the grasping trials.
references:
- doi: 10.1088/2631-8695/ae9901
  arxiv: null
  title: Structural optimization and experimental analysis of vortex gripper for breathable
    garment pieces
  year: 2026
  resolved: true
tags:
- grasp
- capture
confidence: 0.75
status: verified
restricted: false
notes: 'Out-of-class by-product of this seed''s query: it is non-contact suction,
  not a hook, and it belongs with the batch class ''adhesion without vacuum'' - flagged
  here because it competes for the same fingertip envelope as the pad bricks. bio_scale_mm
  uses the 12 mm deflector as the only source-given dimension and a ~25 mm nozzle
  footprint as my estimate, so read that pair as device scale, not organism scale.
  The mechanism is worth a brick for this product because permeability dominance means
  the same printed tip should hold mesh and open-weave cleaning media that a cup cannot;
  a rigid PLA or PETG body with a tangential port is easy to print, but it needs a
  blower, which is why confidence concerns the print, not the whole end-effector.
  Only the abstract was available, so the chamber dimensions behind the ratios are
  not given. No print evidence in the source.'
provenance:
  query: microspine gripper fabric textile grasping
  seed: o008
  source: s2
  worker: o008
  batch: 2
---

# Vortex ring tip for breathable fabric

Organism: None (fluidic engineering device; the source names no biological model).

Structure. A flat non-contact nozzle with a tangential swirl chamber set at an inclination angle, an upper chamber of chosen height ratio, and a central flow deflector around 12 mm across, held at a small standoff gap above a breathable garment piece.

Function. Lifts and moves flexible, porous fabric pieces that porous-jaw vacuum cups cannot hold, because the air simply leaks through the weave and no contact is made with the surface.

Mechanism. The tangential inlet spins a vortex whose low-pressure core, combined with a controlled outflow, presses the fabric onto the face and lifts it. Suction force rises with inlet flow rate and is non-monotonic in gap height, so there is a standoff optimum rather than a 'closer is better' rule. Optimised geometry was a 60 degree swirl chamber inclination, an upper chamber height ratio of 0.500 and a 12 mm flow deflector, and fabric air permeability turned out to be the dominant factor in grasping performance while thickness and grammage had limited influence.

Scale: organism 12 to 25 mm; proposed brick 20 to 60 mm.

References:
- Structural optimization and experimental analysis of vortex gripper for breathable garment pieces (2026), doi:10.1088/2631-8695/ae9901

Notes. Out-of-class by-product of this seed's query: it is non-contact suction, not a hook, and it belongs with the batch class 'adhesion without vacuum' - flagged here because it competes for the same fingertip envelope as the pad bricks. bio_scale_mm uses the 12 mm deflector as the only source-given dimension and a ~25 mm nozzle footprint as my estimate, so read that pair as device scale, not organism scale. The mechanism is worth a brick for this product because permeability dominance means the same printed tip should hold mesh and open-weave cleaning media that a cup cannot; a rigid PLA or PETG body with a tangential port is easy to print, but it needs a blower, which is why confidence concerns the print, not the whole end-effector. Only the abstract was available, so the chamber dimensions behind the ratios are not given. No print evidence in the source.
