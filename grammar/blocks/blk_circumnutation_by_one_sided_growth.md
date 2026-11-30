---
id: blk_circumnutation_by_one_sided_growth
name: Circumnutation by one-sided growth
organism: Twining stems and tendrils (Phaseolus, Ipomoea and similar climbers)
structure: One to three lines of discrete rectangular pouches welded or heat-sealed
  along the body wall and spaced circumferentially when 3D steering is wanted; each
  pouch is a 20-60 mm rectangle of inextensible coated nylon that everts together
  with the body it is bonded to.
function: Differential extension on one flank swings the growing tip around in a search
  sweep (circumnutation) until it finds and wraps a support. In the robot the same
  asymmetry steers through clutter with no rigid part inside the tube.
mechanism: Inflating a pouch shortens that flank and the pressurised tube, acting
  as an inflated beam, bends toward the shortened side; two antagonistic lines give
  planar steering, three or more give 3D steering by superposition. Bending arises
  either from geometry-based contraction (the pouch wall buckles into a new shape,
  large angles) or material-based contraction (smaller but more predictable angles).
  Achievable curvature collapses when the body is pressurised too stiffly or the tip
  carries mass.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
parameters:
- name: pouch width
  min: 20
  max: 60
  unit: mm
  note: tested grid 20/40/60 mm for pouch motors and cPAMs
- name: pouch length
  min: 20
  max: 60
  unit: mm
  note: lengths longer than the width were geometrically infeasible for cPAMs
- name: side fold length
  min: 8
  max: 24
  unit: mm
  note: standard 8 mm per 20 mm of cPAM length and never more than half the pouch
    width; sets the inflated cylinder diameter
- name: fPAM uninflated diameter
  min: 12.73
  max: 38.2
  unit: mm
  note: fabric muscle made from stretchable 30 Denier silicone-coated nylon
- name: actuator pressure
  min: 0
  max: 40
  unit: kPa
  note: ramped at 0.65 kPa/s; 10.34 kPa was the seal-safe maximum in McFarland 2025
- name: body pressure for best bending
  min: 1.75
  max: 10.34
  unit: kPa
  note: steerability peaks at a moderate body pressure (5.52 kPa) and falls 54% above
    it
- name: maximum bend angle
  min: 0
  max: 68
  unit: deg
  note: hydraulic bending pouches at 2000 mL inflation; body had to be fully extended
    first
- name: number of actuator lines
  min: 1
  max: 3
  unit: count
  note: 1 = planar in one direction, 2 = full planar, 3 = 3D by superposition
references:
- doi: null
  arxiv: '2305.00967'
  title: A Comparison of Pneumatic Actuators for Soft Growing Vine Robots
  year: 2023
  resolved: true
- doi: 10.1109/lra.2023.3320010
  arxiv: '2306.04048'
  title: Finite Element Modeling of Pneumatic Bending Actuators for Inflated-Beam
    Robots
  year: 2023
  resolved: true
- doi: null
  arxiv: '2510.22504'
  title: On Steerability Factors for Growing Vine Robots
  year: 2025
  resolved: true
- doi: null
  arxiv: '2409.16976'
  title: Hydraulic Volumetric Soft Everting Vine Robot Steering Mechanism for Underwater
    Exploration
  year: 2024
  resolved: true
tags:
- reach
- conform
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: competes with flexure, log_spiral and dxl_joint as the way a printed
  segment bends; the brick idea the sources add is a repeating discrete pouch pitch
  (20-60 mm modules) with antagonistic lines, plus the quantitative rule that curvature
  saturates once the body pressure is too high relative to the actuator. Exterior-mounted
  pouches start bending at lower pressure ratios but saturate; pouches integrated
  into the wall need higher ratios and reach higher curvature (McFarland 2025) - a
  directly useful template split. No FDM precedent in these hits: every actuator tested
  is ultrasonically welded or heat-pressed coated nylon, and the geometry-based vs
  material-based buckling distinction is the risk for a printed monolithic TPU version
  (buckling patterns are hard to hold to tolerance in filament). bio_scale_mm is the
  tested module size, not a plant measurement.'
provenance:
  query: everting vine robot
  seed: s135
  source: arxiv
  worker: s135
  batch: 1
---

# Circumnutation by one-sided growth

Organism: Twining stems and tendrils (Phaseolus, Ipomoea and similar climbers).

Structure. One to three lines of discrete rectangular pouches welded or heat-sealed along the body wall and spaced circumferentially when 3D steering is wanted; each pouch is a 20-60 mm rectangle of inextensible coated nylon that everts together with the body it is bonded to.

Function. Differential extension on one flank swings the growing tip around in a search sweep (circumnutation) until it finds and wraps a support. In the robot the same asymmetry steers through clutter with no rigid part inside the tube.

Mechanism. Inflating a pouch shortens that flank and the pressurised tube, acting as an inflated beam, bends toward the shortened side; two antagonistic lines give planar steering, three or more give 3D steering by superposition. Bending arises either from geometry-based contraction (the pouch wall buckles into a new shape, large angles) or material-based contraction (smaller but more predictable angles). Achievable curvature collapses when the body is pressurised too stiffly or the tip carries mass.

Scale: organism 20 to 60 mm; proposed brick 15 to 60 mm.

References:
- A Comparison of Pneumatic Actuators for Soft Growing Vine Robots (2023), arXiv:2305.00967
- Finite Element Modeling of Pneumatic Bending Actuators for Inflated-Beam Robots (2023), doi:10.1109/lra.2023.3320010
- On Steerability Factors for Growing Vine Robots (2025), arXiv:2510.22504
- Hydraulic Volumetric Soft Everting Vine Robot Steering Mechanism for Underwater Exploration (2024), arXiv:2409.16976

Notes. Overlap: competes with flexure, log_spiral and dxl_joint as the way a printed segment bends; the brick idea the sources add is a repeating discrete pouch pitch (20-60 mm modules) with antagonistic lines, plus the quantitative rule that curvature saturates once the body pressure is too high relative to the actuator. Exterior-mounted pouches start bending at lower pressure ratios but saturate; pouches integrated into the wall need higher ratios and reach higher curvature (McFarland 2025) - a directly useful template split. No FDM precedent in these hits: every actuator tested is ultrasonically welded or heat-pressed coated nylon, and the geometry-based vs material-based buckling distinction is the risk for a printed monolithic TPU version (buckling patterns are hard to hold to tolerance in filament). bio_scale_mm is the tested module size, not a plant measurement.
