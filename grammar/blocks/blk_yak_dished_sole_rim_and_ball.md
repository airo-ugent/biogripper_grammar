---
id: blk_yak_dished_sole_rim_and_ball
name: Yak dished sole rim and ball
organism: Bos grunniens (domestic yak)
structure: 'The bearing surface of the yak sole is not flat: its outer edge stands
  higher than its middle, so the sole is a shallow dish bounded by a rim, and the
  soft tissue between the digits (a finger pillow) merges into a rounded hoof ball
  toward the front of the foot. The skeletal and muscular arrangement below puts the
  tip of the foot down first.'
function: The rim raises the maximum static friction and fixes the foot on soil and
  rock, which is how a large animal stays steady on loose ground; the pillow-and-ball
  tissue takes the impact load when the foot lands.
mechanism: Loading starts at the raised tip and ramps in through the soft ball before
  the rim engages, and in the bionic foot model tip-first contact gave the best buffering.
  Once loaded, the high outer edge confines the deformable middle, so the pad bulges
  inward and the rim shears into granular substrate rather than sliding over it; the
  curved sole gave a larger maximum static friction than a conventional foot at the
  same normal pressure. In the simulated bionic design the finger-pillow-to-hoof-ball
  structure was the parameter with the greatest effect on cushioning, ahead of the
  sole curve.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: rim height above pad centre
  min: 0.5
  max: 3
  unit: mm
  note: printed proposal; the high-edge/low-middle profile is reported only qualitatively
- name: dish depth to diameter ratio
  min: 0.02
  max: 0.12
  unit: ratio
  note: printed proposal for the concave bearing face
- name: tip ball radius
  min: 3
  max: 12
  unit: mm
  note: printed proposal; the most influential cushioning parameter in the bionic
    design
- name: pad face tip-first tilt
  min: 3
  max: 15
  unit: deg
  note: inclination that makes the tip touch before the heel, the best-buffering case
    reported
- name: maximum static friction gain
  min: null
  max: null
  unit: ratio
  note: abstract says only 'larger than the traditional foot'; measure on a drag coupon
- name: substrate pair
  min: null
  max: null
  unit: null
  note: soil and rock surfaces were simulated; the curved shape performed better on
    soil
references:
- doi: 10.3390/biomimetics9050260
  arxiv: null
  title: Design of Bionic Foot Inspired by the Anti-Slip Cushioning Mechanism of Yak
    Feet
  year: 2024
  resolved: true
tags:
- conform
- adhere
confidence: 0.75
status: verified
restricted: false
notes: 'Abstract-only hit (no text_file), so all six geometry values above are my
  printed proposals and none are the source''s; the only content I took from it is
  qualitative (high edge/low middle, tip-first contact, pillow-ball dominating cushioning)
  plus the fact that it is Solidworks 2022 and Abaqus 2023 simulation with no fabrication
  reported, hence both evidence lists are empty. bio_scale_mm is my assumption for
  a yak claw, not a reported number. Overlap: this is the only card in the seed that
  adds directional friction plus a squeegee-like rim, so it partly overlaps pad_scales
  (snake ventral scales, anisotropic friction) - keep it if the rim earns its place,
  otherwise merge as a pad_plain variant. Relevance to the task set: a rimmed pad
  keeps a held cloth edge engaged on a concave bowl and a convex pipe and sheds liquid
  outward (S2, S3). It is also a leg-up on the robot-foot literature that a competing
  seed may return.'
provenance:
  query: mammal foot pad structure cushioning
  seed: s053
  source: openalex
  worker: s053
  batch: 1
---

# Yak dished sole rim and ball

Organism: Bos grunniens (domestic yak).

Structure. The bearing surface of the yak sole is not flat: its outer edge stands higher than its middle, so the sole is a shallow dish bounded by a rim, and the soft tissue between the digits (a finger pillow) merges into a rounded hoof ball toward the front of the foot. The skeletal and muscular arrangement below puts the tip of the foot down first.

Function. The rim raises the maximum static friction and fixes the foot on soil and rock, which is how a large animal stays steady on loose ground; the pillow-and-ball tissue takes the impact load when the foot lands.

Mechanism. Loading starts at the raised tip and ramps in through the soft ball before the rim engages, and in the bionic foot model tip-first contact gave the best buffering. Once loaded, the high outer edge confines the deformable middle, so the pad bulges inward and the rim shears into granular substrate rather than sliding over it; the curved sole gave a larger maximum static friction than a conventional foot at the same normal pressure. In the simulated bionic design the finger-pillow-to-hoof-ball structure was the parameter with the greatest effect on cushioning, ahead of the sole curve.

Scale: organism 40 to 90 mm; proposed brick 15 to 40 mm.

References:
- Design of Bionic Foot Inspired by the Anti-Slip Cushioning Mechanism of Yak Feet (2024), doi:10.3390/biomimetics9050260

Notes. Abstract-only hit (no text_file), so all six geometry values above are my printed proposals and none are the source's; the only content I took from it is qualitative (high edge/low middle, tip-first contact, pillow-ball dominating cushioning) plus the fact that it is Solidworks 2022 and Abaqus 2023 simulation with no fabrication reported, hence both evidence lists are empty. bio_scale_mm is my assumption for a yak claw, not a reported number. Overlap: this is the only card in the seed that adds directional friction plus a squeegee-like rim, so it partly overlaps pad_scales (snake ventral scales, anisotropic friction) - keep it if the rim earns its place, otherwise merge as a pad_plain variant. Relevance to the task set: a rimmed pad keeps a held cloth edge engaged on a concave bowl and a convex pipe and sheds liquid outward (S2, S3). It is also a leg-up on the robot-foot literature that a competing seed may return.
