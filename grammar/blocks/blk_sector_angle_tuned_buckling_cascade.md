---
id: blk_sector_angle_tuned_buckling_cascade
name: Sector-angle tuned buckling cascade
organism: None (programmable thin-shell buckling; the pattern is used in deployable
  booms and soft robotic spines)
structure: A single faceted shell that mixes modules of different sector angles in
  one continuous pattern, each module keeping the same crease lengths and mating interface
  so they stack directly. Local geometry, not extra parts, defines each module's threshold.
function: Under one global compressive load the modules snap through in a pre-programmed
  order instead of all at once, producing multi-stage shape change, holding useful
  intermediate configurations, and tailoring the overall force-displacement curve.
  It turns buckling from a failure mode into a sequenced response for a finger or
  segment that must yield progressively.
mechanism: The critical buckling force of a module rises with its sector angle, so
  a graded set of angles gives each module its own trigger load and the lowest-threshold
  module collapses first. A single actuator therefore drives a cascade of localized
  snap-throughs, and the embedded pneumatic and tendon routing makes the transitions
  reversible and repeatable. Because the thresholds are set by geometry, the collapse
  order is a design invariant rather than per-joint control.
bio_scale_mm:
- 1000.0
- 1000.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence:
- Hybrid boom combining soft and rigid printed material with pneumatic and tendon
  channels, material unstated and process unstated (reported only as multi-material
  3D printing), Zhou 2025 (arXiv 2505.09919)
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: modules in one graded stack
  min: 2
  max: 6
  unit: count
  note: at least two different sector angles are needed to order the cascade; the
    demonstrator stacks six modules
- name: sector angle gradient between adjacent modules
  min: null
  max: null
  unit: deg
  note: the paper only requires sufficiently different buckling thresholds between
    neighbours; no numeric spacing given
- name: rhombi around circumference (n)
  min: 3
  max: null
  unit: count
  note: n=3 is the closed-form case in arXiv 2405.18558; the fetched hyper-Yoshimura
    text strips its own n
- name: buckling stages per actuator stroke
  min: 2
  max: 6
  unit: count
  note: one cascade step per threshold band, inferred from the multi-stage shape transformations
    reported
- name: module height
  min: 10
  max: 30
  unit: mm
  note: my proposal for a printed finger that yields in stages; not reported
references:
- doi: null
  arxiv: '2505.09919'
  title: 'Hyper Yoshimura: How a slight tweak on a classical folding pattern unleashes
    meta-stability for deployable robots'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2405.18558'
  title: '"Golden Ratio Yoshimura" for Meta-Stable and Massively Reconfigurable Deployment'
  year: 2024
  resolved: true
tags:
- conform
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'This is the second, distinct mechanism in arXiv 2505.09919 (buckling-threshold
  programming by local sector angle), split deliberately from the self-packing card.
  Most valuable for a wiping finger: contact force is spread over a programmed load
  sequence so the pad follows a curved surface without a controller per joint. Confidence
  is the lowest in this seed because printed wall thickness, infill and build orientation
  shift the buckling thresholds enough to spoil a designed cascade, and the fetched
  text never states the printed material or the numeric angle spacing (the fabrication
  section lies beyond the 20k-character cut). bio_scale_mm again records the source''s
  printed prototype scale, not an organism. Overlap: flexure is a single compliant
  hinge with no sequencing; jamming_string and pad_bristle-class bricks switch stiffness
  by friction or contact rather than geometry; vertebra is a faceted stack too but
  locks by plate interlock, not by a buckling threshold. No embedded instructions
  found.'
provenance:
  query: Yoshimura origami robot
  seed: s195
  source: arxiv
  worker: s195
  batch: 1
---

# Sector-angle tuned buckling cascade

Organism: None (programmable thin-shell buckling; the pattern is used in deployable booms and soft robotic spines).

Structure. A single faceted shell that mixes modules of different sector angles in one continuous pattern, each module keeping the same crease lengths and mating interface so they stack directly. Local geometry, not extra parts, defines each module's threshold.

Function. Under one global compressive load the modules snap through in a pre-programmed order instead of all at once, producing multi-stage shape change, holding useful intermediate configurations, and tailoring the overall force-displacement curve. It turns buckling from a failure mode into a sequenced response for a finger or segment that must yield progressively.

Mechanism. The critical buckling force of a module rises with its sector angle, so a graded set of angles gives each module its own trigger load and the lowest-threshold module collapses first. A single actuator therefore drives a cascade of localized snap-throughs, and the embedded pneumatic and tendon routing makes the transitions reversible and repeatable. Because the thresholds are set by geometry, the collapse order is a design invariant rather than per-joint control.

Scale: organism 1000 to 1000 mm; proposed brick 60 to 140 mm.

Other print evidence (not FDM):
- Hybrid boom combining soft and rigid printed material with pneumatic and tendon channels, material unstated and process unstated (reported only as multi-material 3D printing), Zhou 2025 (arXiv 2505.09919)

References:
- Hyper Yoshimura: How a slight tweak on a classical folding pattern unleashes meta-stability for deployable robots (2025), arXiv:2505.09919
- "Golden Ratio Yoshimura" for Meta-Stable and Massively Reconfigurable Deployment (2024), arXiv:2405.18558

Notes. This is the second, distinct mechanism in arXiv 2505.09919 (buckling-threshold programming by local sector angle), split deliberately from the self-packing card. Most valuable for a wiping finger: contact force is spread over a programmed load sequence so the pad follows a curved surface without a controller per joint. Confidence is the lowest in this seed because printed wall thickness, infill and build orientation shift the buckling thresholds enough to spoil a designed cascade, and the fetched text never states the printed material or the numeric angle spacing (the fabrication section lies beyond the 20k-character cut). bio_scale_mm again records the source's printed prototype scale, not an organism. Overlap: flexure is a single compliant hinge with no sequencing; jamming_string and pad_bristle-class bricks switch stiffness by friction or contact rather than geometry; vertebra is a faceted stack too but locks by plate interlock, not by a buckling threshold. No embedded instructions found.
