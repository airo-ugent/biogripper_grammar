---
id: blk_golden_ratio_yoshimura_pop_out_facet
name: Golden-ratio Yoshimura pop-out facet lock
organism: 'None (no biological template: the Yoshimura pattern is the natural buckling
  mode of an axially compressed thin-walled cylindrical shell)'
structure: A tubular segment built from stacked modules, each module one ring of n=3
  rhombic facets bounded by fixed equilateral interface triangles at top and base.
  The sector angle between mountain and valley creases is set larger than the flat-foldable
  value, deliberately at the golden-ratio angle, so the folded module keeps a finite
  height instead of collapsing flat.
function: Pushing individual valley creases outward pops single rhombi through to
  a new curvature and they stay there on their own, giving a soft folded boom discrete
  stiff, load-bearing shapes. A boom of m modules has 8^m geometrically unique metastable
  configurations (arcs, bends, straight booms), each holding load without continuous
  actuation.
mechanism: 'Popping inverts the curvature of one rhombus: the valley fold effectively
  disappears and a new vertical fold appears, and because popping one facet does not
  propagate to its neighbours each facet is an independent binary switch. Snap-through
  into the second curvature minimum plus the geometric frustration of the fixed interface
  triangles makes the popped state elastically stable. Below the golden-ratio sector
  angle the adjacent facets interfere and self-intersect, so that angle is the lower
  admissible bound and also gives the maximum module tilt.'
bio_scale_mm:
- 1000.0
- 1000.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Meter-scale reconfigurable Yoshimura boom weighing 225.6 g, material unstated and
  process unstated (reported only as 3D-printed), Deshpande 2024 (arXiv 2405.18558)
actuation:
- passive
- host_jaw
- other
parameters:
- name: rhombi per module around the circumference (n)
  min: 3
  max: 3
  unit: count
  note: the closed-form golden-ratio result is derived for n=3
- name: popped-out facets per module
  min: 0
  max: 3
  unit: count
  note: 'the paper''s four elastically stable groups: 0, 1, 2 and 3 pop-out'
- name: metastable states per module
  min: 8
  max: 8
  unit: count
  note: a boom of m modules reaches 8^m load-bearing shapes
- name: facet dihedral angle in the 0 pop-out folded state
  min: 0
  max: 55
  unit: deg
  note: 0 deg at the flat-foldable classical bound; one worked enlarged-sector-angle
    example reaches 55 deg (its sector angle is stripped from the fetched text)
- name: sector angle lower bound for admissible pop-out
  min: null
  max: null
  unit: deg
  note: equals the golden-ratio design angle; below it facets self-intersect. The
    numeric value is lost in the fetched text (inline math stripped), so it is not
    filled from memory
- name: module tilt angle between interface triangles
  min: null
  max: null
  unit: deg
  note: maximum at the golden-ratio design and the same for 1 and 2 pop-out but oriented
    differently; numeric value stripped
- name: interface triangle side length
  min: 1
  max: 1
  unit: normalized units
  note: the paper rescales everything to a fixed equilateral mating triangle of side
    1; a brick keeps this face as its stacking/flange datum
- name: module height
  min: 12
  max: 30
  unit: mm
  note: my proposal so a 3-facet module stacks into a 40-90 mm finger segment; not
    reported
references:
- doi: null
  arxiv: '2405.18558'
  title: '"Golden Ratio Yoshimura" for Meta-Stable and Massively Reconfigurable Deployment'
  year: 2024
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'No organism: this is a pure compliant-mechanism card, filed under the batch
  class compliant mechanisms origami and prosthetics; bio_scale_mm therefore records
  the size of the source''s own printed prototype (meter-scale) and print_scale_mm
  is my brick proposal. The fetched text cuts off before Section 4 (fabrication and
  load-bearing tests), so the printing process, material and load numbers are unavailable;
  the only print claim is the 225.6 g 3D-printed meter-scale prototype with the process
  unstated, hence other_print_evidence rather than fdm_evidence. Overlaps: tip_bistable
  (Venus flytrap snap-through) shares bistability, but this adds a facet-scale binary
  switch that is addressable inside a stack; intervertebral and ratchet lock by a
  mating surface or a cord, whereas this locks by geometry alone; jamming_string also
  switches stiffness but by friction, not snap-through. Useful as a reconfigurable
  knuckle or wrist segment whose facets are popped by pressing them against the workpiece
  (host_jaw). Paper is CC BY 4.0. No embedded instructions found.'
provenance:
  query: Yoshimura origami robot
  seed: s195
  source: arxiv
  worker: s195
  batch: 1
---

# Golden-ratio Yoshimura pop-out facet lock

Organism: None (no biological template: the Yoshimura pattern is the natural buckling mode of an axially compressed thin-walled cylindrical shell).

Structure. A tubular segment built from stacked modules, each module one ring of n=3 rhombic facets bounded by fixed equilateral interface triangles at top and base. The sector angle between mountain and valley creases is set larger than the flat-foldable value, deliberately at the golden-ratio angle, so the folded module keeps a finite height instead of collapsing flat.

Function. Pushing individual valley creases outward pops single rhombi through to a new curvature and they stay there on their own, giving a soft folded boom discrete stiff, load-bearing shapes. A boom of m modules has 8^m geometrically unique metastable configurations (arcs, bends, straight booms), each holding load without continuous actuation.

Mechanism. Popping inverts the curvature of one rhombus: the valley fold effectively disappears and a new vertical fold appears, and because popping one facet does not propagate to its neighbours each facet is an independent binary switch. Snap-through into the second curvature minimum plus the geometric frustration of the fixed interface triangles makes the popped state elastically stable. Below the golden-ratio sector angle the adjacent facets interfere and self-intersect, so that angle is the lower admissible bound and also gives the maximum module tilt.

Scale: organism 1000 to 1000 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Meter-scale reconfigurable Yoshimura boom weighing 225.6 g, material unstated and process unstated (reported only as 3D-printed), Deshpande 2024 (arXiv 2405.18558)

References:
- "Golden Ratio Yoshimura" for Meta-Stable and Massively Reconfigurable Deployment (2024), arXiv:2405.18558

Notes. No organism: this is a pure compliant-mechanism card, filed under the batch class compliant mechanisms origami and prosthetics; bio_scale_mm therefore records the size of the source's own printed prototype (meter-scale) and print_scale_mm is my brick proposal. The fetched text cuts off before Section 4 (fabrication and load-bearing tests), so the printing process, material and load numbers are unavailable; the only print claim is the 225.6 g 3D-printed meter-scale prototype with the process unstated, hence other_print_evidence rather than fdm_evidence. Overlaps: tip_bistable (Venus flytrap snap-through) shares bistability, but this adds a facet-scale binary switch that is addressable inside a stack; intervertebral and ratchet lock by a mating surface or a cord, whereas this locks by geometry alone; jamming_string also switches stiffness but by friction, not snap-through. Useful as a reconfigurable knuckle or wrist segment whose facets are popped by pressing them against the workpiece (host_jaw). Paper is CC BY 4.0. No embedded instructions found.
