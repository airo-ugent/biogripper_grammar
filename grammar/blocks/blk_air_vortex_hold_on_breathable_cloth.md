---
id: blk_air_vortex_hold_on_breathable_cloth
name: Air-vortex hold on breathable cloth
organism: None (a rotating-air low-pressure field; the source names no organism)
structure: A shallow swirl chamber fed by an inclined tangential inlet, with a flow
  deflector about 12 mm across at its centre and a small standoff gap to the cloth
  face.
function: It lifts and carries a breathable garment piece without touching it, so
  a limp ply is not creased or dragged by a jaw. As a wiping brick it is only useful
  where the media must be held flat and dry against a face, because the hold dies
  once the seal is broken.
mechanism: Tangential inflow spins the air and the vortex core's low static pressure
  pulls the fabric toward the tip. Suction rises monotonically with inlet flow rate
  but is non-monotonic in gap height, with one optimum standoff, so the brick must
  hold its distance from the surface. Across nine fabrics, air permeability dominated
  holding performance while thickness and grammage mattered little.
bio_scale_mm:
- 12.0
- 40.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- vacuum
parameters:
- name: swirl chamber inclination angle
  min: 60
  max: 60
  unit: deg
  note: optimum from the orthogonal experimental design
- name: upper chamber height ratio
  min: 0.5
  max: 0.5
  unit: ratio
  note: optimum of the CFD plus orthogonal study
- name: flow deflector diameter
  min: 12
  max: 12
  unit: mm
  note: optimum reported for the gripper
- name: gap height
  min: null
  max: null
  unit: mm
  note: suction is non-monotonic in gap height, so an optimum standoff exists; the
    abstract gives no value
- name: inlet flow rate
  min: null
  max: null
  unit: L/min
  note: suction increases with flow rate; no value stated
- name: fabric air permeability
  min: null
  max: null
  unit: permeability
  note: primary factor across the nine tested fabric samples
references:
- doi: 10.1088/2631-8695/ae9901
  arxiv: null
  title: Structural optimization and experimental analysis of vortex gripper for breathable
    garment pieces
  year: 2026
  resolved: true
- doi: 10.1108/ijcst-05-2023-0068
  arxiv: null
  title: Research progress of automatic grasping methods for garment fabrics
  year: 2023
  resolved: true
tags:
- grasp
- capture
- clean
confidence: 0.3
status: verified
restricted: false
notes: Repeats the mechanism of blk_vortex_ring_tip_for_breathable_fabric and is adjacent
  to blk_printed_open_grid_pad_on_porous_fabric; it earns its place only by adding
  numbers (60 deg inclination, 0.500 upper chamber height ratio, 12 mm deflector,
  permeability-dominant). It is a non-contact device, so it holds nothing during a
  wipe stroke and answers this class only partially, and it is air-pressure based
  rather than vacuum-free. No printing of any kind is reported, so both evidence lists
  are empty; a printed swirl chamber would need an airtight smooth bore, which is
  why confidence is low. No organism, so bio_scale_mm carries the reported deflector
  diameter and my estimate of the chamber footprint. I read only this paper's abstract.
provenance:
  query: garment grasping gripper
  seed: m014
  source: openalex
  worker: m014
  batch: 3
---

# Air-vortex hold on breathable cloth

Organism: None (a rotating-air low-pressure field; the source names no organism).

Structure. A shallow swirl chamber fed by an inclined tangential inlet, with a flow deflector about 12 mm across at its centre and a small standoff gap to the cloth face.

Function. It lifts and carries a breathable garment piece without touching it, so a limp ply is not creased or dragged by a jaw. As a wiping brick it is only useful where the media must be held flat and dry against a face, because the hold dies once the seal is broken.

Mechanism. Tangential inflow spins the air and the vortex core's low static pressure pulls the fabric toward the tip. Suction rises monotonically with inlet flow rate but is non-monotonic in gap height, with one optimum standoff, so the brick must hold its distance from the surface. Across nine fabrics, air permeability dominated holding performance while thickness and grammage mattered little.

Scale: organism 12 to 40 mm; proposed brick 30 to 70 mm.

References:
- Structural optimization and experimental analysis of vortex gripper for breathable garment pieces (2026), doi:10.1088/2631-8695/ae9901
- Research progress of automatic grasping methods for garment fabrics (2023), doi:10.1108/ijcst-05-2023-0068

Notes. Repeats the mechanism of blk_vortex_ring_tip_for_breathable_fabric and is adjacent to blk_printed_open_grid_pad_on_porous_fabric; it earns its place only by adding numbers (60 deg inclination, 0.500 upper chamber height ratio, 12 mm deflector, permeability-dominant). It is a non-contact device, so it holds nothing during a wipe stroke and answers this class only partially, and it is air-pressure based rather than vacuum-free. No printing of any kind is reported, so both evidence lists are empty; a printed swirl chamber would need an airtight smooth bore, which is why confidence is low. No organism, so bio_scale_mm carries the reported deflector diameter and my estimate of the chamber footprint. I read only this paper's abstract.
