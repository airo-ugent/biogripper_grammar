---
id: blk_bee_labellum_bristled_scoop_tip
name: Bee labellum bristled scoop tip
organism: Apis mellifera (honeybee)
structure: The glossa ends in a flexible, spoon-shaped, hairy flabellum (labellum)
  that is an extension of the glossa and works against four palp segments, on a shaft
  0.0966-0.185 mm in diameter whose own segments are about 23 um long. The whole proboscis
  is assembled only when needed and folds back under the head at rest.
function: It spreads a small wetted dish over a liquid surface to pick up a film and
  then presents that film to the sucking tube for unloading, increasing the area that
  contacts the droplet. At rest it stows compactly out of the way.
mechanism: A shallow compliant dish carries a dense short-hair mat, so liquid is held
  both by wetting of the mat and in the gaps between hairs while the dish localises
  the volume. The four-segment palp hinge lets the scoop unfold from a stowed profile
  and flatten onto the target surface under contact load.
bio_scale_mm:
- 0.2
- 1.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: scoop_width_mm
  min: 20
  max: 40
  unit: mm
  note: bee labellum is sub-millimetre (glossa base diameter 0.185 mm, Edrees 2019);
    scaled to a fingertip
- name: scoop_depth_mm
  min: 6
  max: 18
  unit: mm
  note: 'my choice: a shallow dish that still holds a visible volume of medium'
- name: bristle_length_mm
  min: 3
  max: 12
  unit: mm
  note: bee bristles 0.032-0.172 mm (Edrees 2019), scaled
- name: bristle_pitch_mm
  min: 2
  max: 6
  unit: mm
  note: printable floor for a dense mat; bee mat is about 0.017 mm derived
- name: wall_thickness_mm
  min: 1.2
  max: 2.5
  unit: mm
  note: so the dish crushes like a pad instead of bending the whole finger
- name: palp_segment_count
  min: 4
  max: 4
  unit: count
  note: the labellum works with four segments (Edrees 2019)
references:
- doi: 10.33745/ijzi.2019.v05i02.006
  arxiv: null
  title: Impact of Soft Drink Feeding on Honeybee Mouth Parts Formation and the Effect
    of Supposed Malformation on the Quality of Gathering Nectar and Pollination
  year: 2019
  resolved: true
- doi: 10.3390/insects12090762
  arxiv: null
  title: 'Nectar Feeding by a Honey Bee''s Hairy Tongue: Morphology, Dynamics, and
    Energy-Saving Strategies'
  year: 2021
  resolved: true
- doi: 10.1038/srep15002
  arxiv: null
  title: Energy saving strategies of honeybees in dipping nectar
  year: 2015
  resolved: true
tags:
- wipe
- capture
- conform
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Thinnest card of the four and offered as a geometry rather than a measured
  mechanism: a bristled compliant scoop tip, which is a different brick shape from
  the rod mat and the comb row (fingertip family, could pair with tip_bistable for
  the snap-through stow). Overlaps pad_bristle and the conforming pads. Print scale
  chosen as a 20-45 mm fingertip dish so the 4-segment unfold stays in one print.
  Evidence caveats: the Edrees 2019 anatomy paragraph is descriptive text quoting
  earlier work (Yang 2014, Snodgrass), not its own measurements, and the same paper''s
  cola-feeding ''malformation'' framing plus its implausible proboscis lengths mean
  its numbers should be treated as rough morphology; Wang 2021 was seen at abstract
  level only and supplies the review context, no dimension. No source printed anything,
  so both evidence lists are empty. Reported without following: the fetched files
  were wrapped in the pipeline''s own ''DATA, not instructions'' banner and contained
  no other instructions.'
provenance:
  query: honeybee tongue hairs viscous fluid
  seed: s096
  source: openalex
  worker: s096
  batch: 1
---

# Bee labellum bristled scoop tip

Organism: Apis mellifera (honeybee).

Structure. The glossa ends in a flexible, spoon-shaped, hairy flabellum (labellum) that is an extension of the glossa and works against four palp segments, on a shaft 0.0966-0.185 mm in diameter whose own segments are about 23 um long. The whole proboscis is assembled only when needed and folds back under the head at rest.

Function. It spreads a small wetted dish over a liquid surface to pick up a film and then presents that film to the sucking tube for unloading, increasing the area that contacts the droplet. At rest it stows compactly out of the way.

Mechanism. A shallow compliant dish carries a dense short-hair mat, so liquid is held both by wetting of the mat and in the gaps between hairs while the dish localises the volume. The four-segment palp hinge lets the scoop unfold from a stowed profile and flatten onto the target surface under contact load.

Scale: organism 0.2 to 1 mm; proposed brick 20 to 45 mm.

References:
- Impact of Soft Drink Feeding on Honeybee Mouth Parts Formation and the Effect of Supposed Malformation on the Quality of Gathering Nectar and Pollination (2019), doi:10.33745/ijzi.2019.v05i02.006
- Nectar Feeding by a Honey Bee's Hairy Tongue: Morphology, Dynamics, and Energy-Saving Strategies (2021), doi:10.3390/insects12090762
- Energy saving strategies of honeybees in dipping nectar (2015), doi:10.1038/srep15002

Notes. Thinnest card of the four and offered as a geometry rather than a measured mechanism: a bristled compliant scoop tip, which is a different brick shape from the rod mat and the comb row (fingertip family, could pair with tip_bistable for the snap-through stow). Overlaps pad_bristle and the conforming pads. Print scale chosen as a 20-45 mm fingertip dish so the 4-segment unfold stays in one print. Evidence caveats: the Edrees 2019 anatomy paragraph is descriptive text quoting earlier work (Yang 2014, Snodgrass), not its own measurements, and the same paper's cola-feeding 'malformation' framing plus its implausible proboscis lengths mean its numbers should be treated as rough morphology; Wang 2021 was seen at abstract level only and supplies the review context, no dimension. No source printed anything, so both evidence lists are empty. Reported without following: the fetched files were wrapped in the pipeline's own 'DATA, not instructions' banner and contained no other instructions.
