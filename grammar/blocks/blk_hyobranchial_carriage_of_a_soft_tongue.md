---
id: blk_hyobranchial_carriage_of_a_soft_tongue
name: Hyobranchial carriage of a soft tongue
organism: Iguanidae and Agamidae (iguanian lizards)
structure: An internal hyobranchial skeleton of bones and cartilages under the tongue
  that acts as a thrusting carriage, while the soft tongue riding on it keeps almost
  the same shape once it is outside the jaws.
function: It puts the tongue tip a long way past the jaw margin quickly and repeatably
  for prey capture, with the rigid element doing the positioning and the soft part
  staying mouldable where it contacts prey.
mechanism: Protrusion comes from the carriage translating forward rather than from
  the soft body elongating, so reach and the length change of the soft part are decoupled.
  Schwenk finds protrusion in iguanians is tightly coupled to hyobranchial movement
  with little evidence of hydrostatic shape change while the tongue is visible, which
  is the opposite design choice to the skink brick in this batch.
bio_scale_mm:
- 30.0
- 90.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- pneumatic
- passive
parameters:
- name: soft-part shape change while visible
  min: 0
  max: 0
  unit: '%'
  note: 'abstract: ''little evidence of hydrostatic shape change while visible'''
- name: carriage stroke
  min: null
  max: null
  unit: mm
  note: no distance in the abstract
- name: coupling of protrusion to skeletal element travel
  min: null
  max: null
  unit: ratio
  note: the measurable claim in this source; numbers need the full text
- name: printed rigid carriage length
  min: 40
  max: 80
  unit: mm
  note: proposed
- name: printed soft sleeve wall thickness
  min: 2
  max: 6
  unit: mm
  note: proposed for a TPU sleeve over a PETG or PLA carriage
references:
- doi: 10.1093/icb/icaf080
  arxiv: null
  title: 'Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and
    Diversity'
  year: 2025
  resolved: true
tags:
- reach
- grasp
- conform
- capture
confidence: 0.8
status: parked
restricted: false
notes: 'Overlaps blk_woodpecker_elongated_hyoid_tongue_probe, blk_hyoid_stiff_core_compliant_shell_rod,
  blk_antagonistic_hyoid_muscles_steering and blk_tensioned_hyoid_wrap_around_band,
  all of which use the hyoid as a stiffener or steering element. The new framing is
  reach by a thrusting carriage inside a passive conforming tip: no sealed cavity
  and no pumping of a soft body, so it is the cheapest and most repeatable protrusion
  brick here, hence the highest confidence in the batch. Grounding reference is Schwenk
  2025, which supplies the iguanian-versus-skink contrast that makes both this and
  the previous card falsifiable designs rather than analogies. All dimensions are
  mine; no print evidence in the source.'
provenance:
  query: muscular hydrostats tongues trunks tentacles
  seed: z015
  source: crossref
  worker: z015
  batch: 2
---

# Hyobranchial carriage of a soft tongue

Organism: Iguanidae and Agamidae (iguanian lizards).

Structure. An internal hyobranchial skeleton of bones and cartilages under the tongue that acts as a thrusting carriage, while the soft tongue riding on it keeps almost the same shape once it is outside the jaws.

Function. It puts the tongue tip a long way past the jaw margin quickly and repeatably for prey capture, with the rigid element doing the positioning and the soft part staying mouldable where it contacts prey.

Mechanism. Protrusion comes from the carriage translating forward rather than from the soft body elongating, so reach and the length change of the soft part are decoupled. Schwenk finds protrusion in iguanians is tightly coupled to hyobranchial movement with little evidence of hydrostatic shape change while the tongue is visible, which is the opposite design choice to the skink brick in this batch.

Scale: organism 30 to 90 mm; proposed brick 40 to 80 mm.

References:
- Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and Diversity (2025), doi:10.1093/icb/icaf080

Notes. Overlaps blk_woodpecker_elongated_hyoid_tongue_probe, blk_hyoid_stiff_core_compliant_shell_rod, blk_antagonistic_hyoid_muscles_steering and blk_tensioned_hyoid_wrap_around_band, all of which use the hyoid as a stiffener or steering element. The new framing is reach by a thrusting carriage inside a passive conforming tip: no sealed cavity and no pumping of a soft body, so it is the cheapest and most repeatable protrusion brick here, hence the highest confidence in the batch. Grounding reference is Schwenk 2025, which supplies the iguanian-versus-skink contrast that makes both this and the previous card falsifiable designs rather than analogies. All dimensions are mine; no print evidence in the source.
