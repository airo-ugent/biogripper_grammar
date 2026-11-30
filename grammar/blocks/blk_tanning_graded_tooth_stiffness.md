---
id: blk_tanning_graded_tooth_stiffness
name: Tanning-graded tooth stiffness
organism: Gastropteron rubrum (red sea slug, Cephalaspidea, Gastropoda) foraging on
  foraminiferans, diatoms and sponges
structure: Teeth in transverse rows on a chitinous ribbon, with inner lateral teeth
  distinct from outer lateral teeth. Along one tooth, hardness and stiffness fall
  continuously from cusp to basis; confocal imaging of the degree of tanning, not
  metal content, tracks that ramp, while the faces that touch food carry silicon and
  calcium.
function: 'Breaks up hard microscopic food without a brittle tool: the cusp takes
  the contact, the softer basis bends instead of snapping, and teeth away from the
  midline do the gentler work. The animal avoids structural failure while eating on
  hard organisms.'
mechanism: 'Gradual cross-linking of the chitin gives a modulus ramp with no interface
  that could delaminate, so stress transfers smoothly from the hard end to the soft
  one. Row position adds a second, coarser gradient, since the whole inner lateral
  row is harder and stiffer than the outer one, meaning a single ribbon carries several
  stiffnesses at once. Printed analogue: a monolithic tooth whose stiffness ramps
  along its length by varying infill density, wall count and skin thickness, or by
  a soft-to-hard dual filament; and a toothed band whose teeth get progressively lower-modulus
  from the centreline to the flanks of a wipe pad.'
bio_scale_mm:
- 0.2
- 1.5
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: gradient_length_mm
  min: 2.0
  max: 10.0
  unit: mm
  note: proposed; length of the cusp-to-basis ramp on a printed tooth, the source
    gives no dimensions
- name: modulus_ratio_cusp_to_basis
  min: 2
  max: 8
  unit: ratio
  note: proposed; the source reports the gradient decreases from cusp to basis but
    gives no values
- name: infill_ramp_pct
  min: 15
  max: 100
  unit: '%'
  note: proposed; the print knob that stands in for the tanning gradient
- name: wall_line_count
  min: 2
  max: 10
  unit: lines
  note: proposed; second knob on the same gradient
- name: skin_thickness_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed; wear-facing skin, the analogue of the Si- and Ca-rich surfaces
- name: rows_across_band
  min: 3
  max: 9
  unit: count
  note: proposed; analogue of the transverse inner and outer lateral rows
- name: durometer_steps_per_band
  min: 2
  max: 3
  unit: count
  note: proposed; inner rows stiffer than outer rows, practical limit for one multimaterial
    print
references:
- doi: 10.1002/ece3.10332
  arxiv: null
  title: Elemental composition and material properties of radular teeth in the heterobranch
    snail Gastropteron rubrum (Mollusca, Gastropoda, Cephalaspidea) foraging on hard
    organisms
  year: 2023
  resolved: true
- doi: 10.1116/6.0003672
  arxiv: null
  title: 'Performance of biological food processing interfaces: Perspectives on the
    science of mollusc radula.'
  year: 2024
  resolved: true
tags:
- scrape
- stiffen
- conform
- clean
confidence: 0.6
status: parked
restricted: false
notes: 'OVERLAP: overlaps blk_graded_goethite_tooth_leading_edge (limpet, verified
  0.55), whose own notes cap confidence because FDM cannot reproduce the mineral nanofibre
  reinforcement. The new content here is a stiffness gradient produced by the degree
  of tanning with no metals involved, which is the strongest argument in this seed
  that a single-filament graded print reproduces the mechanism rather than imitates
  it. It also adds a second gradient axis (inner versus outer lateral rows) that no
  existing brick has, and is a merge candidate for blk_modulus_graded_fingertip_skin_stack
  (human layers) on the grading principle. Nanoindentation hardness and modulus numbers,
  the row position of each measurement and tooth dimensions are all in the full text,
  not the abstract, so every parameter above is proposed; bio_scale_mm is my estimate
  at ribbon scale. print_scale_mm 15-40 mm is the graded tooth band on a fingertip
  or a wrist mount. NO PRINT EVIDENCE: no source printed anything; the coupon argument
  is a 12 x 6 mm tooth with a linear infill ramp from 100 to 15 percent, which is
  a one-part print with no interface to delaminate, matching the biology.'
provenance:
  query: radula tooth wear substrate scraping
  seed: z011
  source: s2
  worker: z011
  batch: 2
---

# Tanning-graded tooth stiffness

Organism: Gastropteron rubrum (red sea slug, Cephalaspidea, Gastropoda) foraging on foraminiferans, diatoms and sponges.

Structure. Teeth in transverse rows on a chitinous ribbon, with inner lateral teeth distinct from outer lateral teeth. Along one tooth, hardness and stiffness fall continuously from cusp to basis; confocal imaging of the degree of tanning, not metal content, tracks that ramp, while the faces that touch food carry silicon and calcium.

Function. Breaks up hard microscopic food without a brittle tool: the cusp takes the contact, the softer basis bends instead of snapping, and teeth away from the midline do the gentler work. The animal avoids structural failure while eating on hard organisms.

Mechanism. Gradual cross-linking of the chitin gives a modulus ramp with no interface that could delaminate, so stress transfers smoothly from the hard end to the soft one. Row position adds a second, coarser gradient, since the whole inner lateral row is harder and stiffer than the outer one, meaning a single ribbon carries several stiffnesses at once. Printed analogue: a monolithic tooth whose stiffness ramps along its length by varying infill density, wall count and skin thickness, or by a soft-to-hard dual filament; and a toothed band whose teeth get progressively lower-modulus from the centreline to the flanks of a wipe pad.

Scale: organism 0.2 to 1.5 mm; proposed brick 15 to 40 mm.

References:
- Elemental composition and material properties of radular teeth in the heterobranch snail Gastropteron rubrum (Mollusca, Gastropoda, Cephalaspidea) foraging on hard organisms (2023), doi:10.1002/ece3.10332
- Performance of biological food processing interfaces: Perspectives on the science of mollusc radula. (2024), doi:10.1116/6.0003672

Notes. OVERLAP: overlaps blk_graded_goethite_tooth_leading_edge (limpet, verified 0.55), whose own notes cap confidence because FDM cannot reproduce the mineral nanofibre reinforcement. The new content here is a stiffness gradient produced by the degree of tanning with no metals involved, which is the strongest argument in this seed that a single-filament graded print reproduces the mechanism rather than imitates it. It also adds a second gradient axis (inner versus outer lateral rows) that no existing brick has, and is a merge candidate for blk_modulus_graded_fingertip_skin_stack (human layers) on the grading principle. Nanoindentation hardness and modulus numbers, the row position of each measurement and tooth dimensions are all in the full text, not the abstract, so every parameter above is proposed; bio_scale_mm is my estimate at ribbon scale. print_scale_mm 15-40 mm is the graded tooth band on a fingertip or a wrist mount. NO PRINT EVIDENCE: no source printed anything; the coupon argument is a 12 x 6 mm tooth with a linear infill ramp from 100 to 15 percent, which is a one-part print with no interface to delaminate, matching the biology.
