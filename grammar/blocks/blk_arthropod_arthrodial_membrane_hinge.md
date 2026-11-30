---
id: blk_arthropod_arthrodial_membrane_hinge
name: Arthropod arthrodial membrane hinge
organism: Arthropoda (insect and crustacean intersegmental cuticle)
structure: Neighbouring sclerotised cuticle plates are joined by a narrow band of
  thin, unsclerotised cuticle (the arthrodial membrane), often folded and fibre-reinforced,
  with no separate pin or bearing. The plate-web-plate sequence is one continuous
  material throughout.
function: It lets each segment pair bend, twist and telescope while the load path
  through the animal stays continuous, and it springs the joint back toward neutral
  when muscle tension is released.
mechanism: 'Compliance is concentrated in one thin web whose bending stiffness scales
  roughly with the cube of its thickness, so the adjacent plates behave as near-rigid
  levers and the hinge line carries almost all the strain. Because web and plates
  are continuous, the joint is monolithic: no pivot friction, no backlash, and elastic
  strain energy in the web gives passive return. The same division of labour is reproduced
  in one print by grading stiff bodies against soft webs, or by pairing a rigid frame
  with elastomer flexures.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence:
- Monolithic flexure joint connecting flexible arm segments, TPU filament on FDM,
  Kulasekera 2025
- Three-point-bending coupons of FFF compliant mechanisms used to map flexural strength-to-modulus
  ratio, FFF polymer (filament grade not named in the abstract), Parkinson 2026
other_print_evidence:
- Dual-material compliant micromanipulator, PLA rigid transmission with TPU flexure
  joints, printing process not stated in the abstract, Ren 2026
- Compliant modified Jansen linkage built from cartwheel flexures, 3D printing with
  FEM and tensile testing, process and material not stated in the abstract, Javed
  2020
- Multi-flexure compliant motion amplifier in a piezo delta actuator, '3D polymer
  compound printing', polymer grade not stated, Chen 2022
actuation:
- passive
- tendon
parameters:
- name: hinge_web_thickness
  min: 0.8
  max: 4.0
  unit: mm
  note: 'Proposed sweep, not a source value: web stiffness sets the hinge; sources
    report no flexure thickness.'
- name: perimeter_wall_count
  min: 1
  max: 4
  unit: walls
  note: 'Parkinson 2026: increasing wall thickness gave the largest measured strength-to-modulus
    ratio of all parameters tried (exact levels not in the abstract).'
- name: top_bottom_ironing
  min: 0
  max: 1
  unit: on/off
  note: 'Parkinson 2026: ironing all layers significantly raised the strength-to-modulus
    ratio.'
- name: infill_pattern
  min: null
  max: null
  unit: pattern
  note: 'Parkinson 2026: honeycomb and rectilinear were the significantly better patterns;
    categorical choice, no numeric range given.'
- name: infill_density
  min: null
  max: null
  unit: '%'
  note: 'Parkinson 2026: little impact on strength-to-modulus ratio, so leave it low
    to save mass and print time.'
- name: infill_angle
  min: null
  max: null
  unit: deg
  note: 'Parkinson 2026: little impact on strength-to-modulus ratio.'
- name: free_bend_angle
  min: 0
  max: 29.2
  unit: deg
  note: 'Kulasekera 2025: 29.2 deg reached under 15.5 N with a linear force-displacement
    response, so deflection is predictable.'
- name: plate_span
  min: 10
  max: 60
  unit: mm
  note: 'Proposed template range: 10 mm webs for a fingertip chain up to 60 mm plates
    for a wrist link; Kulasekera''s joint dimensions are not in the abstract.'
references:
- doi: 10.1109/mercon67903.2025.11217085
  arxiv: null
  title: Monolithic TPU Flexure Joints for Confined-Space Tendon-Driven Robotic Arms
  year: 2025
  resolved: true
- doi: 10.1108/rpj-12-2025-0622
  arxiv: null
  title: Investigating effects of printing parameters on flexural strength-to-modulus
    ratio of 3D printed compliant mechanisms
  year: 2026
  resolved: true
- doi: 10.1088/1742-6596/3291/1/012031
  arxiv: null
  title: A 3D-Printed Dual-Material Compliant Piezoelectric Micromanipulator for Vision-Assisted
    Local Task-Space Positioning
  year: 2026
  resolved: true
- doi: 10.1109/raeecs50817.2020.9265705
  arxiv: null
  title: Design and Analysis of a 3D Printed Compliant Modified Jansen's Linkage by
    Using Cartwheel Flexures
  year: 2020
  resolved: true
- doi: 10.1088/1361-665x/ac8a2c
  arxiv: null
  title: Linear displacement and force characterisation of a 3D-printed flexure-based
    delta actuator
  year: 2022
  resolved: true
tags:
- conform
- reach
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: this is the missing biological source card for the `flexure` brick
  (registry biology is ''none'', and brief-01 lists `flexure` as having no source
  card); it also bears on `dxl_wrist`/`wrist` as a low-friction monolithic connector.
  The Kulasekera joint is described as inspired by octopus arms and elephant trunks,
  so it also touches blk_log_spiral; I carded the arthrodial membrane instead because
  that is the actual biological structure a plate-web-plate flexure copies. Caveats:
  the arthropod anatomy and the ''stiffness scales with the cube of thickness'' argument
  are my own general knowledge, not statements of any hit; bio_scale_mm is an assumed
  insect/crustacean intersegmental joint size, since no source reports one. The seed
  asked about fatigue and this hit set contains NO elastomer cycle-life data: Parkinson
  gives a strength-to-modulus (PRBM) design handle instead, and the only fatigue numbers
  are Shen 2025''s titanium implant limits, which do not transfer. Print scale is
  a proposed gripper band, not a source measurement. Uncitable hit noted for the curator:
  ''Fatigue Testing of 3D-Printed Compliant Joints: An Experimental Study'' (L. Safai,
  2018) has no DOI, no arXiv id and no abstract in hits/s197.json, so it cannot be
  referenced here and should be re-mined with an identifier.'
provenance:
  query: 3D printed compliant mechanism TPU flexure fatigue
  seed: s197
  source: s2
  worker: s197
  batch: 1
---

# Arthropod arthrodial membrane hinge

Organism: Arthropoda (insect and crustacean intersegmental cuticle).

Structure. Neighbouring sclerotised cuticle plates are joined by a narrow band of thin, unsclerotised cuticle (the arthrodial membrane), often folded and fibre-reinforced, with no separate pin or bearing. The plate-web-plate sequence is one continuous material throughout.

Function. It lets each segment pair bend, twist and telescope while the load path through the animal stays continuous, and it springs the joint back toward neutral when muscle tension is released.

Mechanism. Compliance is concentrated in one thin web whose bending stiffness scales roughly with the cube of its thickness, so the adjacent plates behave as near-rigid levers and the hinge line carries almost all the strain. Because web and plates are continuous, the joint is monolithic: no pivot friction, no backlash, and elastic strain energy in the web gives passive return. The same division of labour is reproduced in one print by grading stiff bodies against soft webs, or by pairing a rigid frame with elastomer flexures.

Scale: organism 2 to 20 mm; proposed brick 10 to 60 mm.

FDM evidence:
- Monolithic flexure joint connecting flexible arm segments, TPU filament on FDM, Kulasekera 2025
- Three-point-bending coupons of FFF compliant mechanisms used to map flexural strength-to-modulus ratio, FFF polymer (filament grade not named in the abstract), Parkinson 2026

Other print evidence (not FDM):
- Dual-material compliant micromanipulator, PLA rigid transmission with TPU flexure joints, printing process not stated in the abstract, Ren 2026
- Compliant modified Jansen linkage built from cartwheel flexures, 3D printing with FEM and tensile testing, process and material not stated in the abstract, Javed 2020
- Multi-flexure compliant motion amplifier in a piezo delta actuator, '3D polymer compound printing', polymer grade not stated, Chen 2022

References:
- Monolithic TPU Flexure Joints for Confined-Space Tendon-Driven Robotic Arms (2025), doi:10.1109/mercon67903.2025.11217085
- Investigating effects of printing parameters on flexural strength-to-modulus ratio of 3D printed compliant mechanisms (2026), doi:10.1108/rpj-12-2025-0622
- A 3D-Printed Dual-Material Compliant Piezoelectric Micromanipulator for Vision-Assisted Local Task-Space Positioning (2026), doi:10.1088/1742-6596/3291/1/012031
- Design and Analysis of a 3D Printed Compliant Modified Jansen's Linkage by Using Cartwheel Flexures (2020), doi:10.1109/raeecs50817.2020.9265705
- Linear displacement and force characterisation of a 3D-printed flexure-based delta actuator (2022), doi:10.1088/1361-665x/ac8a2c

Notes. Overlap: this is the missing biological source card for the `flexure` brick (registry biology is 'none', and brief-01 lists `flexure` as having no source card); it also bears on `dxl_wrist`/`wrist` as a low-friction monolithic connector. The Kulasekera joint is described as inspired by octopus arms and elephant trunks, so it also touches blk_log_spiral; I carded the arthrodial membrane instead because that is the actual biological structure a plate-web-plate flexure copies. Caveats: the arthropod anatomy and the 'stiffness scales with the cube of thickness' argument are my own general knowledge, not statements of any hit; bio_scale_mm is an assumed insect/crustacean intersegmental joint size, since no source reports one. The seed asked about fatigue and this hit set contains NO elastomer cycle-life data: Parkinson gives a strength-to-modulus (PRBM) design handle instead, and the only fatigue numbers are Shen 2025's titanium implant limits, which do not transfer. Print scale is a proposed gripper band, not a source measurement. Uncitable hit noted for the curator: 'Fatigue Testing of 3D-Printed Compliant Joints: An Experimental Study' (L. Safai, 2018) has no DOI, no arXiv id and no abstract in hits/s197.json, so it cannot be referenced here and should be re-mined with an identifier.
