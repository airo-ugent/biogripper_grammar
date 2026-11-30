---
id: blk_beaded_string
name: Beaded-string jamming joint
organism: vertebrate spine (abstracted)
structure: A string of rounded beads threaded on a cable, each pair separated by a
  compliant contact.
function: Switches a finger joint between compliant and stiff without vacuum.
mechanism: Pulling the cable presses the beads together; friction and contact geometry
  raise the joint's bending stiffness, and releasing the cable lets the joint comply
  again.
bio_scale_mm:
- 2.0
- 40.0
print_scale_mm:
- 4.0
- 12.0
fdm_evidence:
- 'Beaded-string jamming fingers (2025): bead tops and bottoms FDM printed in Filaflex
  TPU 83A at 100% infill, rigid parts in PLA, on a Creality Ender 3 S1 Plus; TPU 95A
  printed easily but needed high jamming forces'
other_print_evidence: []
actuation:
- tendon
parameters:
- name: pitch_mm
  min: 4.0
  max: 14.0
  unit: mm
  note: null
- name: bead_mm
  min: 4.0
  max: 12.0
  unit: mm
  note: bead size; the paper links bead radius to holding torque
- name: bead_count
  min: 4
  max: 12
  unit: null
  note: null
- name: string_mm
  min: 0.5
  max: 1.0
  unit: mm
  note: cable diameter
references:
- doi: null
  arxiv: '2502.04190'
  title: Compliant Beaded-String Jamming For Variable Stiffness Anthropomorphic Fingers
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- grasp
confidence: 0.7
status: promoted
restricted: false
notes: Cited by brick jamming_string. The biological link (spine) is an abstraction;
  the mechanism is engineered. The source reports joint stiffness between 0.48 and
  1.95 Nm/rad (prior-art scout); with our default TPU 95A the jamming force may be
  high, so a TPU 83A coupon is worth a test.
provenance:
  query: beaded string jamming variable stiffness finger tendon
  seed: s000
  source: curator
  worker: curator
  batch: 0
---

# Beaded-string jamming joint

Organism: vertebrate spine (abstracted).

Structure. A string of rounded beads threaded on a cable, each pair separated by a compliant contact.

Function. Switches a finger joint between compliant and stiff without vacuum.

Mechanism. Pulling the cable presses the beads together; friction and contact geometry raise the joint's bending stiffness, and releasing the cable lets the joint comply again.

Scale: organism 2 to 40 mm; proposed brick 4 to 12 mm.

FDM evidence:
- Beaded-string jamming fingers (2025): bead tops and bottoms FDM printed in Filaflex TPU 83A at 100% infill, rigid parts in PLA, on a Creality Ender 3 S1 Plus; TPU 95A printed easily but needed high jamming forces

References:
- Compliant Beaded-String Jamming For Variable Stiffness Anthropomorphic Fingers (2025), arXiv:2502.04190

Notes. Cited by brick jamming_string. The biological link (spine) is an abstraction; the mechanism is engineered. The source reports joint stiffness between 0.48 and 1.95 Nm/rad (prior-art scout); with our default TPU 95A the jamming force may be high, so a TPU 83A coupon is worth a test.
