---
id: blk_ring_beam_negative_stiffness_snap_cell
name: Ring-beam negative-stiffness snap cell
organism: 'none (engineered negative-stiffness metamaterial cell: straight beam with
  a ring-shaped element)'
structure: A bistable unit of a straight beam joined to a ring-shaped elastic element,
  tiled into a metamaterial; geometry varied in a Taguchi L18 experiment.
function: 'Engineered: the cell snaps through with a negative-stiffness branch, so
  its force plateaus over part of the stroke.'
mechanism: The ring buckles through and supplies negative stiffness that offsets the
  straight beam's positive stiffness. Signal-to-noise and ANOVA analysis of 18 printed
  variants rank which ring and beam dimensions set the snapping force.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence:
- All Taguchi test samples made by additive manufacturing, process and material not
  stated in the abstract, 2024
actuation:
- passive
parameters:
- name: ring_diameter_mm
  min: 4
  max: 20
  unit: mm
  note: my proposal; levels not in the abstract
- name: ring_thickness_mm
  min: 0.8
  max: 3
  unit: mm
  note: my proposal
- name: beam_length_mm
  min: 8
  max: 30
  unit: mm
  note: my proposal
- name: taguchi_runs
  min: 18
  max: 18
  unit: count
  note: L18 mixed-level array
references:
- doi: 10.54684/ijmmt.2024.16.1.101
  arxiv: null
  title: OPTIMIZING THE GEOMETRICAL PARAMETERS OF 3D PRINTED NEGATIVE STIFFNESS METAMATERIAL
    USING TAGUCHI METHOD
  year: 2024
  resolved: true
tags:
- conform
- stiffen
confidence: 0.35
status: verified
restricted: false
notes: Opus escalation card for seed s005, abstract only; no snap force values. A
  negative-stiffness cell behind a wiping pad would hold the normal force nearly constant
  over a concave or convex surface; pad_core lists buckling posts and wrist_buckle_ring
  uses honeycomb buckling, so this is a merge candidate there. No embedded instructions
  found.
provenance:
  query: 3D printed bistable beam snap-through force PLA
  seed: s005
  source: s2
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Ring-beam negative-stiffness snap cell

Organism: none (engineered negative-stiffness metamaterial cell: straight beam with a ring-shaped element).

Structure. A bistable unit of a straight beam joined to a ring-shaped elastic element, tiled into a metamaterial; geometry varied in a Taguchi L18 experiment.

Function. Engineered: the cell snaps through with a negative-stiffness branch, so its force plateaus over part of the stroke.

Mechanism. The ring buckles through and supplies negative stiffness that offsets the straight beam's positive stiffness. Signal-to-noise and ANOVA analysis of 18 printed variants rank which ring and beam dimensions set the snapping force.

Scale: organism 10 to 40 mm; proposed brick 10 to 40 mm.

Other print evidence (not FDM):
- All Taguchi test samples made by additive manufacturing, process and material not stated in the abstract, 2024

References:
- OPTIMIZING THE GEOMETRICAL PARAMETERS OF 3D PRINTED NEGATIVE STIFFNESS METAMATERIAL USING TAGUCHI METHOD (2024), doi:10.54684/ijmmt.2024.16.1.101

Notes. Opus escalation card for seed s005, abstract only; no snap force values. A negative-stiffness cell behind a wiping pad would hold the normal force nearly constant over a concave or convex surface; pad_core lists buckling posts and wrist_buckle_ring uses honeycomb buckling, so this is a merge candidate there. No embedded instructions found.
