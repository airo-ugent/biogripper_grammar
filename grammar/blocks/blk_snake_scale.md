---
id: blk_snake_scale
name: Snake ventral scales (anisotropic friction)
organism: Serpentes (snakes)
structure: Overlapping belly scales with rear-facing free edges, tilted relative to
  the skin.
function: Friction that is higher against the scale direction than along it, which
  snakes use to push off the ground.
mechanism: Tilted scale edges catch on surface asperities when dragged backward and
  slide over them forward; the friction ratio depends on direction.
bio_scale_mm:
- 1.0
- 30.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: length_mm
  min: 8.0
  max: 30.0
  unit: mm
  note: pad length
- name: scale_pitch_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: null
references:
- doi: 10.1073/pnas.0812533106
  arxiv: null
  title: The mechanics of slithering locomotion
  year: 2009
  resolved: true
tags:
- adhere
- scrape
- wipe
- conform
confidence: 0.55
status: promoted
restricted: false
notes: 'Cited by brick pad_scales. No FDM snake-skin pad found yet (the prior-art
  scout lists a multi-material printed skin without a DOI). Mechanical argument: a
  sawtooth of 1 to 4 mm pitch printed pad-down in TPU 95A gives tilted edges at 0.4
  mm nozzle resolution; friction anisotropy needs a coupon test.'
provenance:
  query: snake ventral scales anisotropic friction
  seed: s000
  source: curator
  worker: curator
  batch: 0
---

# Snake ventral scales (anisotropic friction)

Organism: Serpentes (snakes).

Structure. Overlapping belly scales with rear-facing free edges, tilted relative to the skin.

Function. Friction that is higher against the scale direction than along it, which snakes use to push off the ground.

Mechanism. Tilted scale edges catch on surface asperities when dragged backward and slide over them forward; the friction ratio depends on direction.

Scale: organism 1 to 30 mm; proposed brick 8 to 30 mm.

References:
- The mechanics of slithering locomotion (2009), doi:10.1073/pnas.0812533106

Notes. Cited by brick pad_scales. No FDM snake-skin pad found yet (the prior-art scout lists a multi-material printed skin without a DOI). Mechanical argument: a sawtooth of 1 to 4 mm pitch printed pad-down in TPU 95A gives tilted edges at 0.4 mm nozzle resolution; friction anisotropy needs a coupon test.
