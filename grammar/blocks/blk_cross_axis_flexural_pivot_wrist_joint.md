---
id: blk_cross_axis_flexural_pivot_wrist_joint
name: Cross-axis flexural pivot wrist joint
organism: None (engineering flexure; two-axis analog of a vertebrate limb joint)
structure: Two rectangular blades of equal length crossing at their midpoints, printed
  as one piece with the surrounding frame so the intersection is the only thin region.
  Stacking a second identical pivot at right angles gives a two-rotation wrist segment.
function: Provides two rotation axes about a well-defined centre with no bearings,
  backlash or lubrication. In the source it orients a small-satellite payload; for
  us it is the wrist/mount joint that keeps a wipe pad normal to a curved or cornered
  surface.
mechanism: Load passes through the crossing region, which bends like two torsion springs
  in series while the rest of the body stays rigid, so elastic strain replaces a pin.
  Deflection is proportional to applied moment and recovers on unload, and the tapered
  second design keeps the same compliance in a 56% thinner, 44% lighter body by varying
  blade thickness and width along their length. In fused filament printing the achievable
  stiffness is set as much by print direction and inter-layer voids as by geometry,
  so the simple blade design tracked its finite-element model better than the complex
  one.
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence:
- cross-axis flexural pivots (plain CAFP1 and tapered CAFP2) printed as a 2-DOF compliant
  joint in PEKK-A 1.75 mm filament on a Volumic Ultra SC2 FFF printer, Domerg 2024
other_print_evidence:
- soft 3D-printed linear actuators used as the legs of a Stewart platform, replacing
  its rigid legs and spherical/universal joints, process and material not stated,
  Gilmore 2024
actuation:
- passive
- servo
parameters:
- name: rotation_range_per_axis_deg
  min: 45
  max: 45
  unit: deg
  note: reported as +/-45 deg for the printed 2-DOF joint
- name: blades_per_pivot
  min: 2
  max: 2
  unit: count
  note: two rectangular blades crossing at mid-length
- name: blade_thickness_reduction_pct
  min: 56
  max: 56
  unit: '%'
  note: tapered design is 56% thinner than the standard pivot for the same function
- name: blade_weight_reduction_pct
  min: 44
  max: 44
  unit: '%'
  note: tapered design 44% lighter than the standard pivot
- name: pivot_axes
  min: 1
  max: 2
  unit: count
  note: one pivot = 1-DOF hinge, two at right angles = 2-DOF wrist; a third offset
    axis makes a spherical mount
- name: layer_height_mm
  min: 0.2
  max: 0.2
  unit: mm
  note: FFF setting used for the printed pivots
- name: extrusion_width_mm
  min: 0.4
  max: 0.4
  unit: mm
  note: keep blade thickness an integer multiple of this or the flexure weak line
    sits on a layer bond
- name: infill_rate_pct
  min: 70
  max: 100
  unit: '%'
  note: 70% and 100% appear in the print-parameter tables; the source's column mapping
    for pivots vs coupons is ambiguous in the open-access text
references:
- doi: 10.3390/aerospace11040294
  arxiv: null
  title: 'The Development of a 3D-Printed Compliant System for the Orientation of
    Payloads on Small Satellites: Material Characterization and Finite Element Analysis
    of 3D-Printed Polyetherketoneketone (PEKK)'
  year: 2024
  resolved: true
- doi: 10.1109/southeastcon52093.2024.10500165
  arxiv: null
  title: Development of Novel Stewart Robot Equipped with 3D Printed Soft Actuators
  year: 2024
  resolved: true
- doi: 10.1115/detc2024-146407
  arxiv: null
  title: Investigating Mechanical Behavior of 3D Printed Compliant and Origami-Inspired
    Mechanisms
  year: 2024
  resolved: true
tags:
- conform
- reach
confidence: 0.8
status: promoted
restricted: false
notes: 'NOT bio-inspired: the cited papers are compliant-mechanism engineering studies,
  so the organism line is an abstraction, and the curator should decide whether a
  non-organismal card is promotable. Overlap: this is the obvious source card for
  the registry gap `flexure` (family segment, biology ''none (compliant-mechanism
  hinge)'', no source card), and it competes with `dxl_wrist`/`wrist` (seahorse-tail
  base) as the wrist of a pad-carrying chain; unlike those it is monolithic and backlash-free.
  Neither source reports a single millimetre dimension for the pivot, so bio_scale_mm
  here is deliberately the proposed brick size, not a measured biological unit. Transfer
  risk: the printed joint used PEKK at 345 C nozzle / 145 C bed, none of our filaments
  (TPU 95A, PETG, PLA) needs that, but stiffness in FFF is dominated by print orientation
  and layer voids per the paper''s own finding, so the template must fix blade orientation
  and calibrate spring rate on coupons. Parkinson 2024 is cited as an abstract-level
  lead for exactly that (three-point-bending properties vs slicer parameters, and
  single-operation printed living hinges); it is not the mechanism reference. Gilmore
  2024 is cited only as evidence that a monolithic compliant limb can replace a spherical
  joint, no geometry or process detail in the abstract.'
provenance:
  query: spherical compliant mechanism 3D printed
  seed: s158
  source: s2
  worker: s158
  batch: 1
---

# Cross-axis flexural pivot wrist joint

Organism: None (engineering flexure; two-axis analog of a vertebrate limb joint).

Structure. Two rectangular blades of equal length crossing at their midpoints, printed as one piece with the surrounding frame so the intersection is the only thin region. Stacking a second identical pivot at right angles gives a two-rotation wrist segment.

Function. Provides two rotation axes about a well-defined centre with no bearings, backlash or lubrication. In the source it orients a small-satellite payload; for us it is the wrist/mount joint that keeps a wipe pad normal to a curved or cornered surface.

Mechanism. Load passes through the crossing region, which bends like two torsion springs in series while the rest of the body stays rigid, so elastic strain replaces a pin. Deflection is proportional to applied moment and recovers on unload, and the tapered second design keeps the same compliance in a 56% thinner, 44% lighter body by varying blade thickness and width along their length. In fused filament printing the achievable stiffness is set as much by print direction and inter-layer voids as by geometry, so the simple blade design tracked its finite-element model better than the complex one.

Scale: organism 30 to 80 mm; proposed brick 30 to 80 mm.

FDM evidence:
- cross-axis flexural pivots (plain CAFP1 and tapered CAFP2) printed as a 2-DOF compliant joint in PEKK-A 1.75 mm filament on a Volumic Ultra SC2 FFF printer, Domerg 2024

Other print evidence (not FDM):
- soft 3D-printed linear actuators used as the legs of a Stewart platform, replacing its rigid legs and spherical/universal joints, process and material not stated, Gilmore 2024

References:
- The Development of a 3D-Printed Compliant System for the Orientation of Payloads on Small Satellites: Material Characterization and Finite Element Analysis of 3D-Printed Polyetherketoneketone (PEKK) (2024), doi:10.3390/aerospace11040294
- Development of Novel Stewart Robot Equipped with 3D Printed Soft Actuators (2024), doi:10.1109/southeastcon52093.2024.10500165
- Investigating Mechanical Behavior of 3D Printed Compliant and Origami-Inspired Mechanisms (2024), doi:10.1115/detc2024-146407

Notes. NOT bio-inspired: the cited papers are compliant-mechanism engineering studies, so the organism line is an abstraction, and the curator should decide whether a non-organismal card is promotable. Overlap: this is the obvious source card for the registry gap `flexure` (family segment, biology 'none (compliant-mechanism hinge)', no source card), and it competes with `dxl_wrist`/`wrist` (seahorse-tail base) as the wrist of a pad-carrying chain; unlike those it is monolithic and backlash-free. Neither source reports a single millimetre dimension for the pivot, so bio_scale_mm here is deliberately the proposed brick size, not a measured biological unit. Transfer risk: the printed joint used PEKK at 345 C nozzle / 145 C bed, none of our filaments (TPU 95A, PETG, PLA) needs that, but stiffness in FFF is dominated by print orientation and layer voids per the paper's own finding, so the template must fix blade orientation and calibrate spring rate on coupons. Parkinson 2024 is cited as an abstract-level lead for exactly that (three-point-bending properties vs slicer parameters, and single-operation printed living hinges); it is not the mechanism reference. Gilmore 2024 is cited only as evidence that a monolithic compliant limb can replace a spherical joint, no geometry or process detail in the abstract.
