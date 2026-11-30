---
id: blk_conformal_inside_corner_wedge_tip
name: Conformal inside-corner wedge tip
organism: none (inside-corner wipe wedge; corner contact-pressure measurement in a
  model laminate corner)
structure: A silicone sheet standing in for an idealised laminate is compacted against
  a metal mould tool whose corner carries a known radius, with a pressure-mapping
  film sandwiched at the interface, so the corner reads as a pressure field instead
  of a nominal load. Translated to a brick, the analogous pair is a thin printed TPU
  lip with a small apex radius seated in a corner, backed by a stiff PETG body.
function: Predicts whether a printed tip actually touches a corner before it tries
  to clean it. The pressure-mapping experiment shows the internal corner apex unloads
  while the external corner overloads, and the internal pressure loss grows in proportion
  to the part-thickness-to-corner-radius ratio, measured over t/R from 0.2 to 0.8.
mechanism: 'Contact loss in the corner is bending-stiffness driven: as the contacting
  layer gets thick relative to the corner radius it bridges the fillet and the apex
  never loads, which is why a flat soft pad wipes around a corner instead of into
  it. Making the lip thinner (small t) or meeting a larger fillet radius (large R)
  pulls t/R down and restores apex pressure, so the tip''s thickness and apex radius,
  not its durometer alone, decide corner reach. The authors also note the film''s
  own thickness and bulk prevented them from measuring the full pressure rise at external
  corners, so treat the external figure as a lower bound.'
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: t_over_R
  min: 0.2
  max: 0.8
  unit: '-'
  note: Measured ratio range in the corner specimens; internal-corner pressure drop
    rises proportionally with it, so aim below 0.2 for a loaded apex.
- name: lip_t_mm
  min: 0.8
  max: 4
  unit: mm
  note: Proposed thickness of the contacting lip - the 't' a template designer actually
    controls.
- name: apex_r_mm
  min: 0.4
  max: 3
  unit: mm
  note: Proposed printed apex radius; the smallest corner fillet the tip can seat
    into.
- name: wedge_angle_deg
  min: 60
  max: 120
  unit: deg
  note: Proposed included angle of the inside-corner wedge; overlaps tip_nail_scoop's
    10-45 deg wedge reading the same feature from the other side.
- name: land_width_mm
  min: 1
  max: 6
  unit: mm
  note: Proposed flat at the apex that carries the wiping contact.
- name: backing_t_mm
  min: 2
  max: 10
  unit: mm
  note: Proposed stiff backing behind the lip; thickens t and so raises the pressure
    loss if it enters the corner.
references:
- doi: 10.1016/j.compositesa.2021.106639
  arxiv: null
  title: Tool interface pressure during the forming of model composite corners
  year: 2021
  resolved: true
- doi: 10.3390/machines14070825
  arxiv: null
  title: Automated Drive Curve Offset Strategy for Corner Cleaning Based on Enhanced
    Principal Component Analysis
  year: 2026
  resolved: true
tags:
- clean
- reach
- scrape
- conform
confidence: 0.6
status: parked
restricted: false
notes: 'OVERLAP: this is the design rule behind tip_nail_scoop''s wedge edge and the
  reason a pad_core or pad_plain soft pad fails in a concave corner - it adds the
  dimensionless corner-fit number t/R = 0.2 to 0.8 that no existing brick records.
  Hubert and Kratz 2021 was read as the publisher''s open-record page including the
  complete abstract (the fetched text_file is a Pure repository landing record, not
  the article body): it reports the t/R sweep and the proportional internal-corner
  pressure-drop trend but no absolute pressure in kPa, no friction coefficient and
  no cleaning fraction, so none can be quoted; the silicone sheet is an idealising
  laminate analogue, not a printed part, so both evidence lists stay empty. The Machines
  2026 entry is abstract-only and is cited for one point that bears on a wiping brick:
  corner cleaning is the finishing stage that removes residual material left by the
  previous operation, and its own offset strategy needs self-intersection detection
  and critical-point trimming at corners - i.e. a round or offsetting profile does
  not resolve a sharp corner, a vertex does. No numeric value from that abstract is
  used. FDM EVIDENCE ABSENT for the whole card, so the seed''s required class is not
  satisfied here; offered as a wedge-tip constraint card instead.'
provenance:
  query: corner cleaning tool
  seed: rp013a
  source: openalex
  worker: rp013a
  batch: 4
---

# Conformal inside-corner wedge tip

Organism: none (inside-corner wipe wedge; corner contact-pressure measurement in a model laminate corner).

Structure. A silicone sheet standing in for an idealised laminate is compacted against a metal mould tool whose corner carries a known radius, with a pressure-mapping film sandwiched at the interface, so the corner reads as a pressure field instead of a nominal load. Translated to a brick, the analogous pair is a thin printed TPU lip with a small apex radius seated in a corner, backed by a stiff PETG body.

Function. Predicts whether a printed tip actually touches a corner before it tries to clean it. The pressure-mapping experiment shows the internal corner apex unloads while the external corner overloads, and the internal pressure loss grows in proportion to the part-thickness-to-corner-radius ratio, measured over t/R from 0.2 to 0.8.

Mechanism. Contact loss in the corner is bending-stiffness driven: as the contacting layer gets thick relative to the corner radius it bridges the fillet and the apex never loads, which is why a flat soft pad wipes around a corner instead of into it. Making the lip thinner (small t) or meeting a larger fillet radius (large R) pulls t/R down and restores apex pressure, so the tip's thickness and apex radius, not its durometer alone, decide corner reach. The authors also note the film's own thickness and bulk prevented them from measuring the full pressure rise at external corners, so treat the external figure as a lower bound.

Scale: organism 20 to 100 mm; proposed brick 10 to 40 mm.

References:
- Tool interface pressure during the forming of model composite corners (2021), doi:10.1016/j.compositesa.2021.106639
- Automated Drive Curve Offset Strategy for Corner Cleaning Based on Enhanced Principal Component Analysis (2026), doi:10.3390/machines14070825

Notes. OVERLAP: this is the design rule behind tip_nail_scoop's wedge edge and the reason a pad_core or pad_plain soft pad fails in a concave corner - it adds the dimensionless corner-fit number t/R = 0.2 to 0.8 that no existing brick records. Hubert and Kratz 2021 was read as the publisher's open-record page including the complete abstract (the fetched text_file is a Pure repository landing record, not the article body): it reports the t/R sweep and the proportional internal-corner pressure-drop trend but no absolute pressure in kPa, no friction coefficient and no cleaning fraction, so none can be quoted; the silicone sheet is an idealising laminate analogue, not a printed part, so both evidence lists stay empty. The Machines 2026 entry is abstract-only and is cited for one point that bears on a wiping brick: corner cleaning is the finishing stage that removes residual material left by the previous operation, and its own offset strategy needs self-intersection detection and critical-point trimming at corners - i.e. a round or offsetting profile does not resolve a sharp corner, a vertex does. No numeric value from that abstract is used. FDM EVIDENCE ABSENT for the whole card, so the seed's required class is not satisfied here; offered as a wedge-tip constraint card instead.
