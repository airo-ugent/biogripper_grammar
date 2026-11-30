---
id: blk_chain_mail_of_interlocked_truss_grains
name: Chain mail of interlocked truss grains
organism: None claimed by the sources - modelled on medieval chain armour, not on
  an organism
structure: Closed octahedral-sphere grains built from curved beams, each grain linked
  through its neighbours in a periodic lattice the way mail rings are, with a truncated
  face and a small support pad on one side. As-tested sheets are 100-240 mm long and
  one to five plies deep while an individual grain is only 6-10 mm across.
function: 'There is no organism: the engineered sheet is limp and drapable in bending
  at ambient pressure (the gripper version wraps it around a spherical object) and
  turns into a cohesive load-bearing beam as soon as the bag around it is evacuated.
  One garment therefore acts as both a flexible skin and a rigid shell on demand.'
mechanism: Confining pressure p squeezes the grains together with a contact force
  of order D^2 p, and the Hertz stiffness of the double-curved truss contacts grows
  as p^(1/3), so the homogenised bending modulus rises with vacuum - up to about 25-fold
  for layered chain mail. Non-convex link contacts add geometric interlocking that
  resists shear as well as compression, which is why the jammed sheet carries large
  normal and shear loads and the loose mail does not fall apart even at ambient pressure.
  Measured one-ply bending stiffness ranges are 4-10 N/mm and two-ply ranges 12.5-30
  N/mm across 5-80 kPa, with a structural loss factor pinned near 5-7% so stiffness
  tunes without changing damping.
bio_scale_mm:
- 100.0
- 240.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence:
- rounded-octahedron truss mail, Nylon PA12, HP Multi Jet Fusion powder-bed printing,
  Rustighi 2025
- sphere, cube and octahedron grain mail strips, Nylon PA12, HP Multi Jet Fusion,
  Baldini 2023
- interlocked octahedron-truss fabric, clear V4 resin on a Formlabs Form 3 (SLA),
  Zhao & Wang 2023
actuation:
- pneumatic
- passive
parameters:
- name: grain outer diameter D
  min: 6
  max: 10
  unit: mm
  note: Rustighi 2025 tested D = 6 and 10 mm; the contact model tracked the 6 mm grains
    best and over-predicted the tunable range at 10 mm
- name: truss thickness to grain diameter d/D
  min: 0.1
  max: 0.15
  unit: ratio
  note: model precise at 0.10, under-predicted the central resonance shift at 0.15
- name: mail plies stacked in the bag
  min: 1
  max: 5
  unit: layers
  note: 'Baldini 2023: one added octahedra ply raised stiffness about 5x, two-ply
    cubes doubled the one-ply range; Rustighi 2025 overlapped up to five'
- name: confinement vacuum pressure
  min: 5
  max: 80
  unit: kPa
  note: tested at 5, 10, 20, 40, 60, 80 kPa; effective modulus scales as p^(1/3)
- name: grain shape
  min: null
  max: null
  unit: null
  note: spheres, cubes, rounded octahedra; cubes gave the widest stiffness range,
    spheres and octahedra the lowest one-ply stiffness
- name: strip width
  min: 100
  max: 110
  unit: mm
  note: Baldini 2023 Table 1; Rustighi 2025 samples were about 200 x 80 mm
- name: strip thickness
  min: 10
  max: 15
  unit: mm
  note: one to two plies of 6-10 mm grains
- name: grain support pad
  min: null
  max: null
  unit: mm
  note: 'Zhao & Wang 2023 truncate one face of each grain and add a small pad: it
    aids printing and stops the silicone membrane being punctured'
references:
- doi: 10.7712/150125.13712.303005
  arxiv: null
  title: A MODELING STUDY OF ELASTIC PROPERTIES OF STRUCTURED FABRICS UNDER VACUUM
    PRESSURE
  year: 2025
  resolved: true
- doi: 10.7712/150123.9779.444503
  arxiv: null
  title: IN-VACUO STRUCTURED FABRIC TUNEABLE VIBRATION ABSORBER
  year: 2023
  resolved: true
- doi: 10.1109/lra.2023.3266667
  arxiv: null
  title: A Palm-Shape Variable-Stiffness Gripper Based on 3D-Printed Fabric Jamming
  year: 2023
  resolved: true
- doi: 10.1088/2058-7058/34/11/06
  arxiv: null
  title: Chain mail fabric shown to stiffen under pressure
  year: 2021
  resolved: true
tags:
- stiffen
- conform
- lock
- wrap
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: repeats blk_vacuum_jammed_interlocked_printed_fabric (same vacuum-jammed
  printed mail), but adds the parameter set the palm paper does not give - grain diameter
  6/10 mm, d/D 0.10/0.15, 1-5 plies, 5-80 kPa, the p^(1/3) contact model, and the
  measured stiffness windows per grain shape - plus the near-constant 5-7% loss factor.
  bio_scale_mm is the as-tested sheet extent, not an organism measurement, because
  the sources report no organism; print_scale_mm is my proposal: a 60-140 mm patch
  or strip, big enough to be a palm skin or to wrap a gripper wrist while staying
  in the 5-150 mm print window and keeping the 6-10 mm grain the sources used. PRINT
  RISK (main confidence limit): no source prints this mail on a filament printer,
  and Baldini 2023 states MJF was chosen because interconnected geometries are generally
  a problem for FDM or SLA - a closed truss grain cannot be support-removed from its
  interior in FDM, so an FDM template would need open two-part grains or print-in-place
  links. Physics World 2021 is cited only for the folded-then-compressed-stiffening
  claim in its one-line abstract. The claim of a 25-fold bending-modulus increase
  is Rustighi 2025 reporting Wang et al., not a number I read in a Wang paper.'
provenance:
  query: 3D printed chain mail structured fabric tunable stiffness
  seed: r039
  source: openalex
  worker: r039
  batch: 2
---

# Chain mail of interlocked truss grains

Organism: None claimed by the sources - modelled on medieval chain armour, not on an organism.

Structure. Closed octahedral-sphere grains built from curved beams, each grain linked through its neighbours in a periodic lattice the way mail rings are, with a truncated face and a small support pad on one side. As-tested sheets are 100-240 mm long and one to five plies deep while an individual grain is only 6-10 mm across.

Function. There is no organism: the engineered sheet is limp and drapable in bending at ambient pressure (the gripper version wraps it around a spherical object) and turns into a cohesive load-bearing beam as soon as the bag around it is evacuated. One garment therefore acts as both a flexible skin and a rigid shell on demand.

Mechanism. Confining pressure p squeezes the grains together with a contact force of order D^2 p, and the Hertz stiffness of the double-curved truss contacts grows as p^(1/3), so the homogenised bending modulus rises with vacuum - up to about 25-fold for layered chain mail. Non-convex link contacts add geometric interlocking that resists shear as well as compression, which is why the jammed sheet carries large normal and shear loads and the loose mail does not fall apart even at ambient pressure. Measured one-ply bending stiffness ranges are 4-10 N/mm and two-ply ranges 12.5-30 N/mm across 5-80 kPa, with a structural loss factor pinned near 5-7% so stiffness tunes without changing damping.

Scale: organism 100 to 240 mm; proposed brick 60 to 140 mm.

Other print evidence (not FDM):
- rounded-octahedron truss mail, Nylon PA12, HP Multi Jet Fusion powder-bed printing, Rustighi 2025
- sphere, cube and octahedron grain mail strips, Nylon PA12, HP Multi Jet Fusion, Baldini 2023
- interlocked octahedron-truss fabric, clear V4 resin on a Formlabs Form 3 (SLA), Zhao & Wang 2023

References:
- A MODELING STUDY OF ELASTIC PROPERTIES OF STRUCTURED FABRICS UNDER VACUUM PRESSURE (2025), doi:10.7712/150125.13712.303005
- IN-VACUO STRUCTURED FABRIC TUNEABLE VIBRATION ABSORBER (2023), doi:10.7712/150123.9779.444503
- A Palm-Shape Variable-Stiffness Gripper Based on 3D-Printed Fabric Jamming (2023), doi:10.1109/lra.2023.3266667
- Chain mail fabric shown to stiffen under pressure (2021), doi:10.1088/2058-7058/34/11/06

Notes. OVERLAP: repeats blk_vacuum_jammed_interlocked_printed_fabric (same vacuum-jammed printed mail), but adds the parameter set the palm paper does not give - grain diameter 6/10 mm, d/D 0.10/0.15, 1-5 plies, 5-80 kPa, the p^(1/3) contact model, and the measured stiffness windows per grain shape - plus the near-constant 5-7% loss factor. bio_scale_mm is the as-tested sheet extent, not an organism measurement, because the sources report no organism; print_scale_mm is my proposal: a 60-140 mm patch or strip, big enough to be a palm skin or to wrap a gripper wrist while staying in the 5-150 mm print window and keeping the 6-10 mm grain the sources used. PRINT RISK (main confidence limit): no source prints this mail on a filament printer, and Baldini 2023 states MJF was chosen because interconnected geometries are generally a problem for FDM or SLA - a closed truss grain cannot be support-removed from its interior in FDM, so an FDM template would need open two-part grains or print-in-place links. Physics World 2021 is cited only for the folded-then-compressed-stiffening claim in its one-line abstract. The claim of a 25-fold bending-modulus increase is Rustighi 2025 reporting Wang et al., not a number I read in a Wang paper.
