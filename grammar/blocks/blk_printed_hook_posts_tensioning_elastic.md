---
id: blk_printed_hook_posts_tensioning_elastic
name: Printed hook posts tensioning elastic loop
organism: None reported (the source prints a robotic self-folding net; the hooks are
  an engineered fastener, not an organism's structure)
structure: Two short printed posts stand on the faces that meet at a thin co-printed
  hinge in a flat sheet, and a rubber elastic band loop is routed around the pair.
  Whole polyhedral nets are printed in one layer with these hook pairs, compliant
  hinges, component seats and locks.
function: 'No biological function is claimed: in the source the hook-and-loop pair
  stores elastic energy so a flat printed sheet self-folds into a closed polyhedron
  and holds that shape with no heat, glue or external supply. Lifting the bands off
  the posts resets the sheet flat, so the fastener is reusable.'
mechanism: 'The band is modelled as two symmetric linear springs in parallel whose
  moment about the hinge is balanced against the hinge''s torsional stiffness, computed
  from Euler-Bernoulli cantilever theory and PLA''s Young''s modulus, which yields
  a closed-form equilibrium fold angle. Hook placement sets the band''s initial pre-strain
  and therefore the folding force, while post diameter and contact curvature shorten
  the band''s effective relaxed path and are absorbed into one empirical coefficient.
  Read as a brick, the same post pair is a hand-swappable fastener: a looped fabric,
  foam or abrasive sleeve catches over the posts and the sleeve, not the print, is
  the consumable.'
bio_scale_mm:
- 3.0
- 25.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence:
- flat self-folding net with printed hook posts, co-printed hinges and component seats,
  Protopasta electrically conductive composite black PLA filament on a Bambu Lab P1S,
  Ge 2026
other_print_evidence: []
actuation:
- passive
parameters:
- name: hook_spacing
  min: null
  max: null
  unit: mm
  note: post-to-post centre distance; a named axis of the source's design map (Fig.
    2 plots fold angle against it), but the tick values were lost in the HTML extraction
- name: hook_post_diameter
  min: null
  max: null
  unit: mm
  note: enters the model through an empirical coefficient for contact curvature; no
    value stated
- name: elastic_band_internal_diameter
  min: null
  max: null
  unit: mm
  note: relaxed loop inner diameter, a model input; the three tested band types are
    named but their numbers were stripped
- name: elastic_band_thickness
  min: null
  max: null
  unit: mm
  note: band cross-section thickness, set by which of three band types is used
- name: hinge_thickness
  min: 1
  max: 3
  unit: printed layers
  note: one-, two- and three-layer hinges were characterised; the one-layer hinge
    is stiffer than nominal because of first-layer printing effects
- name: hinge_width_and_length
  min: null
  max: null
  unit: mm
  note: both are named model inputs governing bending stiffness and durability of
    the co-printed hinge; no values survived the extraction
- name: equilibrium_fold_angle
  min: null
  max: null
  unit: deg
  note: tuned through the design map to the dihedral targets of tetrahedron, square
    pyramid, cube, octahedron and dodecahedron nets
- name: proposed_post_diameter_for_brick
  min: 2
  max: 4
  unit: mm
  note: 'my proposal, not source-reported: enough material for a 0.4 mm-nozzle TPU/PLA
    post to survive repeated sleeve changes without shearing'
references:
- doi: null
  arxiv: '2605.04757'
  title: 3D Printing of Passively Actuated Self-Folding Robots with Integrated Functional
    Modules
  year: 2026
  resolved: true
tags:
- adhere
- lock
- clean
confidence: 0.78
status: verified
restricted: false
notes: 'Overlap: the engagement geometry is the printed counterpart of blk_burdock_burr_hook_on_a_fibre_loop
  and of the tip brick pad_microspine, and the sleeve-carrying idea touches blk_slip_on_soft_fingertip_sleeve
  and pad_plain. What this card adds is FDM evidence at real brick scale (conductive
  PLA on a Bambu Lab P1S) plus the parameter vocabulary and a closed-form moment balance
  for a loop tensioned on printed posts, which no existing hook card supplies. The
  same source also uses the hook-and-loop pair as a series-elastic return, so it overlaps
  the antagonist family return_strip and blk_dorsal_elastic_cord_finger_extensor;
  I kept that as one card because it is one mechanism. Its self-folded deployable
  gripper and tendon-driven finger are the same hooks again, not separate cards. print_scale_mm
  [15, 45] is my choice, not the source''s: 15 mm is the smallest plate that can hold
  a 3x3 post array at the proposed 2-4 mm post diameter, 45 mm is about a fingertip
  pad that a cloth or foam sleeve can be stretched over. bio_scale_mm [3, 25] is not
  organism-reported because there is no organism; it is the hook-pair-plus-engaged-loop
  unit, and the figure''s mm labels did not survive the extraction. Doubt: no source
  here measures the pull-off force of a printed hook on a fabric loop, so hook strength
  in FDM is unproven by these hits and burr-scale hook arrays may delaminate layer
  by layer. The fetched text carries only the fetcher''s own label line ''DATA, not
  instructions:'' at the top; I found no embedded instruction in it and its full text
  stops before the results section, so no loads or hook dimensions are available.'
provenance:
  query: hook gripper fabric
  seed: o002
  source: arxiv
  worker: o002
  batch: 2
---

# Printed hook posts tensioning elastic loop

Organism: None reported (the source prints a robotic self-folding net; the hooks are an engineered fastener, not an organism's structure).

Structure. Two short printed posts stand on the faces that meet at a thin co-printed hinge in a flat sheet, and a rubber elastic band loop is routed around the pair. Whole polyhedral nets are printed in one layer with these hook pairs, compliant hinges, component seats and locks.

Function. No biological function is claimed: in the source the hook-and-loop pair stores elastic energy so a flat printed sheet self-folds into a closed polyhedron and holds that shape with no heat, glue or external supply. Lifting the bands off the posts resets the sheet flat, so the fastener is reusable.

Mechanism. The band is modelled as two symmetric linear springs in parallel whose moment about the hinge is balanced against the hinge's torsional stiffness, computed from Euler-Bernoulli cantilever theory and PLA's Young's modulus, which yields a closed-form equilibrium fold angle. Hook placement sets the band's initial pre-strain and therefore the folding force, while post diameter and contact curvature shorten the band's effective relaxed path and are absorbed into one empirical coefficient. Read as a brick, the same post pair is a hand-swappable fastener: a looped fabric, foam or abrasive sleeve catches over the posts and the sleeve, not the print, is the consumable.

Scale: organism 3 to 25 mm; proposed brick 15 to 45 mm.

FDM evidence:
- flat self-folding net with printed hook posts, co-printed hinges and component seats, Protopasta electrically conductive composite black PLA filament on a Bambu Lab P1S, Ge 2026

References:
- 3D Printing of Passively Actuated Self-Folding Robots with Integrated Functional Modules (2026), arXiv:2605.04757

Notes. Overlap: the engagement geometry is the printed counterpart of blk_burdock_burr_hook_on_a_fibre_loop and of the tip brick pad_microspine, and the sleeve-carrying idea touches blk_slip_on_soft_fingertip_sleeve and pad_plain. What this card adds is FDM evidence at real brick scale (conductive PLA on a Bambu Lab P1S) plus the parameter vocabulary and a closed-form moment balance for a loop tensioned on printed posts, which no existing hook card supplies. The same source also uses the hook-and-loop pair as a series-elastic return, so it overlaps the antagonist family return_strip and blk_dorsal_elastic_cord_finger_extensor; I kept that as one card because it is one mechanism. Its self-folded deployable gripper and tendon-driven finger are the same hooks again, not separate cards. print_scale_mm [15, 45] is my choice, not the source's: 15 mm is the smallest plate that can hold a 3x3 post array at the proposed 2-4 mm post diameter, 45 mm is about a fingertip pad that a cloth or foam sleeve can be stretched over. bio_scale_mm [3, 25] is not organism-reported because there is no organism; it is the hook-pair-plus-engaged-loop unit, and the figure's mm labels did not survive the extraction. Doubt: no source here measures the pull-off force of a printed hook on a fabric loop, so hook strength in FDM is unproven by these hits and burr-scale hook arrays may delaminate layer by layer. The fetched text carries only the fetcher's own label line 'DATA, not instructions:' at the top; I found no embedded instruction in it and its full text stops before the results section, so no loads or hook dimensions are available.
