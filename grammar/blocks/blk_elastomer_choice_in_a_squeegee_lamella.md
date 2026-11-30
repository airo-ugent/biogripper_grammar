---
id: blk_elastomer_choice_in_a_squeegee_lamella
name: Elastomer choice in a squeegee lamella
organism: none - textile screen-printing squeegee blade (natural rubber vs polyurethane
  lamella)
structure: A rectangular elastomeric blade clamped in a holder, its contact edge deflecting
  under a set applied pressure as it sweeps across a mesh screen.
function: 'Meters how much paste is pushed through the screen: the blade material
  and the applied pressure together set the printed density and how much that density
  varies across a print.'
mechanism: In a 2 x 2 factorial (natural rubber vs polyurethane blade, high vs low
  pressure, measured with strain gauges and pressure sensors), the blade was the dominant
  factor on print density, ahead of pressure and ahead of the blade x pressure interaction,
  at 95% confidence. The natural rubber blade gave higher density, smoother fluctuation
  and lower variation than polyurethane at both pressures, and had the higher tensile
  strength. So a compliant wiping edge is really set by material plus load taken as
  a pair, and the tougher edge under the same load holds more uniform line contact.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: blade_material
  min: null
  max: null
  unit: null
  note: source compares natural rubber vs polyurethane only; for FDM read as a tougher
    TPU grade vs a harder, less tough filament
- name: durometer_shore_a
  min: null
  max: null
  unit: Shore A
  note: not reported by the source; the parameter a printed template must span (e.g.
    85A-98A across TPU grades)
- name: tensile_strength
  min: null
  max: null
  unit: MPa
  note: source states only that the natural rubber blade had higher tensile strength;
    no value in the abstract
- name: print_pressure_level
  min: null
  max: null
  unit: null
  note: source uses relative 'high' and 'low' levels only; absolute values not in
    the abstract
- name: lip_thickness_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed printed lamella section; not from source
references:
- doi: 10.1177/15280837251326240
  arxiv: null
  title: Statistical density analysis of squeegee blade, and pressure on textile screen
    printing
  year: 2025
  resolved: true
tags:
- wipe
- clean
- conform
confidence: 0.3
status: verified
restricted: false
notes: 'The abstract reports no numeric values at all - no snap force, pressure, density
  or deflection figures - only the main-effect ranking (blade > pressure > blade x
  pressure interaction, t-test and two-way ANOVA at 95% confidence) and the qualitative
  ranking natural rubber better than polyurethane on density, fluctuation, variation
  and tensile strength. Nothing was printed by any process, so the class bar ''FDM
  evidence required'' is not met. bio_scale_mm 10-100 mm is an assumed lamella scale
  (the source gives no dimensions) and print_scale_mm 25-70 mm is my proposal for
  a wiping-lamella tip, so both are flagged as non-source. Overlap: this restates
  a materials-main-effect rather than a new geometry, and sits with pad_plain (contact-face
  material and infill choice) and pad_bristle (the brick blk_softer_bristles_clean_better_while,
  softer elements clean better while wearing); its new content is that edge material
  dominated applied load, which argues for characterising a printed wiper at fixed
  durometer across loads rather than the reverse. Confidence 0.3 reflects a real result
  with thin, dimensionless detail. No full text fetched (no text_file on this hit);
  no embedded instruction seen.'
provenance:
  query: squeegee blade deformation
  seed: rp010b
  source: crossref
  worker: rp010b
  batch: 4
---

# Elastomer choice in a squeegee lamella

Organism: none - textile screen-printing squeegee blade (natural rubber vs polyurethane lamella).

Structure. A rectangular elastomeric blade clamped in a holder, its contact edge deflecting under a set applied pressure as it sweeps across a mesh screen.

Function. Meters how much paste is pushed through the screen: the blade material and the applied pressure together set the printed density and how much that density varies across a print.

Mechanism. In a 2 x 2 factorial (natural rubber vs polyurethane blade, high vs low pressure, measured with strain gauges and pressure sensors), the blade was the dominant factor on print density, ahead of pressure and ahead of the blade x pressure interaction, at 95% confidence. The natural rubber blade gave higher density, smoother fluctuation and lower variation than polyurethane at both pressures, and had the higher tensile strength. So a compliant wiping edge is really set by material plus load taken as a pair, and the tougher edge under the same load holds more uniform line contact.

Scale: organism 10 to 100 mm; proposed brick 25 to 70 mm.

References:
- Statistical density analysis of squeegee blade, and pressure on textile screen printing (2025), doi:10.1177/15280837251326240

Notes. The abstract reports no numeric values at all - no snap force, pressure, density or deflection figures - only the main-effect ranking (blade > pressure > blade x pressure interaction, t-test and two-way ANOVA at 95% confidence) and the qualitative ranking natural rubber better than polyurethane on density, fluctuation, variation and tensile strength. Nothing was printed by any process, so the class bar 'FDM evidence required' is not met. bio_scale_mm 10-100 mm is an assumed lamella scale (the source gives no dimensions) and print_scale_mm 25-70 mm is my proposal for a wiping-lamella tip, so both are flagged as non-source. Overlap: this restates a materials-main-effect rather than a new geometry, and sits with pad_plain (contact-face material and infill choice) and pad_bristle (the brick blk_softer_bristles_clean_better_while, softer elements clean better while wearing); its new content is that edge material dominated applied load, which argues for characterising a printed wiper at fixed durometer across loads rather than the reverse. Confidence 0.3 reflects a real result with thin, dimensionless detail. No full text fetched (no text_file on this hit); no embedded instruction seen.
