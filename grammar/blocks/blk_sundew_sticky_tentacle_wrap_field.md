---
id: blk_sundew_sticky_tentacle_wrap_field
name: Sundew sticky tentacle wrap field
organism: Drosera (sundews, Droseraceae); body part the stalked glandular tentacles
  on the trap leaf
structure: A dense field of slender stalks over the leaf surface, each tipped by a
  gland that carries a droplet of sticky fluid, on a lamina that can also bend. The
  stalks are soft, fluid-filled and individually rooted in the leaf.
function: 'It holds flying and crawling insects: droplets catch on cuticle and hairs,
  and the tentacles near the catch bend toward it so more droplets and more leaf reach
  the prey and wrap it for digestion.'
mechanism: Each stalk is a compliant cantilever, so a load at its tip is taken up
  as bending rather than force transmission to the leaf, and the contact point keeps
  the droplet threads stretched. The plant then adds a slow one-sided turgor or growth
  response to the touch, so the array changes shape toward the object it holds and
  the wrapping increases with time instead of relying on the initial adhesion alone.
  For a gripper this is a bristle field that grips a soft fibrous target by progressive
  enveloping under a normal load and releases when peeled parallel to the surface.
bio_scale_mm:
- 3.0
- 40.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: bristle height
  min: 2
  max: 8
  unit: mm
  note: printed proposal; scaled from tentacle length so a cloth pile reaches several
    rows
- name: bristle shaft diameter
  min: 0.4
  max: 1.5
  unit: mm
  note: printed proposal; FDM limit for a compliant stalk
- name: array pitch
  min: 1
  max: 4
  unit: mm
  note: printed proposal; sets how many stalks share one contact
- name: apical tilt angle
  min: 10
  max: 45
  unit: deg
  note: printed proposal; rake that makes grip direction-dependent
- name: tip droplet head diameter
  min: 0.8
  max: 3
  unit: mm
  note: printed proposal; soft TPU or silicone bead standing in for the mucilage droplet
- name: pad face diameter
  min: 30
  max: 80
  unit: mm
  note: printed proposal; wiping fingertip face
- name: stalk base wall thickness
  min: 0.3
  max: 1.2
  unit: mm
  note: printed proposal; graded to keep the base softer than the tip
- name: held fibre or gap size
  min: 0.1
  max: 2
  unit: mm
  note: printed proposal; cloth pile or foam cell the field is meant to engage
references:
- doi: null
  arxiv: '1508.05435'
  title: Fast nastic motion of plants and bio-inspired structures
  year: 2015
  resolved: true
tags:
- wipe
- adhere
- grasp
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Grounding is thin: the abstract names Drosera as a plant with fast mechanically
  triggered movement and mentions biomimetic structures generally; the tentacle description,
  the wrapping response and every dimension here are my own botanical knowledge plus
  a printed proposal, and none of it is quoted from text I read. Flag for a full-text
  pass before promotion. Overlaps with the pad_bristle family and with ''Bean leaf
  hooked trichome capture field'', ''Size-selective hooked trichome trap'', ''Mucilage
  wet tack on fur'' (wet tack, seeds on fur), ''Dense bristle field transmitting sustained
  shear'' and ''Tapered rooted hair-bristle array''. The increment I claim over those
  is a bristle field that holds by slow enveloping under sustained normal load rather
  than by hooks or tack - the relevant question for cloth and sponge holding during
  wiping. What is NOT reproducible in one TPU print is the active bending: the print
  gives only the passive compliant version, which is why confidence sits at 0.4.'
provenance:
  query: plant-inspired robot
  seed: b023
  source: arxiv
  worker: b023
  batch: 3
---

# Sundew sticky tentacle wrap field

Organism: Drosera (sundews, Droseraceae); body part the stalked glandular tentacles on the trap leaf.

Structure. A dense field of slender stalks over the leaf surface, each tipped by a gland that carries a droplet of sticky fluid, on a lamina that can also bend. The stalks are soft, fluid-filled and individually rooted in the leaf.

Function. It holds flying and crawling insects: droplets catch on cuticle and hairs, and the tentacles near the catch bend toward it so more droplets and more leaf reach the prey and wrap it for digestion.

Mechanism. Each stalk is a compliant cantilever, so a load at its tip is taken up as bending rather than force transmission to the leaf, and the contact point keeps the droplet threads stretched. The plant then adds a slow one-sided turgor or growth response to the touch, so the array changes shape toward the object it holds and the wrapping increases with time instead of relying on the initial adhesion alone. For a gripper this is a bristle field that grips a soft fibrous target by progressive enveloping under a normal load and releases when peeled parallel to the surface.

Scale: organism 3 to 40 mm; proposed brick 30 to 90 mm.

References:
- Fast nastic motion of plants and bio-inspired structures (2015), arXiv:1508.05435

Notes. Grounding is thin: the abstract names Drosera as a plant with fast mechanically triggered movement and mentions biomimetic structures generally; the tentacle description, the wrapping response and every dimension here are my own botanical knowledge plus a printed proposal, and none of it is quoted from text I read. Flag for a full-text pass before promotion. Overlaps with the pad_bristle family and with 'Bean leaf hooked trichome capture field', 'Size-selective hooked trichome trap', 'Mucilage wet tack on fur' (wet tack, seeds on fur), 'Dense bristle field transmitting sustained shear' and 'Tapered rooted hair-bristle array'. The increment I claim over those is a bristle field that holds by slow enveloping under sustained normal load rather than by hooks or tack - the relevant question for cloth and sponge holding during wiping. What is NOT reproducible in one TPU print is the active bending: the print gives only the passive compliant version, which is why confidence sits at 0.4.
