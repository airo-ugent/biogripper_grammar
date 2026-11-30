---
id: blk_earwig_anal_fan_ring_fold
name: Earwig anal-fan ring fold
organism: 'Dermaptera (earwigs: Forficula auricularia, Labia minor)'
structure: Fan-shaped anal lobe of the hindwing in which long radial veins and short
  intercalary veins alternate, their roots spread around a circular rib base sitting
  at the middle of the wing rather than at its attachment. Each vein carries an oval
  bending point (hinge) at mid-fan, and one transversal, increasingly zigzagging ring
  fold links all of those hinges together.
function: Folds the most wing area of any insect in a single fanwise step, letting
  the animal fly and then fully flex its abdomen to use its cerci and wriggle into
  soil and narrow crevices. The same crease pattern redeploys into a flat, evenly
  spread flight surface.
mechanism: Hinge axes run parallel to the wing plane, so the fan collapses into a
  thin stack instead of bulging like a knuckle, and flat-foldable degree-four vertices
  at the rib joints let the radial creases and the ring fold rotate at the same time.
  The ring-fold vertices are deliberately shifted out of coincidence by a clearance
  offset, which is what keeps stacked hinges from colliding and makes the pattern
  workable at finite panel thickness. The fan alone gives a 5-9x area reduction; adding
  two axial folds reaches 10-18x.
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Earwig fan rib frame with hinge parts positioned along the ring fold so all hinges
  store compactly without interference, three-dimensional printed (process not stated),
  Saito 2020
actuation:
- passive
- tendon
- pneumatic
parameters:
- name: fan_segments
  min: 8
  max: 10
  unit: count
  note: FW8 / FW10 artificial wings (Ishiguro 2023)
- name: fan_folding_ratio
  min: 5
  max: 9
  unit: x area
  note: first, fanwise fold alone (Ishiguro 2023 after Saito 2020); their models measured
    4.99 and 6.87
- name: total_folding_ratio
  min: 10
  max: 18
  unit: x area
  note: 1:10 Forficula auricularia, 1:18 Labia minor (Binder 2025); packing to about
    1/15 of surface (Saito 2020)
- name: unfolded_sheet_thickness
  min: 0.161
  max: 0.168
  unit: mm
  note: heat-pressed 3x Kapton + 2x adhesive laminate (Ishiguro 2023)
- name: folded_stack_thickness
  min: 1.327
  max: 1.673
  unit: mm
  note: same wings closed; the stowed-height budget for a folded brick
- name: ring_fold_radius
  min: null
  max: null
  unit: mm
  note: circle-O radius, a design input in Saito 2020 and Binder 2025; no absolute
    value in the texts read
- name: segment_angular_pitch
  min: null
  max: null
  unit: deg
  note: 'Binder 2025 reduce the pattern to four inputs: proximal length, distal length,
    radius, angular width plus fold-line deflection'
- name: hinge_clearance_offset
  min: null
  max: null
  unit: deg
  note: 'phi_i in Saito 2020: ''parallel-edge'' = most compact for film, ''equal-clearance''
    = clears thick hinge parts (the FDM case)'
references:
- doi: 10.1073/pnas.2005769117
  arxiv: null
  title: 'Earwig fan designing: Biomimetic and evolutionary biology applications'
  year: 2020
  resolved: true
- doi: 10.3390/biomimetics11010009
  arxiv: null
  title: 'Quantifying Nature’s Bistability: Simulation of Earwig Fan Folding'
  year: 2025
  resolved: true
- doi: 10.1088/1748-3190/adfb3b
  arxiv: null
  title: Earwig fan folding with thick panels
  year: 2025
  resolved: true
- doi: 10.3389/frobt.2023.1255666
  arxiv: null
  title: Earwig-inspired foldable origami wing for micro air vehicle gliding
  year: 2023
  resolved: true
tags:
- conform
- wrap
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: only loosely with flexure (a single symmetric compliant hinge); this
  is a multi-crease fan with published design rules plus a thick-panel accommodation
  route (Kitajima 2025 abstract: parametric patterns for finite-thickness panels,
  prototypes folded and deployed collision-free). bio_scale_mm is an estimate - the
  texts read report folding ratios, never the wing in mm; 8-25 mm is the anal fan
  of a 12-20 mm earwig. print_scale_mm: Ishiguro''s 125 mm span with 8-10 segments
  implies roughly 12-15 mm per facet, so 40-90 mm unfolded = a 4-6 facet fingertip
  skin. Intended brick: a stowed fan that opens into a curved sweeping/wiping shell
  for pipes, bowls and coves, and stows to ~1.5 mm thick. Doubt: Binder 2025 states
  plainly that any physical model built from Saito''s zero-thickness algorithm with
  a thickness above paper is not foldable, so a 1.5-2.5 mm printed fan must use the
  equal-clearance / thickness-accommodated variant; no printed earwig fan has been
  demonstrated at gripper scale.'
provenance:
  query: earwig wing folding
  seed: s198
  source: openalex
  worker: s198
  batch: 1
---

# Earwig anal-fan ring fold

Organism: Dermaptera (earwigs: Forficula auricularia, Labia minor).

Structure. Fan-shaped anal lobe of the hindwing in which long radial veins and short intercalary veins alternate, their roots spread around a circular rib base sitting at the middle of the wing rather than at its attachment. Each vein carries an oval bending point (hinge) at mid-fan, and one transversal, increasingly zigzagging ring fold links all of those hinges together.

Function. Folds the most wing area of any insect in a single fanwise step, letting the animal fly and then fully flex its abdomen to use its cerci and wriggle into soil and narrow crevices. The same crease pattern redeploys into a flat, evenly spread flight surface.

Mechanism. Hinge axes run parallel to the wing plane, so the fan collapses into a thin stack instead of bulging like a knuckle, and flat-foldable degree-four vertices at the rib joints let the radial creases and the ring fold rotate at the same time. The ring-fold vertices are deliberately shifted out of coincidence by a clearance offset, which is what keeps stacked hinges from colliding and makes the pattern workable at finite panel thickness. The fan alone gives a 5-9x area reduction; adding two axial folds reaches 10-18x.

Scale: organism 8 to 25 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Earwig fan rib frame with hinge parts positioned along the ring fold so all hinges store compactly without interference, three-dimensional printed (process not stated), Saito 2020

References:
- Earwig fan designing: Biomimetic and evolutionary biology applications (2020), doi:10.1073/pnas.2005769117
- Quantifying Nature’s Bistability: Simulation of Earwig Fan Folding (2025), doi:10.3390/biomimetics11010009
- Earwig fan folding with thick panels (2025), doi:10.1088/1748-3190/adfb3b
- Earwig-inspired foldable origami wing for micro air vehicle gliding (2023), doi:10.3389/frobt.2023.1255666

Notes. Overlap: only loosely with flexure (a single symmetric compliant hinge); this is a multi-crease fan with published design rules plus a thick-panel accommodation route (Kitajima 2025 abstract: parametric patterns for finite-thickness panels, prototypes folded and deployed collision-free). bio_scale_mm is an estimate - the texts read report folding ratios, never the wing in mm; 8-25 mm is the anal fan of a 12-20 mm earwig. print_scale_mm: Ishiguro's 125 mm span with 8-10 segments implies roughly 12-15 mm per facet, so 40-90 mm unfolded = a 4-6 facet fingertip skin. Intended brick: a stowed fan that opens into a curved sweeping/wiping shell for pipes, bowls and coves, and stows to ~1.5 mm thick. Doubt: Binder 2025 states plainly that any physical model built from Saito's zero-thickness algorithm with a thickness above paper is not foldable, so a 1.5-2.5 mm printed fan must use the equal-clearance / thickness-accommodated variant; no printed earwig fan has been demonstrated at gripper scale.
