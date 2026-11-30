---
id: blk_hydrostatic_elongation_for_repeated
name: Hydrostatic elongation for repeated flicks
organism: Squamata (lizards and snakes)
structure: A slender, light sensory tongue that leaves the mouth by elongating its
  own muscle mass, with no reliance on a thrusting internal skeleton.
function: It samples chemicals from surfaces and air with many short protrusions and
  retractions while the animal keeps moving, without disturbing posture or grip.
mechanism: Activating the circular fibres narrows the organ and, at constant volume,
  ejects length out of the mouth; longitudinal fibres recover it. Schwenk reports
  this drives flicking in all squamates including iguanians, and notes the trade-off
  that where protrusion is bought from the hyobranchial carriage instead the attainable
  protrusion distance is limited - the sentence is truncated in the abstract stored
  in our hits file, so the quantitative comparison is unverified.
bio_scale_mm:
- 20.0
- 120.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- tendon
- passive
parameters:
- name: probe length
  min: 30
  max: 120
  unit: mm
  note: proposed, for reaching a gap or joint line
- name: probe width
  min: 4
  max: 12
  unit: mm
  note: proposed
- name: slenderness ratio
  min: 8
  max: 20
  unit: ratio
  note: proposed from the slender tongue form; no ratio in the source
- name: protrusion distance by elongation
  min: null
  max: null
  unit: mm
  note: the comparative claim of this source; the number is cut off in our copy
- name: flick frequency
  min: null
  max: null
  unit: Hz
  note: not in the abstract
references:
- doi: 10.1093/icb/icaf080
  arxiv: null
  title: 'Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and
    Diversity'
  year: 2025
  resolved: true
tags:
- reach
- clean
- capture
confidence: 0.6
status: parked
restricted: false
notes: 'Overlaps blk_sponge_tool_sheath_on_tapered_probe and blk_bristled_magnetic_fibre_probe_tip
  for a probe that enters a gap and withdraws. Distinct from the skink card: that
  one is about width-for-length shaping at the grip, this one is about cheap repeated
  low-mass extension and retraction of a slender probe that can carry a wisp of cleaning
  media or a sensor out of a narrow space. Confidence is capped by buckling of a 100+
  mm slender TPU element unless it is internally constrained, and by the fact that
  the abstract''s own quantitative comparison is truncated in our copy. No print evidence;
  all dimensions are my proposals.'
provenance:
  query: muscular hydrostats tongues trunks tentacles
  seed: z015
  source: crossref
  worker: z015
  batch: 2
---

# Hydrostatic elongation for repeated flicks

Organism: Squamata (lizards and snakes).

Structure. A slender, light sensory tongue that leaves the mouth by elongating its own muscle mass, with no reliance on a thrusting internal skeleton.

Function. It samples chemicals from surfaces and air with many short protrusions and retractions while the animal keeps moving, without disturbing posture or grip.

Mechanism. Activating the circular fibres narrows the organ and, at constant volume, ejects length out of the mouth; longitudinal fibres recover it. Schwenk reports this drives flicking in all squamates including iguanians, and notes the trade-off that where protrusion is bought from the hyobranchial carriage instead the attainable protrusion distance is limited - the sentence is truncated in the abstract stored in our hits file, so the quantitative comparison is unverified.

Scale: organism 20 to 120 mm; proposed brick 30 to 120 mm.

References:
- Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and Diversity (2025), doi:10.1093/icb/icaf080

Notes. Overlaps blk_sponge_tool_sheath_on_tapered_probe and blk_bristled_magnetic_fibre_probe_tip for a probe that enters a gap and withdraws. Distinct from the skink card: that one is about width-for-length shaping at the grip, this one is about cheap repeated low-mass extension and retraction of a slender probe that can carry a wisp of cleaning media or a sensor out of a narrow space. Confidence is capped by buckling of a 100+ mm slender TPU element unless it is internally constrained, and by the fact that the abstract's own quantitative comparison is truncated in our copy. No print evidence; all dimensions are my proposals.
