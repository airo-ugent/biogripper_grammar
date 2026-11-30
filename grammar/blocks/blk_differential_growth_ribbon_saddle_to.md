---
id: blk_differential_growth_ribbon_saddle_to
name: Differential-growth ribbon saddle-to-helix switch
organism: Orchidaceae petals (Dendrobium helix, Pancratium maritimum) and twining
  vine stems; flattened slender plant organs
structure: 'A ribbon rather than a rod: a slender organ whose thickness h is much
  smaller than its width a, which is much smaller than its length l0, with slenderness
  eta = h/a << 1. In the sources this is a narrow orchid petal that twists, a petal
  that bends into a saddle, or a flattened twining stem that forms a helix.'
function: The same differential expansion between faces and between edges of a thin
  organ gives flowers their twisted or hinged three-dimensional shape and gives climbing
  stems their helical grip around a support.
mechanism: 'Liu et al. reduce 3D morphoelasticity to a 1D Kirchhoff-type ribbon whose
  equilibrium shape follows from an intrinsic curvature-twist vector: growth strain
  varying through the thickness drives bending, growth strain varying across the width
  drives twist kappa3, and axial strain stays of order eta^2 while kappa2 and kappa3
  scale as eta/a. Analytical solutions give saddle (anticlastic) bending and pure
  twisting for specific gradients, and numerical continuation shows a post-buckling
  bifurcation from the flat or saddle state into a helix above a critical gradient,
  with phase diagrams in gradient magnitude against ribbon slenderness. So a printed
  flat strip can be commanded to saddle-bend (conform to a doubly curved cleaning
  surface) or to helically coil (wrap a rod) purely by where the strain gradient is
  placed, without changing its material.'
bio_scale_mm:
- 5.0
- 200.0
print_scale_mm:
- 30.0
- 180.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: thickness-to-width aspect ratio eta
  min: 0.05
  max: 0.34
  unit: '-'
  note: source assumes eta = h/a << 1 without a numeric bound; range is my printable
    reading
- name: width-to-length ratio a/l0
  min: 0.02
  max: 0.1
  unit: '-'
  note: source ordering h << a << l0
- name: through-thickness strain gradient
  min: 0.0
  max: 0.1
  unit: strain
  note: my proposal; the bending driver, print as a bilayer or a two-temperature PLA/PETG
    interface
- name: across-width strain gradient
  min: 0.0
  max: 0.1
  unit: strain
  note: my proposal; the twisting driver and the selector between saddle bend and
    helix
- name: strip thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: printed proposal, 2-4 perimeters of TPU or PETG
- name: strip width
  min: 5
  max: 25
  unit: mm
  note: printed proposal for a wiping pad or wrap band
- name: strip length
  min: 30
  max: 180
  unit: mm
  note: printed proposal
- name: helix pitch after buckling
  min: 10
  max: 80
  unit: mm
  note: my proposal for wrapping 15-60 mm supports; the source gives pitch only through
    its phase diagrams
references:
- doi: null
  arxiv: '2506.17604'
  title: 'Morphoelastic ribbons: Differential growth-induced curvature and torsion'
  year: 2025
  resolved: true
tags:
- conform
- wrap
- wipe
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_twining_stem_differential_growth_helix (the same organ set, including
  Dendrobium and Pancratium maritimum), blk_pre_stretched_bilayer_self_coiling and
  blk_printed_pre_coiled_bilayer_strip. What this reference adds over them is a selection
  rule and a threshold rather than another coiling demo: a through-thickness gradient
  gives saddle/anticlastic bending while a cross-width gradient gives twist, and past
  a critical gradient the flat ribbon post-buckles into a helix, with the thresholds
  tabulated against eta = h/a. That makes the ribbon (not the rod) the design object,
  which is new for the library and suits a flat conforming wiping pad that can also
  be asked to coil. Purely theoretical source: it prints nothing and measures nothing,
  so both evidence lists are empty and all absolute dimensions are my proposals; the
  untested step is realizing a controllable cross-width residual-strain gradient in
  FDM, which is why confidence sits at 0.5. Actuation ''other'' = print-temperature
  or heat-shrink programmed residual strain; ''passive'' = shape released on cut/anneal.'
provenance:
  query: tendril robot
  seed: b022
  source: arxiv
  worker: b022
  batch: 3
---

# Differential-growth ribbon saddle-to-helix switch

Organism: Orchidaceae petals (Dendrobium helix, Pancratium maritimum) and twining vine stems; flattened slender plant organs.

Structure. A ribbon rather than a rod: a slender organ whose thickness h is much smaller than its width a, which is much smaller than its length l0, with slenderness eta = h/a << 1. In the sources this is a narrow orchid petal that twists, a petal that bends into a saddle, or a flattened twining stem that forms a helix.

Function. The same differential expansion between faces and between edges of a thin organ gives flowers their twisted or hinged three-dimensional shape and gives climbing stems their helical grip around a support.

Mechanism. Liu et al. reduce 3D morphoelasticity to a 1D Kirchhoff-type ribbon whose equilibrium shape follows from an intrinsic curvature-twist vector: growth strain varying through the thickness drives bending, growth strain varying across the width drives twist kappa3, and axial strain stays of order eta^2 while kappa2 and kappa3 scale as eta/a. Analytical solutions give saddle (anticlastic) bending and pure twisting for specific gradients, and numerical continuation shows a post-buckling bifurcation from the flat or saddle state into a helix above a critical gradient, with phase diagrams in gradient magnitude against ribbon slenderness. So a printed flat strip can be commanded to saddle-bend (conform to a doubly curved cleaning surface) or to helically coil (wrap a rod) purely by where the strain gradient is placed, without changing its material.

Scale: organism 5 to 200 mm; proposed brick 30 to 180 mm.

References:
- Morphoelastic ribbons: Differential growth-induced curvature and torsion (2025), arXiv:2506.17604

Notes. Overlaps blk_twining_stem_differential_growth_helix (the same organ set, including Dendrobium and Pancratium maritimum), blk_pre_stretched_bilayer_self_coiling and blk_printed_pre_coiled_bilayer_strip. What this reference adds over them is a selection rule and a threshold rather than another coiling demo: a through-thickness gradient gives saddle/anticlastic bending while a cross-width gradient gives twist, and past a critical gradient the flat ribbon post-buckles into a helix, with the thresholds tabulated against eta = h/a. That makes the ribbon (not the rod) the design object, which is new for the library and suits a flat conforming wiping pad that can also be asked to coil. Purely theoretical source: it prints nothing and measures nothing, so both evidence lists are empty and all absolute dimensions are my proposals; the untested step is realizing a controllable cross-width residual-strain gradient in FDM, which is why confidence sits at 0.5. Actuation 'other' = print-temperature or heat-shrink programmed residual strain; 'passive' = shape released on cut/anneal.
