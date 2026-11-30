---
id: blk_sand_boa_ventral_scale_shingle_tread
name: Sand boa ventral scale shingle tread
organism: Oriental sand boa (source gives only this common name), ventral scales;
  snakes generally (Serpentes) ventral scale microstructure
structure: Rearward-oriented, overlapping ventral scales shingled along the belly,
  each a stiff outer flap over a softer layer, with an oriented microstructure on
  the free edge.
function: Lets the snake push against the ground for propulsion while shedding backward
  slip, so forward movement stays cheap and reversal is blocked; the same asymmetry
  is used for grip on prey and on loose substrate.
mechanism: Each scale's distal edge lifts and slides when the body moves forward and
  catches into the counter-surface when the load reverses, so friction is high backward
  and low forward. The effect depends on scale rake, overlap and the stiffness contrast
  between the flap and its backing, which is why the print analogues pair a hard textured
  layer with a soft support layer.
bio_scale_mm:
- 30.0
- 600.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Multiscale biomimetic structural alumina ceramics with the ventral-scale architecture
  of the Oriental sand boa, made by direct-ink writing 3D printing combined with femtosecond
  laser patterning, with a W3C/polyimide hybrid coating and MoS2 films working with
  the patterned surface for synergistic lubrication, Wang et al. as cited in Hossain
  2026 (DIW and laser texturing, not a filament print)
actuation:
- passive
- host_jaw
parameters:
- name: scale_pitch
  min: 1.0
  max: 6.0
  unit: mm
  note: proposed; existing library brick uses 1-4 mm
- name: scale_rake_angle
  min: 20
  max: 60
  unit: deg
  note: proposed; the review states orientation qualitatively
- name: overlap_fraction
  min: 0.2
  max: 0.8
  unit: fraction of scale length
  note: proposed shingle overlap
- name: flap_thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed stiff leaf over a soft backing
- name: backing_soft_layer
  min: 1.0
  max: 4.0
  unit: mm
  note: the soft half of the soft-hard composite the review emphasises
- name: solid_lubricant_fill
  min: 0
  max: 10
  unit: vol% MoS2-type filler
  note: 'borrowed from the ceramic analogue: texture plus solid lubricant is synergistic,
    not additive'
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- lock
- grasp
- wipe
- scrape
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: this restates pad_scales (snake ventral scales, anisotropic friction;
  snake scale and fish-scale shingle micro-papillae bricks). It is kept only because
  the source adds a printed realisation of the sand boa ventral-scale architecture
  (DIW alumina plus femtosecond laser patterning) and the finding that patterned texture
  and a solid lubricant film act synergistically for friction and wear resistance
  - both new to that brick. No FDM evidence in this source, so fdm_evidence stays
  empty; the library''s own FDM snake-scale tread is what makes 0.6 reasonable. print_scale_mm
  [25, 60] mm is a full finger-face tread. The review gives no measured friction coefficients,
  angles or sizes for the scales; bio_scale_mm [30, 600] mm is the boa belly / whole
  ventral surface assumed for context, not a reported figure.'
provenance:
  query: 3D printed angled pillars friction anisotropy
  seed: g013
  source: openalex
  worker: g013
  batch: 4
---

# Sand boa ventral scale shingle tread

Organism: Oriental sand boa (source gives only this common name), ventral scales; snakes generally (Serpentes) ventral scale microstructure.

Structure. Rearward-oriented, overlapping ventral scales shingled along the belly, each a stiff outer flap over a softer layer, with an oriented microstructure on the free edge.

Function. Lets the snake push against the ground for propulsion while shedding backward slip, so forward movement stays cheap and reversal is blocked; the same asymmetry is used for grip on prey and on loose substrate.

Mechanism. Each scale's distal edge lifts and slides when the body moves forward and catches into the counter-surface when the load reverses, so friction is high backward and low forward. The effect depends on scale rake, overlap and the stiffness contrast between the flap and its backing, which is why the print analogues pair a hard textured layer with a soft support layer.

Scale: organism 30 to 600 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Multiscale biomimetic structural alumina ceramics with the ventral-scale architecture of the Oriental sand boa, made by direct-ink writing 3D printing combined with femtosecond laser patterning, with a W3C/polyimide hybrid coating and MoS2 films working with the patterned surface for synergistic lubrication, Wang et al. as cited in Hossain 2026 (DIW and laser texturing, not a filament print)

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Overlap: this restates pad_scales (snake ventral scales, anisotropic friction; snake scale and fish-scale shingle micro-papillae bricks). It is kept only because the source adds a printed realisation of the sand boa ventral-scale architecture (DIW alumina plus femtosecond laser patterning) and the finding that patterned texture and a solid lubricant film act synergistically for friction and wear resistance - both new to that brick. No FDM evidence in this source, so fdm_evidence stays empty; the library's own FDM snake-scale tread is what makes 0.6 reasonable. print_scale_mm [25, 60] mm is a full finger-face tread. The review gives no measured friction coefficients, angles or sizes for the scales; bio_scale_mm [30, 600] mm is the boa belly / whole ventral surface assumed for context, not a reported figure.
