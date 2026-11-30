---
id: blk_microfoamed_fdm_lattice_pad_body
name: Microfoamed FDM lattice pad body
organism: Homo sapiens (medial longitudinal arch and plantar pad); orthosis geometry
  copied from commercial wool pads
structure: A soft pad whose whole body is an open three-dimensional lattice - triangular
  and hexagonal cell families packed through the thickness - printed in a solid or
  microcellular foaming filament, so stiffness varies by architecture at fixed outer
  shape.
function: Under body load the lattice collapses progressively, so the pad keeps the
  contact area broad and moves peak pressure off one spot instead of resisting with
  a uniform block of foam.
mechanism: 'Cell topology sets how much strut bends per unit load: the closed icosahedral
  family stays stiff and dense while Voronoi and kagome stay open and soft, giving
  a two-orders-of-magnitude stiffness spread from one printer and one outer shape.
  Foaming filaments thicken the printed walls (0.66-2.19 mm measured) and add recoverable
  crush, so the same design can be tuned softer or tougher without changing geometry.
  The consequence at the interface is contact area: the compliant lattice conformations
  redistributed plantar pressure and increased measured contact area, which is the
  same lever card 1 pulls at the surface.'
bio_scale_mm:
- 60.0
- 140.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- FDM lattice and solid flatfoot pads in five cell families (Voronoi, tetrahedral,
  kagome, rhombic, icosahedral) with TPU, LW-TPU and LW-PLA at 10% infill, 5.96-13.86
  g, Chowdhury 2026
- FDM soft pneumatic actuators with bio-inspired lattice chambers (auxetic, columns,
  FCC, honeycomb, isotruss, oct-vertex-centroid, square honeycomb) printed from varioShore
  TPU with a foaming agent, 100-500 kPa, Dezaki 2022 - lattice chambers controlling
  internal contact area, not a friction face
other_print_evidence:
- Density-graded 3D-printed lattice socket coupons (offset diamond with blend-radius
  density alteration) for compression and release zones, printing process unstated,
  Myers 2024
actuation:
- passive
- host_jaw
- pneumatic
parameters:
- name: compressive initial modulus of the pad body
  min: 0.06
  max: 5.23
  unit: MPa
  note: Voronoi in TPU at the soft end to icosahedral in LW-PLA at the stiff end (Chowdhury
    2026); the template's stiffness ladder
- name: printed wall thickness
  min: 0.66
  max: 2.19
  unit: mm
  note: measured across filaments; foamed filaments print thicker walls than plain
    TPU at the same geometry
- name: infill density
  min: 10
  max: 100
  unit: '%'
  note: lattice pads at 10% against a solid reference in the same outer shape
- name: toughness per pad
  min: 2.38
  max: 7.58
  unit: J
  note: tetrahedral lowest, icosahedral LW-TPU highest; the energy-absorption axis
    for a wiping pad that must not pack down
- name: pad mass
  min: 5.96
  max: 13.86
  unit: g
  note: same outer shape, five lattices and three filaments; a proxy for finger payload
- name: lattice family
  min: null
  max: null
  unit: categorical
  note: Voronoi, tetrahedral, kagome, rhombic, icosahedral, solid; ranked stiff-to-soft
    by nozzle-path count and modulus
- name: density-gradient transition length between stiff and soft zones
  min: null
  max: null
  unit: mm
  note: Myers 2024 made transitional tapered lattices but publishes no gradient length
references:
- doi: 10.1038/s41598-026-36008-0
  arxiv: null
  title: Analysis of 3D printed longitudinal Flatfoot pads with lattice structures
    using various microfoaming filament
  year: 2026
  resolved: true
- doi: 10.1002/adem.202200797
  arxiv: null
  title: Soft Pneumatic Actuators with Controllable Stiffness by Bio-Inspired Lattice
    Chambers and Fused Deposition Modeling 3D Printing
  year: 2022
  resolved: true
- doi: 10.1097/pxr.0000000000000406
  arxiv: null
  title: Assessing 3D printable density-graded lattice structures to minimize risk
    of tissue damage from compression-release stabilized sockets
  year: 2024
  resolved: true
tags:
- conform
- wipe
- clean
- grasp
- adhere
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: sits under pad_plain with blk_heel_pad_compartmented_lattice, blk_spring_array_tpu_fingertip_pad,
  blk_spring_lamella_tpu_fingertip_pad, blk_interlacing_lattice_with_viscoelastic_infill
  and blk_hexagonal_infill_tpu_bending_load_shell, and it re-opens blk_foamed_tpu_stable_friction_wiping_skin
  (parked, Bratileanu 2025, no organism). What is new here is a printed stiffness
  ladder in FDM terms - five named cell families, 0.06-5.23 MPa from one shape and
  one machine, plus measured printed wall thickness and the warning that foamed filaments
  change the wall you designed. CAVEAT: the organism is the human plantar pad as background
  only; the source''s own design input was a commercial wool pad, and bio_scale_mm
  [60, 140] is my estimate of an arch-pad footprint, not reported by the source. print_scale_mm
  [40, 120] is a finger-wrapping pad segment; the printed originals were insole-sized.
  Doubt: pressure redistribution in standing is not shear at a wipe interface, so
  this card supports conforming contact area but does not itself demonstrate friction;
  pair it with card 1''s face. The Chowdhury paper is an accepted-manuscript-in-press
  PDF with watermark artefacts, so read numbers off the published version before templating.
  No embedded instructions found.'
provenance:
  query: lattice soft pad friction contact area printed
  seed: g035
  source: s2
  worker: g035
  batch: 3
---

# Microfoamed FDM lattice pad body

Organism: Homo sapiens (medial longitudinal arch and plantar pad); orthosis geometry copied from commercial wool pads.

Structure. A soft pad whose whole body is an open three-dimensional lattice - triangular and hexagonal cell families packed through the thickness - printed in a solid or microcellular foaming filament, so stiffness varies by architecture at fixed outer shape.

Function. Under body load the lattice collapses progressively, so the pad keeps the contact area broad and moves peak pressure off one spot instead of resisting with a uniform block of foam.

Mechanism. Cell topology sets how much strut bends per unit load: the closed icosahedral family stays stiff and dense while Voronoi and kagome stay open and soft, giving a two-orders-of-magnitude stiffness spread from one printer and one outer shape. Foaming filaments thicken the printed walls (0.66-2.19 mm measured) and add recoverable crush, so the same design can be tuned softer or tougher without changing geometry. The consequence at the interface is contact area: the compliant lattice conformations redistributed plantar pressure and increased measured contact area, which is the same lever card 1 pulls at the surface.

Scale: organism 60 to 140 mm; proposed brick 40 to 120 mm.

FDM evidence:
- FDM lattice and solid flatfoot pads in five cell families (Voronoi, tetrahedral, kagome, rhombic, icosahedral) with TPU, LW-TPU and LW-PLA at 10% infill, 5.96-13.86 g, Chowdhury 2026
- FDM soft pneumatic actuators with bio-inspired lattice chambers (auxetic, columns, FCC, honeycomb, isotruss, oct-vertex-centroid, square honeycomb) printed from varioShore TPU with a foaming agent, 100-500 kPa, Dezaki 2022 - lattice chambers controlling internal contact area, not a friction face

Other print evidence (not FDM):
- Density-graded 3D-printed lattice socket coupons (offset diamond with blend-radius density alteration) for compression and release zones, printing process unstated, Myers 2024

References:
- Analysis of 3D printed longitudinal Flatfoot pads with lattice structures using various microfoaming filament (2026), doi:10.1038/s41598-026-36008-0
- Soft Pneumatic Actuators with Controllable Stiffness by Bio-Inspired Lattice Chambers and Fused Deposition Modeling 3D Printing (2022), doi:10.1002/adem.202200797
- Assessing 3D printable density-graded lattice structures to minimize risk of tissue damage from compression-release stabilized sockets (2024), doi:10.1097/pxr.0000000000000406

Notes. Overlap: sits under pad_plain with blk_heel_pad_compartmented_lattice, blk_spring_array_tpu_fingertip_pad, blk_spring_lamella_tpu_fingertip_pad, blk_interlacing_lattice_with_viscoelastic_infill and blk_hexagonal_infill_tpu_bending_load_shell, and it re-opens blk_foamed_tpu_stable_friction_wiping_skin (parked, Bratileanu 2025, no organism). What is new here is a printed stiffness ladder in FDM terms - five named cell families, 0.06-5.23 MPa from one shape and one machine, plus measured printed wall thickness and the warning that foamed filaments change the wall you designed. CAVEAT: the organism is the human plantar pad as background only; the source's own design input was a commercial wool pad, and bio_scale_mm [60, 140] is my estimate of an arch-pad footprint, not reported by the source. print_scale_mm [40, 120] is a finger-wrapping pad segment; the printed originals were insole-sized. Doubt: pressure redistribution in standing is not shear at a wipe interface, so this card supports conforming contact area but does not itself demonstrate friction; pair it with card 1's face. The Chowdhury paper is an accepted-manuscript-in-press PDF with watermark artefacts, so read numbers off the published version before templating. No embedded instructions found.
