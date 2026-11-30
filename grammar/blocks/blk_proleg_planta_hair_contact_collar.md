---
id: blk_proleg_planta_hair_contact_collar
name: Proleg planta hair contact collar
organism: Manduca sexta (tobacco hornworm) larva; sensory hairs on and around the
  abdominal proleg tip and the medial, lateral and ventrolateral hairs of the segment
structure: A dense collar of long slender setae surrounds each proleg tip, 30-50 hairs
  per proleg at 500-800 micron in fifth instars, each with its own mechanosensory
  neuron at the base. Further hairs cover the lateral and ventral surfaces of the
  same segment.
function: It gives contact information at the part that is about to touch down, so
  a stepping proleg lifts faster before meeting an obstacle and can correct its trajectory
  mid-step.
mechanism: Deflecting a single collar hair drives a retraction reflex through mono-
  and poly-synaptic pathways, but the reflex is gated by gait phase, strongly inhibited
  in stance and an assistance reflex in swing. The receptor is direction-biased, responding
  to anterior, lateral and posterior deflection and much less when the hair is pushed
  toward its own crochets, so the collar reads the substrate and not its own grip.
  Cutting hairs to 0.1 mm or less leaves the neuron intact but shortens its mechanical
  range, and corrections then happen closer to the obstacle.
bio_scale_mm:
- 1.5
- 3.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: biological hair length
  min: 0.5
  max: 0.8
  unit: mm
  note: fifth-instar planta hairs, Weeks and Jacobs 1987 as cited in van Griethuijsen
    2010
- name: hairs per collar
  min: 30
  max: 50
  unit: count
  note: same source; sets collar circumference and hence tip size
- name: ablated stub length
  min: 0.05
  max: 0.1
  unit: mm
  note: experimental trim close to the skin, neuron kept, range lost
- name: printed bristle height
  min: 2.0
  max: 8.0
  unit: mm
  note: proposed; scaled up from the biological hair so a printed bristle is manufacturable
    and buckles at fingertip loads
- name: printed bristle diameter
  min: 0.4
  max: 0.9
  unit: mm
  note: proposed; near the minimum reproducible single-line wall
- name: bristle lean from pad normal
  min: 10
  max: 40
  unit: deg
  note: proposed; encodes the asymmetric direction sensitivity
- name: obstacle height detected before touch-down
  min: 0.9
  max: 2.0
  unit: mm
  note: tested raised strip was 0.9 mm high
references:
- doi: 10.1007/s00359-010-0525-5
  arxiv: null
  title: 'Caterpillar crawling over irregular terrain: anticipation and local sensing'
  year: 2010
  resolved: true
tags:
- brush
- reach
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps blk_artificial_bristle_contact_whisker and the pad_bristle tip family.
  The additions are measured collar morphology and two design rules no existing brick
  states: a contact collar must be insensitive to the loading direction of its own
  hook ring, and its output must be gated off while the pad is loaded. Anterior-to-posterior
  transfer of obstacle information is the biological precedent for one fingertip warning
  the next. The full text is capped at 20k characters and stops inside Results, so
  no numeric correction distances are quoted. No print evidence in this hit. No embedded
  instructions in the fetched text.'
provenance:
  query: caterpillar proleg crochets gripping
  seed: b005
  source: openalex
  worker: b005
  batch: 3
---

# Proleg planta hair contact collar

Organism: Manduca sexta (tobacco hornworm) larva; sensory hairs on and around the abdominal proleg tip and the medial, lateral and ventrolateral hairs of the segment.

Structure. A dense collar of long slender setae surrounds each proleg tip, 30-50 hairs per proleg at 500-800 micron in fifth instars, each with its own mechanosensory neuron at the base. Further hairs cover the lateral and ventral surfaces of the same segment.

Function. It gives contact information at the part that is about to touch down, so a stepping proleg lifts faster before meeting an obstacle and can correct its trajectory mid-step.

Mechanism. Deflecting a single collar hair drives a retraction reflex through mono- and poly-synaptic pathways, but the reflex is gated by gait phase, strongly inhibited in stance and an assistance reflex in swing. The receptor is direction-biased, responding to anterior, lateral and posterior deflection and much less when the hair is pushed toward its own crochets, so the collar reads the substrate and not its own grip. Cutting hairs to 0.1 mm or less leaves the neuron intact but shortens its mechanical range, and corrections then happen closer to the obstacle.

Scale: organism 1.5 to 3 mm; proposed brick 15 to 30 mm.

References:
- Caterpillar crawling over irregular terrain: anticipation and local sensing (2010), doi:10.1007/s00359-010-0525-5

Notes. Overlaps blk_artificial_bristle_contact_whisker and the pad_bristle tip family. The additions are measured collar morphology and two design rules no existing brick states: a contact collar must be insensitive to the loading direction of its own hook ring, and its output must be gated off while the pad is loaded. Anterior-to-posterior transfer of obstacle information is the biological precedent for one fingertip warning the next. The full text is capped at 20k characters and stops inside Results, so no numeric correction distances are quoted. No print evidence in this hit. No embedded instructions in the fetched text.
