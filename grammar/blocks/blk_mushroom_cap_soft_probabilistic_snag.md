---
id: blk_mushroom_cap_soft_probabilistic_snag
name: Mushroom-cap soft probabilistic snag array
organism: Basidiomycota fruiting body (cap on stem) used as a shape analogue
structure: A compliant pad studded with an ordered array of small stems that end in
  a wider hemispherical cap, so the element overhangs its own neck and has no sharp
  tip. Cast pads were 25 x 25 mm carrying 114, 361 or 441 elements at 2.3, 1.3 and
  1.1 mm pitch, with a neck cross-section of 152 um2.
function: Grips a textile or other fibrous substrate by snagging loose loops, then
  releases without leaving visible damage on either the element or the substrate,
  which a hook that pierces fibres cannot promise. The array is reusable because the
  elements do not break during detachment.
mechanism: Under a normal preload the fabric bulges between elements and threads over
  the caps; pull-off then loads many elements at once, each detaching at a random
  stretch, so force rises with a strain-stiffening power law set by the fabric (exponent
  1 to 32) and falls as surviving elements shed load onto neighbours in fibre-bundle
  fashion. Raising element density raises total force but lowers the strength of each
  element, and peak stress saturates once every reachable loop is engaged, so density
  is a tuning knob rather than a maximise-and-forget variable. Detachment ran continuously
  past the peak under strain control and repeated over five cycles with no element
  fracture.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- mushroom-studded silicone (PDMS) fastener arrays cast from a 3D-printed positive
  master, with an intermediate perfluorosilane-coated silicone negative peeled off
  it; the master's printing process is not stated in the text read - Sharma 2021 samples
  as recapitulated by Filippov 2024
actuation:
- passive
- host_jaw
parameters:
- name: pad side length
  min: 25
  max: 80
  unit: mm
  note: 25 x 25 mm in the source; upper end is a full fingertip or finger-belly pad
- name: inter-element distance
  min: 1.1
  max: 2.3
  unit: mm
  note: the three pitches actually used, at constant element geometry
- name: elements per pad
  min: 114
  max: 441
  unit: count
  note: per 625 mm2; more elements gave more total force but less force per element
- name: element neck cross-section
  min: 152
  max: 152
  unit: um2
  note: single measured value (about 14 um equivalent diameter), orders of magnitude
    below FDM, so it cannot be printed directly
- name: printed cap neck diameter
  min: 0.8
  max: 3
  unit: mm
  note: 'proposal, not from the source: the FDM-realisable scaling of the same cap-on-stem
    proportion, which a 0.4 mm nozzle can resolve with a bridged cap'
- name: compliant material modulus
  min: 1.8
  max: 20
  unit: MPa
  note: PDMS at about 1.8 MPa, fitted non-linear stiffness A of 6.4-20 MPa; TPU 95A
    is considerably stiffer, so the margin that lets the fabric release before either
    part is damaged must be re-measured on a printed coupon
- name: strain-stiffening exponent alpha
  min: 1
  max: 32
  unit: dimensionless
  note: sigma scales as A*eps^alpha; it is a property of the counter-surface fabric
    network, not of the pad, so a template cannot set it but must tolerate it
- name: engagement strain at peak strength
  min: 0.9
  max: 1.2
  unit: dimensionless (gap / 10 mm)
  note: detachments peaked at near-unity stretch of the retraction stroke; preload
    beyond saturation adds nothing
references:
- doi: 10.1116/6.0000634
  arxiv: null
  title: 'Hooked on mushrooms: Preparation and mechanics of a bioinspired soft probabilistic
    fastener'
  year: 2021
  resolved: true
- doi: 10.3389/fphy.2024.1412352
  arxiv: null
  title: Fibre bundle models as a framework for the detachment dynamics of soft probabilistic
    fasteners
  year: 2024
  resolved: true
- doi: 10.1111/nph.17396
  arxiv: null
  title: Functional morphology of plants - a key to biomimetic applications
  year: 2021
  resolved: true
tags:
- adhere
- conform
- capture
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'The non-destructive route to a snag pad: it holds a microfibre cloth or mesh
  sleeve without piercing it, which is exactly where the burdock hook fails for media
  handling (picking a flat and a crumpled cloth). Overlaps the batch''s own adhesion
  seed s127 (mushroom-shaped microstructures adhesion) - rank together, do not promote
  twice. Caveats: (a) the biology is a shape analogy that the source states outright,
  and neither paper reports a fungal fruiting-body size, so bio_scale_mm is a generic
  sporocarp scale of mine rather than a measured functional unit - a curator may prefer
  to fold this card into the pestle-loop card as one head-on-stem family with two
  stiffness regimes; (b) the elements are far below FDM resolution, so a printed brick
  reproduces the mechanism only after a 1.5-2 order scale-up, which changes the snag
  target from a textile loop to a cord or mesh; (c) the only printing evidence is
  a master printed by an unstated process plus silicone casting, so other_print_evidence
  is populated and fdm_evidence empty - this mechanism has not been shown in filament.
  The third reference supports form-structure-function transfer as method, not this
  geometry. Cheap acceptance test for a printed coupon: the fit sigma0 = sigma_c *
  (rho*e)^(1/rho) lets per-element strength be read off a single whole-pad pull-off
  curve.'
provenance:
  query: burdock hook velcro attachment mechanics
  seed: s119
  source: openalex
  worker: s119
  batch: 1
---

# Mushroom-cap soft probabilistic snag array

Organism: Basidiomycota fruiting body (cap on stem) used as a shape analogue.

Structure. A compliant pad studded with an ordered array of small stems that end in a wider hemispherical cap, so the element overhangs its own neck and has no sharp tip. Cast pads were 25 x 25 mm carrying 114, 361 or 441 elements at 2.3, 1.3 and 1.1 mm pitch, with a neck cross-section of 152 um2.

Function. Grips a textile or other fibrous substrate by snagging loose loops, then releases without leaving visible damage on either the element or the substrate, which a hook that pierces fibres cannot promise. The array is reusable because the elements do not break during detachment.

Mechanism. Under a normal preload the fabric bulges between elements and threads over the caps; pull-off then loads many elements at once, each detaching at a random stretch, so force rises with a strain-stiffening power law set by the fabric (exponent 1 to 32) and falls as surviving elements shed load onto neighbours in fibre-bundle fashion. Raising element density raises total force but lowers the strength of each element, and peak stress saturates once every reachable loop is engaged, so density is a tuning knob rather than a maximise-and-forget variable. Detachment ran continuously past the peak under strain control and repeated over five cycles with no element fracture.

Scale: organism 5 to 60 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- mushroom-studded silicone (PDMS) fastener arrays cast from a 3D-printed positive master, with an intermediate perfluorosilane-coated silicone negative peeled off it; the master's printing process is not stated in the text read - Sharma 2021 samples as recapitulated by Filippov 2024

References:
- Hooked on mushrooms: Preparation and mechanics of a bioinspired soft probabilistic fastener (2021), doi:10.1116/6.0000634
- Fibre bundle models as a framework for the detachment dynamics of soft probabilistic fasteners (2024), doi:10.3389/fphy.2024.1412352
- Functional morphology of plants - a key to biomimetic applications (2021), doi:10.1111/nph.17396

Notes. The non-destructive route to a snag pad: it holds a microfibre cloth or mesh sleeve without piercing it, which is exactly where the burdock hook fails for media handling (picking a flat and a crumpled cloth). Overlaps the batch's own adhesion seed s127 (mushroom-shaped microstructures adhesion) - rank together, do not promote twice. Caveats: (a) the biology is a shape analogy that the source states outright, and neither paper reports a fungal fruiting-body size, so bio_scale_mm is a generic sporocarp scale of mine rather than a measured functional unit - a curator may prefer to fold this card into the pestle-loop card as one head-on-stem family with two stiffness regimes; (b) the elements are far below FDM resolution, so a printed brick reproduces the mechanism only after a 1.5-2 order scale-up, which changes the snag target from a textile loop to a cord or mesh; (c) the only printing evidence is a master printed by an unstated process plus silicone casting, so other_print_evidence is populated and fdm_evidence empty - this mechanism has not been shown in filament. The third reference supports form-structure-function transfer as method, not this geometry. Cheap acceptance test for a printed coupon: the fit sigma0 = sigma_c * (rho*e)^(1/rho) lets per-element strength be read off a single whole-pad pull-off curve.
