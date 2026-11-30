---
id: blk_crustacean_arthrodial_membrane_webbing
name: Crustacean arthrodial membrane webbing
organism: Crustacea (crayfish and crab intersegmental cuticle)
structure: Between the hardened plates of a crustacean limb or abdomen runs a thin
  unsclerotised cuticle sheet, the arthrodial membrane, which stays continuous across
  every joint and is corrugated or folded when the animal is relaxed. Muscle and tendon
  attachments that cross segment boundaries, and the animal's haemolymph pressure,
  are both carried by this same sheet.
function: It lets neighbouring plates flex, rotate and slide while keeping the animal
  sealed against water, particles and desiccation, and it mechanically couples one
  segment's bend to the next. Where the sheet is broad it also stores and returns
  elastic energy after muscle shortening, so fewer actuators span more body.
mechanism: All the bending strain of a joint is concentrated into a sheet far thinner
  and softer than the plates around it, so hinge stiffness in the intended direction
  is low while the same sheet still resists puncture and in-plane tension. Its folds
  unfold progressively, giving large rotation without tearing. The bonded margins
  into each plate transmit shear, so the plates share load instead of peeling apart.
bio_scale_mm:
- 3.0
- 25.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- other
parameters:
- name: web_thickness
  min: 0.4
  max: 2
  unit: mm
  note: proposed; one to a few printed walls of TPU, source gives none
- name: unsupported_span_between_rigid_plates
  min: 10
  max: 40
  unit: mm
  note: proposed from one connective sheet spanning a tile array
- name: bonded_overlap_into_plate
  min: 3
  max: 10
  unit: mm
  note: proposed; the margin anchoring the sheet so shear transfers between plates
- name: fold_or_corrugation_pitch
  min: 2
  max: 8
  unit: mm
  note: proposed; sets how far the sheet unfolds before membrane stress dominates
- name: tile_dof
  min: 3
  max: 3
  unit: dimensionless
  note: 'source: array of 3-DoF origami-inspired tiles'
- name: manipulated_area_gain_at_fixed_actuator_count
  min: 1.84
  max: 1.84
  unit: ratio
  note: 'source: the inter-tile compliant layer raises manipulated area 1.84x with
    no extra actuators'
- name: tile_pitch
  min: null
  max: null
  unit: mm
  note: source reduces actuator density but states no tile pitch
references:
- doi: null
  arxiv: '2509.13998'
  title: 'Flexible and Foldable: Workspace Analysis and Object Manipulation Using
    a Soft, Interconnected, Origami-Inspired Actuator Array'
  year: 2025
  resolved: true
tags:
- conform
- wrap
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: distinct from flexure (a flexure localises bending at one hinge line;
  this is a continuous sheet spanning many joints and keeping the surface closed)
  and complementary to the segmented bricks vertebra, fin_ray and taper, which have
  plates but no connective membrane; different from return_strip, an antagonistic
  spring rather than a sealed skin. The brittle-star ossicle cards already cover discrete
  ossicle-plus-ligament joints, so the new information is the continuous-skin idea
  plus the quantitative claim that a compliant connective layer raises usable manipulation
  area 1.84x at unchanged actuator count. Only the abstract was available for this
  hit, so no process or material is stated; origami arrays are usually printed in
  filament but that must not be inferred, hence empty evidence lists. Bio description
  is my own general knowledge, the paper is an engineered analog. Print scale proposed
  to span two printed wrist segments.'
provenance:
  query: compliant end effector surface
  seed: s156
  source: arxiv
  worker: s156
  batch: 1
---

# Crustacean arthrodial membrane webbing

Organism: Crustacea (crayfish and crab intersegmental cuticle).

Structure. Between the hardened plates of a crustacean limb or abdomen runs a thin unsclerotised cuticle sheet, the arthrodial membrane, which stays continuous across every joint and is corrugated or folded when the animal is relaxed. Muscle and tendon attachments that cross segment boundaries, and the animal's haemolymph pressure, are both carried by this same sheet.

Function. It lets neighbouring plates flex, rotate and slide while keeping the animal sealed against water, particles and desiccation, and it mechanically couples one segment's bend to the next. Where the sheet is broad it also stores and returns elastic energy after muscle shortening, so fewer actuators span more body.

Mechanism. All the bending strain of a joint is concentrated into a sheet far thinner and softer than the plates around it, so hinge stiffness in the intended direction is low while the same sheet still resists puncture and in-plane tension. Its folds unfold progressively, giving large rotation without tearing. The bonded margins into each plate transmit shear, so the plates share load instead of peeling apart.

Scale: organism 3 to 25 mm; proposed brick 20 to 60 mm.

References:
- Flexible and Foldable: Workspace Analysis and Object Manipulation Using a Soft, Interconnected, Origami-Inspired Actuator Array (2025), arXiv:2509.13998

Notes. Overlap: distinct from flexure (a flexure localises bending at one hinge line; this is a continuous sheet spanning many joints and keeping the surface closed) and complementary to the segmented bricks vertebra, fin_ray and taper, which have plates but no connective membrane; different from return_strip, an antagonistic spring rather than a sealed skin. The brittle-star ossicle cards already cover discrete ossicle-plus-ligament joints, so the new information is the continuous-skin idea plus the quantitative claim that a compliant connective layer raises usable manipulation area 1.84x at unchanged actuator count. Only the abstract was available for this hit, so no process or material is stated; origami arrays are usually printed in filament but that must not be inferred, hence empty evidence lists. Bio description is my own general knowledge, the paper is an engineered analog. Print scale proposed to span two printed wrist segments.
