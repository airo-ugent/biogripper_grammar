---
id: blk_point_loaded_conforming_blade_spine
name: Point-loaded conforming blade spine
organism: 'None reported (framed wiper: eight rocker or yoke press points driving
  one rubber brush)'
structure: A compliant wiping strip whose backing is pushed at a row of isolated points
  - eight rocker ends in a framed blade - with unconstrained strip between them.
function: 'Lets one nominally straight bar follow a doubly curved or concave surface
  without a chain of joints: each press point sinks into the local high and the strip
  bridges the rest.'
mechanism: 'Holenko et al. write it as an Euler-Bernoulli beam on an elastic foundation
  loaded by eight Dirac point forces, with the Pasternak shear operator added because
  neighbouring points drag each other sideways. Lee et al. get the same picture by
  FEA: contact force peaks at the eight yoke points and falls to zero between them,
  about 1.15 N at the six inner points and 0.94 N at the two ends under 8.82 N total.
  Bridging is therefore done by the strip''s own bending, the same point-contact versus
  wrap-contact choice Zhou et al. analyse for a tubular string pressed against a concave
  bore wall.'
bio_scale_mm:
- 81.0
- 650.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: press points per blade
  min: 8
  max: 8
  unit: count
  note: rockers grip the brush at 8 points per Holenko et al. 2024, the same 8 loads
    of their equation 1
- name: outer point reaction
  min: 0.94
  max: 0.95
  unit: N
  note: Ra and Rh in Lee et al. 2015 Table 2, about 18 % below the inner points
- name: inner point reaction
  min: 1.15
  max: 1.16
  unit: N
  note: Rb through Rg, stable across all six attack angles
- name: between-point contact force
  min: 0
  max: 0
  unit: N
  note: FEA without rubber gives zero pressure between yokes, so the printed skin
    must be soft enough to bridge the gaps itself
- name: total normal load
  min: 8.82
  max: 8.82
  unit: N
  note: vertical force the arm spring delivers in Lee et al. 2015, from 29.92 N/mm
    at 424.87 N preload
- name: press-point pitch
  min: 81
  max: 81
  unit: mm
  note: 'derived: 650 mm blade span divided by 8 points; sets the span the skin must
    bridge'
- name: attack angle
  min: 0
  max: 88
  unit: deg
  note: the six frame-to-glass angles Lee et al. analyse, 0, 17, 34, 51, 68, 88; reactions
    barely change with angle
- name: foundation subgrade modulus k
  min: null
  max: null
  unit: N/m3
  note: the Winkler stiffness a printed skin must emulate; the sources set the term
    up but give no value
references:
- doi: 10.7467/ksae.2015.23.3.292
  arxiv: null
  title: Development of Contact Pressure Analysis Model of Automobile Wiper Blades
  year: 2015
  resolved: true
- doi: 10.15587/1729-4061.2024.298204
  arxiv: null
  title: Determining the characteristics of contact interaction between the two-row
    windshield wiper and a curvilinear glass surface
  year: 2024
  resolved: true
- doi: 10.1038/s41598-025-10714-7
  arxiv: null
  title: Mechanism of wellbore instability considering tubular-string contact with
    the wellbore wall
  year: 2025
  resolved: true
tags:
- conform
- wipe
- reach
- scrape
confidence: 0.68
status: verified
restricted: false
notes: 'A discrete press-point spine is a printed alternative to multi-joint finger
  chains for holding a wipe bar against a concave surface such as a pipe interior
  or a corner. Overlap: structurally adjacent to blk_double_rocker_finger_phalanx_chain,
  blk_series_double_rocker_four_bar_finger_chain and blk_passive_self_aligning_wiper_wrist_pad,
  but those are kinematic; this contributes the measured point-load distribution plus
  the honest warning that force collapses to zero between points. Zhou et al. 2025
  is drilling engineering read from its abstract only, used purely for the point-contact
  versus wrap-contact framing on a concave bore, not as gripper or printing evidence.
  No FDM evidence in the seed. print_scale_mm 80 to 150 mm, with press feet moulded
  at a scaled pitch, since the source 81 mm pitch is too coarse for a fingertip bar
  - keep 4 to 6 points over 100 mm.'
provenance:
  query: squeegee wiper blade contact pressure mechanics
  seed: p011
  source: s2
  worker: p011
  batch: 3
---

# Point-loaded conforming blade spine

Organism: None reported (framed wiper: eight rocker or yoke press points driving one rubber brush).

Structure. A compliant wiping strip whose backing is pushed at a row of isolated points - eight rocker ends in a framed blade - with unconstrained strip between them.

Function. Lets one nominally straight bar follow a doubly curved or concave surface without a chain of joints: each press point sinks into the local high and the strip bridges the rest.

Mechanism. Holenko et al. write it as an Euler-Bernoulli beam on an elastic foundation loaded by eight Dirac point forces, with the Pasternak shear operator added because neighbouring points drag each other sideways. Lee et al. get the same picture by FEA: contact force peaks at the eight yoke points and falls to zero between them, about 1.15 N at the six inner points and 0.94 N at the two ends under 8.82 N total. Bridging is therefore done by the strip's own bending, the same point-contact versus wrap-contact choice Zhou et al. analyse for a tubular string pressed against a concave bore wall.

Scale: organism 81 to 650 mm; proposed brick 80 to 150 mm.

References:
- Development of Contact Pressure Analysis Model of Automobile Wiper Blades (2015), doi:10.7467/ksae.2015.23.3.292
- Determining the characteristics of contact interaction between the two-row windshield wiper and a curvilinear glass surface (2024), doi:10.15587/1729-4061.2024.298204
- Mechanism of wellbore instability considering tubular-string contact with the wellbore wall (2025), doi:10.1038/s41598-025-10714-7

Notes. A discrete press-point spine is a printed alternative to multi-joint finger chains for holding a wipe bar against a concave surface such as a pipe interior or a corner. Overlap: structurally adjacent to blk_double_rocker_finger_phalanx_chain, blk_series_double_rocker_four_bar_finger_chain and blk_passive_self_aligning_wiper_wrist_pad, but those are kinematic; this contributes the measured point-load distribution plus the honest warning that force collapses to zero between points. Zhou et al. 2025 is drilling engineering read from its abstract only, used purely for the point-contact versus wrap-contact framing on a concave bore, not as gripper or printing evidence. No FDM evidence in the seed. print_scale_mm 80 to 150 mm, with press feet moulded at a scaled pitch, since the source 81 mm pitch is too coarse for a fingertip bar - keep 4 to 6 points over 100 mm.
