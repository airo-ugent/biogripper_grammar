---
id: blk_pressure_stiffened_self_supporting_stem
name: Pressure-stiffened self-supporting stem
organism: Herbaceous stems, petioles and coleoptiles (turgor-stiffened axes)
structure: A thin-walled pressurised cylinder whose entire bending stiffness comes
  from internal pressure; its cross-section is free to ovalise, and that ovalisation
  is what fails.
function: Keeps an unsupported span straight long enough to reach the far side of
  a gap - a shoot growing across a hole in a floor, or a wiping arm held out in air
  - without any rigid skeleton.
mechanism: 'Internal pressure resists ovalisation of the cross-section, so the length
  at which the beam collapses under its own weight grows linearly with diameter, with
  the square root of pressure, and non-linearly with the magnitude of the launch angle
  relative to gravity. Past that critical length it snaps flat; added tip mass or
  lower pressure pulls the limit back in. Practical corollary from the steerability
  study: an over-stiff body cannot be bent, so pressure is a trade-off, not a free
  gain.'
bio_scale_mm:
- 32.0
- 129.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: inflated diameter
  min: 32
  max: 129
  unit: mm
  note: collapse length scales linearly with diameter
- name: internal pressure
  min: 2.07
  max: 10.34
  unit: kPa
  note: collapse length scales with the square root of pressure
- name: launch angle from horizontal
  min: 0
  max: 180
  unit: deg
  note: collapse length grows non-linearly with angle magnitude; vertical growth is
    demonstrated
- name: unsupported length tested
  min: 300
  max: 760
  unit: mm
  note: steerability rises with length until self-weight collapse; vertical range
    falls 30% over that span
- name: tip mass
  min: 0
  max: 200
  unit: g
  note: collapse margin in the steerability study
- name: reinforcement ribs per printed sleeve
  min: 4
  max: 16
  unit: count
  note: proposed ring/helical ribbing as a solid-state stand-in for turgor; not from
    a source
references:
- doi: null
  arxiv: '2307.00089'
  title: Collapse of Straight Soft Growing Inflated Beam Robots Under Their Own Weight
  year: 2023
  resolved: true
- doi: null
  arxiv: '2510.22504'
  title: On Steerability Factors for Growing Vine Robots
  year: 2025
  resolved: true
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
tags:
- stiffen
- reach
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: fin_ray is the library''s existing answer to ''stop a flexible appendage
  buckling'' (bony rays), and jamming_string covers stiffness switching; what this
  card adds is a quantitative selection rule for a printed reaching finger - how much
  rib reinforcement or holding pressure a 50-150 mm span needs before it droops under
  its own weight and tool load. The printable brick is the ribbed sleeve, not the
  pressure. Note the tension with the steerability result (best steering at a moderate
  5.52 kPa body pressure, 54% loss of curvature above it), which is the same trade
  the library must span in a template. FEM models are stated to be open source (vinerobots.org),
  worth chasing in a later batch, but no FDM print evidence exists in these hits.'
provenance:
  query: everting vine robot
  seed: s135
  source: arxiv
  worker: s135
  batch: 1
---

# Pressure-stiffened self-supporting stem

Organism: Herbaceous stems, petioles and coleoptiles (turgor-stiffened axes).

Structure. A thin-walled pressurised cylinder whose entire bending stiffness comes from internal pressure; its cross-section is free to ovalise, and that ovalisation is what fails.

Function. Keeps an unsupported span straight long enough to reach the far side of a gap - a shoot growing across a hole in a floor, or a wiping arm held out in air - without any rigid skeleton.

Mechanism. Internal pressure resists ovalisation of the cross-section, so the length at which the beam collapses under its own weight grows linearly with diameter, with the square root of pressure, and non-linearly with the magnitude of the launch angle relative to gravity. Past that critical length it snaps flat; added tip mass or lower pressure pulls the limit back in. Practical corollary from the steerability study: an over-stiff body cannot be bent, so pressure is a trade-off, not a free gain.

Scale: organism 32 to 129 mm; proposed brick 12 to 45 mm.

References:
- Collapse of Straight Soft Growing Inflated Beam Robots Under Their Own Weight (2023), arXiv:2307.00089
- On Steerability Factors for Growing Vine Robots (2025), arXiv:2510.22504
- A Comparison of Pneumatic Actuators for Soft Growing Vine Robots (2023), arXiv:2305.00967
- Finite Element Modeling of Pneumatic Bending Actuators for Inflated-Beam Robots (2023), doi:10.1109/lra.2023.3320010

Notes. Overlap: fin_ray is the library's existing answer to 'stop a flexible appendage buckling' (bony rays), and jamming_string covers stiffness switching; what this card adds is a quantitative selection rule for a printed reaching finger - how much rib reinforcement or holding pressure a 50-150 mm span needs before it droops under its own weight and tool load. The printable brick is the ribbed sleeve, not the pressure. Note the tension with the steerability result (best steering at a moderate 5.52 kPa body pressure, 54% loss of curvature above it), which is the same trade the library must span in a template. FEM models are stated to be open source (vinerobots.org), worth chasing in a later batch, but no FDM print evidence exists in these hits.
