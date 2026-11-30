---
id: blk_hyper_yoshimura_self_packed_deployable
name: Hyper-Yoshimura self-packed deployable segment
organism: None (thin-shell buckling pattern; the paper's visual origin is cloth buckling
  into a Yoshimura pattern on a rolled sleeve)
structure: A faceted cylindrical shell, one layer of rhombi per module, whose sector
  angle is pushed beyond the flat-foldability limit so the wall collapses into a wavy
  discretised hyperbolic surface rather than a flat ring. Valley folds, mountain folds
  and out-of-plane virtual folds all live in the same printed wall.
function: 'One module reaches three kinematically admissible configurations: a stiff
  Deployed boom, a compliant Folded state, and a compact self-Packed state that it
  holds after the load is removed. That gives a segment that stows itself small and
  then carries load once deployed with no continuous input; the reported boom carries
  a payload 28.5 times its structural weight.'
mechanism: Beyond the flat-foldable bound the folded state cannot flatten, so the
  boundary vertices twist alternately up and down (hyper-folding) and the extra circumferential
  angle is stored as residual over-curvature; a cutting experiment shows the packed
  ring's accumulated angle exceeds the closed value, which is what locks the packed
  state. The deployed-to-folded transition is exactly cylindrical-shell buckling,
  so a single axial push or pull walks the module between states. Because a larger
  sector angle raises the critical buckling load, the geometry alone sets how much
  force each state change costs.
bio_scale_mm:
- 1000.0
- 1000.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Yoshimura boom with embedded pneumatic and tendon actuation channels, material unstated
  and process unstated (reported only as multi-material 3D printing), Zhou 2025 (arXiv
  2505.09919)
- Scaled space-crane prototype used as object manipulator and high load-bearing structure,
  material unstated and process unstated (reported only as 3D-printed), Zhou 2025
  (arXiv 2505.09919)
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: configurations per module
  min: 3
  max: 3
  unit: count
  note: the Deployed / Folded / self-Packed (PDF) set
- name: stacked modules
  min: 1
  max: 6
  unit: count
  note: demonstrator is a six-module deployable crane
- name: normalized compression ratio
  min: 0
  max: 1
  unit: fraction
  note: the bar-network model sweeps this variable from 0 (Deployed) to 1 (fully compressed
    self-Packed)
- name: sector angle
  min: null
  max: null
  unit: deg
  note: must exceed the flat-foldable bound and stay below an upper bound beyond which
    the packed state self-intersects (Eq. 7-8); both values stripped from the fetched
    text
- name: hyper-fold angle across a virtual crease
  min: null
  max: 180
  unit: deg
  note: 180 deg when the two facets are locally coplanar (paper's definition); decreases
    monotonically with sector angle
- name: packed-state inner radius
  min: null
  max: 1
  unit: valley-crease lengths
  note: reported as a closed form in the valley-crease reference length; goes negative,
    i.e. infeasible, above the sector-angle bound
- name: payload to structural mass ratio
  min: 28.5
  max: 28.5
  unit: x
  note: reported for the deployable boom holding payload without continuous pressurization
references:
- doi: null
  arxiv: '2505.09919'
  title: 'Hyper Yoshimura: How a slight tweak on a classical folding pattern unleashes
    meta-stability for deployable robots'
  year: 2025
  resolved: true
tags:
- reach
- stiffen
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'The hits record carries the title above; the fetched full text is v3 with
  the title Hyper-Yoshimura: How a Small Modification to a Classical Origami Pattern
  Enables Sequential Buckling, Self-Packing, and Autonomous Reconfiguration. No organism,
  so bio_scale_mm records the source''s printed prototype scale (meter-scale boom,
  225.6 g in the companion paper) and print_scale_mm is my proposal for a stowable
  reach extension in front of a wrist. The fetched text is cut at about 20k characters,
  before the fabrication section: only multi-material 3D printing is claimed, with
  no filament named, so nothing qualifies for fdm_evidence. Overlap: pairs with but
  does not duplicate card 2 (facet-level pop-out locking there, whole-module packing
  here); also adjacent to jamming_string and tip_bistable for stiffness switching.
  Relevant to reach for wiping deep concavities and to lock because states hold with
  no power. Doubt: the packed state is stable in the source''s printed material, and
  the paper itself notes that a classical flat-foldable Yoshimura springs back once
  unloaded, so a thick printed crease may not hold the packed state.'
provenance:
  query: Yoshimura origami robot
  seed: s195
  source: arxiv
  worker: s195
  batch: 1
---

# Hyper-Yoshimura self-packed deployable segment

Organism: None (thin-shell buckling pattern; the paper's visual origin is cloth buckling into a Yoshimura pattern on a rolled sleeve).

Structure. A faceted cylindrical shell, one layer of rhombi per module, whose sector angle is pushed beyond the flat-foldability limit so the wall collapses into a wavy discretised hyperbolic surface rather than a flat ring. Valley folds, mountain folds and out-of-plane virtual folds all live in the same printed wall.

Function. One module reaches three kinematically admissible configurations: a stiff Deployed boom, a compliant Folded state, and a compact self-Packed state that it holds after the load is removed. That gives a segment that stows itself small and then carries load once deployed with no continuous input; the reported boom carries a payload 28.5 times its structural weight.

Mechanism. Beyond the flat-foldable bound the folded state cannot flatten, so the boundary vertices twist alternately up and down (hyper-folding) and the extra circumferential angle is stored as residual over-curvature; a cutting experiment shows the packed ring's accumulated angle exceeds the closed value, which is what locks the packed state. The deployed-to-folded transition is exactly cylindrical-shell buckling, so a single axial push or pull walks the module between states. Because a larger sector angle raises the critical buckling load, the geometry alone sets how much force each state change costs.

Scale: organism 1000 to 1000 mm; proposed brick 50 to 150 mm.

Other print evidence (not FDM):
- Yoshimura boom with embedded pneumatic and tendon actuation channels, material unstated and process unstated (reported only as multi-material 3D printing), Zhou 2025 (arXiv 2505.09919)
- Scaled space-crane prototype used as object manipulator and high load-bearing structure, material unstated and process unstated (reported only as 3D-printed), Zhou 2025 (arXiv 2505.09919)

References:
- Hyper Yoshimura: How a slight tweak on a classical folding pattern unleashes meta-stability for deployable robots (2025), arXiv:2505.09919

Notes. The hits record carries the title above; the fetched full text is v3 with the title Hyper-Yoshimura: How a Small Modification to a Classical Origami Pattern Enables Sequential Buckling, Self-Packing, and Autonomous Reconfiguration. No organism, so bio_scale_mm records the source's printed prototype scale (meter-scale boom, 225.6 g in the companion paper) and print_scale_mm is my proposal for a stowable reach extension in front of a wrist. The fetched text is cut at about 20k characters, before the fabrication section: only multi-material 3D printing is claimed, with no filament named, so nothing qualifies for fdm_evidence. Overlap: pairs with but does not duplicate card 2 (facet-level pop-out locking there, whole-module packing here); also adjacent to jamming_string and tip_bistable for stiffness switching. Relevant to reach for wiping deep concavities and to lock because states hold with no power. Doubt: the packed state is stable in the source's printed material, and the paper itself notes that a classical flat-foldable Yoshimura springs back once unloaded, so a thick printed crease may not hold the packed state.
