---
id: blk_ammonite_hierarchical_fractal_suture
name: Ammonite hierarchical fractal suture
organism: Ammonite shell septal sutures (Cephalopoda, extinct; modelled fractally)
structure: 'The line where an internal chamber wall meets the outer shell wall is
  a wave that repeats itself at several scales: a primary tooth carries smaller teeth
  on its flanks, which carry smaller ones again, giving a fractal-like fringe of interlocking
  teeth of successive order.'
function: It bears and transmits load between the chamber wall and the shell while
  absorbing energy, and it accommodates growth and respiratory volume change without
  a seam failure; the deep folded line is the same geometry that makes fossil ammonite
  septa remarkably crack-resistant.
mechanism: 'In the deterministic fractal model the number of hierarchy levels N is
  the dominant knob: stiffness, strength and failure scale nonlinearly and with very
  high sensitivity with N, over orders of magnitude at fixed volume and weight. Higher-order
  teeth engage and carry load once the major teeth begin to open, which sheds stress
  from the big teeth, prevents catastrophic failure there and makes the joint flaw-tolerant.
  For printing this means adding a second, finer row of teeth on the flanks of a first-row
  seam buys locking area at almost no volume cost.'
bio_scale_mm:
- 15.0
- 80.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: hierarchy level N
  min: 1
  max: 3
  unit: count
  note: 'the knob of the model: properties amplify nonlinearly with N at fixed volume
    and weight'
- name: level-1 tooth pitch
  min: 8
  max: 30
  unit: mm
  note: brick scale, one primary tooth per segment joint
- name: level-2 tooth pitch
  min: 1.2
  max: 6
  unit: mm
  note: proposed floor 1.2 mm, about 1.5 x the 0.8 mm min wall of TPU 95A; finer teeth
    will not print cleanly
- name: pitch ratio level-2 to level-1
  min: 0.15
  max: 0.4
  unit: ratio
  note: proposed fractal reduction factor; the abstracts give no number for it
- name: amplitude to pitch per level
  min: 0.2
  max: 0.6
  unit: ratio
  note: waviness knob, same direction as Wu 2022
- name: level-1 teeth per seam
  min: 2
  max: 5
  unit: count
  note: proposed for a 20-60 mm seam
references:
- doi: 10.1103/physreve.85.031901
  arxiv: null
  title: Bioinspired, mechanical, deterministic fractal model for hierarchical suture
    joints
  year: 2012
  resolved: true
- doi: 10.1103/physreve.84.062904
  arxiv: null
  title: Stiffness and strength of suture joints in nature
  year: 2011
  resolved: true
- doi: 10.1016/j.apples.2021.100056
  arxiv: null
  title: Interlocking mechanism design based on deep-learning methods
  year: 2021
  resolved: true
- doi: 10.1007/s10483-022-2907-5
  arxiv: null
  title: Stiffness and toughness of soft/stiff suture joints in biological composites
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Not a duplicate of any existing brick: nothing in the library has hierarchy
  as a parameter, and it is the cheapest way to make the half_round_lock of intervertebral
  or a suture seam tolerant of a chipped tooth. Lowest confidence of the batch because
  both Li papers are analytical and FE models only, no printed or FDM version appears
  in anything I read, and the second-level teeth sit near the FDM feature floor; criterion
  1 of .claude/agents/brick-curator.md would rest on the plain mechanical argument
  that a two-level zigzag contour is drawn in a plane parallel to the bed, so it needs
  no support. If printed, the natural coupon is a 40 mm seam in PLA with N = 1, 2,
  3 at fixed volume, in three-point bending, to reproduce the amplification claim
  cheaply. bio_scale_mm [15, 80] is my estimate of a septal suture fringe on a medium
  ammonite shell; the sources report no absolute size, only the hierarchy level N
  and that the geometry is fractal-like. No embedded instructions in the fetched text
  (the MIT landing page carried only the abstract and repository metadata).'
provenance:
  query: interlocking suture joints biological
  seed: s029
  source: openalex
  worker: s029
  batch: 1
---

# Ammonite hierarchical fractal suture

Organism: Ammonite shell septal sutures (Cephalopoda, extinct; modelled fractally).

Structure. The line where an internal chamber wall meets the outer shell wall is a wave that repeats itself at several scales: a primary tooth carries smaller teeth on its flanks, which carry smaller ones again, giving a fractal-like fringe of interlocking teeth of successive order.

Function. It bears and transmits load between the chamber wall and the shell while absorbing energy, and it accommodates growth and respiratory volume change without a seam failure; the deep folded line is the same geometry that makes fossil ammonite septa remarkably crack-resistant.

Mechanism. In the deterministic fractal model the number of hierarchy levels N is the dominant knob: stiffness, strength and failure scale nonlinearly and with very high sensitivity with N, over orders of magnitude at fixed volume and weight. Higher-order teeth engage and carry load once the major teeth begin to open, which sheds stress from the big teeth, prevents catastrophic failure there and makes the joint flaw-tolerant. For printing this means adding a second, finer row of teeth on the flanks of a first-row seam buys locking area at almost no volume cost.

Scale: organism 15 to 80 mm; proposed brick 20 to 60 mm.

References:
- Bioinspired, mechanical, deterministic fractal model for hierarchical suture joints (2012), doi:10.1103/physreve.85.031901
- Stiffness and strength of suture joints in nature (2011), doi:10.1103/physreve.84.062904
- Interlocking mechanism design based on deep-learning methods (2021), doi:10.1016/j.apples.2021.100056
- Stiffness and toughness of soft/stiff suture joints in biological composites (2022), doi:10.1007/s10483-022-2907-5

Notes. Not a duplicate of any existing brick: nothing in the library has hierarchy as a parameter, and it is the cheapest way to make the half_round_lock of intervertebral or a suture seam tolerant of a chipped tooth. Lowest confidence of the batch because both Li papers are analytical and FE models only, no printed or FDM version appears in anything I read, and the second-level teeth sit near the FDM feature floor; criterion 1 of .claude/agents/brick-curator.md would rest on the plain mechanical argument that a two-level zigzag contour is drawn in a plane parallel to the bed, so it needs no support. If printed, the natural coupon is a 40 mm seam in PLA with N = 1, 2, 3 at fixed volume, in three-point bending, to reproduce the amplification claim cheaply. bio_scale_mm [15, 80] is my estimate of a septal suture fringe on a medium ammonite shell; the sources report no absolute size, only the hierarchy level N and that the geometry is fractal-like. No embedded instructions in the fetched text (the MIT landing page carried only the abstract and repository metadata).
