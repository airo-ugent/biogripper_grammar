---
id: blk_twining_stem_differential_growth_helix
name: Twining-stem differential growth helix
organism: twining plant stems; Orchidaceae petals (Dendrobium helix, Pancratium maritimum)
structure: 'A slender organ modelled as a ribbon: thickness far smaller than width,
  width far smaller than length (h << a << l0), so it can take large global deformations
  while also bending and twisting its own narrow section. Orchid petals of one species
  twist, another coils into a true helix, a third saddle-bends.'
function: 'Turns uneven internal growth into a permanent 3D shape: the helix of a
  twining stem braces the plant against a support, while twisting and saddle-bending
  open and shape the flower. The morphologies are how the organ relieves the stress
  that differential growth builds up.'
mechanism: A growth gradient across the section creates a strain mismatch that the
  body partly relieves as intrinsic curvature and torsion; the direction of the coil
  is set by the helical arrangement of cortical microtubules and cellulose microfibrils.
  Above a threshold growth strain a straight ribbon post-buckles into a helix, so
  a small through-thickness asymmetry buys a large-scale coil with a predictable pitch,
  and the paper maps those bifurcation thresholds as phase diagrams. In the ribbon
  limit the bending curvature scales as eta^2/a and both the twist and the second
  bending curvature as eta/a, with eta = h/a.
bio_scale_mm:
- 1.0
- 100.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- 'synthetic analogue of the same law, differential contraction instead of growth:
  printed Janus LCE/passive-elastomer filaments whose natural curvature and twist
  are prescribed at every cross-section, co-extruded acrylate inks, UV-cured, rotational
  multimaterial 3D printing (not fused filament), Abdelrahman et al. 2026'
actuation:
- passive
- pneumatic
- other
parameters:
- name: thickness-to-width ratio eta = h/a
  min: null
  max: null
  unit: '-'
  note: the model's first small parameter; eta << 1 is what makes it a ribbon rather
    than a rod. No numeric value survives in the extracted text
- name: width-to-length ratio a/l0
  min: null
  max: null
  unit: '-'
  note: second slenderness parameter used in the two-step dimension reduction
- name: bending curvature kappa1
  min: null
  max: null
  unit: mm^-1
  note: of order eta^2/a in the asymptotic scaling
- name: twisting curvature kappa3
  min: null
  max: null
  unit: mm^-1
  note: 'of order eta/a, same order as kappa2: twist is cheap relative to bending
    in a ribbon'
- name: through-thickness growth shear g_alpha1
  min: null
  max: null
  unit: '-'
  note: 'of order eta; the compatible-growth scaling that couples bending and torsion.
    Printed analogue: mismatch between two co-extruded or dual-extruded materials'
- name: axial growth strain g_11
  min: null
  max: null
  unit: '-'
  note: of order eta^2
- name: helix pitch after post-buckling
  min: null
  max: null
  unit: mm
  note: thresholds given dimensionlessly in phase diagrams; absolute pitch not in
    the extracted portion
- name: constitutive law
  min: null
  max: null
  unit: '-'
  note: incompressible Mooney-Rivlin hyperelastic tissue; maps onto an inextensible
    TPU-like elastomer print
references:
- doi: null
  arxiv: '2506.17604'
  title: 'Morphoelastic ribbons: Differential growth-induced curvature and torsion'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.04694'
  title: Rotational 3D printing of active-passive filaments and lattices with programmable
    shape morphing
  year: 2026
  resolved: true
tags:
- wrap
- conform
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'This is a mechanics/design-law card, not an anatomical one: its value for
  the brick library is the recipe ''imprint a strain gradient across a thin section
  and the part self-coils into a helix above a threshold'', which a dual-material
  FDM print can reproduce passively as a pre-curved wrapping finger or as a coil that
  tightens when pulled. OVERLAP: blk_log_spiral is a geometric taper, whereas this
  gives the bifurcation rule behind any coil; it also informs blk_taper. Weakness:
  pure theory plus numerical continuation, no experiment and no print inside this
  paper, and everything quantitative is dimensionless (numerics with units were lost
  in extraction and the paper is cut at 20k characters before the results), hence
  most parameter values null and confidence 0.5. bio_scale_mm [1,100] is my bound
  for the mm-to-cm plant organs it discusses (petals, tendrils, twining stems); the
  paper reports no absolute sizes in the text I read. actuation ''other'' = thermal
  / hygroscopic expansion of the printed analogue, following the source''s note that
  Pancratium''s differential parenchyma expansion responds to temperature, light and
  humidity. No embedded instructions found in the fetched text.'
provenance:
  query: tendril robot
  seed: s009
  source: arxiv
  worker: s009
  batch: 1
---

# Twining-stem differential growth helix

Organism: twining plant stems; Orchidaceae petals (Dendrobium helix, Pancratium maritimum).

Structure. A slender organ modelled as a ribbon: thickness far smaller than width, width far smaller than length (h << a << l0), so it can take large global deformations while also bending and twisting its own narrow section. Orchid petals of one species twist, another coils into a true helix, a third saddle-bends.

Function. Turns uneven internal growth into a permanent 3D shape: the helix of a twining stem braces the plant against a support, while twisting and saddle-bending open and shape the flower. The morphologies are how the organ relieves the stress that differential growth builds up.

Mechanism. A growth gradient across the section creates a strain mismatch that the body partly relieves as intrinsic curvature and torsion; the direction of the coil is set by the helical arrangement of cortical microtubules and cellulose microfibrils. Above a threshold growth strain a straight ribbon post-buckles into a helix, so a small through-thickness asymmetry buys a large-scale coil with a predictable pitch, and the paper maps those bifurcation thresholds as phase diagrams. In the ribbon limit the bending curvature scales as eta^2/a and both the twist and the second bending curvature as eta/a, with eta = h/a.

Scale: organism 1 to 100 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- synthetic analogue of the same law, differential contraction instead of growth: printed Janus LCE/passive-elastomer filaments whose natural curvature and twist are prescribed at every cross-section, co-extruded acrylate inks, UV-cured, rotational multimaterial 3D printing (not fused filament), Abdelrahman et al. 2026

References:
- Morphoelastic ribbons: Differential growth-induced curvature and torsion (2025), arXiv:2506.17604
- Rotational 3D printing of active-passive filaments and lattices with programmable shape morphing (2026), arXiv:2603.04694

Notes. This is a mechanics/design-law card, not an anatomical one: its value for the brick library is the recipe 'imprint a strain gradient across a thin section and the part self-coils into a helix above a threshold', which a dual-material FDM print can reproduce passively as a pre-curved wrapping finger or as a coil that tightens when pulled. OVERLAP: blk_log_spiral is a geometric taper, whereas this gives the bifurcation rule behind any coil; it also informs blk_taper. Weakness: pure theory plus numerical continuation, no experiment and no print inside this paper, and everything quantitative is dimensionless (numerics with units were lost in extraction and the paper is cut at 20k characters before the results), hence most parameter values null and confidence 0.5. bio_scale_mm [1,100] is my bound for the mm-to-cm plant organs it discusses (petals, tendrils, twining stems); the paper reports no absolute sizes in the text I read. actuation 'other' = thermal / hygroscopic expansion of the printed analogue, following the source's note that Pancratium's differential parenchyma expansion responds to temperature, light and humidity. No embedded instructions found in the fetched text.
