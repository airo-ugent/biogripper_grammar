---
id: blk_earthworm_setae_bristle_field_skin
name: Earthworm setae bristle-field skin
organism: Oligochaeta (earthworms)
structure: The earthworm body wall carries segmental rows of short stiff bristles
  (setae) that leave the epidermis at an angle to the body axis. Tirado et al. copy
  this as a soft removable sleeve whose outer face carries an ordered field of compliant
  bristles arranged in triangular or square grids at two spatial densities.
function: Setae anchor the worm against soil so it can pull itself forward while sliding
  back easily in extension, assisting crawling and burrowing. The printed skin converts
  a simple extension stroke of a soft actuator into net rostral motion in both straight
  and curved channels.
mechanism: 'Each bristle is a cantilever: it flattens with little resistance when
  dragged the rake way and stalls on its own steep back face when loaded the other
  way, so friction depends on sliding direction. The measured rostral-to-caudal friction
  ratio stays above 1, and doubling the bristle count raised speed 1.78x on the triangular
  grid versus only 1.06x on the square grid.'
bio_scale_mm:
- 2.0
- 30.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Soft skins with bristles made by a multi-material fabrication technique (materials
  and printer not stated in the retrieved text), Tirado 2024
actuation:
- passive
- pneumatic
- host_jaw
parameters:
- name: bristle grid layout
  min: null
  max: null
  unit: null
  note: triangular and square grids both tested; triangular gained far more from added
    density
- name: bristle areal density
  min: 1
  max: 2
  unit: x baseline
  note: two spatial densities tested; doubling raised speed 1.78x (triangular), 1.06x
    (square)
- name: friction anisotropy ratio muR/muC
  min: 1.0
  max: null
  unit: ratio
  note: source reports only the inequality >1, with variation across arrangement and
    elongation
- name: skin elongation stroke
  min: 15
  max: 45
  unit: '% strain'
  note: 30% gave 0.9 mm/s vs 0.5 mm/s at 15%; 45% reached 1 mm/s but risked actuator
    durability
- name: bristle height
  min: null
  max: null
  unit: mm
  note: not reported in retrieved text; propose 1.5-3.0 mm so TPU bristles stand proud
    but survive wiping loads
- name: bristle pitch
  min: null
  max: null
  unit: mm
  note: not reported; propose 3-6 mm, the coarsest pitch that still gives continuous
    anchoring on a 30 mm pad
- name: bristle rake angle
  min: null
  max: null
  unit: deg
  note: not reported; the mechanism needs an angled (not normal) bristle, propose
    30-60 deg from the surface
references:
- doi: 10.1002/advs.202400012
  arxiv: null
  title: Earthworm-Inspired Soft Skin Crawling Robot
  year: 2024
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- conform
- brush
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps pad_scales / blk_snake_scale (directional-friction skin) and pad_bristle
  (insect comb setae): what this card adds is a printed soft-sleeve realisation with
  a measured friction ratio plus density and stroke data, and a bristle field (cantilever
  catch) rather than an overlapping ridge. bio_scale_mm [2,30] is our estimate of
  segment-to-body scale; the retrieved text is a repository abstract page with no
  organism or bristle dimensions. print_scale_mm [30,70] chosen as a wrap-around fingertip
  sleeve/pad a cobot jaw can close on. Low absolute bristle detail is the FDM risk:
  mm-scale angled TPU bristles are printable, sub-mm are not.'
provenance:
  query: printed soft skin anisotropic friction gripper
  seed: s064
  source: s2
  worker: s064
  batch: 1
---

# Earthworm setae bristle-field skin

Organism: Oligochaeta (earthworms).

Structure. The earthworm body wall carries segmental rows of short stiff bristles (setae) that leave the epidermis at an angle to the body axis. Tirado et al. copy this as a soft removable sleeve whose outer face carries an ordered field of compliant bristles arranged in triangular or square grids at two spatial densities.

Function. Setae anchor the worm against soil so it can pull itself forward while sliding back easily in extension, assisting crawling and burrowing. The printed skin converts a simple extension stroke of a soft actuator into net rostral motion in both straight and curved channels.

Mechanism. Each bristle is a cantilever: it flattens with little resistance when dragged the rake way and stalls on its own steep back face when loaded the other way, so friction depends on sliding direction. The measured rostral-to-caudal friction ratio stays above 1, and doubling the bristle count raised speed 1.78x on the triangular grid versus only 1.06x on the square grid.

Scale: organism 2 to 30 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Soft skins with bristles made by a multi-material fabrication technique (materials and printer not stated in the retrieved text), Tirado 2024

References:
- Earthworm-Inspired Soft Skin Crawling Robot (2024), doi:10.1002/advs.202400012
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Overlaps pad_scales / blk_snake_scale (directional-friction skin) and pad_bristle (insect comb setae): what this card adds is a printed soft-sleeve realisation with a measured friction ratio plus density and stroke data, and a bristle field (cantilever catch) rather than an overlapping ridge. bio_scale_mm [2,30] is our estimate of segment-to-body scale; the retrieved text is a repository abstract page with no organism or bristle dimensions. print_scale_mm [30,70] chosen as a wrap-around fingertip sleeve/pad a cobot jaw can close on. Low absolute bristle detail is the FDM risk: mm-scale angled TPU bristles are printable, sub-mm are not.
