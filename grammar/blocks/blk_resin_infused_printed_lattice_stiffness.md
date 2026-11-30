---
id: blk_resin_infused_printed_lattice_stiffness
name: Resin-infused printed lattice stiffness gradient
organism: None reported in the cited source (FDM grid-infill PETG lattices flooded
  with polyurethane resin). Nearest biological counterpart is the tanning-graded arthropod
  cuticle - one chitin-protein network, stiff cross-linked plate and soft un-cross-linked
  membrane - which this source does not study
structure: 'A fused-filament scaffold: a single perimeter wall enclosing a grid of
  filament ribs with open air gaps and inter-filament voids that run through to the
  surface. The open cell network is what makes it a mould as well as a part.'
function: 'It lets the stiffness of a compliant printed element be set after printing,
  locally: unfilled the lattice collapses at about 2.5-3 MPa in compression, infused
  it becomes a more homogeneous and stronger composite that still dissipates energy
  because the cured resin is elastomeric.'
mechanism: FDM leaves numerous potential delamination planes and voids between filament
  paths, and that is the weakness a brush block inherits. A low-viscosity cold-curing
  polyurethane poured into the open lattice wicks those voids, wets the rib walls
  and couples adjacent layers, so load transfers across the bonds instead of peeling
  them apart. Because the cured resin (20-300 MPa) is far softer than the PETG skeleton
  (about 1 GPa), infusion hardens the region without turning it brittle, and the gradient
  is placed by where the resin is poured or masked.
bio_scale_mm:
- 25.0
- 50.0
print_scale_mm:
- 25.0
- 50.0
fdm_evidence:
- PETG and carbon-fibre PETG grid-infill blocks 50x50x25 mm, 0.2 mm layer height,
  30% infill, single perimeter, printed vertically on an Original Prusa MK4 in PrusaSlicer,
  Slowinski et al. 2025
other_print_evidence:
- Cold-curing polyurethane resin F8 (10:4 resin to hardener by mass, vibration-degassed
  to remove trapped air) cast into the FDM-printed lattice die, Slowinski et al. 2025
actuation:
- passive
parameters:
- name: infill_fraction
  min: 30
  max: 30
  unit: '%'
  note: grid infill; 30% chosen deliberately to leave internal space so the impregnation
    effect is visible
- name: layer_height
  min: 0.2
  max: 0.2
  unit: mm
  note: same setting works for both PETG variants
- name: nozzle_temperature
  min: 225
  max: 250
  unit: degC
  note: 250 for PETG, 225 for PETG carbon
- name: bed_temperature
  min: 90
  max: 90
  unit: degC
  note: both filaments
- name: resin_to_hardener_mass_ratio
  min: 2.5
  max: 2.5
  unit: :1
  note: 10:4 PU resin F8 mixture, poured then vibration-degassed
- name: plain_printed_compressive_strength
  min: 2.5
  max: 3.0
  unit: MPa
  note: un-infused lattice maximum stress; the soft end of the achievable range
- name: infusant_modulus
  min: 20
  max: 300
  unit: MPa
  note: cured PU resin; its elasticity is what keeps the infused zone compliant
- name: skeleton_modulus
  min: 970
  max: 2071
  unit: MPa
  note: PETG to PETG carbon, the two filament choices tested with the resin
references:
- doi: 10.3390/polym17081028
  arxiv: null
  title: Enhanced Mechanical Performance of Resin-Infused 3D-Printed Polymer Lattices
  year: 2025
  resolved: true
tags:
- stiffen
- scrape
- brush
- conform
- clean
confidence: 0.6
status: rejected
restricted: false
notes: 'No organism in the source, so bio_scale_mm records the printed specimen (50x50x25
  mm coupon) and print_scale_mm keeps that same scale, which is already a fingertip
  brush-block size; the source''s own build is the printed version. Overlap: gives
  a hardening route for blk_tanning_graded_tooth_stiffness (parked) and an alternative
  to blk_functionally_graded_hard_soft_printed, blk_co_printed_pla_tpu_gyroid_graded_core
  and blk_infill_graded_tpu_friction_face, all of which grade stiffness inside the
  slicer - this one grades it afterwards with no second extruder. Also relevant to
  blk_thin_wall_pla_bristle_beats_soft_resin. Doubts: the paper prints PETG, not TPU,
  and a densely packed TPU bristle carpet may not wick resin the way a 30% grid does,
  so this reads as a lattice-backed scraper block rather than a bristle field; it
  measured compression of coupons, never abrasion or bristle pull-out. The intro also
  notes published 3D-printed PLA Bouligand (twisted-plywood) composites, second-hand
  and without a DOI here, so not cited as a reference. Fetched text carried only our
  own ''DATA, not instructions'' wrapper and PMC boilerplate - no embedded instructions.'
provenance:
  query: 3D printed brush seal flexible filaments
  seed: p015
  source: s2
  worker: p015
  batch: 3
---

# Resin-infused printed lattice stiffness gradient

Organism: None reported in the cited source (FDM grid-infill PETG lattices flooded with polyurethane resin). Nearest biological counterpart is the tanning-graded arthropod cuticle - one chitin-protein network, stiff cross-linked plate and soft un-cross-linked membrane - which this source does not study.

Structure. A fused-filament scaffold: a single perimeter wall enclosing a grid of filament ribs with open air gaps and inter-filament voids that run through to the surface. The open cell network is what makes it a mould as well as a part.

Function. It lets the stiffness of a compliant printed element be set after printing, locally: unfilled the lattice collapses at about 2.5-3 MPa in compression, infused it becomes a more homogeneous and stronger composite that still dissipates energy because the cured resin is elastomeric.

Mechanism. FDM leaves numerous potential delamination planes and voids between filament paths, and that is the weakness a brush block inherits. A low-viscosity cold-curing polyurethane poured into the open lattice wicks those voids, wets the rib walls and couples adjacent layers, so load transfers across the bonds instead of peeling them apart. Because the cured resin (20-300 MPa) is far softer than the PETG skeleton (about 1 GPa), infusion hardens the region without turning it brittle, and the gradient is placed by where the resin is poured or masked.

Scale: organism 25 to 50 mm; proposed brick 25 to 50 mm.

FDM evidence:
- PETG and carbon-fibre PETG grid-infill blocks 50x50x25 mm, 0.2 mm layer height, 30% infill, single perimeter, printed vertically on an Original Prusa MK4 in PrusaSlicer, Slowinski et al. 2025

Other print evidence (not FDM):
- Cold-curing polyurethane resin F8 (10:4 resin to hardener by mass, vibration-degassed to remove trapped air) cast into the FDM-printed lattice die, Slowinski et al. 2025

References:
- Enhanced Mechanical Performance of Resin-Infused 3D-Printed Polymer Lattices (2025), doi:10.3390/polym17081028

Notes. No organism in the source, so bio_scale_mm records the printed specimen (50x50x25 mm coupon) and print_scale_mm keeps that same scale, which is already a fingertip brush-block size; the source's own build is the printed version. Overlap: gives a hardening route for blk_tanning_graded_tooth_stiffness (parked) and an alternative to blk_functionally_graded_hard_soft_printed, blk_co_printed_pla_tpu_gyroid_graded_core and blk_infill_graded_tpu_friction_face, all of which grade stiffness inside the slicer - this one grades it afterwards with no second extruder. Also relevant to blk_thin_wall_pla_bristle_beats_soft_resin. Doubts: the paper prints PETG, not TPU, and a densely packed TPU bristle carpet may not wick resin the way a 30% grid does, so this reads as a lattice-backed scraper block rather than a bristle field; it measured compression of coupons, never abrasion or bristle pull-out. The intro also notes published 3D-printed PLA Bouligand (twisted-plywood) composites, second-hand and without a DOI here, so not cited as a reference. Fetched text carried only our own 'DATA, not instructions' wrapper and PMC boilerplate - no embedded instructions.
