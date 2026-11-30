---
id: blk_root_tip_penetration_of_gaps
name: Root tip penetration of gaps
organism: Seed-plant root and shoot apices (root cap, coleoptile)
structure: A blunt-to-tapered low-friction cap over a pressurised thin tube; behind
  the cap the body has no skeleton and is shaped only by internal pressure and by
  the walls of the channel it occupies.
function: Drives through soil, litter and rubble, deflecting around obstacles and
  squeezing through openings narrower than the diameter of the body it leaves behind,
  which is exactly the access a wiping finger needs under rims and into corners.
mechanism: Turgor at the apex plus a lubricated non-sliding surface converts growth
  into forward force; because material arrives by eversion rather than sliding, penetration
  resistance stays roughly constant with depth. Lateral oscillation of the tip helps
  it work into a clutter of mixed obstacle sizes and weights, and one-sided contraction
  steers it around whatever it cannot push through.
bio_scale_mm:
- 32.0
- 129.0
print_scale_mm:
- 8.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: probe diameter
  min: 32
  max: 129
  unit: mm
  note: inflated diameters tested; small bodies need relatively higher pressure to
    avoid collapse
- name: smallest passage passed
  min: null
  max: null
  unit: null
  note: reported as smaller than the robot's own diameter, no ratio given
- name: growth pressure
  min: 1.75
  max: 10.34
  unit: kPa
  note: continuous eversion threshold stepped at 0.1 kPa in testing
- name: tip load tolerated
  min: 0
  max: 200
  unit: g
  note: steerability drops 89% between 0 and 200 g; 200 g was the collapse margin
- name: oscillation
  min: null
  max: null
  unit: null
  note: pneumatic muscles used for steering and oscillation; treated as an experimental
    factor for penetration depth, values not in the abstract
- name: taper half-angle
  min: 15
  max: 45
  unit: deg
  note: proposed for a printed nose cone; the sources give no taper
- name: printed wall thickness
  min: 1.2
  max: 3
  unit: mm
  note: proposed
references:
- doi: null
  arxiv: '2409.10000'
  title: Development and Testing of a Vine Robot for Urban Search and Rescue in Confined
    Rubble Environments
  year: 2024
  resolved: true
- doi: null
  arxiv: '2305.00967'
  title: A Comparison of Pneumatic Actuators for Soft Growing Vine Robots
  year: 2023
  resolved: true
- doi: null
  arxiv: '2510.22504'
  title: On Steerability Factors for Growing Vine Robots
  year: 2025
  resolved: true
tags:
- reach
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: pad_scales also deals with wall friction but rectifies sliding (anisotropic),
  whereas this mechanism removes sliding altogether; taper already provides a geometric
  taper in the library, so this card''s new content is the penetration rule set (constant
  insertion force, aperture smaller than body diameter, oscillation-assisted entry
  into debris). Corroborating field evidence in these hits: a 4.8 m robot travelled
  through a passage smaller than its diameter; vine robots are noted as squeezing
  through small apertures and growing into a salamander burrow. Printable brick is
  a soft tapered nose with a low-friction skin and a central air/lumen channel; the
  growth itself would have to come from the host gripper''s air supply or be replaced
  by a telescoping printed probe.'
provenance:
  query: everting vine robot
  seed: s135
  source: arxiv
  worker: s135
  batch: 1
---

# Root tip penetration of gaps

Organism: Seed-plant root and shoot apices (root cap, coleoptile).

Structure. A blunt-to-tapered low-friction cap over a pressurised thin tube; behind the cap the body has no skeleton and is shaped only by internal pressure and by the walls of the channel it occupies.

Function. Drives through soil, litter and rubble, deflecting around obstacles and squeezing through openings narrower than the diameter of the body it leaves behind, which is exactly the access a wiping finger needs under rims and into corners.

Mechanism. Turgor at the apex plus a lubricated non-sliding surface converts growth into forward force; because material arrives by eversion rather than sliding, penetration resistance stays roughly constant with depth. Lateral oscillation of the tip helps it work into a clutter of mixed obstacle sizes and weights, and one-sided contraction steers it around whatever it cannot push through.

Scale: organism 32 to 129 mm; proposed brick 8 to 40 mm.

References:
- Development and Testing of a Vine Robot for Urban Search and Rescue in Confined Rubble Environments (2024), arXiv:2409.10000
- A Comparison of Pneumatic Actuators for Soft Growing Vine Robots (2023), arXiv:2305.00967
- On Steerability Factors for Growing Vine Robots (2025), arXiv:2510.22504

Notes. Overlap: pad_scales also deals with wall friction but rectifies sliding (anisotropic), whereas this mechanism removes sliding altogether; taper already provides a geometric taper in the library, so this card's new content is the penetration rule set (constant insertion force, aperture smaller than body diameter, oscillation-assisted entry into debris). Corroborating field evidence in these hits: a 4.8 m robot travelled through a passage smaller than its diameter; vine robots are noted as squeezing through small apertures and growing into a salamander burrow. Printable brick is a soft tapered nose with a low-friction skin and a central air/lumen channel; the growth itself would have to come from the host gripper's air supply or be replaced by a telescoping printed probe.
