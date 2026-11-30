---
id: blk_girdle_margin_wrinkle_fluid_channels
name: Girdle margin wrinkle fluid channels
organism: Chitonina (scaled-girdle chitons, e.g. Rhyssoplax canariensis)
structure: 'The soft margin of a scaled girdle is not a smooth band: between the tile-armoured
  skirt and the free edge it wrinkles locally, and those folds form inhalant and exhalent
  channels for seawater. The same skirt must also seal the body against the rock when
  the animal sits exposed at low tide.'
function: The channels circulate water under and around the clamped animal, and the
  folding margin lets a hard-tiled skirt keep conforming to an uneven surface. It
  is how one continuous skin provides both a seal and a flow path.
mechanism: 'The source only reports the wrinkling, citing earlier work, so the mechanics
  here is my reading: a soft shell whose thickness falls roughly an order of magnitude
  toward the margin, joined to a much stiffer tiled band, buckles into folds when
  the girdle is compressed circumferentially, and the fold amplitude sets the channel
  height. Because the tiles themselves stay rigid, the folds form and close reversibly
  as the animal conforms. The source invokes no valve or sphincter for it.'
bio_scale_mm:
- 3.0
- 20.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: channel width
  min: null
  max: null
  unit: mm
  note: not reported by the source; only the existence of inhalant and exhalent channels
    is stated
- name: channel height
  min: null
  max: null
  unit: mm
  note: not reported
- name: soft margin thickness (biology)
  min: 0.01
  max: 0.2
  unit: mm
  note: fibrous layer thickness range over the girdle, the parameter that drives which
    band buckles first
- name: printed wrinkle wavelength
  min: 3
  max: 12
  unit: mm
  note: proposed; scales with the printed wall thickness in a post-buckling fold
- name: printed channel height
  min: 0.5
  max: 3
  unit: mm
  note: proposed; enough to pass swill yet close under pad load
- name: stiff band to soft band modulus ratio
  min: 5
  max: 50
  unit: ratio
  note: proposed contrast between tiled armour and bare margin; the biological contrast
    is mineral vs collagenous mat
references:
- doi: 10.1038/s41467-019-13215-0
  arxiv: null
  title: Bioinspired design of flexible armor based on chiton scales
  year: 2019
  resolved: true
tags:
- clean
- wipe
- conform
- reach
confidence: 0.3
status: verified
restricted: false
notes: 'Weakest card in the set and the lowest confidence for that reason: the mechanism
  is a one-clause secondary claim in Connors 2019 (their refs 35, 41, 42), with no
  geometry, no measurement and no print. Kept because fluid routing at the contact
  line is directly useful for a wiping brick - swill delivery and debris evacuation
  under a pad edge. Overlap: blk_branching_food_groove_debris_channels (sea dollar
  branching grooves moving debris by ciliary action - different driver), blk_bristle_seal_with_sliding_membrane_wiper,
  blk_constant_force_tapered_waterbomb_panel (post-buckling thin-shell folds as a
  designed feature, the engineering route to the same effect). A curator should treat
  this as a prompt to find the primary wrinkle-channel literature, not as sourced
  geometry.'
provenance:
  query: chiton girdle scales
  seed: b036
  source: openalex
  worker: b036
  batch: 3
---

# Girdle margin wrinkle fluid channels

Organism: Chitonina (scaled-girdle chitons, e.g. Rhyssoplax canariensis).

Structure. The soft margin of a scaled girdle is not a smooth band: between the tile-armoured skirt and the free edge it wrinkles locally, and those folds form inhalant and exhalent channels for seawater. The same skirt must also seal the body against the rock when the animal sits exposed at low tide.

Function. The channels circulate water under and around the clamped animal, and the folding margin lets a hard-tiled skirt keep conforming to an uneven surface. It is how one continuous skin provides both a seal and a flow path.

Mechanism. The source only reports the wrinkling, citing earlier work, so the mechanics here is my reading: a soft shell whose thickness falls roughly an order of magnitude toward the margin, joined to a much stiffer tiled band, buckles into folds when the girdle is compressed circumferentially, and the fold amplitude sets the channel height. Because the tiles themselves stay rigid, the folds form and close reversibly as the animal conforms. The source invokes no valve or sphincter for it.

Scale: organism 3 to 20 mm; proposed brick 15 to 60 mm.

References:
- Bioinspired design of flexible armor based on chiton scales (2019), doi:10.1038/s41467-019-13215-0

Notes. Weakest card in the set and the lowest confidence for that reason: the mechanism is a one-clause secondary claim in Connors 2019 (their refs 35, 41, 42), with no geometry, no measurement and no print. Kept because fluid routing at the contact line is directly useful for a wiping brick - swill delivery and debris evacuation under a pad edge. Overlap: blk_branching_food_groove_debris_channels (sea dollar branching grooves moving debris by ciliary action - different driver), blk_bristle_seal_with_sliding_membrane_wiper, blk_constant_force_tapered_waterbomb_panel (post-buckling thin-shell folds as a designed feature, the engineering route to the same effect). A curator should treat this as a prompt to find the primary wrinkle-channel literature, not as sourced geometry.
