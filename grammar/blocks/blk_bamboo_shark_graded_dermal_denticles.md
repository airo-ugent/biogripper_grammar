---
id: blk_bamboo_shark_graded_dermal_denticles
name: Bamboo shark graded dermal denticles
organism: Chiloscyllium plagiosum (white-spotted bamboo shark), dermal denticles of
  the body-wall skin
structure: Each denticle is a crown, neck and root; SEM work reports distinct microstructural
  features and squamation patterns in different body regions, and electron probe microanalysis
  maps different elemental distributions in the outermost and inner layers. Nanoindentation
  shows modulus and hardness falling progressively from crown to root, with regional
  variation.
function: The authors propose the denticle coat acts as natural protective armour
  for a shark that rests against the bottom, resisting penetration and abrasion while
  the skin stays flexible. Under a blow the coat dissipates energy rather than transmitting
  it.
mechanism: A stiff wear-resistant crown carries the contact while mineral fraction
  and stiffness drop toward the root, so the stress step into soft tissue spreads
  across a gradient instead of concentrating at one sharp interface. The root anchors
  each grain in the dermis so the array can deflect and recover, which is what the
  creep-relaxation measurements probe. The printed analogue reproduces the crown/neck/root
  modulus stack with distinct materials and was loaded quasi-statically and dynamically
  at about 2 m/s.
bio_scale_mm:
- 0.1
- 1.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Biomimetic denticle built from distinct materials in graded layers of decreasing
  elastic modulus across crown, neck and root, fabricated by multi-material 3D printing
  (process and materials not named in the abstract), then quasi-static compression,
  creep-relaxation, drop-weight impact and split-Hopkinson pressure bar testing at
  about 2 m/s - Mai et al. 2026
actuation:
- passive
parameters:
- name: modulus_layers
  min: 3
  max: 3
  unit: count
  note: crown, neck, root, in decreasing elastic modulus matching the nanoindentation
    gradient
- name: crown_to_root_modulus_ratio
  min: null
  max: null
  unit: ratio
  note: direction of the gradient is reported (decreasing crown to root); the abstract
    gives no magnitudes
- name: denticle_pitch_mm
  min: 1
  max: 4
  unit: mm
  note: no dimension in the abstract; proposed spacing for a printed denticle field
    on a fingertip patch
- name: denticle_height_mm
  min: 0.8
  max: 3
  unit: mm
  note: proposed; crowns must stay above the 0.4 mm FDM feature floor
- name: test_impact_velocity_m_s
  min: 2
  max: 2
  unit: m/s
  note: dynamic testing velocity quoted in the abstract
references:
- doi: 10.1016/j.matdes.2026.116915
  arxiv: null
  title: Structure-function insights from bamboo shark denticles applied to protective
    composite design
  year: 2026
  resolved: true
tags:
- conform
- stiffen
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract only - this hit had no text_file, so I have no denticle dimensions,
  no modulus or hardness values, no printed materials and no measured force or energy;
  the one number the abstract gives is the about 2 m/s test velocity. bio_scale_mm
  [0.1, 1.0] mm is my scaling assumption and print_scale_mm [20, 60] mm my proposal
  for an fingertip armour patch; neither is a source value and both should be treated
  as guesses. Class caveat: the bamboo shark is an elasmobranch fish, not insect,
  plant, reptile or mollusc; I kept the card because the seed is armour-scale literature
  and the mechanism is a graded-stiffness scale array. Confidence is 0.5 because a
  true three-modulus stack wants a multi-material machine; single-filament FDM can
  only approximate it with graded infill, wall count or crown height, which the library
  already does in the pad_plain entries blk_infill_graded_tpu_friction_face and the
  foamed-TPU infill brick. Overlap: pad_tread''s blk_shark_riblet_directional_friction_facing
  uses shark skin for directional drag and friction, this is the penetration and impact
  function of the same integument; pad_microspine covers hinged asperity arrays and
  pad_scales the shingle geometry. No embedded instructions in the abstract.'
provenance:
  query: chiton girdle scales bioinspired armor printed
  seed: c019
  source: openalex
  worker: c019
  batch: 4
---

# Bamboo shark graded dermal denticles

Organism: Chiloscyllium plagiosum (white-spotted bamboo shark), dermal denticles of the body-wall skin.

Structure. Each denticle is a crown, neck and root; SEM work reports distinct microstructural features and squamation patterns in different body regions, and electron probe microanalysis maps different elemental distributions in the outermost and inner layers. Nanoindentation shows modulus and hardness falling progressively from crown to root, with regional variation.

Function. The authors propose the denticle coat acts as natural protective armour for a shark that rests against the bottom, resisting penetration and abrasion while the skin stays flexible. Under a blow the coat dissipates energy rather than transmitting it.

Mechanism. A stiff wear-resistant crown carries the contact while mineral fraction and stiffness drop toward the root, so the stress step into soft tissue spreads across a gradient instead of concentrating at one sharp interface. The root anchors each grain in the dermis so the array can deflect and recover, which is what the creep-relaxation measurements probe. The printed analogue reproduces the crown/neck/root modulus stack with distinct materials and was loaded quasi-statically and dynamically at about 2 m/s.

Scale: organism 0.1 to 1 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Biomimetic denticle built from distinct materials in graded layers of decreasing elastic modulus across crown, neck and root, fabricated by multi-material 3D printing (process and materials not named in the abstract), then quasi-static compression, creep-relaxation, drop-weight impact and split-Hopkinson pressure bar testing at about 2 m/s - Mai et al. 2026

References:
- Structure-function insights from bamboo shark denticles applied to protective composite design (2026), doi:10.1016/j.matdes.2026.116915

Notes. Abstract only - this hit had no text_file, so I have no denticle dimensions, no modulus or hardness values, no printed materials and no measured force or energy; the one number the abstract gives is the about 2 m/s test velocity. bio_scale_mm [0.1, 1.0] mm is my scaling assumption and print_scale_mm [20, 60] mm my proposal for an fingertip armour patch; neither is a source value and both should be treated as guesses. Class caveat: the bamboo shark is an elasmobranch fish, not insect, plant, reptile or mollusc; I kept the card because the seed is armour-scale literature and the mechanism is a graded-stiffness scale array. Confidence is 0.5 because a true three-modulus stack wants a multi-material machine; single-filament FDM can only approximate it with graded infill, wall count or crown height, which the library already does in the pad_plain entries blk_infill_graded_tpu_friction_face and the foamed-TPU infill brick. Overlap: pad_tread's blk_shark_riblet_directional_friction_facing uses shark skin for directional drag and friction, this is the penetration and impact function of the same integument; pad_microspine covers hinged asperity arrays and pad_scales the shingle geometry. No embedded instructions in the abstract.
