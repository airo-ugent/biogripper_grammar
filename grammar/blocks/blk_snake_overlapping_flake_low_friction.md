---
id: blk_snake_overlapping_flake_low_friction
name: Snake overlapping flake low-friction texture
organism: Serpentes (snakes), imbricate cutaneous flake layers
structure: The skin is built of superimposed, shingle-like flake layers with a characteristic
  orientation, so the surface is textured rather than smooth, with each element lapping
  over the next downstream. The review treats the pattern and the arrangement of the
  layers as the functional feature, not the smoothness of the material.
function: Lets the animal slide smoothly over abrasive ground in the low-friction
  direction while still transmitting push forces, so locomotion does not cost the
  body surface.
mechanism: Overlapping edges present a compliant, low-resistance face to motion along
  the lay and lift like a shingle, whereas the reverse direction catches; the effective
  coefficient of friction therefore depends on orientation and not on the polymer
  itself. That directional asymmetry is exactly what a wiping or scraping stroke wants,
  and the textured element can be set to slide on the return stroke and bite on the
  working stroke.
bio_scale_mm:
- 20.0
- 200.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Steel industrial surfaces made to resemble the snake flake layer (process unstated,
  not confirmed additive), built around 2009-2010 and reported in Eliades 2023
actuation:
- passive
- host_jaw
parameters:
- name: flake_length
  min: 2.0
  max: 8.0
  unit: mm
  note: proposed for a printed shingle; source gives no element size
- name: flake_width
  min: 3.0
  max: 12.0
  unit: mm
  note: proposed; wider than tall so the free edge can lift
- name: overlap_fraction
  min: 0.2
  max: 0.6
  unit: fraction
  note: proposed; governs how much of each element is exposed to the sliding direction
- name: flake_orientation
  min: 15
  max: 60
  unit: deg
  note: proposed angle of the free edge to the stroke direction; orientation is the
    parameter the source actually emphasises
- name: free_edge_thickness
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed; near the FDM floor, thin edges lift and thicken the low-friction
    effect
- name: friction_reduction
  min: null
  max: 50
  unit: percent
  note: oriented snake-flake textures reduced the friction coefficient by almost a
    half against a modelled untextured surface (Eliades 2023); the paper is a review,
    so treat it as a secondary citation
references:
- doi: 10.1016/j.jdsr.2023.10.005
  arxiv: null
  title: 'From biomimetics to smart materials and 3D technology: Applications in orthodontic
    bonding, debonding, and appliance design or fabrication'
  year: 2023
  resolved: true
- doi: 10.1088/1748-3190/ae39bc
  arxiv: null
  title: 'Print, pattern, stick: low-cost gecko-inspired adhesives using embedded
    diffraction structures'
  year: 2026
  resolved: true
- doi: 10.1002/eng2.70352
  arxiv: null
  title: 'Scalable Gecko-Inspired Adhesives via Diffraction-Grated Molds: A Low-Cost,
    Directional PDMS System'
  year: 2025
  resolved: true
tags:
- wipe
- conform
- scrape
- adhere
confidence: 0.7
status: verified
restricted: false
notes: 'DIRECT OVERLAP with blk_snake_scale / pad_scales (same organism, same anisotropic-friction
  principle), which is why the value I claim for it is narrow: the review supplies
  a number no existing brick has (nearly 50 percent friction-coefficient reduction
  from oriented flakes) and names the design variable as the orientation of superimposed
  layers rather than scale shape. It is also the low-friction half of that mechanism,
  useful where the existing snake brick is used for grip: on a wiping tool one flank
  wants to slide on the return stroke. The two gecko casting papers are listed as
  corroborating evidence that direction-by-geometry friction control is reproducible
  in printed elastomers, not as snake sources. Evidence is second-hand (a review;
  the underlying study is reference [4] there, unread by me) and no additive process
  is stated for the steel surfaces, so both this card''s numbers and its material
  claim should be re-verified before promotion. Confidence is high only because overlapping
  shingles 2-8 mm across are trivially printable in TPU on a fingertip flank.'
provenance:
  query: gecko adhesive 3D printed mould
  seed: s118
  source: s2
  worker: s118
  batch: 1
---

# Snake overlapping flake low-friction texture

Organism: Serpentes (snakes), imbricate cutaneous flake layers.

Structure. The skin is built of superimposed, shingle-like flake layers with a characteristic orientation, so the surface is textured rather than smooth, with each element lapping over the next downstream. The review treats the pattern and the arrangement of the layers as the functional feature, not the smoothness of the material.

Function. Lets the animal slide smoothly over abrasive ground in the low-friction direction while still transmitting push forces, so locomotion does not cost the body surface.

Mechanism. Overlapping edges present a compliant, low-resistance face to motion along the lay and lift like a shingle, whereas the reverse direction catches; the effective coefficient of friction therefore depends on orientation and not on the polymer itself. That directional asymmetry is exactly what a wiping or scraping stroke wants, and the textured element can be set to slide on the return stroke and bite on the working stroke.

Scale: organism 20 to 200 mm; proposed brick 25 to 70 mm.

Other print evidence (not FDM):
- Steel industrial surfaces made to resemble the snake flake layer (process unstated, not confirmed additive), built around 2009-2010 and reported in Eliades 2023

References:
- From biomimetics to smart materials and 3D technology: Applications in orthodontic bonding, debonding, and appliance design or fabrication (2023), doi:10.1016/j.jdsr.2023.10.005
- Print, pattern, stick: low-cost gecko-inspired adhesives using embedded diffraction structures (2026), doi:10.1088/1748-3190/ae39bc
- Scalable Gecko-Inspired Adhesives via Diffraction-Grated Molds: A Low-Cost, Directional PDMS System (2025), doi:10.1002/eng2.70352

Notes. DIRECT OVERLAP with blk_snake_scale / pad_scales (same organism, same anisotropic-friction principle), which is why the value I claim for it is narrow: the review supplies a number no existing brick has (nearly 50 percent friction-coefficient reduction from oriented flakes) and names the design variable as the orientation of superimposed layers rather than scale shape. It is also the low-friction half of that mechanism, useful where the existing snake brick is used for grip: on a wiping tool one flank wants to slide on the return stroke. The two gecko casting papers are listed as corroborating evidence that direction-by-geometry friction control is reproducible in printed elastomers, not as snake sources. Evidence is second-hand (a review; the underlying study is reference [4] there, unread by me) and no additive process is stated for the steel surfaces, so both this card's numbers and its material claim should be re-verified before promotion. Confidence is high only because overlapping shingles 2-8 mm across are trivially printable in TPU on a fingertip flank.
