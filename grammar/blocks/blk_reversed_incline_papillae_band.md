---
id: blk_reversed_incline_papillae_band
name: Reversed-incline papillae band
organism: Rattus norvegicus (Wistar rat)
structure: Filiform papillae cover the dorsal tongue with a height gradient (shortest
  at the apex, tallest on the anterior body) and a density gradient (densest on the
  posterior body, sparsest on the lingual protuberance), and on that protuberance
  they lean the other way, postero-anteriorly, opposite to every other region. Each
  papilla also has a histologically different anterior and posterior face.
function: It reverses locally which direction the tongue surface slides freely, so
  material being worked between the tongue and the palate is held on one stroke and
  released on the other, during mastication and grooming.
mechanism: 'The asymmetric bristle is a ratchet tooth: the sloped face passes an object
  over it, the steep back face catches it. Where a whole patch is inclined the opposite
  way the easy direction of the ratchet flips, so one surface carries two friction
  bands with opposite signs and a low-density band between them. A printed tile can
  reproduce this by changing the sign of the bristle lean across a band boundary in
  one part.'
bio_scale_mm:
- 2.0
- 25.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: band_length_mm
  min: 6
  max: 20
  unit: mm
  note: extent of the reversed zone; protuberance size not given in the abstract
- name: bristle_incline_deg
  min: 15
  max: 45
  unit: deg
  note: sign flips across the band boundary
- name: bristle_height_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; rat heights are reported only relatively (tallest on anterior body,
    shortest at apex)
- name: pitch_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: sparsest inside the reversed band (highest pitch), densest on the posterior
    body
- name: face_asymmetry_ratio
  min: 1.2
  max: 3
  unit: ratio
  note: proposed steep-back to slope-front width ratio; the two faces differ histologically
    in the rat
- name: band_count
  min: 1
  max: 2
  unit: count
  note: one or two sign reversals across a 15 to 45 mm tile
references:
- doi: 10.3390/biology11060920
  arxiv: null
  title: Morphometric Features and Microanatomy of the Lingual Filiform Papillae in
    the Wistar Rat
  year: 2022
  resolved: true
tags:
- scrape
- wipe
- brush
- lock
- capture
- clean
confidence: 0.75
status: verified
restricted: false
notes: 'Extends blk_snake_scale / pad_scales from one anisotropic direction to two
  opposite directions on the same pad, which is what a wipe-and-return stroke over
  a curved surface actually needs; overlap stated as instructed. The bio scale 2 to
  25 mm is inferred for the protuberance patch (the abstract reports gradients, not
  field sizes), and the print scale is my proposal. Note a real conflict inside this
  seed: the rat''s densest filiform zone is the posterior body, the rabbit''s is the
  anterior part, so density direction is species/diet-specific and a template must
  sweep spacing as its own knob rather than copy one animal.'
provenance:
  query: cattle tongue papillae prehension
  seed: s072
  source: openalex
  worker: s072
  batch: 1
---

# Reversed-incline papillae band

Organism: Rattus norvegicus (Wistar rat).

Structure. Filiform papillae cover the dorsal tongue with a height gradient (shortest at the apex, tallest on the anterior body) and a density gradient (densest on the posterior body, sparsest on the lingual protuberance), and on that protuberance they lean the other way, postero-anteriorly, opposite to every other region. Each papilla also has a histologically different anterior and posterior face.

Function. It reverses locally which direction the tongue surface slides freely, so material being worked between the tongue and the palate is held on one stroke and released on the other, during mastication and grooming.

Mechanism. The asymmetric bristle is a ratchet tooth: the sloped face passes an object over it, the steep back face catches it. Where a whole patch is inclined the opposite way the easy direction of the ratchet flips, so one surface carries two friction bands with opposite signs and a low-density band between them. A printed tile can reproduce this by changing the sign of the bristle lean across a band boundary in one part.

Scale: organism 2 to 25 mm; proposed brick 15 to 45 mm.

References:
- Morphometric Features and Microanatomy of the Lingual Filiform Papillae in the Wistar Rat (2022), doi:10.3390/biology11060920

Notes. Extends blk_snake_scale / pad_scales from one anisotropic direction to two opposite directions on the same pad, which is what a wipe-and-return stroke over a curved surface actually needs; overlap stated as instructed. The bio scale 2 to 25 mm is inferred for the protuberance patch (the abstract reports gradients, not field sizes), and the print scale is my proposal. Note a real conflict inside this seed: the rat's densest filiform zone is the posterior body, the rabbit's is the anterior part, so density direction is species/diet-specific and a template must sweep spacing as its own knob rather than copy one animal.
