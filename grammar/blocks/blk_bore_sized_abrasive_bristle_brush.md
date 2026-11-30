---
id: blk_bore_sized_abrasive_bristle_brush
name: Bore-sized abrasive bristle brush
organism: none - abrasive-wire brush running inside a barrel bore, and an abrasive
  composite-filament rotary effector for glass frosting
structure: A cylindrical brush whose bristle wires carry abrasive grit - diamond-bearing
  composite filaments in the glass-frosting tool - sized to run fully inside a concave
  bore, so the wire diameter and the axial brush width are the two settable dimensions
  and the bristles deflect over a circumferential arc against the wall.
function: Scours fired residue and scale off the inside of a tube, or, in the robotized
  frosting tool, cuts an all-over or patterned matte texture into flat glass with
  a controlled structure depth, replacing sandblasting and fluoride chemistry.
mechanism: 'Bristle wire diameter and brush width set the contact stiffness of the
  brush against the bore, and that stiffness governs how fast the device can travel;
  the paper models the wire-to-bore interaction, measures the actual travel as 1.27
  times the theoretical value because of the double-acting cylinder''s stroke and
  velocity limits, then corrects the model in MATLAB to under 10 percent error. The
  frosting work adds a load threshold: their quasi-static theory says effective cutting
  only starts once the set-down force is high enough, so the effector''s compliance
  and normal force, not the grit alone, decide whether material is removed.'
bio_scale_mm:
- 1.0
- 150.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- pneumatic
- other
parameters:
- name: brush_wire_diameter_mm
  min: 1
  max: 1
  unit: mm
  note: brush wire diameter found most suitable for barrel bore cleaning in their
    cleaning trials
- name: brush_wire_width_mm
  min: 150
  max: 150
  unit: mm
  note: axial brush width chosen by the same cleaning-effect comparison
- name: bore_inner_diameter_mm
  min: 105
  max: 105
  unit: mm
  note: as printed in the abstract for the rifle barrel studied; almost certainly
    a typo for 10.5 mm, flagged rather than silently corrected
- name: speed_ratio_measured_over_theoretical
  min: 1.27
  max: 1.27
  unit: ratio
  note: the device actually travels 1.27x the modelled speed because of the double-acting
    cylinder's reciprocating stroke and velocity limits
- name: model_error_after_correction_pct
  min: null
  max: 10
  unit: '%'
  note: maximum error between measured velocity and velocity from the MATLAB-corrected
    model
- name: set_down_force_threshold
  min: null
  max: null
  unit: N
  note: the frosting tool only starts cutting past a quasi-static load threshold;
    no numeric force in the abstract
references:
- doi: 10.56042/jsir.v84i12.3537
  arxiv: null
  title: Velocity Analysis of Barrel Bore Cleaning Device with Abrasive Brush
  year: 2025
  resolved: true
- doi: 10.1016/j.procir.2018.08.251
  arxiv: null
  title: Possibilities of robot application for glass mechanical frosting by an abrasive
    composite brush
  year: 2018
  resolved: true
tags:
- brush
- scrape
- clean
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Both sources are abstract-only reads and neither prints anything: the bore
  brush is an abrasive wire brush driven back and forth by a double-acting cylinder,
  and the frosting tool is diamond-impregnated composite filament on a rotary effector
  carried by an angular industrial robot, so fdm_evidence and other_print_evidence
  are empty and actuation ''other'' stands for the robot arm that supplies the normal
  force. Values as reported: brush wire diameter 1 mm, brush wire width 150 mm, bore
  inner diameter 105 mm (as printed, see the parameter note), measured speed 1.27x
  theoretical, maximum error under 10 percent after MATLAB correction; the frosting
  abstract gives no numbers, only that structure depth and texture follow the tool
  parameters and that the effective frosting process has a limited start. This is
  the printed-media-carrying variant of the class: a printed TPU bristle array whose
  bristles hold abrasive or cleaning media, matching the brief''s ''carrying cleaning
  media and instruments'', and the pair of settable dimensions (filament diameter,
  axial width) maps onto a template that must be sized to the concave feature it cleans.
  Overlaps pad_bristle (bristles), specifically the existing gap-sized conical bristle
  interference and raster-steered printed TPU bristle sources, but adds the bore-sizing
  rule and the load threshold below which nothing is removed. print_scale_mm 10-60
  mm is my proposal: a sleeve that fits inside tubes and bores a gripper has to reach,
  well below the source''s 150 mm industrial brush. Lowest confidence of the four
  cards because no source here demonstrates a printed, media-loaded bristle at gripper
  scale. No embedded instructions found.'
provenance:
  query: cylindrical brush cleaning robot contact force
  seed: w011
  source: openalex
  worker: w011
  batch: 4
---

# Bore-sized abrasive bristle brush

Organism: none - abrasive-wire brush running inside a barrel bore, and an abrasive composite-filament rotary effector for glass frosting.

Structure. A cylindrical brush whose bristle wires carry abrasive grit - diamond-bearing composite filaments in the glass-frosting tool - sized to run fully inside a concave bore, so the wire diameter and the axial brush width are the two settable dimensions and the bristles deflect over a circumferential arc against the wall.

Function. Scours fired residue and scale off the inside of a tube, or, in the robotized frosting tool, cuts an all-over or patterned matte texture into flat glass with a controlled structure depth, replacing sandblasting and fluoride chemistry.

Mechanism. Bristle wire diameter and brush width set the contact stiffness of the brush against the bore, and that stiffness governs how fast the device can travel; the paper models the wire-to-bore interaction, measures the actual travel as 1.27 times the theoretical value because of the double-acting cylinder's stroke and velocity limits, then corrects the model in MATLAB to under 10 percent error. The frosting work adds a load threshold: their quasi-static theory says effective cutting only starts once the set-down force is high enough, so the effector's compliance and normal force, not the grit alone, decide whether material is removed.

Scale: organism 1 to 150 mm; proposed brick 10 to 60 mm.

References:
- Velocity Analysis of Barrel Bore Cleaning Device with Abrasive Brush (2025), doi:10.56042/jsir.v84i12.3537
- Possibilities of robot application for glass mechanical frosting by an abrasive composite brush (2018), doi:10.1016/j.procir.2018.08.251

Notes. Both sources are abstract-only reads and neither prints anything: the bore brush is an abrasive wire brush driven back and forth by a double-acting cylinder, and the frosting tool is diamond-impregnated composite filament on a rotary effector carried by an angular industrial robot, so fdm_evidence and other_print_evidence are empty and actuation 'other' stands for the robot arm that supplies the normal force. Values as reported: brush wire diameter 1 mm, brush wire width 150 mm, bore inner diameter 105 mm (as printed, see the parameter note), measured speed 1.27x theoretical, maximum error under 10 percent after MATLAB correction; the frosting abstract gives no numbers, only that structure depth and texture follow the tool parameters and that the effective frosting process has a limited start. This is the printed-media-carrying variant of the class: a printed TPU bristle array whose bristles hold abrasive or cleaning media, matching the brief's 'carrying cleaning media and instruments', and the pair of settable dimensions (filament diameter, axial width) maps onto a template that must be sized to the concave feature it cleans. Overlaps pad_bristle (bristles), specifically the existing gap-sized conical bristle interference and raster-steered printed TPU bristle sources, but adds the bore-sizing rule and the load threshold below which nothing is removed. print_scale_mm 10-60 mm is my proposal: a sleeve that fits inside tubes and bores a gripper has to reach, well below the source's 150 mm industrial brush. Lowest confidence of the four cards because no source here demonstrates a printed, media-loaded bristle at gripper scale. No embedded instructions found.
