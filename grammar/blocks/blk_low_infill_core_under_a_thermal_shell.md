---
id: blk_low_infill_core_under_a_thermal_shell
name: Low-infill core under a thermal shell
organism: No organism named in source (a gecko-inspired gripper appears only as prior
  art); a wear-resistant skin over a compliant pad is this scout's analogy
structure: 'Concentric layers: an FDM-printed TPU core at 10-15% infill, a cast silicone
  (Moldstar AS40) structural layer, an outer thermal shell made from layered 70% PTFE
  / 30% PETG sheet, a thin flexible aerogel insulation membrane, and a reflective
  aluminium outer film. A brushed liquid-polyurethane coat on the gripping face supplies
  the tack, and the nylon fishing-line tendons are brushed with molybdenum-disulphide
  grease.'
function: It keeps a tendon-driven soft gripper able to close on irregular objects
  while the outside swings between about -197 C in shadow and +205 C in sunlight,
  with the interior only seeing -96 C to +153 C. The stack also resolves the conflicting
  demand for a compliant, grippy inside and a tough, non-sticking outside.
mechanism: 'Each layer buys one property and sits where its weak point is shielded:
  the low-infill TPU lattice bends, the silicone carries structure and damps silicone
  vibration, the PTFE sheet changes elasticity by only about 10% across the range,
  and aerogel plus aluminium slow the heat wave. Layer thicknesses come from a transient
  conduction-radiation model that holds a safety factor of 1.2 to each material''s
  crystallisation and melting limits. The by-product is a temperature-driven stiffness
  switch, with grasp force rising up to 220% cold and falling by no more than 50%
  hot.'
bio_scale_mm:
- 100.0
- 100.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence:
- Inner compliant core layer, TPU at 10-15% infill, printed by Fused Deposition Modeling
  - Ruiz et al. 2023 (arXiv 2311.08942)
other_print_evidence:
- Silicone (AS40 with catalyst) structural layer cured 4-6 h in a mould that can be
  3D printed - Ruiz et al. 2023 (arXiv 2311.08942)
- Thermal shell formed by layering 70% PTFE / 30% PETG sheet onto the body (sheet
  process not stated; the source calls printing pure PTFE unrobust, and cold moulding
  and sintering complex) - Ruiz et al. 2023 (arXiv 2311.08942)
actuation:
- tendon
- servo
- passive
parameters:
- name: core_infill
  min: 10
  max: 15
  unit: '%'
  note: FDM TPU core, low infill for inherent flexibility and light weight
- name: shell_infill_equivalent
  min: 25
  max: 30
  unit: '%'
  note: low infill cited for the PTFE layer; in the prototype the shell is sheet rather
    than printed
- name: modelled_gripper_diameter
  min: 100
  max: 100
  unit: mm
  note: constant 10 cm diameter used for the thermal simulation and the prototype
- name: operating_temperature
  min: -180
  max: 220
  unit: C
  note: demonstrated performance range
- name: thermal_design_safety_factor
  min: 1.2
  max: 1.2
  unit: ratio
  note: each layer kept 1.2 away from its crystallisation and melting limits
- name: grasp_force_change_with_temperature
  min: -50
  max: 220
  unit: '%'
  note: 'hot: no more than 50% loss; cryogenic: up to 220% gain, i.e. a passive stiffness
    switch'
- name: silicone_cure_time
  min: 4
  max: 6
  unit: h
  note: AS40 poured into the printed mould
- name: ptfe_share_in_shell_blend
  min: 70
  max: 70
  unit: '%'
  note: 70% PTFE / 30% PETG sheet, the PETG being the printable binder
references:
- doi: null
  arxiv: '2311.08942'
  title: Thermally-Resilient Soft Gripper for On-Orbit Operations
  year: 2023
  resolved: true
tags:
- conform
- capture
- scrape
- clean
- stiffen
confidence: 0.6
status: rejected
restricted: false
notes: 'OVERLAP: layered stiffness gradients are well covered by blk_modulus_graded_fingertip_skin_stack,
  blk_ostrich_toe_pad_trilayer_stack, blk_cat_paw_pad_two_layer_lattice_cushion, blk_human_finger_tri_layer_stiffness_gradient
  and blk_interlacing_lattice_with_viscoelastic_infill; what is new here is the outside-in
  rule that a printed low-infill TPU body can be kept working by bonding a near-inelastic,
  low-adhesion sheet facing, which is exactly the abrasion problem for a wiping and
  scraping brick, and the low-friction/high-friction split between the PTFE back face
  and the brushed PU grip face. This is also the only FDM-named source in the seed.
  bio_scale_mm carries the source''s 100 mm modelled gripper diameter because no organism
  is named; print_scale_mm proposes a 40-100 mm printed lattice blank for a cobot
  finger or pad. DOUBTS: Table III''s layer-thickness figures (26 / 23 / 32 / 19)
  come through the text extraction with their units dropped, so they are deliberately
  not used as mm; the +220% cryogenic force gain is a hazard in the source''s own
  framing and I am only borrowing it as a stiffness-switch demonstration; aerogel
  and aluminium film are not printable, so a printed brick would reproduce the core
  plus sheet facing only. CAUTION: the paper also uses the abbreviation FDM for finite
  difference method, so only the manufacturing paragraph is printing evidence.'
provenance:
  query: servo-driven soft gripper
  seed: v016
  source: arxiv
  worker: v016
  batch: 2
---

# Low-infill core under a thermal shell

Organism: No organism named in source (a gecko-inspired gripper appears only as prior art); a wear-resistant skin over a compliant pad is this scout's analogy.

Structure. Concentric layers: an FDM-printed TPU core at 10-15% infill, a cast silicone (Moldstar AS40) structural layer, an outer thermal shell made from layered 70% PTFE / 30% PETG sheet, a thin flexible aerogel insulation membrane, and a reflective aluminium outer film. A brushed liquid-polyurethane coat on the gripping face supplies the tack, and the nylon fishing-line tendons are brushed with molybdenum-disulphide grease.

Function. It keeps a tendon-driven soft gripper able to close on irregular objects while the outside swings between about -197 C in shadow and +205 C in sunlight, with the interior only seeing -96 C to +153 C. The stack also resolves the conflicting demand for a compliant, grippy inside and a tough, non-sticking outside.

Mechanism. Each layer buys one property and sits where its weak point is shielded: the low-infill TPU lattice bends, the silicone carries structure and damps silicone vibration, the PTFE sheet changes elasticity by only about 10% across the range, and aerogel plus aluminium slow the heat wave. Layer thicknesses come from a transient conduction-radiation model that holds a safety factor of 1.2 to each material's crystallisation and melting limits. The by-product is a temperature-driven stiffness switch, with grasp force rising up to 220% cold and falling by no more than 50% hot.

Scale: organism 100 to 100 mm; proposed brick 40 to 100 mm.

FDM evidence:
- Inner compliant core layer, TPU at 10-15% infill, printed by Fused Deposition Modeling - Ruiz et al. 2023 (arXiv 2311.08942)

Other print evidence (not FDM):
- Silicone (AS40 with catalyst) structural layer cured 4-6 h in a mould that can be 3D printed - Ruiz et al. 2023 (arXiv 2311.08942)
- Thermal shell formed by layering 70% PTFE / 30% PETG sheet onto the body (sheet process not stated; the source calls printing pure PTFE unrobust, and cold moulding and sintering complex) - Ruiz et al. 2023 (arXiv 2311.08942)

References:
- Thermally-Resilient Soft Gripper for On-Orbit Operations (2023), arXiv:2311.08942

Notes. OVERLAP: layered stiffness gradients are well covered by blk_modulus_graded_fingertip_skin_stack, blk_ostrich_toe_pad_trilayer_stack, blk_cat_paw_pad_two_layer_lattice_cushion, blk_human_finger_tri_layer_stiffness_gradient and blk_interlacing_lattice_with_viscoelastic_infill; what is new here is the outside-in rule that a printed low-infill TPU body can be kept working by bonding a near-inelastic, low-adhesion sheet facing, which is exactly the abrasion problem for a wiping and scraping brick, and the low-friction/high-friction split between the PTFE back face and the brushed PU grip face. This is also the only FDM-named source in the seed. bio_scale_mm carries the source's 100 mm modelled gripper diameter because no organism is named; print_scale_mm proposes a 40-100 mm printed lattice blank for a cobot finger or pad. DOUBTS: Table III's layer-thickness figures (26 / 23 / 32 / 19) come through the text extraction with their units dropped, so they are deliberately not used as mm; the +220% cryogenic force gain is a hazard in the source's own framing and I am only borrowing it as a stiffness-switch demonstration; aerogel and aluminium film are not printable, so a printed brick would reproduce the core plus sheet facing only. CAUTION: the paper also uses the abbreviation FDM for finite difference method, so only the manufacturing paragraph is printing evidence.
