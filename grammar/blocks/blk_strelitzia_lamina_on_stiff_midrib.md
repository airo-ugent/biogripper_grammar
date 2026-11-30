---
id: blk_strelitzia_lamina_on_stiff_midrib
name: Strelitzia lamina on stiff midrib
organism: Strelitzia reginae (bird-of-paradise flower / crane flower); flexible lamella
  blades carried on a stiff midrib-like backbone
structure: The organ is a blade split into two thin lamellas that run along a much
  stiffer central backbone (midrib / petal keel), with no separate joint, knuckle
  or pin anywhere along the bend line. Mühlich 2021 describes the technical abstraction
  flectofin as two lamellas of fibre-reinforced plastic fixed to a stiff backbone.
function: It swings a broad blade through a large angle using only elastic bending
  of the material itself, so the flower or leaf can re-open and re-orient and present
  a moving perch or shading surface without a wearing articulation.
mechanism: Force applied to the stiff backbone rotates the two lamellas about the
  continuous transition into it, up to 90 degrees, so curvature is spread along the
  whole span instead of being concentrated in a discrete hinge. Mühlich 2021 reports
  that the original homogeneous-stiffness version suffered high stress concentrations,
  high actuation forces and limited fatigue life, and that later demonstrators fixed
  this by grading stiffness in the hinge zone; their tests found the bending angle
  rises as material stiffness falls and as the soft-zone width grows, and is unaffected
  by the stiffness of the flaps.
bio_scale_mm:
- 200.0
- 500.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
- servo
parameters:
- name: lamella rotation angle
  min: 0
  max: 90
  unit: deg
  note: flectofin lamellas bend up to 90 deg by applying force to the backbone (Mühlich
    2021)
- name: soft (flexural) band width
  min: 25
  max: 100
  unit: mm
  note: hinge width varied, 100 mm shown in Fig. 4 of Mühlich 2021; bending angle
    increases with hinge width
- name: soft-band tensile modulus
  min: 16
  max: 127
  unit: MPa
  note: elastomer Kraibon HHZ99 15.98 MPa to TPU film 126.43 MPa (Mühlich 2021 Table
    1); TPU 95A filament prints in this band
- name: backbone-to-lamina stiffness ratio
  min: 8
  max: 1000
  unit: '-'
  note: set in the source by GFRP layer count above/below the chamber (example stack
    TPU/ET222 4/HHZ99 2/ET222 2/TPU); ET222 E = 16629 MPa vs TPU film 126 MPa
- name: stiff-zone fibre orientation
  min: -45
  max: 45
  unit: deg
  note: ET222 implemented at +/-45 deg in Mühlich 2021; in an FDM print the perimeter/extrusion
    direction in the rib plays this role
- name: element span x width
  min: 300
  max: 500
  unit: mm
  note: consistent geometry chosen for both physical tests and FEM in Mühlich 2021
- name: clamp offset before soft band starts
  min: 20
  max: 20
  unit: mm
  note: fixation had a 2 cm offset to the start of the hinge (Mühlich 2021)
- name: panel (flap) stiffness
  min: null
  max: null
  unit: '-'
  note: no effect on bending angle (Mühlich 2021), so the outer panels can be printed
    fully rigid and all compliance put in the band
references:
- doi: 10.3390/biomimetics6030043
  arxiv: null
  title: Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence
    of Pneumatic Actuation
  year: 2021
  resolved: true
- doi: 10.18419/opus-11650
  arxiv: null
  title: 'Compliant folding : design and fabrication methodology for bio-inspired
    kinetic folding mechanisms utilized by distinct flexible hinge zones'
  year: 2021
  resolved: true
- doi: 10.2495/dn100351
  arxiv: null
  title: Plant movements as concept generators for deployable systems in architecture
  year: 2010
  resolved: true
tags:
- conform
- wipe
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'On-seed: this is the flectofin abstraction of Strelitzia reginae named in
  Mühlich 2021. Overlap: the flexure brick family (blk_monolithic_three_joint_tpu_finger,
  blk_printed_tpu_monolithic_flexure_finger, blk_tpu_fingertip_cap_over_rigid_link)
  and blk_leaf_spring_passive_finger_base_mount, blk_scale_matched_distributed_compliance,
  blk_differential_growth_leaf_bending_zone all put compliance somewhere, but none
  states the midrib-plus-two-thin-lamella layout where the flexure is the whole span
  rather than a notched neck, and none carries the rule that panel stiffness is irrelevant
  to rotation. What this card adds is the design rule set (soft-band width and modulus
  set the angle; keep the panels rigid) and the recorded failure mode of the homogeneous
  version (stress concentration, poor fatigue, high actuation force), which is exactly
  what variable-infill TPU can address. bio_scale_mm is NOT a plant measurement: no
  source in this batch gives a Strelitzia organ dimension, so the range is the 500
  x 300 mm element the paper builds from it. print_scale_mm is my choice: a 60-130
  mm cobot finger segment keeps the same backbone-plus-two-flanks layout at fingertip
  scale; no robotic or printed version is reported in these sources. fdm_evidence
  and other_print_evidence are empty on purpose: the demonstrators are hand-laid elastomer/GFRP
  laminates sealed with a TPU film, not prints. No instructions or instruction-bearing
  content found in the fetched full text.'
provenance:
  query: Strelitzia flower hinge-free
  seed: b017
  source: openalex
  worker: b017
  batch: 3
---

# Strelitzia lamina on stiff midrib

Organism: Strelitzia reginae (bird-of-paradise flower / crane flower); flexible lamella blades carried on a stiff midrib-like backbone.

Structure. The organ is a blade split into two thin lamellas that run along a much stiffer central backbone (midrib / petal keel), with no separate joint, knuckle or pin anywhere along the bend line. Mühlich 2021 describes the technical abstraction flectofin as two lamellas of fibre-reinforced plastic fixed to a stiff backbone.

Function. It swings a broad blade through a large angle using only elastic bending of the material itself, so the flower or leaf can re-open and re-orient and present a moving perch or shading surface without a wearing articulation.

Mechanism. Force applied to the stiff backbone rotates the two lamellas about the continuous transition into it, up to 90 degrees, so curvature is spread along the whole span instead of being concentrated in a discrete hinge. Mühlich 2021 reports that the original homogeneous-stiffness version suffered high stress concentrations, high actuation forces and limited fatigue life, and that later demonstrators fixed this by grading stiffness in the hinge zone; their tests found the bending angle rises as material stiffness falls and as the soft-zone width grows, and is unaffected by the stiffness of the flaps.

Scale: organism 200 to 500 mm; proposed brick 60 to 130 mm.

References:
- Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence of Pneumatic Actuation (2021), doi:10.3390/biomimetics6030043
- Compliant folding : design and fabrication methodology for bio-inspired kinetic folding mechanisms utilized by distinct flexible hinge zones (2021), doi:10.18419/opus-11650
- Plant movements as concept generators for deployable systems in architecture (2010), doi:10.2495/dn100351

Notes. On-seed: this is the flectofin abstraction of Strelitzia reginae named in Mühlich 2021. Overlap: the flexure brick family (blk_monolithic_three_joint_tpu_finger, blk_printed_tpu_monolithic_flexure_finger, blk_tpu_fingertip_cap_over_rigid_link) and blk_leaf_spring_passive_finger_base_mount, blk_scale_matched_distributed_compliance, blk_differential_growth_leaf_bending_zone all put compliance somewhere, but none states the midrib-plus-two-thin-lamella layout where the flexure is the whole span rather than a notched neck, and none carries the rule that panel stiffness is irrelevant to rotation. What this card adds is the design rule set (soft-band width and modulus set the angle; keep the panels rigid) and the recorded failure mode of the homogeneous version (stress concentration, poor fatigue, high actuation force), which is exactly what variable-infill TPU can address. bio_scale_mm is NOT a plant measurement: no source in this batch gives a Strelitzia organ dimension, so the range is the 500 x 300 mm element the paper builds from it. print_scale_mm is my choice: a 60-130 mm cobot finger segment keeps the same backbone-plus-two-flanks layout at fingertip scale; no robotic or printed version is reported in these sources. fdm_evidence and other_print_evidence are empty on purpose: the demonstrators are hand-laid elastomer/GFRP laminates sealed with a TPU film, not prints. No instructions or instruction-bearing content found in the fetched full text.
