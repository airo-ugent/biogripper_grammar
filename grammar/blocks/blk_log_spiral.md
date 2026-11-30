---
id: blk_log_spiral
name: Logarithmic-spiral tapered appendage
organism: Octopoda arms and Elephantidae trunks
structure: A tapering chain whose segment size shrinks by a constant ratio from base
  to tip, so its curled shape is a logarithmic spiral.
function: Wrapping objects across a wide size range with one design rule, from the
  tip inward.
mechanism: Constant-ratio taper makes each segment a scaled copy of the previous;
  two or three cables curl the chain, the thin tip wraps small objects and the base
  larger ones.
bio_scale_mm:
- 50.0
- 2000.0
print_scale_mm:
- 30.0
- 150.0
fdm_evidence:
- 'SpiRobs (Wang et al. 2023): robots printed on a Bambu Lab X1 Carbon in eTPU-95A
  filament, cm-scale and a long arm printed in four parts with dovetail connectors'
- 'Hansen et al. 2026: tendon-actuated continuum robots with a 3D-printed tapered
  TPU backbone'
- Nijs P1 (2026) used the SpiRobs finger model in TPU on a Bambu P1S (thesis p. 47)
other_print_evidence:
- 'SpiRobs: a miniature version in resin by stereolithography (BMF S130)'
actuation:
- tendon
parameters:
- name: pitch_mm
  min: 3.0
  max: 16.0
  unit: mm
  note: null
- name: ratio
  min: 0.8
  max: 0.95
  unit: null
  note: segment-to-segment scale factor; the taper brick allows 0.80 to 1.0
- name: start_mm
  min: 6.0
  max: 25.0
  unit: mm
  note: base segment size
- name: count
  min: 4
  max: 14
  unit: null
  note: segment count
references:
- doi: null
  arxiv: '2303.09861'
  title: 'SpiRobs: Logarithmic Spiral-shaped Robots for Versatile Grasping Across
    Scales'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2603.19124'
  title: 'Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design,
    Fabrication, and Modeling'
  year: 2026
  resolved: true
tags:
- wrap
- grasp
- reach
- conform
confidence: 0.85
status: promoted
restricted: false
notes: Cited by bricks log_spiral and taper. The SpiRobs MakerWorld model is third-party
  (Standard Digital File License) and is not in the repo; the brick is our own template.
provenance:
  query: logarithmic spiral robot octopus arm elephant trunk tapered tendon
  seed: s000
  source: curator
  worker: curator
  batch: 0
---

# Logarithmic-spiral tapered appendage

Organism: Octopoda arms and Elephantidae trunks.

Structure. A tapering chain whose segment size shrinks by a constant ratio from base to tip, so its curled shape is a logarithmic spiral.

Function. Wrapping objects across a wide size range with one design rule, from the tip inward.

Mechanism. Constant-ratio taper makes each segment a scaled copy of the previous; two or three cables curl the chain, the thin tip wraps small objects and the base larger ones.

Scale: organism 50 to 2000 mm; proposed brick 30 to 150 mm.

FDM evidence:
- SpiRobs (Wang et al. 2023): robots printed on a Bambu Lab X1 Carbon in eTPU-95A filament, cm-scale and a long arm printed in four parts with dovetail connectors
- Hansen et al. 2026: tendon-actuated continuum robots with a 3D-printed tapered TPU backbone
- Nijs P1 (2026) used the SpiRobs finger model in TPU on a Bambu P1S (thesis p. 47)

Other print evidence (not FDM):
- SpiRobs: a miniature version in resin by stereolithography (BMF S130)

References:
- SpiRobs: Logarithmic Spiral-shaped Robots for Versatile Grasping Across Scales (2023), arXiv:2303.09861
- Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design, Fabrication, and Modeling (2026), arXiv:2603.19124

Notes. Cited by bricks log_spiral and taper. The SpiRobs MakerWorld model is third-party (Standard Digital File License) and is not in the repo; the brick is our own template.
