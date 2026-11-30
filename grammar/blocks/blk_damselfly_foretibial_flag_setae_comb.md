---
id: blk_damselfly_foretibial_flag_setae_comb
name: Damselfly foretibial flag-setae comb
organism: Ischnura elegans (blue-fronted damselfly)
structure: 'Six to seven flattened paddle-bristles in a row on the inner margin of
  each fore tibia: a well-developed socket gives rise to a seta about 210 µm long
  and 44 µm wide, from whose shaft a concave cuticular lamina flares toward the medial
  side, its free edge lobed and indented. Dirt collects inside the concave face of
  the lamina.'
function: Raised and dragged over the compound eye and the dorsal side of the antenna
  in short bouts, it strips off adherent dust; damselflies with the devices cut off
  ended a grooming session with a strongly increased contaminated eye area.
mechanism: 'The inclined bristles work as a squeegee array rather than a brush: the
  stiff sclerotised lower shaft carries the scraping load while the flexible lamina
  drapes over the curved eye, and each stroke peels particles off the surface and
  holds them in the scoop behind the bristle instead of pushing them along. Removal
  scales with particle size relative to the lamina-to-surface gap, so the comb is
  a rake for coarse contamination on a convex target.'
bio_scale_mm:
- 0.044
- 0.21
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle_length_mm
  min: 3.0
  max: 6.0
  unit: mm
  note: bio 0.21 mm; ~20x so a printed tooth stands up in TPU 95A
- name: bristle_count
  min: 6
  max: 14
  unit: count
  note: bio 6.27 to 7.08 per tibia (mean by sex)
- name: comb_strip_length_mm
  min: 15
  max: 45
  unit: mm
  note: fingertip pad width; array extent not reported by the source
- name: lamina_width_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: bio 0.044 mm lamina width
- name: bristle_pitch_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: sets the smallest retained debris; bio spacing not reported
- name: rake_angle_deg
  min: 20
  max: 50
  unit: deg
  note: not reported by source; bracket chosen for a peeling stroke
- name: target_particle_mm
  min: 0.3
  max: 2.0
  unit: mm
  note: bio test powder 0.0345 mm (34.5 +/- 3.5 um talc)
references:
- doi: 10.3762/bjnano.15.102
  arxiv: null
  title: Functional morphology of cleaning devices in the damselfly Ischnura elegans
    (Odonata, Coenagrionidae)
  year: 2024
  resolved: true
tags:
- brush
- scrape
- clean
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Direct source for the registry gap pad_bristle (template, no card; brief names
  insect grooming combs and setae as its seed). No printed version in this paper,
  so no print evidence: mechanical argument is a comb printed bristle-up in TPU 95A
  on the H2D, teeth 3 to 6 mm long at 1.5 to 4 mm pitch from a 0.4 mm nozzle, which
  is well above cantilever resolution and needs no support if the strip is inclined
  about 30 deg. Print scale 15 to 45 mm chosen as a fingertip-mounted comb strip (compare
  pad_scales brick at 8 to 30 mm), with teeth blown up about 20x from the biological
  210 um so that the printed brick rakes household crumbs and fibres rather than 34
  um powder. Overlaps pad_plain and pad_scales: same raked-edge contact, but here
  the rakes are spaced and backed by a scoop so they capture instead of only scraping.'
provenance:
  query: fly leg grooming setae particle removal
  seed: s086
  source: s2
  worker: s086
  batch: 1
---

# Damselfly foretibial flag-setae comb

Organism: Ischnura elegans (blue-fronted damselfly).

Structure. Six to seven flattened paddle-bristles in a row on the inner margin of each fore tibia: a well-developed socket gives rise to a seta about 210 µm long and 44 µm wide, from whose shaft a concave cuticular lamina flares toward the medial side, its free edge lobed and indented. Dirt collects inside the concave face of the lamina.

Function. Raised and dragged over the compound eye and the dorsal side of the antenna in short bouts, it strips off adherent dust; damselflies with the devices cut off ended a grooming session with a strongly increased contaminated eye area.

Mechanism. The inclined bristles work as a squeegee array rather than a brush: the stiff sclerotised lower shaft carries the scraping load while the flexible lamina drapes over the curved eye, and each stroke peels particles off the surface and holds them in the scoop behind the bristle instead of pushing them along. Removal scales with particle size relative to the lamina-to-surface gap, so the comb is a rake for coarse contamination on a convex target.

Scale: organism 0.044 to 0.21 mm; proposed brick 15 to 45 mm.

References:
- Functional morphology of cleaning devices in the damselfly Ischnura elegans (Odonata, Coenagrionidae) (2024), doi:10.3762/bjnano.15.102

Notes. Direct source for the registry gap pad_bristle (template, no card; brief names insect grooming combs and setae as its seed). No printed version in this paper, so no print evidence: mechanical argument is a comb printed bristle-up in TPU 95A on the H2D, teeth 3 to 6 mm long at 1.5 to 4 mm pitch from a 0.4 mm nozzle, which is well above cantilever resolution and needs no support if the strip is inclined about 30 deg. Print scale 15 to 45 mm chosen as a fingertip-mounted comb strip (compare pad_scales brick at 8 to 30 mm), with teeth blown up about 20x from the biological 210 um so that the printed brick rakes household crumbs and fibres rather than 34 um powder. Overlaps pad_plain and pad_scales: same raked-edge contact, but here the rakes are spaced and backed by a scoop so they capture instead of only scraping.
