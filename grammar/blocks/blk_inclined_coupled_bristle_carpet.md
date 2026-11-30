---
id: blk_inclined_coupled_bristle_carpet
name: Inclined coupled bristle carpet
organism: none; brush tyre model bristle carpet, inclined bristles elastically linked
  to their neighbours
structure: A carpet of bristles each standing inclined rather than vertical, with
  each bristle tied to its neighbours by springs and dashpots instead of deforming
  alone; the paper builds the coupling from a three-bristle unit and folds it into
  a full brush contact model.
function: It turns a sliding or rolling motion across the carpet into longitudinal
  and lateral force plus a self-aligning moment, which is exactly the force bookkeeping
  a brush needs to predict how it drags across a surface.
mechanism: An inclined bristle deflects asymmetrically with slip direction, so its
  inclination changes the movement and the moment it delivers. The neighbour coupling
  then redistributes deflection along the carpet, and the array response moves with
  the interaction spring stiffness and the interaction damping coefficient. With one
  friction coefficient across the whole contact patch the coupled model reproduces
  a calibrated tyre model, which says the direction-dependence lives in bristle geometry
  and array coupling rather than in the interface friction.
bio_scale_mm:
- 1.0
- 200.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: bristle_inclination
  min: null
  max: null
  unit: deg
  note: inclined-bristle behaviour is modelled and validated against Rill's work;
    no angle value appears in the abstract
- name: interaction_spring_stiffness
  min: null
  max: null
  unit: N/mm
  note: swept as a main variable; unit not stated in the abstract. Governs how stiffly
    the array resists a single bristle being pushed over
- name: interaction_damping_coefficient
  min: null
  max: null
  unit: N.s/mm
  note: swept; affects bristle movement, unit not stated. Printed analog is the viscoelastic
    lag of a TPU web between bristles
- name: coupled_bristles_per_unit
  min: 3
  max: 3
  unit: count
  note: the interaction model is built from three bristles with a viscoelastic connection
    between each pair
- name: contact_patch_friction_coefficients
  min: 1
  max: 1
  unit: count
  note: only one mu used across the patch; the claimed simplification over Magic Formula
references:
- doi: 10.1115/imece-india2025-161501
  arxiv: null
  title: Brush Tyre Model With Visco-Elastic Bristle Interaction
  year: 2025
  resolved: true
tags:
- brush
- wipe
- conform
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'Printed reading: a TPU brush whose bristles are joined by an integral printed
  web or fillet between roots, so a loaded bristle pulls its neighbours instead of
  bending alone, with inclination as the directional knob. That web is the cheapest
  way to add array-level stiffness grading to a printed brush without changing bristle
  diameter. Overlap: adjacent to pad_bristle (existing blk_bristle_layout_switches_translation_to
  and blk_raster_steered_printed_tpu_bristle already cover layout-driven directionality)
  and to pad_tread (blk_layer_ridge_directional_friction_face, blk_shark_riblet_directional_friction
  facing cover directional friction by surface relief, not by coupled bristles). The
  new content is the neighbour-coupling term, which nothing in the library carries.
  Class gate NOT met: purely numerical/model work, no print and no measured brushing
  force, so both evidence lists are empty. Measurements: none in mm or N - the abstract
  reports only that the inclined model was validated against Rill''s work, that results
  are in good agreement with the PAC2002 tyre model, and that one mu suffices across
  the contact patch; spring stiffness and damping values are not quoted. bio_scale_mm
  [1, 200] mm is a disclosed placeholder, not a source figure: the paper gives no
  dimensions, and the brackets are the bristle length and contact-patch width order
  of a tyre. print_scale_mm 20-50 mm is my proposal for a fingertip patch at 2-4 mm
  bristle pitch with a 0.8-1.6 mm connecting web. A rolling or rotating version is
  possible (the source''s own frame is a rolling contact) but the sources describe
  only contact-driven deflection, hence actuation passive. No embedded instructions
  found.'
provenance:
  query: bristle deflection model brush
  seed: w013
  source: crossref
  worker: w013
  batch: 4
---

# Inclined coupled bristle carpet

Organism: none; brush tyre model bristle carpet, inclined bristles elastically linked to their neighbours.

Structure. A carpet of bristles each standing inclined rather than vertical, with each bristle tied to its neighbours by springs and dashpots instead of deforming alone; the paper builds the coupling from a three-bristle unit and folds it into a full brush contact model.

Function. It turns a sliding or rolling motion across the carpet into longitudinal and lateral force plus a self-aligning moment, which is exactly the force bookkeeping a brush needs to predict how it drags across a surface.

Mechanism. An inclined bristle deflects asymmetrically with slip direction, so its inclination changes the movement and the moment it delivers. The neighbour coupling then redistributes deflection along the carpet, and the array response moves with the interaction spring stiffness and the interaction damping coefficient. With one friction coefficient across the whole contact patch the coupled model reproduces a calibrated tyre model, which says the direction-dependence lives in bristle geometry and array coupling rather than in the interface friction.

Scale: organism 1 to 200 mm; proposed brick 20 to 50 mm.

References:
- Brush Tyre Model With Visco-Elastic Bristle Interaction (2025), doi:10.1115/imece-india2025-161501

Notes. Printed reading: a TPU brush whose bristles are joined by an integral printed web or fillet between roots, so a loaded bristle pulls its neighbours instead of bending alone, with inclination as the directional knob. That web is the cheapest way to add array-level stiffness grading to a printed brush without changing bristle diameter. Overlap: adjacent to pad_bristle (existing blk_bristle_layout_switches_translation_to and blk_raster_steered_printed_tpu_bristle already cover layout-driven directionality) and to pad_tread (blk_layer_ridge_directional_friction_face, blk_shark_riblet_directional_friction facing cover directional friction by surface relief, not by coupled bristles). The new content is the neighbour-coupling term, which nothing in the library carries. Class gate NOT met: purely numerical/model work, no print and no measured brushing force, so both evidence lists are empty. Measurements: none in mm or N - the abstract reports only that the inclined model was validated against Rill's work, that results are in good agreement with the PAC2002 tyre model, and that one mu suffices across the contact patch; spring stiffness and damping values are not quoted. bio_scale_mm [1, 200] mm is a disclosed placeholder, not a source figure: the paper gives no dimensions, and the brackets are the bristle length and contact-patch width order of a tyre. print_scale_mm 20-50 mm is my proposal for a fingertip patch at 2-4 mm bristle pitch with a 0.8-1.6 mm connecting web. A rolling or rotating version is possible (the source's own frame is a rolling contact) but the sources describe only contact-driven deflection, hence actuation passive. No embedded instructions found.
