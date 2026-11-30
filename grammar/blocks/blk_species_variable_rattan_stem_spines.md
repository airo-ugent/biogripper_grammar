---
id: blk_species_variable_rattan_stem_spines
name: Species-variable rattan stem spines
organism: 'Rattans (Arecaceae: Calamoideae) - Calamus pogonacanthus, C. scipionum,
  C. manan, C. javensis, C. ulur, Daemonorops robusta, D. sabut, D. margaritae, Korthalsia
  ferox, K. junghuhnii, K. echinometra, Plectocomiopsis geminiflora; stem, leaf-surface
  and climbing-organ spines'
structure: 'Epidermal spines on the stem and, in some species, on the upper or lower
  leaf surfaces, whose cross-section and stance are species characters: long triangular,
  big flat triangular, small triangular, slim and long, smooth, or spreading, with
  one species (Calamus ulur) unarmed. In Daemonorops sabut the long smooth spines
  form a tunnel around the stem.'
function: They help the palm climb by gripping whatever support the stem or the cirrus
  lies against, and the same spine pattern is what botanists use to separate species
  - evidence that the geometry does real mechanical work rather than being incidental.
mechanism: 'Cross-section sets the mode of contact: a triangular spine puts the load
  on a sharp edge and bites into the substrate, a broad flat spine works as a barb
  resisting pull-out, and a smooth slim one bristles against the support and slides
  without damaging it. Stance sets directionality - appressed spines resist backward
  slip, spreading spines catch from more approach angles - and banding them along
  an otherwise compliant stem gives anisotropic friction that ratchets the stem along.
  Species vary which surfaces are armed (stem only, both leaf faces, the climbing
  organ), so the same element can be loaded at different places depending on which
  face does the gripping.'
bio_scale_mm:
- 60.0
- 230.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: spine_cross_section
  min: null
  max: null
  unit: shape class
  note: 'reported per species by Baitika et al. 2018: long triangular (C. pogonacanthus,
    C. orthostachys), big flat triangular (C. scipionum), small triangular (C. javensis),
    triangle (C. manan, D. margaritae, K. ferox), slim and long (P. geminiflora),
    long and smooth forming a tunnel (D. sabut), spreading (K. junghuhnii), absent
    (C. ulur)'
- name: spine_length
  min: 3
  max: 25
  unit: mm
  note: proposed print band; Baitika et al. 2018 says only 'long' or 'small', and
    Syam et al. 2023 records longest- and shortest-spine length as survey characters
    without values in the abstract
- name: grip_diameter
  min: 60
  max: 230
  unit: mm
  note: rattan stem diameters reported by Baitika et al. 2018 - the spine field has
    to work across this range
- name: armed_surface
  min: 1
  max: 3
  unit: count of zones
  note: stem, upper leaf face, lower leaf face, cirrus or flagellum; the per-species
    combinations in Baitika et al. 2018 Table 1 map onto which face of a printed brick
    carries spines
- name: spread_angle
  min: 0
  max: 80
  unit: deg from the surface
  note: proposed; appressed versus spreading is reported qualitatively (K. junghuhnii
    'spreading thorns on a single stem')
- name: spine_density
  min: null
  max: null
  unit: per cm2
  note: not quantified in the sources read
- name: printed_sleeve_length
  min: 20
  max: 60
  unit: mm
  note: proposed; a spine-bearing sleeve or segment that slips over a fingertip pad
    and is replaceable
references:
- doi: 10.26554/sti.2018.3.2.66-72
  arxiv: null
  title: Morphological Diversity of Rattan on The Three Conservation Areas In South
    Sumatera
  year: 2018
  resolved: true
- doi: 10.36987/jpbn.v9i3.4357
  arxiv: null
  title: Rattan Species Inventory in Rawa Singkil Region of Conservation Forest Management
    Unit Area
  year: 2023
  resolved: true
tags:
- adhere
- brush
- clean
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'The value here is a spine cross-section library rather than a new mechanism:
  two descriptive surveys report triangular, flat-triangular, small-triangular, slim-long,
  smooth and absent spines as if interchangeable, and read mechanically those are
  the bite / barb / slide / unarmed options for a printed bristle or hook template
  - the ''printed TPU bristles, hooks and scrapers'' half of this batch, which is
  why I kept it separate from the hook-ratchet card. Overlap: sits with blk_burdock_needle_profile_hooked_bract,
  blk_downward_oriented_prickle_hook_array, blk_backward_facing_tip_hook_array, blk_hinged_microspine_array_in_soft_pad
  (pad_microspine family) and the angled-bristle cards blk_angled_bristle_array_anisotropic
  and blk_tapered_rooted_hair_bristle_array; none of those is sourced from a palm
  and none varies cross-section as a template parameter. Weakest card of the four:
  both sources are surveys with no mechanics and no measurements, and the D. sabut
  ''tunnel of long smooth thorns'' is one table entry - check a taxonomic monograph
  before drawing a brick from it. bio_scale_mm 60-230 mm is the rattan stem diameter
  reported by Baitika et al. 2018 (spines are not dimensioned); print_scale_mm 20-60
  mm is my proposal for a replaceable sleeve over a fingertip pad. Confidence 0.7
  because a triangular-section TPU or PETG spine array is a routine FDM print - of
  the four cards this is the one least likely to fail at the printer.'
provenance:
  query: climbing rattan hooks cirrus
  seed: b015
  source: openalex
  worker: b015
  batch: 3
---

# Species-variable rattan stem spines

Organism: Rattans (Arecaceae: Calamoideae) - Calamus pogonacanthus, C. scipionum, C. manan, C. javensis, C. ulur, Daemonorops robusta, D. sabut, D. margaritae, Korthalsia ferox, K. junghuhnii, K. echinometra, Plectocomiopsis geminiflora; stem, leaf-surface and climbing-organ spines.

Structure. Epidermal spines on the stem and, in some species, on the upper or lower leaf surfaces, whose cross-section and stance are species characters: long triangular, big flat triangular, small triangular, slim and long, smooth, or spreading, with one species (Calamus ulur) unarmed. In Daemonorops sabut the long smooth spines form a tunnel around the stem.

Function. They help the palm climb by gripping whatever support the stem or the cirrus lies against, and the same spine pattern is what botanists use to separate species - evidence that the geometry does real mechanical work rather than being incidental.

Mechanism. Cross-section sets the mode of contact: a triangular spine puts the load on a sharp edge and bites into the substrate, a broad flat spine works as a barb resisting pull-out, and a smooth slim one bristles against the support and slides without damaging it. Stance sets directionality - appressed spines resist backward slip, spreading spines catch from more approach angles - and banding them along an otherwise compliant stem gives anisotropic friction that ratchets the stem along. Species vary which surfaces are armed (stem only, both leaf faces, the climbing organ), so the same element can be loaded at different places depending on which face does the gripping.

Scale: organism 60 to 230 mm; proposed brick 20 to 60 mm.

References:
- Morphological Diversity of Rattan on The Three Conservation Areas In South Sumatera (2018), doi:10.26554/sti.2018.3.2.66-72
- Rattan Species Inventory in Rawa Singkil Region of Conservation Forest Management Unit Area (2023), doi:10.36987/jpbn.v9i3.4357

Notes. The value here is a spine cross-section library rather than a new mechanism: two descriptive surveys report triangular, flat-triangular, small-triangular, slim-long, smooth and absent spines as if interchangeable, and read mechanically those are the bite / barb / slide / unarmed options for a printed bristle or hook template - the 'printed TPU bristles, hooks and scrapers' half of this batch, which is why I kept it separate from the hook-ratchet card. Overlap: sits with blk_burdock_needle_profile_hooked_bract, blk_downward_oriented_prickle_hook_array, blk_backward_facing_tip_hook_array, blk_hinged_microspine_array_in_soft_pad (pad_microspine family) and the angled-bristle cards blk_angled_bristle_array_anisotropic and blk_tapered_rooted_hair_bristle_array; none of those is sourced from a palm and none varies cross-section as a template parameter. Weakest card of the four: both sources are surveys with no mechanics and no measurements, and the D. sabut 'tunnel of long smooth thorns' is one table entry - check a taxonomic monograph before drawing a brick from it. bio_scale_mm 60-230 mm is the rattan stem diameter reported by Baitika et al. 2018 (spines are not dimensioned); print_scale_mm 20-60 mm is my proposal for a replaceable sleeve over a fingertip pad. Confidence 0.7 because a triangular-section TPU or PETG spine array is a routine FDM print - of the four cards this is the one least likely to fail at the printer.
