---
id: blk_bird_tendon_lock
name: Avian digital tendon-locking mechanism
organism: Aves (perching birds)
structure: Ridged tubercles on the flexor tendon face a ridged (plicate) inner surface
  of the tendon sheath under the toes.
function: Holds the toes closed on a perch with little or no muscle effort.
mechanism: Under load the tendon's tubercles mesh with the sheath's ridges like a
  ratchet and pawl, so the tendon cannot slide back; releasing the load or lifting
  the foot frees it.
bio_scale_mm:
- 0.05
- 2.0
print_scale_mm:
- 5.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 'Bionic bird claw with a digit-locking mechanism (LRA 2024): physical prototype,
  fabrication process not checked'
actuation:
- tendon
- passive
parameters:
- name: pitch_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: tooth pitch
- name: teeth
  min: 6
  max: 24
  unit: null
  note: null
references:
- doi: 10.1007/bf00312195
  arxiv: null
  title: The digital tendon locking mechanism of the avian foot (Aves)
  year: 1990
  resolved: true
- doi: 10.1071/mu06019
  arxiv: null
  title: 'The digital tendon locking mechanism of owls: variation in the structure
    and arrangement of the mechanism and functional implications'
  year: 2007
  resolved: true
- doi: 10.1109/lra.2024.3440095
  arxiv: null
  title: Bionic Bird Claw Design for Grabbing and Perching Inspired by Tendon-Locking
    Mechanism
  year: 2024
  resolved: true
tags:
- lock
- grasp
confidence: 0.65
status: promoted
restricted: false
notes: 'Cited by brick ratchet. No FDM tendon sheath found (prior-art scout). Mechanical
  argument: a 1 to 3 mm sawtooth with 0.4 mm nozzle walls prints as a 2.5D profile
  lying flat in PETG or TPU 95A; tooth wear and the release path need a coupon test.'
provenance:
  query: avian digital tendon locking mechanism perching ratchet
  seed: s000
  source: curator
  worker: curator
  batch: 0
---

# Avian digital tendon-locking mechanism

Organism: Aves (perching birds).

Structure. Ridged tubercles on the flexor tendon face a ridged (plicate) inner surface of the tendon sheath under the toes.

Function. Holds the toes closed on a perch with little or no muscle effort.

Mechanism. Under load the tendon's tubercles mesh with the sheath's ridges like a ratchet and pawl, so the tendon cannot slide back; releasing the load or lifting the foot frees it.

Scale: organism 0.05 to 2 mm; proposed brick 5 to 60 mm.

Other print evidence (not FDM):
- Bionic bird claw with a digit-locking mechanism (LRA 2024): physical prototype, fabrication process not checked

References:
- The digital tendon locking mechanism of the avian foot (Aves) (1990), doi:10.1007/bf00312195
- The digital tendon locking mechanism of owls: variation in the structure and arrangement of the mechanism and functional implications (2007), doi:10.1071/mu06019
- Bionic Bird Claw Design for Grabbing and Perching Inspired by Tendon-Locking Mechanism (2024), doi:10.1109/lra.2024.3440095

Notes. Cited by brick ratchet. No FDM tendon sheath found (prior-art scout). Mechanical argument: a 1 to 3 mm sawtooth with 0.4 mm nozzle walls prints as a 2.5D profile lying flat in PETG or TPU 95A; tooth wear and the release path need a coupon test.
