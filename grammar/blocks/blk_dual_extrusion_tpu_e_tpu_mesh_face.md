---
id: blk_dual_extrusion_tpu_e_tpu_mesh_face
name: Dual-extrusion TPU/E-TPU mesh face
organism: none; dual-extruder FDM part with a pure-TPU flexible covering and a conductive-TPU
  mesh sensing component
structure: 'A two-material flexible part printed on a dual-extruder FDM machine: a
  flat flexible covering of pure TPU that carries the load, bonded to a mesh sensor
  component of electrically conductive TPU (E-TPU, carbon-loaded, 35 atomic % C /
  33 wt % C by SEM-EDS) whose lattice geometry doubles as the compliant substructure.'
function: The mesh changes resistance as it is stretched, so the same printed element
  that lets a soft face bend also reports compression, bending and twisting in real
  time; as a brick idea it is a brush or lamella face that signals when its bristles
  are loaded and how worn the array has become.
mechanism: Conductive contacts between carbon particles in the E-TPU struts separate
  and re-form as the mesh stretches, changing resistance; the pure-TPU skin keeps
  the assembly gas-tight and flexible so the mesh sees strain rather than abrasion.
  The composite reaches 250% stretchability and survives repeated compression, bending
  and twisting; tensile tests at 50, 70 and 100 mm/min gave stress at break 13.5,
  16.4 and 25.5 MPa, strain at break 310%, 300% and 290%, and strain at yield 9%,
  12% and 13%.
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence:
- TPU + electrically conductive TPU (E-TPU) dual-extruder FDM composite flexible strain
  sensor with a flat flexible covering and a mesh sensor component, Farid 2025
other_print_evidence: []
actuation:
- passive
parameters:
- name: mesh_cell_pitch_mm
  min: 1
  max: 5
  unit: mm
  note: PROPOSED - the abstract gives no mesh dimensions; bio_scale_mm mirrors this
    placeholder, it is not a reported size
- name: skin_thickness_mm
  min: 0.8
  max: 2
  unit: mm
  note: PROPOSED - library pad_core skin_mm for the pure-TPU covering layer
- name: stretchability_pct
  min: 250
  max: 250
  unit: '%'
  note: measured functional stretch of the composite sensor
- name: strain_at_break_pct
  min: 290
  max: 310
  unit: '%'
  note: measured at 100 to 50 mm/min respectively (310% at 50, 300% at 70, 290% at
    100 mm/min)
- name: strain_at_yield_pct
  min: 9
  max: 13
  unit: '%'
  note: 'measured at 50, 70 and 100 mm/min: 9%, 12%, 13%'
- name: stress_at_break_MPa
  min: 13.5
  max: 25.5
  unit: MPa
  note: measured 13.5 / 16.4 / 25.5 MPa at 50 / 70 / 100 mm/min
- name: carbon_content_at_pct
  min: 35
  max: 35
  unit: at%
  note: SEM-EDS on the E-TPU, 33 wt% carbon
- name: test_speed_mm_min
  min: 50
  max: 100
  unit: mm/min
  note: crosshead speeds used for the tensile series
references:
- doi: 10.1002/app.56859
  arxiv: null
  title: High‐Performance 3D Printed Thermoplastic Polyurethane Composite Resistive
    Flexible Strain Sensor
  year: 2025
  resolved: true
tags:
- conform
- brush
- wipe
confidence: 0.55
status: parked
restricted: false
notes: 'Overlap: pad_core (a mesh is a lamella/post array in another guise - blk_buckling_gated_printed_tpu_post_array
  is the closest existing mechanism) and, if it were used as a self-sensing brush
  face, pad_bristle. Nothing in the library currently carries a printed-in TPU strain-sensing
  element, so its value is the two-material FDM recipe, not a cleaning mechanism.
  LIMITS: no brushing or wiping measurement, no cleaning fraction, and no gripper
  - it is a wearable/soft-robotics sensor; only the abstract was available (no text_file
  for this hit), so the mesh geometry, nozzle, temperatures and layer settings are
  unknown and confidence is capped. The resistive-sensing claim depends on conductive
  filament availability, which is outside the TPU/PETG/PLA set this batch is written
  for; a pure-structure brick (mesh backing without the E-TPU) is reproducible at
  0.7+. bio_scale_mm [1,5] is a placeholder for the proposed mesh cell pitch, NOT
  an organism size (there is no organism); print_scale_mm [15,40] chosen so the mesh
  could sit under a bristle field at library pad length scales.'
provenance:
  query: flexible filament printed brush
  seed: w006
  source: s2
  worker: w006
  batch: 4
---

# Dual-extrusion TPU/E-TPU mesh face

Organism: none; dual-extruder FDM part with a pure-TPU flexible covering and a conductive-TPU mesh sensing component.

Structure. A two-material flexible part printed on a dual-extruder FDM machine: a flat flexible covering of pure TPU that carries the load, bonded to a mesh sensor component of electrically conductive TPU (E-TPU, carbon-loaded, 35 atomic % C / 33 wt % C by SEM-EDS) whose lattice geometry doubles as the compliant substructure.

Function. The mesh changes resistance as it is stretched, so the same printed element that lets a soft face bend also reports compression, bending and twisting in real time; as a brick idea it is a brush or lamella face that signals when its bristles are loaded and how worn the array has become.

Mechanism. Conductive contacts between carbon particles in the E-TPU struts separate and re-form as the mesh stretches, changing resistance; the pure-TPU skin keeps the assembly gas-tight and flexible so the mesh sees strain rather than abrasion. The composite reaches 250% stretchability and survives repeated compression, bending and twisting; tensile tests at 50, 70 and 100 mm/min gave stress at break 13.5, 16.4 and 25.5 MPa, strain at break 310%, 300% and 290%, and strain at yield 9%, 12% and 13%.

Scale: organism 1 to 5 mm; proposed brick 15 to 40 mm.

FDM evidence:
- TPU + electrically conductive TPU (E-TPU) dual-extruder FDM composite flexible strain sensor with a flat flexible covering and a mesh sensor component, Farid 2025

References:
- High‐Performance 3D Printed Thermoplastic Polyurethane Composite Resistive Flexible Strain Sensor (2025), doi:10.1002/app.56859

Notes. Overlap: pad_core (a mesh is a lamella/post array in another guise - blk_buckling_gated_printed_tpu_post_array is the closest existing mechanism) and, if it were used as a self-sensing brush face, pad_bristle. Nothing in the library currently carries a printed-in TPU strain-sensing element, so its value is the two-material FDM recipe, not a cleaning mechanism. LIMITS: no brushing or wiping measurement, no cleaning fraction, and no gripper - it is a wearable/soft-robotics sensor; only the abstract was available (no text_file for this hit), so the mesh geometry, nozzle, temperatures and layer settings are unknown and confidence is capped. The resistive-sensing claim depends on conductive filament availability, which is outside the TPU/PETG/PLA set this batch is written for; a pure-structure brick (mesh backing without the E-TPU) is reproducible at 0.7+. bio_scale_mm [1,5] is a placeholder for the proposed mesh cell pitch, NOT an organism size (there is no organism); print_scale_mm [15,40] chosen so the mesh could sit under a bristle field at library pad length scales.
