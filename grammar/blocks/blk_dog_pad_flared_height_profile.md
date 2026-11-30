---
id: blk_dog_pad_flared_height_profile
name: Dog pad flared height profile
organism: Canis lupus familiaris (domestic dog)
structure: 'In cross-section the digital pad is an irregular wedge whose cross-sectional
  area grows in step with pad height, a near-linear gradient (R2 = 0.99) rather than
  a prism of constant section. Equal volume and equal height are not enough to reproduce
  its behaviour: the same group built equal-volume, equal-height comparison models
  of different shape and they responded differently.'
function: It cushions the paw as the animal lands, holding the peak normal ground
  reaction force low and steady across a range of impact speeds. The shape does most
  of the work early in compression, so the pad is compliant at touch-down and still
  load-bearing at the end of the stroke.
mechanism: Because the section widens with height, compressing the pad has to move
  material into a progressively larger free surface, so early stiffness comes from
  geometry rather than from rubber elasticity alone. Static finite-element comparison
  attributed the morphological effect mainly to the early deformation phase and the
  viscoelastic material effect mainly to later load-bearing capacity. Under dynamic
  impact the shaped pad gave a more stable force history with no instantaneous spike
  at first contact and a lower peak normal ground reaction force than the equal-volume
  prisms at the same impact speeds.
bio_scale_mm:
- 20.0
- 50.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: area-height linearity
  min: 0.99
  max: 0.99
  unit: R-squared
  note: reported fit of cross-sectional area against pad height for the biological
    pad
- name: width as exponent of height
  min: 0.5
  max: 1.5
  unit: exponent
  note: linear flare is the biological case; other exponents let one template span
    the source's comparison models (constant-section prism is the limit case)
- name: base-to-tip width ratio (printed)
  min: 1.3
  max: 2.2
  unit: ratio
  note: my flare guess; the source reports the gradient, not absolute dimensions
- name: pad height (printed)
  min: 6
  max: 18
  unit: mm
  note: printed brick
- name: footprint area
  min: null
  max: null
  unit: mm2
  note: not reported numerically; hold volume constant across the template so shape
    is the only variable, as the source did
- name: material share of response
  min: null
  max: null
  unit: null
  note: late-phase behaviour is material-driven, so set the profile for touch-down
    and the filament choice (TPU95A vs PETG) for holding load
references:
- doi: 10.3390/app16052378
  arxiv: null
  title: Effects of Canine Paw Pad Morphology on Nonlinear Mechanical Behavior and
    Cushioning Performance
  year: 2026
  resolved: true
tags:
- conform
- grasp
confidence: 0.85
status: verified
restricted: false
notes: 'Abstract-only hit: no text_file in this seed''s results, so the two comparison
  models, the morphological data and the impact speeds are all unknown to me and every
  dimension above except the 0.99 fit is a printed proposal. bio_scale_mm is my assumption
  for a canine digital pad, not a reported number. Overlap: same tip family as pad_plain,
  and it is the macro-shape sibling of the honeycomb card in this seed; it says nothing
  about texture, so it does not overlap pad_scales. Printability argument: a flared
  one-piece pad is a plain pad-down print with no thin walls and no overhang beyond
  the 50-degree limit in grammar/bricks/pad_plain.yaml. Useful for the conforming-pads
  class because it makes the nonlinearity geometric, i.e. tunable by shape alone in
  a single material and single print.'
provenance:
  query: mammal foot pad structure cushioning
  seed: s053
  source: openalex
  worker: s053
  batch: 1
---

# Dog pad flared height profile

Organism: Canis lupus familiaris (domestic dog).

Structure. In cross-section the digital pad is an irregular wedge whose cross-sectional area grows in step with pad height, a near-linear gradient (R2 = 0.99) rather than a prism of constant section. Equal volume and equal height are not enough to reproduce its behaviour: the same group built equal-volume, equal-height comparison models of different shape and they responded differently.

Function. It cushions the paw as the animal lands, holding the peak normal ground reaction force low and steady across a range of impact speeds. The shape does most of the work early in compression, so the pad is compliant at touch-down and still load-bearing at the end of the stroke.

Mechanism. Because the section widens with height, compressing the pad has to move material into a progressively larger free surface, so early stiffness comes from geometry rather than from rubber elasticity alone. Static finite-element comparison attributed the morphological effect mainly to the early deformation phase and the viscoelastic material effect mainly to later load-bearing capacity. Under dynamic impact the shaped pad gave a more stable force history with no instantaneous spike at first contact and a lower peak normal ground reaction force than the equal-volume prisms at the same impact speeds.

Scale: organism 20 to 50 mm; proposed brick 12 to 30 mm.

References:
- Effects of Canine Paw Pad Morphology on Nonlinear Mechanical Behavior and Cushioning Performance (2026), doi:10.3390/app16052378

Notes. Abstract-only hit: no text_file in this seed's results, so the two comparison models, the morphological data and the impact speeds are all unknown to me and every dimension above except the 0.99 fit is a printed proposal. bio_scale_mm is my assumption for a canine digital pad, not a reported number. Overlap: same tip family as pad_plain, and it is the macro-shape sibling of the honeycomb card in this seed; it says nothing about texture, so it does not overlap pad_scales. Printability argument: a flared one-piece pad is a plain pad-down print with no thin walls and no overhang beyond the 50-degree limit in grammar/bricks/pad_plain.yaml. Useful for the conforming-pads class because it makes the nonlinearity geometric, i.e. tunable by shape alone in a single material and single print.
