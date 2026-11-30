---
id: blk_chiton_girdle_margin_compliance_gradient
name: Chiton girdle margin compliance-gradient skirt
organism: Rhyssoplax canariensis (chiton, Chitonidae), distal (free) margin of the
  scaled girdle
structure: 'The outer half of the same armour band, graded rather than uniform: the
  dorsal scales shrink in size from the proximal to the distal margin and the non-mineralised
  fibrous layer underneath thins from ca. 200 um at the body side to ca. 10 um at
  the free edge. The result is one continuous trilayer strip whose mineral faces and
  soft core all get thinner toward the lip.'
function: The thin, free lip is what lets the girdle wrinkle into inhalant and exhalent
  channels and drape and seal against rock to reduce desiccation at low tide, while
  the thicker proximal band keeps carrying protection over the body wall.
mechanism: Because stiffness falls outward as a thickness gradient in a single continuous
  sheet, imposed curvature concentrates at the lip and the proximal band stays comparatively
  flat and armoured. It is a graded living hinge made of wall thickness and tile size,
  not of a crease, so it can drape over a convex edge without any joint line. In a
  print the same gradient comes from tapering wall count, infill density and lip thickness
  along one axis.
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: band_back_t_mm
  min: 3
  max: 6
  unit: mm
  note: proposed root of the gradient; biological proximal fibrous layer ca. 200 um
    plus mineral scales
- name: lip_t_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: proposed free edge; anything below ca. 0.8 mm is a filament printability floor
    for TPU
- name: thickness_taper_ratio
  min: 0.05
  max: 0.3
  unit: null
  note: lip t / root t; biological fibrous layer ratio is ca. 10/200 = 0.05
- name: band_width_mm
  min: 8
  max: 25
  unit: mm
  note: proposed radial skirt width; source gives no girdle width, only that the band
    skirts a ca. 20 mm body
- name: tile_pitch_proximal_mm
  min: 2
  max: 4
  unit: mm
  note: proposed; biological scales are largest and most imbricated proximally (100-500
    um)
- name: tile_pitch_distal_mm
  min: 1
  max: 2
  unit: mm
  note: proposed; biological scales decrease in size toward the distal margin
- name: wrinkle_pitch_mm
  min: 3
  max: 8
  unit: mm
  note: proposed ridge spacing if the lip is meant to lift into channels; the source
    reports no channel width, depth or pitch
references:
- doi: 10.1038/s41467-019-13215-0
  arxiv: null
  title: Bioinspired design of flexible armor based on chiton scales
  year: 2019
  resolved: true
tags:
- conform
- wipe
- reach
- clean
confidence: 0.72
status: merged
restricted: false
notes: 'Overlaps pad_core (its ''auxetic rib conforming contact liner'', ''tpu auxetic
  rib conformal liner'' and graded lattice backings) on the conforming-liner job,
  but here the compliance gradient is made by layer THICKNESS and tile size, not by
  cell geometry - a cheaper print and a different template axis. Weak overlap with
  tip_corner_scraper: that brick''s compliant bowl rim does the same inside-corner
  drape, but the chiton lip carries no rigid edge, no wedge angle and no scraping
  function, so report it as a rim-shape analogy only, not a scraping mechanism. What
  the structure does mechanically: localise bending by thinning a continuous armoured
  sheet so the free edge conforms and wrinkles. What it does not do: it does not fold
  on a hinge line, does not lock or stiffen on demand, does not produce a force plateau,
  and has no directional friction of its own. All measured values in the source for
  this region: fibrous layer ca. 200 um (body side) decreasing to ca. 10 um (distal
  margin), measured in circumferential cross-section; dorsal scales ca. 100-500 um
  and decreasing proximal to distal; inter-scale spacing ca. 5 um; body ca. 20 mm;
  scale reduced modulus 79.7 +/- 4.6 GPa and hardness 3.8 +/- 0.6 GPa (n=96); constituent
  fibres of the middle layer several hundred nm in diameter with band-like striations.
  No wrinkle pitch, channel dimension, bend angle or force is reported. No printed
  version of the graded margin is described in the fetched text, so both evidence
  lists are empty. Print scale chosen as a skirt 20-50 mm long and 8-25 mm wide for
  a fingertip front edge, because the whole point of the gradient is a lip thin enough
  to drape yet thick enough to print in one pass.'
provenance:
  query: tessellated armour flexibility scales conform
  seed: a09
  source: s2
  worker: a09
  batch: 5
---

# Chiton girdle margin compliance-gradient skirt

Organism: Rhyssoplax canariensis (chiton, Chitonidae), distal (free) margin of the scaled girdle.

Structure. The outer half of the same armour band, graded rather than uniform: the dorsal scales shrink in size from the proximal to the distal margin and the non-mineralised fibrous layer underneath thins from ca. 200 um at the body side to ca. 10 um at the free edge. The result is one continuous trilayer strip whose mineral faces and soft core all get thinner toward the lip.

Function. The thin, free lip is what lets the girdle wrinkle into inhalant and exhalent channels and drape and seal against rock to reduce desiccation at low tide, while the thicker proximal band keeps carrying protection over the body wall.

Mechanism. Because stiffness falls outward as a thickness gradient in a single continuous sheet, imposed curvature concentrates at the lip and the proximal band stays comparatively flat and armoured. It is a graded living hinge made of wall thickness and tile size, not of a crease, so it can drape over a convex edge without any joint line. In a print the same gradient comes from tapering wall count, infill density and lip thickness along one axis.

Scale: organism 2 to 20 mm; proposed brick 20 to 50 mm.

References:
- Bioinspired design of flexible armor based on chiton scales (2019), doi:10.1038/s41467-019-13215-0

Notes. Overlaps pad_core (its 'auxetic rib conforming contact liner', 'tpu auxetic rib conformal liner' and graded lattice backings) on the conforming-liner job, but here the compliance gradient is made by layer THICKNESS and tile size, not by cell geometry - a cheaper print and a different template axis. Weak overlap with tip_corner_scraper: that brick's compliant bowl rim does the same inside-corner drape, but the chiton lip carries no rigid edge, no wedge angle and no scraping function, so report it as a rim-shape analogy only, not a scraping mechanism. What the structure does mechanically: localise bending by thinning a continuous armoured sheet so the free edge conforms and wrinkles. What it does not do: it does not fold on a hinge line, does not lock or stiffen on demand, does not produce a force plateau, and has no directional friction of its own. All measured values in the source for this region: fibrous layer ca. 200 um (body side) decreasing to ca. 10 um (distal margin), measured in circumferential cross-section; dorsal scales ca. 100-500 um and decreasing proximal to distal; inter-scale spacing ca. 5 um; body ca. 20 mm; scale reduced modulus 79.7 +/- 4.6 GPa and hardness 3.8 +/- 0.6 GPa (n=96); constituent fibres of the middle layer several hundred nm in diameter with band-like striations. No wrinkle pitch, channel dimension, bend angle or force is reported. No printed version of the graded margin is described in the fetched text, so both evidence lists are empty. Print scale chosen as a skirt 20-50 mm long and 8-25 mm wide for a fingertip front edge, because the whole point of the gradient is a lip thin enough to drape yet thick enough to print in one pass.
