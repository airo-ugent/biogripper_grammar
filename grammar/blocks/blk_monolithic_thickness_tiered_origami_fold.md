---
id: blk_monolithic_thickness_tiered_origami_fold
name: Monolithic thickness-tiered origami fold
organism: none (spatially programmed stiffness anisotropy)
structure: 'One printed soft folding actuator whose facets and creases are the same
  material in the same print, differentiated only by wall thickness tiers: thick where
  the bend must not happen, thin along the fold line, arranged in an origami geometry
  so the body is compliant in the intended direction and stiff in every other one.'
function: 'No organism. It solves the recurring soft-robot failure of a compliant
  finger bulging and twisting where you did not ask: a single module gives an accurate,
  repeatable fold, and modules link and orient to each other so a chain of identical
  parts mechanically programs a multi-DoF path with no controller in the loop.'
mechanism: Stiffness anisotropy is encoded in geometry instead of in reinforcements,
  inlays or assembly - thickness tiers set the local bending stiffness, so deformation
  is steered into the crease and resisted along the facets. Because the fold direction
  is a property of the printed shape, chaining modules and rotating each relative
  to its neighbour presets the trajectory (geometry-encoded grasp paths), and the
  same primitive was reused to build a 4-DoF wearable haptic device, a 3-DoF kinesthetic
  joystick and a modular underwater gripper. Single material, single print, zero assembly
  is what makes it scale to a brick library.
bio_scale_mm:
- 15.0
- 80.0
print_scale_mm:
- 15.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Three multi-DoF systems stated as fully 3D-printed in a single material in one print
  with no assembly (4-DoF VR haptic device, 3-DoF teleoperation joystick, modular
  underwater gripper); the abstract does not name the process or the filament, so
  it is not counted as FDM evidence (Jang 2026)
actuation:
- tendon
- pneumatic
parameters:
- name: facet wall thickness tier
  min: 1.6
  max: 4
  unit: mm
  note: PROPOSED from our own print envelope; the source specifies thickness tiers
    without giving values - read the full text before templating
- name: crease wall thickness tier
  min: 0.4
  max: 1.2
  unit: mm
  note: PROPOSED; the soft tier. Borrow the 0.54 mm crease against a 1.5 mm facet
    ratio (0.36) that a sibling origami paper measured as workable
- name: crease-to-facet thickness ratio
  min: 0.3
  max: 0.7
  unit: '-'
  note: the actual control knob for stiffness anisotropy; PROPOSED range, source gives
    no ratio
- name: modules per printed monolith
  min: 1
  max: 4
  unit: '-'
  note: the source composes the same module into 3-DoF and 4-DoF devices by linking
    and orienting them
- name: facet count per folding unit
  min: 4
  max: 12
  unit: '-'
  note: PROPOSED; sets how sharply the module bends and how the anisotropy resolves
references:
- doi: null
  arxiv: '2609.00751'
  title: 'One Print, Many Moves: Monolithic Origami-inspired Folding Actuator for
    Composable Soft Multi-DoF Systems'
  year: 2026
  resolved: true
tags:
- grasp
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'ABSTRACT ONLY - no text file for this hit, so every parameter is proposed
  and flagged, and the print process is not stated (a single-material no-assembly
  print is exactly our FDM model, but I will not write it into fdm_evidence without
  the source naming filament). organism is honestly ''none''; bio_scale_mm and print_scale_mm
  are the same proposed module envelope (15-80 mm) because the source reports no dimensions.
  OVERLAP: this is a design rule, not a new tip or segment - it validates what flexure
  (compliant hinge, biology ''none'') already claims, and adds the two things our
  template grammar lacks: multi-tier thickness inside one print, and composing identical
  modules at relative rotations to hard-code a trajectory instead of programming one.
  Most useful cross-check against blk_venus_flytrap (tip_bistable), which gets its
  motion from latching rather than from programmed anisotropy. Worth fetching in batch
  02 for the thickness-tier values and the actuation channel (listed here as plausible
  tendon/pneumatic, not confirmed by the abstract).'
provenance:
  query: origami gripper
  seed: s193
  source: arxiv
  worker: s193
  batch: 1
---

# Monolithic thickness-tiered origami fold

Organism: none (spatially programmed stiffness anisotropy).

Structure. One printed soft folding actuator whose facets and creases are the same material in the same print, differentiated only by wall thickness tiers: thick where the bend must not happen, thin along the fold line, arranged in an origami geometry so the body is compliant in the intended direction and stiff in every other one.

Function. No organism. It solves the recurring soft-robot failure of a compliant finger bulging and twisting where you did not ask: a single module gives an accurate, repeatable fold, and modules link and orient to each other so a chain of identical parts mechanically programs a multi-DoF path with no controller in the loop.

Mechanism. Stiffness anisotropy is encoded in geometry instead of in reinforcements, inlays or assembly - thickness tiers set the local bending stiffness, so deformation is steered into the crease and resisted along the facets. Because the fold direction is a property of the printed shape, chaining modules and rotating each relative to its neighbour presets the trajectory (geometry-encoded grasp paths), and the same primitive was reused to build a 4-DoF wearable haptic device, a 3-DoF kinesthetic joystick and a modular underwater gripper. Single material, single print, zero assembly is what makes it scale to a brick library.

Scale: organism 15 to 80 mm; proposed brick 15 to 80 mm.

Other print evidence (not FDM):
- Three multi-DoF systems stated as fully 3D-printed in a single material in one print with no assembly (4-DoF VR haptic device, 3-DoF teleoperation joystick, modular underwater gripper); the abstract does not name the process or the filament, so it is not counted as FDM evidence (Jang 2026)

References:
- One Print, Many Moves: Monolithic Origami-inspired Folding Actuator for Composable Soft Multi-DoF Systems (2026), arXiv:2609.00751

Notes. ABSTRACT ONLY - no text file for this hit, so every parameter is proposed and flagged, and the print process is not stated (a single-material no-assembly print is exactly our FDM model, but I will not write it into fdm_evidence without the source naming filament). organism is honestly 'none'; bio_scale_mm and print_scale_mm are the same proposed module envelope (15-80 mm) because the source reports no dimensions. OVERLAP: this is a design rule, not a new tip or segment - it validates what flexure (compliant hinge, biology 'none') already claims, and adds the two things our template grammar lacks: multi-tier thickness inside one print, and composing identical modules at relative rotations to hard-code a trajectory instead of programming one. Most useful cross-check against blk_venus_flytrap (tip_bistable), which gets its motion from latching rather than from programmed anisotropy. Worth fetching in batch 02 for the thickness-tier values and the actuation channel (listed here as plausible tendon/pneumatic, not confirmed by the abstract).
