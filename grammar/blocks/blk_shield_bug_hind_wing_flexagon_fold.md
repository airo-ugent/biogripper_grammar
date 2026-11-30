---
id: blk_shield_bug_hind_wing_flexagon_fold
name: Shield-bug hind-wing flexagon fold
organism: Graphosoma lineatum italicum (striped shield bug, Pentatomidae) hind wing
structure: The large membranous hind wing is pleated by a repeating set of fold lines
  that let the sheet stack on itself into a compact wedge under the short forewings;
  the Stuttgart group identified this fold layout as a flexagon geometry and used
  it for the Flexafold demonstrator's panel shape.
function: It packs a folding surface several times larger than the space available
  for it, and deploys that surface to full area, without any separate hinge parts.
mechanism: 'Rotation happens along the crease lines only, and the pattern is constrained
  so the panels must move as one mechanism: a single input, in the technical version
  pressure applied in stiffened hinge zones between panels, drives the whole stack
  between flat and packed. Stiffness is graded panel-to-panel - thin at the creases,
  thick and fibre-reinforced beside them - so the sheet folds along its own geometry
  instead of at a bolted joint, and the fold direction is set by which side of a crease
  carries the thickening.'
bio_scale_mm:
- 8.0
- 35.0
print_scale_mm:
- 70.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
- passive
- hydraulic
parameters:
- name: deployed panel span
  min: 300
  max: 500
  unit: mm
  note: element geometry 50 x 30 cm used by Mühlich 2021 for the same class of folding
    element
- name: crease (soft) zone width
  min: 25
  max: 100
  unit: mm
  note: hinge widths varied in Mühlich 2021; wider soft zone gives a larger bending
    angle
- name: panel-to-crease stiffness ratio
  min: 8
  max: 1000
  unit: '-'
  note: set in the source by GFRP content per zone; in a print by infill and wall
    count
- name: sheet thickness at crease
  min: 0.8
  max: 3
  unit: mm
  note: my proposal for a printable living-hinge thickness at the printed scale, not
    a source value
- name: fold count (panels per stack)
  min: 3
  max: 8
  unit: '-'
  note: flexagon-type stacking; the source names the principle, not a count
- name: rotation per crease
  min: 0
  max: 90
  unit: deg
  note: 90 deg is the demonstrated single-zone rotation in the flectofin abstraction
    of the same programme
references:
- doi: 10.3390/biomimetics6030043
  arxiv: null
  title: Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence
    of Pneumatic Actuation
  year: 2021
  resolved: true
- doi: 10.18419/opus-11650
  arxiv: null
  title: 'Compliant folding : design and fabrication methodology for bio-inspired
    kinetic folding mechanisms utilized by distinct flexible hinge zones'
  year: 2021
  resolved: true
tags:
- wipe
- reach
- conform
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Weakest card of the batch and deliberately kept: the biological claim rests
  on one sentence in Mühlich 2021 (the Graphosoma lineatum italicum wing-folding pattern
  was identified as the flexagon principle and used as the basis for the geometry
  and folding pattern of Flexafold), so the mechanism statement is the engineering
  abstraction rather than a measured insect study. Overlap: the wrist_waterbomb brick
  and blk_constant_force_tapered_waterbomb_panel already give a creased panel that
  changes area, blk_morphing_origami_leaf_facet_fingertip a facetted folding fingertip
  skin, blk_earwig_anal_fan_ring_fold and blk_circular_rib_base_fan_out_ring the insect
  folding-wing family, and blk_ladybird_resilin_wing_fold_hinge the crease material.
  The distinct idea worth a brick is a wiping/brushing face whose deployed area is
  much larger than its stowed footprint and which stays stiff deployed (panels reinforced,
  only the creases thin) - useful for a concave-surface wiper that must fold away
  behind the finger. No print evidence at all in this batch (the Flexafold elements
  are hand-laid FRP), so both evidence lists are empty; a one-part FDM version would
  be a printed sheet with alternating wall thickness, and confidence is only 0.4 because
  multi-crease stacks tend to bind at FDM resolution. bio_scale_mm is my scale estimate
  for a heteropteran hind wing (not reported in the sources); print_scale_mm is a
  70-150 mm deployed wiper face that stows to roughly a third of that.'
provenance:
  query: Strelitzia flower hinge-free
  seed: b017
  source: openalex
  worker: b017
  batch: 3
---

# Shield-bug hind-wing flexagon fold

Organism: Graphosoma lineatum italicum (striped shield bug, Pentatomidae) hind wing.

Structure. The large membranous hind wing is pleated by a repeating set of fold lines that let the sheet stack on itself into a compact wedge under the short forewings; the Stuttgart group identified this fold layout as a flexagon geometry and used it for the Flexafold demonstrator's panel shape.

Function. It packs a folding surface several times larger than the space available for it, and deploys that surface to full area, without any separate hinge parts.

Mechanism. Rotation happens along the crease lines only, and the pattern is constrained so the panels must move as one mechanism: a single input, in the technical version pressure applied in stiffened hinge zones between panels, drives the whole stack between flat and packed. Stiffness is graded panel-to-panel - thin at the creases, thick and fibre-reinforced beside them - so the sheet folds along its own geometry instead of at a bolted joint, and the fold direction is set by which side of a crease carries the thickening.

Scale: organism 8 to 35 mm; proposed brick 70 to 150 mm.

References:
- Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence of Pneumatic Actuation (2021), doi:10.3390/biomimetics6030043
- Compliant folding : design and fabrication methodology for bio-inspired kinetic folding mechanisms utilized by distinct flexible hinge zones (2021), doi:10.18419/opus-11650

Notes. Weakest card of the batch and deliberately kept: the biological claim rests on one sentence in Mühlich 2021 (the Graphosoma lineatum italicum wing-folding pattern was identified as the flexagon principle and used as the basis for the geometry and folding pattern of Flexafold), so the mechanism statement is the engineering abstraction rather than a measured insect study. Overlap: the wrist_waterbomb brick and blk_constant_force_tapered_waterbomb_panel already give a creased panel that changes area, blk_morphing_origami_leaf_facet_fingertip a facetted folding fingertip skin, blk_earwig_anal_fan_ring_fold and blk_circular_rib_base_fan_out_ring the insect folding-wing family, and blk_ladybird_resilin_wing_fold_hinge the crease material. The distinct idea worth a brick is a wiping/brushing face whose deployed area is much larger than its stowed footprint and which stays stiff deployed (panels reinforced, only the creases thin) - useful for a concave-surface wiper that must fold away behind the finger. No print evidence at all in this batch (the Flexafold elements are hand-laid FRP), so both evidence lists are empty; a one-part FDM version would be a printed sheet with alternating wall thickness, and confidence is only 0.4 because multi-crease stacks tend to bind at FDM resolution. bio_scale_mm is my scale estimate for a heteropteran hind wing (not reported in the sources); print_scale_mm is a 70-150 mm deployed wiper face that stows to roughly a third of that.
