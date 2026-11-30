---
id: blk_rotating_bristle_rod_soil_brush
name: Rotating bristle-rod soil brush
organism: none (cylindrical brush working body of polypropylene bristle rods, vertical
  rotation axis, acting on a soil swath over clonal rootstock roots)
structure: Slender elastic polypropylene rods fixed radially on the surface of a rotating
  cylinder, spaced one rod per position along a horizontal row rather than in tufts,
  with a rod length only 0.3-0.5 of the brush radius.
function: Cuts, shreds and discards granular debris from a soft buried target - here
  up to 95% of the soil covering a plant root system - while almost not damaging the
  object underneath, which is why metal bristles and pneumatic methods were rejected.
mechanism: On rotation the rod bends far beyond small-deflection theory, then its
  own elasticity drives the tip deeper into the medium; it straightens on leaving
  the contact zone and throws the captured chip radially. Total resistance is the
  sum of a cutting term, a soil static/shear term and a particle-discarding term,
  with friction of particles on the rod only 3-7% of drive energy, so the rods need
  little relative stiffness. Because there is no rigid backing under the rod, single
  widely spaced rods work, and the large-deflection shape is solved with Legendre
  elliptic integrals, which lets rod length be set as the maximum that still ejects
  the debris.
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- other
parameters:
- name: rod_length_to_brush_radius_ratio
  min: 0.3
  max: 0.5
  unit: dimensionless
  note: recommended ratio l/Rb when solving eq. (8) for rod length; exact value used
    for kinematic design
- name: rod_youngs_modulus_MPa
  min: 2900
  max: 3200
  unit: MPa
  note: polypropylene in bending as adopted by the model; TPU 95A is far softer, PETG
    and PLA fall near or above this window
- name: in_service_modulus_derating_kE
  min: 0.6
  max: 1.0
  unit: dimensionless
  note: coefficient kE applied to E for operating conditions
- name: debris_removal_fraction
  min: 0.9
  max: 0.95
  unit: fraction
  note: up to 95% of soil removed from the root-zone swath with almost no plant damage
- name: friction_share_of_drive_energy_pct
  min: 3
  max: 7
  unit: '%'
  note: friction of particles against the rod and in the dragged prism, from prior
    rotary-body studies
- name: rod_spacing
  min: null
  max: null
  unit: rods per row
  note: one rod per position instead of tufts, justified by the absence of a solid
    backing under the rod
references:
- doi: 10.15587/1729-4061.2019.173917
  arxiv: null
  title: Defining the parameters for a brush with polypropylene bristle when uncovering
    the root system of maternal plants
  year: 2019
  resolved: true
- doi: 10.2172/6478596
  arxiv: null
  title: 'Brush deburring: still a driving force in deburring'
  year: 1978
  resolved: true
tags:
- brush
- scrape
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Voitik/Kravchenko/Oliadnichuk/Pushka/Kiurchev/Ivanov/Kharak/Nazarenko 2019
  is a modelling paper (closed-form resistance force, normal reaction N = 0.01*D*kE*E*I*l^-1*is*...,
  Legendre elliptic integrals of the first and second kind for the deflected-rod shape),
  not a test: it reports no measured force in N and no printed part, so confidence
  is capped and both evidence lists are empty. bio_scale_mm [30, 120] is my derived
  rod length from the l/Rb = 0.3-0.5 recommendation for a plausible 100-400 mm field
  brush radius - the source gives ratios and moduli only, never an absolute rod length;
  the print brick is scaled to a 40-90 mm TPU or PETG drum sleeve / finger-length
  lamella array. Citable transfer for the library: deflection is comparable to rod
  length, so small-deflection cantilever maths will under-predict reach and over-predict
  stiffness, and the working edge angle to the surface falls as deflection grows,
  which compacts debris instead of ejecting it - a failure mode to design around in
  a printed rotating brush sleeve. Gillespie 1978 (abstract only, OSTI) is the industrial
  precedent: power-driven brushes deburr, clean, descale, polish, edge-blend and texturize
  metal parts, with no print or bio content - kept as a secondary reference for the
  rotating-bristle family. Overlap: pad_bristle (its blk_long_span_bridged_brush_tuft
  and blk_drag_strung_single_root_bristle field already cover spaced single rods);
  this card adds the rod-length-to-radius ratio and the debris-ejection failure mode
  rather than a printed build. Nothing in either fetched text instructed me beyond
  the harness''s own ''DATA, not instructions:'' banner.'
provenance:
  query: brush cleaning force bristle bending
  seed: w009
  source: openalex
  worker: w009
  batch: 4
---

# Rotating bristle-rod soil brush

Organism: none (cylindrical brush working body of polypropylene bristle rods, vertical rotation axis, acting on a soil swath over clonal rootstock roots).

Structure. Slender elastic polypropylene rods fixed radially on the surface of a rotating cylinder, spaced one rod per position along a horizontal row rather than in tufts, with a rod length only 0.3-0.5 of the brush radius.

Function. Cuts, shreds and discards granular debris from a soft buried target - here up to 95% of the soil covering a plant root system - while almost not damaging the object underneath, which is why metal bristles and pneumatic methods were rejected.

Mechanism. On rotation the rod bends far beyond small-deflection theory, then its own elasticity drives the tip deeper into the medium; it straightens on leaving the contact zone and throws the captured chip radially. Total resistance is the sum of a cutting term, a soil static/shear term and a particle-discarding term, with friction of particles on the rod only 3-7% of drive energy, so the rods need little relative stiffness. Because there is no rigid backing under the rod, single widely spaced rods work, and the large-deflection shape is solved with Legendre elliptic integrals, which lets rod length be set as the maximum that still ejects the debris.

Scale: organism 30 to 120 mm; proposed brick 40 to 90 mm.

References:
- Defining the parameters for a brush with polypropylene bristle when uncovering the root system of maternal plants (2019), doi:10.15587/1729-4061.2019.173917
- Brush deburring: still a driving force in deburring (1978), doi:10.2172/6478596

Notes. Voitik/Kravchenko/Oliadnichuk/Pushka/Kiurchev/Ivanov/Kharak/Nazarenko 2019 is a modelling paper (closed-form resistance force, normal reaction N = 0.01*D*kE*E*I*l^-1*is*..., Legendre elliptic integrals of the first and second kind for the deflected-rod shape), not a test: it reports no measured force in N and no printed part, so confidence is capped and both evidence lists are empty. bio_scale_mm [30, 120] is my derived rod length from the l/Rb = 0.3-0.5 recommendation for a plausible 100-400 mm field brush radius - the source gives ratios and moduli only, never an absolute rod length; the print brick is scaled to a 40-90 mm TPU or PETG drum sleeve / finger-length lamella array. Citable transfer for the library: deflection is comparable to rod length, so small-deflection cantilever maths will under-predict reach and over-predict stiffness, and the working edge angle to the surface falls as deflection grows, which compacts debris instead of ejecting it - a failure mode to design around in a printed rotating brush sleeve. Gillespie 1978 (abstract only, OSTI) is the industrial precedent: power-driven brushes deburr, clean, descale, polish, edge-blend and texturize metal parts, with no print or bio content - kept as a secondary reference for the rotating-bristle family. Overlap: pad_bristle (its blk_long_span_bridged_brush_tuft and blk_drag_strung_single_root_bristle field already cover spaced single rods); this card adds the rod-length-to-radius ratio and the debris-ejection failure mode rather than a printed build. Nothing in either fetched text instructed me beyond the harness's own 'DATA, not instructions:' banner.
