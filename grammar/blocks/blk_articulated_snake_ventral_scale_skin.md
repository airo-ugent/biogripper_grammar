---
id: blk_articulated_snake_ventral_scale_skin
name: Articulated snake ventral-scale skin
organism: Serpentes (snake), ventral (gastrial) scales of the belly skin
structure: 'Backward-facing, overlapping keratinous scales set wide on the belly,
  each hinged in the skin so its free edge can lift. The robotic version is an articulated
  pseudo-skin: separate angled scale elements carried on a modular backing so individual
  scales can be removed and replaced.'
function: Gives the snake's skin frictional anisotropy, so muscular waves push the
  body forward without the body slipping backward, and lets the same skin grip bark,
  grass and rough ground during lateral undulation, concertina and climbing.
mechanism: 'Each scale is a compliant cantilever set at an angle of attack: loaded
  in the backward direction it stands up and engages the asperities of the surface,
  loaded forward it lays flat, so friction depends on sliding direction. Sweeping
  the angle changes forward, backward and lateral friction differently, and the resulting
  frictional ratios were tested against locomotion speed on four surfaces.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: scale_angle_of_attack_deg
  min: 15
  max: 45
  unit: deg
  note: tested values 15, 25, 35, 45 in the source
- name: surface_type
  min: null
  max: null
  unit: list
  note: grass, bark, smooth surface, carpet; each measured separately
- name: scale_pitch_mm
  min: null
  max: null
  unit: mm
  note: not reported in the abstract; propose 3-6 mm so several scales span a 30 mm
    pad face
- name: scale_protrusion_mm
  min: null
  max: null
  unit: mm
  note: not reported; must exceed the surface asperity depth to engage carpet and
    bark
- name: scale_thickness_mm
  min: null
  max: null
  unit: mm
  note: not reported; cantilever stiffness sets how far the flap lifts under load
- name: modularity
  min: 1
  max: 1
  unit: count
  note: scales are removable and replaceable, one articulated element per scale
references:
- doi: null
  arxiv: '2603.03735'
  title: Characterization and Correlation of Robotic Snake Scale Friction and Locomotion
    Speed
  year: 2026
  resolved: true
tags:
- grasp
- conform
- scrape
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps pad_scales (snake ventral scales, anisotropic friction). Adds what
  that brick lacks: an explicit angle-of-attack sweep (15/25/35/45 deg), lateral as
  well as forward/backward friction, and a replaceable-scale modular mount. No numeric
  friction coefficients, forces or scale dimensions appear in the abstract (no full
  text available for this hit), so nothing is quoted as a measured value; the paper''s
  own conclusion is that frictional ratios alone did not predict locomotion speed,
  so treat the ratio as a design knob, not a predictor. fdm_evidence is empty because
  the abstract never names a printing process, though the pseudo-skin is described
  as easy to construct. bio_scale_mm is my order-of-magnitude estimate for a scale-bearing
  belly segment of a medium snake (the source reports no anatomical size); print_scale_mm
  30-60 mm is a fingertip pad face on a cobot jaw, chosen so 5-15 angled elements
  span the contact patch. Print as TPU 95A flaps on a PETG pad body.'
provenance:
  query: snake robot skin
  seed: c013
  source: arxiv
  worker: c013
  batch: 4
---

# Articulated snake ventral-scale skin

Organism: Serpentes (snake), ventral (gastrial) scales of the belly skin.

Structure. Backward-facing, overlapping keratinous scales set wide on the belly, each hinged in the skin so its free edge can lift. The robotic version is an articulated pseudo-skin: separate angled scale elements carried on a modular backing so individual scales can be removed and replaced.

Function. Gives the snake's skin frictional anisotropy, so muscular waves push the body forward without the body slipping backward, and lets the same skin grip bark, grass and rough ground during lateral undulation, concertina and climbing.

Mechanism. Each scale is a compliant cantilever set at an angle of attack: loaded in the backward direction it stands up and engages the asperities of the surface, loaded forward it lays flat, so friction depends on sliding direction. Sweeping the angle changes forward, backward and lateral friction differently, and the resulting frictional ratios were tested against locomotion speed on four surfaces.

Scale: organism 10 to 60 mm; proposed brick 30 to 60 mm.

References:
- Characterization and Correlation of Robotic Snake Scale Friction and Locomotion Speed (2026), arXiv:2603.03735

Notes. Overlaps pad_scales (snake ventral scales, anisotropic friction). Adds what that brick lacks: an explicit angle-of-attack sweep (15/25/35/45 deg), lateral as well as forward/backward friction, and a replaceable-scale modular mount. No numeric friction coefficients, forces or scale dimensions appear in the abstract (no full text available for this hit), so nothing is quoted as a measured value; the paper's own conclusion is that frictional ratios alone did not predict locomotion speed, so treat the ratio as a design knob, not a predictor. fdm_evidence is empty because the abstract never names a printing process, though the pseudo-skin is described as easy to construct. bio_scale_mm is my order-of-magnitude estimate for a scale-bearing belly segment of a medium snake (the source reports no anatomical size); print_scale_mm 30-60 mm is a fingertip pad face on a cobot jaw, chosen so 5-15 angled elements span the contact patch. Print as TPU 95A flaps on a PETG pad body.
