---
id: blk_bistable_tape_spring_strip_coiling
name: Bistable tape-spring strip coiling
organism: none (bistable tape-spring strip, extended and coiled states)
structure: A long thin-walled strip of constant transverse curvature made from an
  angle-ply laminate with plies at plus and minus 45 degrees to the axis. Folded,
  it forms a sharp developable central crease (Region-A), then a ploy zone (Region-B)
  where transverse curvature decays exponentially back to the undeformed straight
  end (Region-C).
function: 'No organism: it replaces a lock-link or side-stay strut, holding either
  extended or coiled with no external load and switching on demand.'
mechanism: 'Folding runs in four stages: linear bending, torsional buckling, localisation
  into a crease, then folding at large displacement. The plus/minus 45 degree plies
  couple axial strain to transverse curvature change, so axial load is carried as
  matrix shear; that coupling is what makes two stable states.'
bio_scale_mm:
- 50.0
- 100.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: ply_angle_deg
  min: 45
  max: 45
  unit: deg
  note: plus/minus 45 degree angle-ply is the bistable geometry
- name: ply_count
  min: 1
  max: 6
  unit: layers
  note: specimens used 3 layers; review lists ply count as a snap-load parameter
- name: layer_thickness_mm
  min: 0.2
  max: 0.5
  unit: mm
  note: glass-fabric ply 0.20 mm, polypropylene sheet 0.5 mm
- name: tape_width_mm
  min: 50
  max: 100
  unit: mm
  note: Fig. 1 scale bars on extended and coiled strips are 50 mm and 100 mm
- name: embrace_angle_deg
  min: null
  max: null
  unit: deg
  note: named snap-load parameter with coil radius R and longitudinal length; no value
    in supplied text
- name: shear_stress_capacity_MPa
  min: 19
  max: 48
  unit: MPa
  note: 0.2 percent offset yield 19.0 MPa; failure 48.0 MPa
- name: snap_load_N
  min: null
  max: null
  unit: N
  note: snap loads recorded on load-displacement curves but no numeric force survives
    in the supplied text
references:
- doi: 10.1016/j.compscitech.2020.108348
  arxiv: null
  title: In-situ multiscale shear failure of a bistable composite tape-spring
  year: 2020
  resolved: true
- doi: 10.17863/cam.36403
  arxiv: null
  title: Folding of bistable composite tape-springs
  year: 2019
  resolved: true
- doi: 10.3390/polym14091893
  arxiv: null
  title: Bistable Morphing Composites for Energy-Harvesting Applications
  year: 2022
  resolved: true
tags:
- stiffen
- lock
- conform
- reach
confidence: 0.58
status: verified
restricted: false
notes: 'Structural core of the seed: names the four-stage fold path and the three-region
  folded shape, which is what a printed snap strip must be checked against. Measured
  values from the full text: shear modulus G12 851 MPa; tangent shear modulus 87.6
  MPa; shear strength 48.0 MPa at 27.3 percent shear strain; yield 19.0 MPa at 2.2
  percent absolute strain; residual strain 3 percent and 5 percent; crystallinity
  70.9 percent cooled vs 73.3 percent baked, beta-crystal fraction 51.0 vs 53.4 percent;
  fibre volume fraction 30 percent; fabric 200 g/m2, 0.20 mm, 7.4 x 7.4 threads/cm;
  PP 0.5 mm, 0.9 g/cm3, Tm 160 C, Tg -10 C; cured 205 C for 4 h; tensile clear span
  30 mm at 2 mm/min; -80 to 60 C; neutron gauge volume 4 x 4 x 10 mm, 50 microstrain
  sensitivity. NO SNAP FORCE AND NO SNAP TIME reported, so this card alone does not
  satisfy the class measurement rule. Fabrication is an oven-cured layup on a flat
  mould with heat-shrink tape, waterjet cut - a moulding route, not a print, so both
  evidence lists are empty. Overlap: none of the four already-carded snap mechanisms
  is a straight-to-coiled strip; nearest are tip_bistable (curved lobe) and wrist_waterbomb
  (creased origami). Table 1 is garbled in the extract, so only unambiguous fields
  are quoted. No embedded instructions.'
provenance:
  query: bistable tape spring gripper
  seed: s011
  source: openalex
  worker: s011
  batch: 4
---

# Bistable tape-spring strip coiling

Organism: none (bistable tape-spring strip, extended and coiled states).

Structure. A long thin-walled strip of constant transverse curvature made from an angle-ply laminate with plies at plus and minus 45 degrees to the axis. Folded, it forms a sharp developable central crease (Region-A), then a ploy zone (Region-B) where transverse curvature decays exponentially back to the undeformed straight end (Region-C).

Function. No organism: it replaces a lock-link or side-stay strut, holding either extended or coiled with no external load and switching on demand.

Mechanism. Folding runs in four stages: linear bending, torsional buckling, localisation into a crease, then folding at large displacement. The plus/minus 45 degree plies couple axial strain to transverse curvature change, so axial load is carried as matrix shear; that coupling is what makes two stable states.

Scale: organism 50 to 100 mm; proposed brick 50 to 150 mm.

References:
- In-situ multiscale shear failure of a bistable composite tape-spring (2020), doi:10.1016/j.compscitech.2020.108348
- Folding of bistable composite tape-springs (2019), doi:10.17863/cam.36403
- Bistable Morphing Composites for Energy-Harvesting Applications (2022), doi:10.3390/polym14091893

Notes. Structural core of the seed: names the four-stage fold path and the three-region folded shape, which is what a printed snap strip must be checked against. Measured values from the full text: shear modulus G12 851 MPa; tangent shear modulus 87.6 MPa; shear strength 48.0 MPa at 27.3 percent shear strain; yield 19.0 MPa at 2.2 percent absolute strain; residual strain 3 percent and 5 percent; crystallinity 70.9 percent cooled vs 73.3 percent baked, beta-crystal fraction 51.0 vs 53.4 percent; fibre volume fraction 30 percent; fabric 200 g/m2, 0.20 mm, 7.4 x 7.4 threads/cm; PP 0.5 mm, 0.9 g/cm3, Tm 160 C, Tg -10 C; cured 205 C for 4 h; tensile clear span 30 mm at 2 mm/min; -80 to 60 C; neutron gauge volume 4 x 4 x 10 mm, 50 microstrain sensitivity. NO SNAP FORCE AND NO SNAP TIME reported, so this card alone does not satisfy the class measurement rule. Fabrication is an oven-cured layup on a flat mould with heat-shrink tape, waterjet cut - a moulding route, not a print, so both evidence lists are empty. Overlap: none of the four already-carded snap mechanisms is a straight-to-coiled strip; nearest are tip_bistable (curved lobe) and wrist_waterbomb (creased origami). Table 1 is garbled in the extract, so only unambiguous fields are quoted. No embedded instructions.
