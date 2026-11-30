---
id: blk_bilayer_moment_driven_bistable_tape
name: Bilayer moment-driven bistable tape spring
organism: none; bilayer morphing specimen, active smart-material layer bonded to a
  passive antisymmetric tape-spring layer
structure: 'Two layers bonded across the full width: an active layer that strains
  when stimulated, and a passive antisymmetric tape-spring layer that carries the
  two stable shapes. A variant embeds magnetic response, built in three designs of
  differing initial strip length.'
function: Switches the strip between latched states remotely with no motor, gearbox
  or cabling along a deployed structure, saving mass and complexity - the same trick
  a printed gripper link needs to snap without a tip actuator.
mechanism: Stimulus strain in the active layer acts as an equivalent bending moment
  on the tape spring; once that moment passes the strip's snap threshold the fold
  nucleates and the strip jumps to the other state and latches with no further power.
  Bistability survives only inside specific moment boundaries, and the active layer
  must stay below a critical thickness or the strip stops snapping. Required actuation
  strain drops as the active layer thickens, the analytical model matching simulation
  with 6.0% mean error, and initial strip length moves the driving boundaries.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Three magnetically responsive bistable tape-spring structures designed and produced
  with material and process unstated, Zhang 2025
actuation:
- other
parameters:
- name: active_layer_thickness_ratio
  min: 0.1
  max: 0.5
  unit: dimensionless
  note: fraction of total thickness; a critical upper bound is proven but not quantified
    - range proposed
- name: total_thickness_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed two-material printed strip
- name: strip_width_mm
  min: 10
  max: 60
  unit: mm
  note: proposed, matching the rolling-fold card
- name: initial_strip_length_mm
  min: 40
  max: 200
  unit: mm
  note: length shifts the driving boundaries; no values reported
- name: model_error_pct
  min: 6.0
  max: 6.0
  unit: '%'
  note: analytical versus numerical mean error; a calibration target, not a print
    tolerance
- name: driving_bending_moment
  min: null
  max: null
  unit: N.mm
  note: must stay inside the strip's moment boundaries; boundaries not quantified
    in the abstract
references:
- doi: 10.1002/pc.70968
  arxiv: null
  title: Bilayered Smart Driving Mechanics of a Bistable Composite Tape-Spring Structure
  year: 2026
  resolved: true
- doi: 10.1109/comea66280.2025.11241951
  arxiv: null
  title: Magnetic Shape Morphing of a Bistable Composite Tape-Spring
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Measured values available from this seed: 6.0% mean analytical-vs-numerical
  error; three magnetic designs produced and tested; strip initial length identified
  as the variable moving the driving boundaries. No snap force, no snap time, no dimension,
  so bio_scale_mm [40,120] is the proposed specimen size and only model_error_pct
  is a source number. NO FDM EVIDENCE: neither abstract names a filament printer,
  so the specimens sit in other_print_evidence with the process unstated. Printed
  analogue is my proposal with no source support: replace the smart layer with a second
  material or raster schedule, a TPU or mismatched-PETG skin over a stiffer PETG core
  or opposite diagonal perimeter rasters, so residual stress holds the strip just
  under its snap threshold until a light tendon or host_jaw push releases it. Confidence
  0.45 because a passive printed skin cannot reliably match an active layer''s strain;
  the underlying bistable strip scores higher in the rolling-fold card. Overlap: the
  trigger half of the same snap family as tip_bistable; no printed build or snap force
  here for the four excluded snap mechanisms. Both abstracts seen in tool results,
  no full text fetched.'
provenance:
  query: tape spring bistable gripper
  seed: s008
  source: s2
  worker: s008
  batch: 4
---

# Bilayer moment-driven bistable tape spring

Organism: none; bilayer morphing specimen, active smart-material layer bonded to a passive antisymmetric tape-spring layer.

Structure. Two layers bonded across the full width: an active layer that strains when stimulated, and a passive antisymmetric tape-spring layer that carries the two stable shapes. A variant embeds magnetic response, built in three designs of differing initial strip length.

Function. Switches the strip between latched states remotely with no motor, gearbox or cabling along a deployed structure, saving mass and complexity - the same trick a printed gripper link needs to snap without a tip actuator.

Mechanism. Stimulus strain in the active layer acts as an equivalent bending moment on the tape spring; once that moment passes the strip's snap threshold the fold nucleates and the strip jumps to the other state and latches with no further power. Bistability survives only inside specific moment boundaries, and the active layer must stay below a critical thickness or the strip stops snapping. Required actuation strain drops as the active layer thickens, the analytical model matching simulation with 6.0% mean error, and initial strip length moves the driving boundaries.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Three magnetically responsive bistable tape-spring structures designed and produced with material and process unstated, Zhang 2025

References:
- Bilayered Smart Driving Mechanics of a Bistable Composite Tape-Spring Structure (2026), doi:10.1002/pc.70968
- Magnetic Shape Morphing of a Bistable Composite Tape-Spring (2025), doi:10.1109/comea66280.2025.11241951

Notes. Measured values available from this seed: 6.0% mean analytical-vs-numerical error; three magnetic designs produced and tested; strip initial length identified as the variable moving the driving boundaries. No snap force, no snap time, no dimension, so bio_scale_mm [40,120] is the proposed specimen size and only model_error_pct is a source number. NO FDM EVIDENCE: neither abstract names a filament printer, so the specimens sit in other_print_evidence with the process unstated. Printed analogue is my proposal with no source support: replace the smart layer with a second material or raster schedule, a TPU or mismatched-PETG skin over a stiffer PETG core or opposite diagonal perimeter rasters, so residual stress holds the strip just under its snap threshold until a light tendon or host_jaw push releases it. Confidence 0.45 because a passive printed skin cannot reliably match an active layer's strain; the underlying bistable strip scores higher in the rolling-fold card. Overlap: the trigger half of the same snap family as tip_bistable; no printed build or snap force here for the four excluded snap mechanisms. Both abstracts seen in tool results, no full text fetched.
