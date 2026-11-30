---
id: blk_wheat_awn_micro_barb_one_way_transport
name: Wheat awn micro-barb one-way transport
organism: Wheat (Triticum spp., awned cultivars; source says only 'wheat awns'), awn
  surface micro-barbs
structure: Rows of stiff, rearward-tilted micro-barbs along a slender awn, on a body
  that swells and shrinks with humidity.
function: Guides one-way motion of the seed and its dispersal unit, so the awn advances
  through the ground or fur and resists being pulled back; the same asymmetry steers
  contact in a single direction.
mechanism: Each barb presents a shallow ramp when pushed with the grain and a steep
  face when pushed against it, so repeated press-and-release cycles translate the
  appendage one way while blocking reversal. Directional transport therefore emerges
  from the rake and spacing of the barbs, not from any actuator in the awn itself.
bio_scale_mm:
- 5.0
- 100.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: barb_rake_angle
  min: 15
  max: 45
  unit: deg from surface
  note: proposed; ramp-forward / face-backward asymmetry, source gives no value
- name: barb_pitch
  min: 1.0
  max: 5.0
  unit: mm
  note: proposed; coarse stand-in for micron-scale barbs
- name: barb_height
  min: 0.8
  max: 4.0
  unit: mm
  note: proposed; must exceed the debris size to move it
- name: barb_length
  min: 0.4
  max: 2.0
  unit: mm
  note: FDM floor on the steep catching face
- name: rows
  min: 2
  max: 12
  unit: count
  note: proposed transport length per stroke
- name: stroke_count
  min: 1
  max: 20
  unit: press-release cycles
  note: the test to measure how far a printed field walks grit off the pad
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- capture
- clean
- brush
- lock
confidence: 0.4
status: verified
restricted: false
notes: 'Weakest card in the batch and included as a directional-transport idea: the
  source supports it with a single clause listing fish scales and wheat awns as surfaces
  with asymmetric micro-barbs that guide motion or aid seed dispersal. No print study,
  no measured value and no dimension appears, so both evidence lists are empty and
  bio_scale_mm [5, 100] mm (awn length order) is assumed. Overlap: functionally adjacent
  to pad_microspine (hooks that lock) and pad_scales (shingles that shed backward
  slip), but its purpose is the opposite of those two - shedding debris along the
  pad rather than gripping it, which is why it is worth a self-cleaning texture for
  a cleaning gripper. Print as an angled barb field in TPU at 0.4-2 mm features; the
  ratchet effect should be measurable as a one-direction difference in grit transport
  before any adhesion claim is made.'
provenance:
  query: 3D printed angled pillars friction anisotropy
  seed: g013
  source: openalex
  worker: g013
  batch: 4
---

# Wheat awn micro-barb one-way transport

Organism: Wheat (Triticum spp., awned cultivars; source says only 'wheat awns'), awn surface micro-barbs.

Structure. Rows of stiff, rearward-tilted micro-barbs along a slender awn, on a body that swells and shrinks with humidity.

Function. Guides one-way motion of the seed and its dispersal unit, so the awn advances through the ground or fur and resists being pulled back; the same asymmetry steers contact in a single direction.

Mechanism. Each barb presents a shallow ramp when pushed with the grain and a steep face when pushed against it, so repeated press-and-release cycles translate the appendage one way while blocking reversal. Directional transport therefore emerges from the rake and spacing of the barbs, not from any actuator in the awn itself.

Scale: organism 5 to 100 mm; proposed brick 15 to 40 mm.

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Weakest card in the batch and included as a directional-transport idea: the source supports it with a single clause listing fish scales and wheat awns as surfaces with asymmetric micro-barbs that guide motion or aid seed dispersal. No print study, no measured value and no dimension appears, so both evidence lists are empty and bio_scale_mm [5, 100] mm (awn length order) is assumed. Overlap: functionally adjacent to pad_microspine (hooks that lock) and pad_scales (shingles that shed backward slip), but its purpose is the opposite of those two - shedding debris along the pad rather than gripping it, which is why it is worth a self-cleaning texture for a cleaning gripper. Print as an angled barb field in TPU at 0.4-2 mm features; the ratchet effect should be measurable as a one-direction difference in grit transport before any adhesion claim is made.
