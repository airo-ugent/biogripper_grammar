---
id: blk_lignified_stiffness_gradient_in_tendon
name: Lignified stiffness gradient in tendon column
organism: 'Spermatophyta plant stems and tendrils (body part: lignified vascular tissue
  of the stem/tendril cross-section)'
structure: Modular cylinders whose internal metamaterial lattice has a different relative
  density in each region, joined face to face by embedded magnets, with tendons threaded
  through them and assembled in serial and parallel layouts.
function: 'Plants deposit lignin in chosen wall regions, hardening part of a stem
  or tendril so growth and loading give directed, asymmetric bending and self-support
  instead of uniform sagging. A printed column inherits that: one tendon input produces
  bending, twisting, double bending or contraction according to where the stiff struts
  sit.'
mechanism: Axial pull from the tendon is reacted by each module's local compressive
  stiffness, which is set by strut thickness and hence relative density. The softer
  regions compress and rotate more, so the stiffness map steers the deformation into
  a chosen mode, and computational plus experimental compression tests fix the optimum
  strut-thickness variation.
bio_scale_mm:
- 1.0
- 30.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Modular tendon-driven graded-architecture metamaterial cylinders with embedded magnets,
  printed from elastic resin (resin process not further specified), Ochoa/Cuan-Urquizo/Sandoval-Castro/Gonzalez
  2026
actuation:
- tendon
parameters:
- name: relative density between regions
  min: null
  max: null
  unit: ratio
  note: the graded variable; the abstract gives no values, only that local relative
    density sets the deformation mode
- name: strut thickness variation
  min: 0.5
  max: 3
  unit: mm
  note: the source optimises strut thickness by compression tests; my window is FDM
    wall-scale in PETG or TPU
- name: cylinder diameter
  min: 15
  max: 40
  unit: mm
  note: not in the abstract; my proposal for a finger-scale module
- name: module length
  min: 15
  max: 40
  unit: mm
  note: not in the abstract; one magnet-jointed module
- name: modules per column
  min: 1
  max: 4
  unit: count
  note: serial and parallel multi-module assemblies are characterised, plus a hybrid
    assembly that grasps
- name: tendon inputs
  min: 1
  max: 1
  unit: count
  note: 'the point of the design: a single input drives several modes'
- name: deformation modes encoded
  min: 1
  max: 4
  unit: count
  note: bending, twisting, double bending, contraction
references:
- doi: 10.1088/1361-665x/ae83f0
  arxiv: null
  title: Modular tendon-driven metamaterial cylinders for tunable deformation in soft
    robotic actuation
  year: 2026
  resolved: true
tags:
- stiffen
- conform
- wrap
- reach
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract only - this hit has no text_file in experiments/scout/batch-03/hits/j020/,
  so every number except the material class (elastic resin) and the single-tendon
  input is my proposal and is flagged as such. Overlap: the graded-stiffness idea
  is already carded from animals in blk_elephant_trunk_graded_stiffness_sections,
  blk_graded_return_stiffness_closes_knuckle, blk_graded_restoring_stiffness_along_the
  and blk_allometric_caudal_bending_strength, and graded infill appears in blk_infill_graded_tpu_friction_face;
  this card adds a plant mechanism (lignification) plus a tendon-driven demonstration.
  Confidence is modest because the printed evidence is resin, not filament: the FDM
  analogue is graded wall thickness or infill fraction in PETG/TPU, and the magnet
  joints would become printed snap or press fits. Fdm_evidence is deliberately empty
  - the source says 3D metamaterial and elastic resin, which does not name fused filament.'
provenance:
  query: topologically interlocked structure tunable stiffness tendon
  seed: j020
  source: s2
  worker: j020
  batch: 3
---

# Lignified stiffness gradient in tendon column

Organism: Spermatophyta plant stems and tendrils (body part: lignified vascular tissue of the stem/tendril cross-section).

Structure. Modular cylinders whose internal metamaterial lattice has a different relative density in each region, joined face to face by embedded magnets, with tendons threaded through them and assembled in serial and parallel layouts.

Function. Plants deposit lignin in chosen wall regions, hardening part of a stem or tendril so growth and loading give directed, asymmetric bending and self-support instead of uniform sagging. A printed column inherits that: one tendon input produces bending, twisting, double bending or contraction according to where the stiff struts sit.

Mechanism. Axial pull from the tendon is reacted by each module's local compressive stiffness, which is set by strut thickness and hence relative density. The softer regions compress and rotate more, so the stiffness map steers the deformation into a chosen mode, and computational plus experimental compression tests fix the optimum strut-thickness variation.

Scale: organism 1 to 30 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- Modular tendon-driven graded-architecture metamaterial cylinders with embedded magnets, printed from elastic resin (resin process not further specified), Ochoa/Cuan-Urquizo/Sandoval-Castro/Gonzalez 2026

References:
- Modular tendon-driven metamaterial cylinders for tunable deformation in soft robotic actuation (2026), doi:10.1088/1361-665x/ae83f0

Notes. Abstract only - this hit has no text_file in experiments/scout/batch-03/hits/j020/, so every number except the material class (elastic resin) and the single-tendon input is my proposal and is flagged as such. Overlap: the graded-stiffness idea is already carded from animals in blk_elephant_trunk_graded_stiffness_sections, blk_graded_return_stiffness_closes_knuckle, blk_graded_restoring_stiffness_along_the and blk_allometric_caudal_bending_strength, and graded infill appears in blk_infill_graded_tpu_friction_face; this card adds a plant mechanism (lignification) plus a tendon-driven demonstration. Confidence is modest because the printed evidence is resin, not filament: the FDM analogue is graded wall thickness or infill fraction in PETG/TPU, and the magnet joints would become printed snap or press fits. Fdm_evidence is deliberately empty - the source says 3D metamaterial and elastic resin, which does not name fused filament.
