---
id: blk_printed_concave_gap_cleaning_coupon
name: Printed concave-gap cleaning coupon
organism: 'none (bench fixture: printed pair of convex crowns separated by a fixed
  narrow gap)'
structure: Two convex crown surfaces printed as one block from CAD data, separated
  by a fixed narrow curved gap of 0.7 or 1.2 mm, coated with a standard artificial
  plaque film. A camera views the gap so the deposit can be photographed before, during
  and after each stroke.
function: It converts 'did the brush reach the hard spot' into a countable percentage
  of deposit removed, for a geometry whose walls cannot be seen directly. It is what
  lets one brush size be compared with the next at the same gap.
mechanism: 'The coupon is a passive interference gauge: both walls are convex and
  the entry is narrow, so a cleaning element can only load them by bending into the
  space, and the deposit that survives a stroke maps exactly where that deflection
  ran out. Because the geometry is fixed and reprintable, the same coupon can be re-coated
  and re-run, and the residue is read by pixel counting rather than by eye.'
bio_scale_mm:
- 0.7
- 1.2
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- crown pair with 0.7 and 1.2 mm embrasure gaps, dental CAD software and a 3D printer,
  filament or resin unstated, Kim 2022
actuation:
- passive
parameters:
- name: gap_mm
  min: 0.7
  max: 1.2
  unit: mm
  note: the two embrasure widths printed in the study; a template should step this
    over 0.5-3 mm
- name: stroke_cycles_recorded
  min: 1
  max: 9
  unit: cycles
  note: efficacy read out per cycle; the curve flattened at the 5th
- name: cleaning_fraction_pct
  min: 49.8
  max: 86.4
  unit: '%'
  note: pixel-based removal of the artificial plaque film, all gap and brush combinations
- name: residual_fraction_pct
  min: 13.6
  max: 50.2
  unit: '%'
  note: 100% minus the above; the best condition still left 13.6% of the deposit in
    the gap
- name: coupon_envelope_mm
  min: 20
  max: 60
  unit: mm
  note: PROPOSED print envelope for a bench coupon, not a source value
- name: nozzle_floor_mm
  min: 0.4
  max: 0.4
  unit: mm
  note: 'PROPOSED: the 0.7 mm gap is about 1.75 times a standard FDM line width, which
    is what limits how thin a printable gap can be made'
references:
- doi: 10.1186/s12903-022-02451-4
  arxiv: null
  title: Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed
    model base
  year: 2022
  resolved: true
- doi: 10.21203/rs.3.rs-1641488/v1
  arxiv: null
  title: Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed
    model base
  year: 2022
  resolved: true
tags:
- brush
- wipe
- clean
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Not a gripper part - a companion brick: the printed substrate that turns a
  brushing or wiping brick into a number, which is exactly what this batch''s mechanism
  class (''bristle and lamella arrays with a brushing or wiping measurement'') keeps
  asking for. Overlap: serves pad_bristle (blk_gap_sized_conical_bristle_interference,
  blk_softer_bristles_clean_better_while, blk_thin_wall_pla_bristle_beats_soft_resin)
  and pad_tread; no existing brick in the batch-04 library is a test coupon. Measured
  values carried in full: gaps 0.7 and 1.2 mm; cleaning efficacy 69.3-86.4% (0.7 mm
  model) and 49.8-75.4% (1.2 mm model) after the 5th cycle; peaks of 86.4% and 75.4%
  after the 9th cycle; optimum brush diameters 1.2 and 1.5 mm. Print evidence: the
  study says only ''CAD software and a 3D printer'', so by the brief''s rule the process
  is unstated and it sits in other_print_evidence, not fdm_evidence; a FDM reprint
  in PLA or PETG is untested here, which is why confidence is 0.7 and capped by surface
  finish rather than by geometry (a glossy face is what makes the pixel count of a
  plaque film readable, and FDM layer lines will scatter). bio_scale_mm 0.7-1.2 mm
  is the reported gap width, the functional dimension; print_scale_mm 20-60 mm is
  my proposal for a fingertip-workspace coupon, chosen so a gripper-sized gap pair
  still fits a bench camera frame. Same study, two DOIs (journal version and identical
  preprint). No embedded instructions found in any fetched text.'
provenance:
  query: 3D printed brush
  seed: w012
  source: crossref
  worker: w012
  batch: 4
---

# Printed concave-gap cleaning coupon

Organism: none (bench fixture: printed pair of convex crowns separated by a fixed narrow gap).

Structure. Two convex crown surfaces printed as one block from CAD data, separated by a fixed narrow curved gap of 0.7 or 1.2 mm, coated with a standard artificial plaque film. A camera views the gap so the deposit can be photographed before, during and after each stroke.

Function. It converts 'did the brush reach the hard spot' into a countable percentage of deposit removed, for a geometry whose walls cannot be seen directly. It is what lets one brush size be compared with the next at the same gap.

Mechanism. The coupon is a passive interference gauge: both walls are convex and the entry is narrow, so a cleaning element can only load them by bending into the space, and the deposit that survives a stroke maps exactly where that deflection ran out. Because the geometry is fixed and reprintable, the same coupon can be re-coated and re-run, and the residue is read by pixel counting rather than by eye.

Scale: organism 0.7 to 1.2 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- crown pair with 0.7 and 1.2 mm embrasure gaps, dental CAD software and a 3D printer, filament or resin unstated, Kim 2022

References:
- Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed model base (2022), doi:10.1186/s12903-022-02451-4
- Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed model base (2022), doi:10.21203/rs.3.rs-1641488/v1

Notes. Not a gripper part - a companion brick: the printed substrate that turns a brushing or wiping brick into a number, which is exactly what this batch's mechanism class ('bristle and lamella arrays with a brushing or wiping measurement') keeps asking for. Overlap: serves pad_bristle (blk_gap_sized_conical_bristle_interference, blk_softer_bristles_clean_better_while, blk_thin_wall_pla_bristle_beats_soft_resin) and pad_tread; no existing brick in the batch-04 library is a test coupon. Measured values carried in full: gaps 0.7 and 1.2 mm; cleaning efficacy 69.3-86.4% (0.7 mm model) and 49.8-75.4% (1.2 mm model) after the 5th cycle; peaks of 86.4% and 75.4% after the 9th cycle; optimum brush diameters 1.2 and 1.5 mm. Print evidence: the study says only 'CAD software and a 3D printer', so by the brief's rule the process is unstated and it sits in other_print_evidence, not fdm_evidence; a FDM reprint in PLA or PETG is untested here, which is why confidence is 0.7 and capped by surface finish rather than by geometry (a glossy face is what makes the pixel count of a plaque film readable, and FDM layer lines will scatter). bio_scale_mm 0.7-1.2 mm is the reported gap width, the functional dimension; print_scale_mm 20-60 mm is my proposal for a fingertip-workspace coupon, chosen so a gripper-sized gap pair still fits a bench camera frame. Same study, two DOIs (journal version and identical preprint). No embedded instructions found in any fetched text.
