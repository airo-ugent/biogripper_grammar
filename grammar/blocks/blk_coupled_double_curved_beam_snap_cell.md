---
id: blk_coupled_double_curved_beam_snap_cell
name: Coupled double-curved beam snap cell
organism: 'none (compliant structure: two opposed curved beams joined by a membrane
  link)'
structure: 'Two curved beams facing each other, tied at their ends by a straight membrane
  so the whole thing prints as one piece with effectively fixed beam ends. The geometry
  is three ratios to beam thickness: apex height h'', span length l'', and membrane
  length g''.'
function: 'Under slow compression it gives a negative-stiffness push that ends in
  a second stable shape and stays there, then returns when pushed back. As a brick
  it is a push-triggered snap strip: one press sets the fingertip, a press the other
  way releases it, with no latch, spring or holding signal.'
mechanism: Each beam buckles, and the membrane converts rotation of either beam centre
  into axial motion of the other, which suppresses the sideways second-mode buckling
  that would otherwise let the pair spring back. Positive structural stiffness and
  peak force correlate with l', a higher h' deepens the negative-stiffness phase,
  and a larger g' tightens the constraint on mode 2. The transition from reversible
  to bistable is driven by these ratios, and the gap between theory and test shows
  bistability collapses unless the beam ends really are fixed, which is a print-design
  constraint as much as a modelling one.
bio_scale_mm:
- 30.0
- 70.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence:
- Monolithic double-curved-beam compliant structures, fused filament fabrication with
  a composite filament (the accessible text names only 'a composite material', not
  PETG, PLA or TPU), Wu, Peng, Tran and Rutz 2024
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: h' apex height to beam thickness
  min: null
  max: null
  unit: ratio
  note: higher h' gives a more pronounced negative-stiffness phase; numeric range
    not available in the fetched text
- name: l' span length to beam thickness
  min: null
  max: null
  unit: ratio
  note: sets positive structural stiffness and peak force, the main force-tuning knob;
    range not available
- name: g' membrane length to beam thickness
  min: null
  max: null
  unit: ratio
  note: larger g' couples the beams better against buckling Mode 2; the paper's first
    recommendation for gaining bistability despite manufacturing defects
- name: number of coupling beams
  min: 2
  max: 4
  unit: count
  note: the paper's second recommendation for increasing bi-stability; tested counts
    are not in the fetched text, so 2-4 is a proposal
- name: beam thickness
  min: 2
  max: 5
  unit: mm
  note: proposed absolute scale; the source works in ratios to thickness, so thickness
    alone sets part size at fixed h', l', g'
- name: end boundary condition
  min: null
  max: null
  unit: enum
  note: 'fixed versus pinned: print the beam ends into a rigid PETG or PLA frame at
    high infill or the snap will not hold'
references:
- doi: 10.36922/msam.4960
  arxiv: null
  title: Investigation of reversibility and bi-stability of 3D-printed compliant structures
    with double curved beams
  year: 2024
  resolved: true
tags:
- lock
- stiffen
- grasp
confidence: 0.7
status: parked
restricted: false
notes: 'Overlap: tip_bistable (flytrap snap) is the biological sibling; this is the
  engineered coupled-beam version, and it is distinct from the four snap mechanisms
  the brief excludes. No snap force or snap time could be recorded: the text file
  fetched for this DOI contained the publisher abstract, licence and reference list
  only, not the article body, so absolute peak forces, displacements and the numeric
  h''/l''/g'' ranges are unavailable; the parameters above carry the source''s qualitative
  directions of effect and are flagged accordingly, and bio_scale_mm mirrors print_scale_mm
  for the same reason (organism none, no specimen size retrieved). Qualitative conclusions
  available: positive stiffness and peak force correlate with l''; higher h'' deepens
  the negative-stiffness phase; larger g'' constrains buckling Mode 2 by transferring
  rotation of one beam centre into axial motion of the other; two routes to more bistability
  are higher g'' and more coupling beams. The load-bearing practical finding is that
  fixed-end boundary conditions and print defects, not the beam curve alone, decide
  whether the cell snaps and holds or springs back, so this card should be read together
  with the faceted-arc print-quality card.'
provenance:
  query: fused filament bistable curved beam
  seed: s006
  source: s2
  worker: s006
  batch: 4
---

# Coupled double-curved beam snap cell

Organism: none (compliant structure: two opposed curved beams joined by a membrane link).

Structure. Two curved beams facing each other, tied at their ends by a straight membrane so the whole thing prints as one piece with effectively fixed beam ends. The geometry is three ratios to beam thickness: apex height h', span length l', and membrane length g'.

Function. Under slow compression it gives a negative-stiffness push that ends in a second stable shape and stays there, then returns when pushed back. As a brick it is a push-triggered snap strip: one press sets the fingertip, a press the other way releases it, with no latch, spring or holding signal.

Mechanism. Each beam buckles, and the membrane converts rotation of either beam centre into axial motion of the other, which suppresses the sideways second-mode buckling that would otherwise let the pair spring back. Positive structural stiffness and peak force correlate with l', a higher h' deepens the negative-stiffness phase, and a larger g' tightens the constraint on mode 2. The transition from reversible to bistable is driven by these ratios, and the gap between theory and test shows bistability collapses unless the beam ends really are fixed, which is a print-design constraint as much as a modelling one.

Scale: organism 30 to 70 mm; proposed brick 30 to 70 mm.

FDM evidence:
- Monolithic double-curved-beam compliant structures, fused filament fabrication with a composite filament (the accessible text names only 'a composite material', not PETG, PLA or TPU), Wu, Peng, Tran and Rutz 2024

References:
- Investigation of reversibility and bi-stability of 3D-printed compliant structures with double curved beams (2024), doi:10.36922/msam.4960

Notes. Overlap: tip_bistable (flytrap snap) is the biological sibling; this is the engineered coupled-beam version, and it is distinct from the four snap mechanisms the brief excludes. No snap force or snap time could be recorded: the text file fetched for this DOI contained the publisher abstract, licence and reference list only, not the article body, so absolute peak forces, displacements and the numeric h'/l'/g' ranges are unavailable; the parameters above carry the source's qualitative directions of effect and are flagged accordingly, and bio_scale_mm mirrors print_scale_mm for the same reason (organism none, no specimen size retrieved). Qualitative conclusions available: positive stiffness and peak force correlate with l'; higher h' deepens the negative-stiffness phase; larger g' constrains buckling Mode 2 by transferring rotation of one beam centre into axial motion of the other; two routes to more bistability are higher g' and more coupling beams. The load-bearing practical finding is that fixed-end boundary conditions and print defects, not the beam curve alone, decide whether the cell snaps and holds or springs back, so this card should be read together with the faceted-arc print-quality card.
