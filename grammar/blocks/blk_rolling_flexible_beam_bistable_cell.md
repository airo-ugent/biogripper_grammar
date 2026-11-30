---
id: blk_rolling_flexible_beam_bistable_cell
name: Rolling flexible beam bistable cell
organism: none (architected metamaterial; the source demonstrates drone perching and
  rapid-response grippers)
structure: A unit cell of flexible beams that roll over one another instead of bending,
  with several rolling beams packed into one cell and cells stacked to make a larger
  element.
function: Delivers bistable and negative-stiffness response at large strain with high
  force density and long fatigue life, for fast low-power actuators, shock dissipation
  and stable switched states.
mechanism: Load is taken by a migrating contact line as one beam rolls along its neighbour,
  so material strain stays low while the structure moves a long way; continuing the
  roll drives a snap to the second stable state. Because the beams never bend to high
  curvature, plastic strain does not accumulate, and the force-displacement curve
  was unchanged after more than 10,000 cycles. Parallel beams multiply force, series
  stacking multiplies displacement, and the roll permits linear, rotational or combined
  motion.
bio_scale_mm:
- 30.0
- 100.0
print_scale_mm:
- 30.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
- other
parameters:
- name: beam length
  min: 15
  max: 80
  unit: mm
  note: proposed; source reports no dimensions in the abstract
- name: beam thickness
  min: 1
  max: 4
  unit: mm
  note: proposed; sets rolling contact stress and snap load
- name: rolling radius of curvature
  min: 5
  max: 40
  unit: mm
  note: proposed; the beams roll rather than bend, so this is the governing geometry
- name: beams per unit cell
  min: 1
  max: 4
  unit: count
  note: the abstract says multiple rolling beams per cell amplify force density
- name: cells in series
  min: 1
  max: 6
  unit: count
  note: proposed displacement multiplier
- name: fatigue life
  min: 10000
  max: 10000
  unit: cycles
  note: 'reported: negligible change in force-displacement after more than 10,000
    cycles'
- name: element size
  min: 30
  max: 100
  unit: mm
  note: proposed gripper-element envelope
references:
- doi: 10.1039/d6mh00042h
  arxiv: null
  title: Rolling contact bistable passive and active metamaterials
  year: 2026
  resolved: true
tags:
- lock
- stiffen
- capture
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Only the abstract was available (no text_file), so every number here is the
  abstract''s own and no fabrication process may be quoted: it names tensile tests
  and finite-element analysis but does not say the parts were printed, so both evidence
  lists are empty and confidence is capped. It is the strongest fatigue evidence in
  the seed (response unchanged past 10,000 cycles), which is exactly what a repeated
  snap-through wrist or fingertip latch needs. Overlap: blk_rolling_contact_flexure_knee_hinge
  and the rolling_contact brick share the rolling-contact principle but as a human-knee
  flexure hinge with no bistability; blk_impact_latched_bistable_arch_gripper and
  blk_bistable_snap_through_wrist_orientation share the two-state latch. This card''s
  new content is rolling instead of bending as the strain-release route, which is
  the argument for using it where a bending bistable arch would yield in PETG. bio_scale_mm
  equals print_scale_mm deliberately: there is no organism and the source reports
  no specimen size, so the bracket is the cell size I propose for a gripper element.
  The electroactive version used dielectrophoretic liquid zipping, recorded as hydraulic/other
  and not promotable.'
provenance:
  query: 3D printed bistable beam snap-through PETG
  seed: t019
  source: openalex
  worker: t019
  batch: 2
---

# Rolling flexible beam bistable cell

Organism: none (architected metamaterial; the source demonstrates drone perching and rapid-response grippers).

Structure. A unit cell of flexible beams that roll over one another instead of bending, with several rolling beams packed into one cell and cells stacked to make a larger element.

Function. Delivers bistable and negative-stiffness response at large strain with high force density and long fatigue life, for fast low-power actuators, shock dissipation and stable switched states.

Mechanism. Load is taken by a migrating contact line as one beam rolls along its neighbour, so material strain stays low while the structure moves a long way; continuing the roll drives a snap to the second stable state. Because the beams never bend to high curvature, plastic strain does not accumulate, and the force-displacement curve was unchanged after more than 10,000 cycles. Parallel beams multiply force, series stacking multiplies displacement, and the roll permits linear, rotational or combined motion.

Scale: organism 30 to 100 mm; proposed brick 30 to 100 mm.

References:
- Rolling contact bistable passive and active metamaterials (2026), doi:10.1039/d6mh00042h

Notes. Only the abstract was available (no text_file), so every number here is the abstract's own and no fabrication process may be quoted: it names tensile tests and finite-element analysis but does not say the parts were printed, so both evidence lists are empty and confidence is capped. It is the strongest fatigue evidence in the seed (response unchanged past 10,000 cycles), which is exactly what a repeated snap-through wrist or fingertip latch needs. Overlap: blk_rolling_contact_flexure_knee_hinge and the rolling_contact brick share the rolling-contact principle but as a human-knee flexure hinge with no bistability; blk_impact_latched_bistable_arch_gripper and blk_bistable_snap_through_wrist_orientation share the two-state latch. This card's new content is rolling instead of bending as the strain-release route, which is the argument for using it where a bending bistable arch would yield in PETG. bio_scale_mm equals print_scale_mm deliberately: there is no organism and the source reports no specimen size, so the bracket is the cell size I propose for a gripper element. The electroactive version used dielectrophoretic liquid zipping, recorded as hydraulic/other and not promotable.
