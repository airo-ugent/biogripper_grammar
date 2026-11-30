---
id: blk_bistable_latch_sampling_capsule
name: Bistable latch sampling capsule
organism: none (engineered ingestible capsule with an additively manufactured bistable
  mechanism)
structure: A passive capsule whose opening, sampling and closing functions are built
  into one additively manufactured bistable mechanism.
function: 'Engineered: collects a microbiota sample in the small intestine with no
  on-board actuator, opening and then closing once.'
mechanism: The bistable element holds the capsule closed, is triggered to open and
  admit a sample, and snaps closed again; integrating all three functions into one
  printed compliant part keeps the device compact.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Bistable mechanism obtained by additive manufacturing, process not stated in the
  abstract, Microbiota sampling capsule 2018
actuation:
- passive
parameters:
- name: capsule_length_mm
  min: 10
  max: 30
  unit: mm
  note: my estimate for an ingestible capsule
- name: stable_states
  min: 2
  max: 2
  unit: count
  note: open and closed
references:
- doi: 10.1109/embc.2018.8513141
  arxiv: null
  title: Design of a Microbiota Sampling Capsule using 3D-Printed Bistable Mechanism
  year: 2018
  resolved: true
tags:
- capture
- lock
confidence: 0.3
status: verified
restricted: false
notes: Opus escalation card for seed s007, abstract only. Low relevance; kept as a
  printed bistable open-sample-close latch at 10 to 30 mm. Hits 0, 2, 3 and 8 are
  carded in batches 1 to 4 and were not carded again; hits 4, 6 and 9 (PETG material
  tests) were not carded. No embedded instructions found.
provenance:
  query: PETG printed bistable mechanism
  seed: s007
  source: s2
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Bistable latch sampling capsule

Organism: none (engineered ingestible capsule with an additively manufactured bistable mechanism).

Structure. A passive capsule whose opening, sampling and closing functions are built into one additively manufactured bistable mechanism.

Function. Engineered: collects a microbiota sample in the small intestine with no on-board actuator, opening and then closing once.

Mechanism. The bistable element holds the capsule closed, is triggered to open and admit a sample, and snaps closed again; integrating all three functions into one printed compliant part keeps the device compact.

Scale: organism 10 to 30 mm; proposed brick 10 to 30 mm.

Other print evidence (not FDM):
- Bistable mechanism obtained by additive manufacturing, process not stated in the abstract, Microbiota sampling capsule 2018

References:
- Design of a Microbiota Sampling Capsule using 3D-Printed Bistable Mechanism (2018), doi:10.1109/embc.2018.8513141

Notes. Opus escalation card for seed s007, abstract only. Low relevance; kept as a printed bistable open-sample-close latch at 10 to 30 mm. Hits 0, 2, 3 and 8 are carded in batches 1 to 4 and were not carded again; hits 4, 6 and 9 (PETG material tests) were not carded. No embedded instructions found.
