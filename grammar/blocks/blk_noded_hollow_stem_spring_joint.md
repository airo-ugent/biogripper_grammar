---
id: blk_noded_hollow_stem_spring_joint
name: Noded hollow stem spring joint
organism: Thin hollow-stemmed plants whose stems are subdivided by transverse diaphragms
  at nodes (resonance-tested stems reported in Gallentine, Wooten et al. 2020)
structure: A hollow cylindrical tube divided into stacked compartments by transverse
  diaphragmatic walls at the nodes, with the node itself as the compliant zone between
  stiff internodes.
function: Stores strain energy when the shoot bends or twists in wind or under its
  own weight and returns the stem toward its original posture, without any dedicated
  joint or muscle.
mechanism: 'Each internode behaves as a spring, and spring constants measured by resonance-frequency
  tests match theory only when the nodes are modelled as spring-like joints. Puncturing
  the diaphragms reduces nodal spring constants by as much as 35%, so compartment
  state is a stiffness switch on the same geometry. For a printed brick this means
  a hollow tube with internal transverse walls: keeping the walls intact stores more
  energy and restores harder, venting or omitting selected walls softens just those
  joints.'
bio_scale_mm:
- 10.0
- 150.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: internode spacing between diaphragms
  min: 10
  max: 60
  unit: mm
  note: design proposal; plant values not reported
- name: tube outer diameter
  min: 6
  max: 20
  unit: mm
  note: design proposal for a finger segment or wrist mount
- name: wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: design proposal at 2-3 perimeters
- name: diaphragm thickness
  min: 0.4
  max: 1.6
  unit: mm
  note: thin enough to print as an infill plane in one wall
- name: number of diaphragms
  min: 1
  max: 6
  unit: count
  note: sets how many discrete spring joints per brick
- name: diaphragm state (intact vs punctured)
  min: null
  max: null
  unit: null
  note: the switch; source measures the punctured condition
- name: nodal spring constant reduction when punctured
  min: 0
  max: 35
  unit: '%'
  note: 'source: reduced by as much as 35%'
- name: stem length to diameter ratio
  min: 100
  max: null
  unit: null
  note: source range for thin stems and thin continuum robots; a brick is much stockier
references:
- doi: 10.3389/frobt.2020.00118
  arxiv: null
  title: 'Searching and Intertwining: Climbing Plants and GrowBots'
  year: 2020
  resolved: true
tags:
- stiffen
- conform
- lock
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: nearest to the return_strip brick (blk_graded_restoring_stiffness_along_the)
  and to blk_fin_ray, blk_tension_coiled_beam_with_knee_bend and ''Sector-angle tuned
  buckling cascade'' for distributed elastic joints. New handle: a discrete, countable
  internal wall whose removal costs up to 35% of nodal stiffness, which is a simple
  printable stiffness-switch template (vent one node, keep the next). Not an adhesion
  mechanism, kept because the seed''s full text quantified it and it belongs to the
  batch''s stiffness-switching and TPU-compliant-element classes. bio_scale_mm [10,
  150] is my estimate for internode length - the paper gives only L/D ratios; print_scale_mm
  [40, 120] as a segment between two existing joints. No printing reported by the
  source for this feature.'
provenance:
  query: climbing plant hooks attachment mechanics
  seed: r122
  source: openalex
  worker: r122
  batch: 2
---

# Noded hollow stem spring joint

Organism: Thin hollow-stemmed plants whose stems are subdivided by transverse diaphragms at nodes (resonance-tested stems reported in Gallentine, Wooten et al. 2020).

Structure. A hollow cylindrical tube divided into stacked compartments by transverse diaphragmatic walls at the nodes, with the node itself as the compliant zone between stiff internodes.

Function. Stores strain energy when the shoot bends or twists in wind or under its own weight and returns the stem toward its original posture, without any dedicated joint or muscle.

Mechanism. Each internode behaves as a spring, and spring constants measured by resonance-frequency tests match theory only when the nodes are modelled as spring-like joints. Puncturing the diaphragms reduces nodal spring constants by as much as 35%, so compartment state is a stiffness switch on the same geometry. For a printed brick this means a hollow tube with internal transverse walls: keeping the walls intact stores more energy and restores harder, venting or omitting selected walls softens just those joints.

Scale: organism 10 to 150 mm; proposed brick 40 to 120 mm.

References:
- Searching and Intertwining: Climbing Plants and GrowBots (2020), doi:10.3389/frobt.2020.00118

Notes. Overlap: nearest to the return_strip brick (blk_graded_restoring_stiffness_along_the) and to blk_fin_ray, blk_tension_coiled_beam_with_knee_bend and 'Sector-angle tuned buckling cascade' for distributed elastic joints. New handle: a discrete, countable internal wall whose removal costs up to 35% of nodal stiffness, which is a simple printable stiffness-switch template (vent one node, keep the next). Not an adhesion mechanism, kept because the seed's full text quantified it and it belongs to the batch's stiffness-switching and TPU-compliant-element classes. bio_scale_mm [10, 150] is my estimate for internode length - the paper gives only L/D ratios; print_scale_mm [40, 120] as a segment between two existing joints. No printing reported by the source for this feature.
