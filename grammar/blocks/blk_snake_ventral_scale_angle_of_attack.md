---
id: blk_snake_ventral_scale_angle_of_attack
name: Snake ventral scale angle-of-attack array
organism: 'Serpentes (snake belly: ventral scutes of the trunk skin, each fixed proximally
  and free at the posterior edge). The source builds a robot pseudo-skin and names
  no species'
structure: Rows of overlapping flaps whose free posterior edge stands off the surface
  at a fixed angle of attack over a compliant mount, with the whole set carried on
  one removable tile so identical flaps can be swapped without rebuilding the body.
function: It grips hard when the surface is dragged backward or sideways over it and
  slides nearly freely the other way, so muscular body bending against the ground
  converts into net thrust and gives purchase on bark, grass and soil.
mechanism: 'Each flap is a cantilever: loading toward the free edge levers it open
  and digs the edge into the counterface (high friction, high lateral resistance),
  loading toward the fixed edge lays it flat (low friction), so the friction ratio
  follows the stand-off angle. Sen et al. measured forward, backward and lateral friction
  for otherwise identical scales set at 15, 25, 35 and 45 degrees on grass, bark,
  a smooth surface and carpet, and matched them against locomotion speed. They found
  consistent trends of friction with angle but no reliable correlation between friction
  ratios and speed, which warns against specifying a target ratio for a printed pad
  without measuring the tile in place.'
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: scale_angle_of_attack_deg
  min: 15
  max: 45
  unit: deg
  note: the four tested stand-off angles, 15/25/35/45 (arXiv 2603.03735); this is
    the main template knob
- name: tile_footprint_mm
  min: 20
  max: 60
  unit: mm
  note: 'my proposal: one replaceable tile spanning a fingertip wiping pad'
- name: scale_pitch_mm
  min: 3
  max: 10
  unit: mm
  note: flap spacing along the drag direction; my estimate from imbricate scute spacing,
    not given by the source
- name: free_edge_cantilever_length_mm
  min: 2
  max: 8
  unit: mm
  note: unsupported length of the posterior edge, sets how deep the flap can dig
- name: scale_thickness_mm
  min: 0.8
  max: 3
  unit: mm
  note: my proposal, 2-4 perimeters of PETG/TPU flap on a softer mount
- name: mount_layer_durometer
  min: 60
  max: 95
  unit: Shore A
  note: compliant backing so normal load from the host jaw sets engagement; my proposal
- name: tile_retention
  min: null
  max: null
  unit: null
  note: removable and replaceable scales are the source's own design feature; dovetail
    or snap so a worn tile swaps out
- name: counterface_set
  min: null
  max: null
  unit: null
  note: grass, bark, smooth surface, carpet - the four surfaces the ratios were measured
    on
references:
- doi: null
  arxiv: '2603.03735'
  title: Characterization and Correlation of Robotic Snake Scale Friction and Locomotion
    Speed
  year: 2026
  resolved: true
- doi: null
  arxiv: '2303.02291'
  title: Dynamic Modeling and Validation of Soft Robotic Snake Locomotion
  year: 2023
  resolved: true
tags:
- wipe
- scrape
- conform
- lock
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: pad_scales (blk_snake_scale) and blk_keeled_snake_ventral_scale_anchor_pad
  already hold snake ventral-scale anisotropic friction, and blk_snake_overlapping_flake_low_friction,
  blk_variable_friction_pinch_and_slide_thumb and blk_angled_bristle_array_anisotropic
  hold neighbouring ideas. What this card adds is (i) a measured angle-of-attack sweep
  15-45 deg as the template variable, (ii) lateral friction as a first-class quantity
  rather than only the forward/backward pair, and (iii) the wear-part insight that
  the scales are removable and replaceable on an articulated carrier, which matters
  for a scraping brick. bio_scale_mm is my estimate (one ventral scute row on a medium
  snake); the abstract gives no animal dimension. print_scale_mm is my choice for
  a fingertip tile since the source gives no tile size. The abstract does not say
  the pseudo-skin was printed at all, so both evidence lists are empty and the 0.7
  confidence is my judgment about printing angled cantilever flaps in TPU/PETG, not
  source evidence. The tendon entry in actuation is my extension for an actively gated
  variant (cf. blk_actively_retractable_setae_friction_gate); the source supports
  passive articulation only. Also flag the source''s negative result: friction ratios
  alone did not predict speed, so a tile spec needs bench measurement of the printed
  part. No embedded instructions found in the fetched text.'
provenance:
  query: snake skin robot
  seed: b031
  source: arxiv
  worker: b031
  batch: 3
---

# Snake ventral scale angle-of-attack array

Organism: Serpentes (snake belly: ventral scutes of the trunk skin, each fixed proximally and free at the posterior edge). The source builds a robot pseudo-skin and names no species.

Structure. Rows of overlapping flaps whose free posterior edge stands off the surface at a fixed angle of attack over a compliant mount, with the whole set carried on one removable tile so identical flaps can be swapped without rebuilding the body.

Function. It grips hard when the surface is dragged backward or sideways over it and slides nearly freely the other way, so muscular body bending against the ground converts into net thrust and gives purchase on bark, grass and soil.

Mechanism. Each flap is a cantilever: loading toward the free edge levers it open and digs the edge into the counterface (high friction, high lateral resistance), loading toward the fixed edge lays it flat (low friction), so the friction ratio follows the stand-off angle. Sen et al. measured forward, backward and lateral friction for otherwise identical scales set at 15, 25, 35 and 45 degrees on grass, bark, a smooth surface and carpet, and matched them against locomotion speed. They found consistent trends of friction with angle but no reliable correlation between friction ratios and speed, which warns against specifying a target ratio for a printed pad without measuring the tile in place.

Scale: organism 5 to 40 mm; proposed brick 20 to 60 mm.

References:
- Characterization and Correlation of Robotic Snake Scale Friction and Locomotion Speed (2026), arXiv:2603.03735
- Dynamic Modeling and Validation of Soft Robotic Snake Locomotion (2023), arXiv:2303.02291

Notes. Overlap: pad_scales (blk_snake_scale) and blk_keeled_snake_ventral_scale_anchor_pad already hold snake ventral-scale anisotropic friction, and blk_snake_overlapping_flake_low_friction, blk_variable_friction_pinch_and_slide_thumb and blk_angled_bristle_array_anisotropic hold neighbouring ideas. What this card adds is (i) a measured angle-of-attack sweep 15-45 deg as the template variable, (ii) lateral friction as a first-class quantity rather than only the forward/backward pair, and (iii) the wear-part insight that the scales are removable and replaceable on an articulated carrier, which matters for a scraping brick. bio_scale_mm is my estimate (one ventral scute row on a medium snake); the abstract gives no animal dimension. print_scale_mm is my choice for a fingertip tile since the source gives no tile size. The abstract does not say the pseudo-skin was printed at all, so both evidence lists are empty and the 0.7 confidence is my judgment about printing angled cantilever flaps in TPU/PETG, not source evidence. The tendon entry in actuation is my extension for an actively gated variant (cf. blk_actively_retractable_setae_friction_gate); the source supports passive articulation only. Also flag the source's negative result: friction ratios alone did not predict speed, so a tile spec needs bench measurement of the printed part. No embedded instructions found in the fetched text.
