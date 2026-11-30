---
id: blk_preshaped_curved_beam_with_stop_blocks
name: Preshaped curved beam with stop blocks
organism: 'none (engineered bistable module: preshaped curved beam constrained by
  stop blocks)'
structure: A preshaped curved beam carrying a central shuttle, with stop blocks placed
  between its two stable positions; built both as a silicon MEMS device and as an
  FDM print for mesorobots.
function: 'Engineered: a bistable module that holds a shuttle at one of two positions
  with a defined holding force, used as the elementary module of open-loop microrobots
  and mesorobots.'
mechanism: The curved beam snaps between two stable shapes; stop blocks placed in
  the linear part of its force-displacement curve fix the two positions and the holding
  force at each. The source compares the analytical snapping-force model with MEMS
  and FDM builds and lists where FDM prints depart from the model.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence:
- Bistable curved-beam structures made by FDM additive manufacturing and compared
  with MEMS builds, Ben Salem 2019 (J. Micro-Bio Robotics)
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: beam_length_mm
  min: 20
  max: 60
  unit: mm
  note: my proposal; the companion DETC 2019 paper printed 20 and 187 mm beams
- name: beam_thickness_mm
  min: 0.35
  max: 2
  unit: mm
  note: range of the companion FDM paper
- name: stop_block_position
  min: null
  max: null
  unit: mm
  note: sets the holding force at each stable state
- name: rise_to_thickness_ratio
  min: 2.31
  max: null
  unit: ratio
  note: bistability needs rise over thickness above about 2.31, quoted in the companion
    paper
references:
- doi: 10.1007/s12213-019-00113-3
  arxiv: null
  title: Characterization of bistable mechanisms for microrobotics and mesorobotics
  year: 2019
  resolved: true
tags:
- lock
confidence: 0.55
status: merged
restricted: false
notes: 'Opus escalation card for seed s020 (worker output failed the schema twice:
  cards without restricted), from the abstract and full text 02. The companion paper
  (10.1115/detc2019-97872, FDM on a Stratasys Fortus 400mc) is carded in batch 2 (blk_fdm_small_scale_bistable_arch_latch);
  this card adds the stop-block holding-force idea. The 2018 MARSS paper of the same
  group (hit 8) says the same and was not carded separately. No embedded instructions
  found.'
provenance:
  query: bistable beam fused deposition snap force
  seed: s020
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Preshaped curved beam with stop blocks

Organism: none (engineered bistable module: preshaped curved beam constrained by stop blocks).

Structure. A preshaped curved beam carrying a central shuttle, with stop blocks placed between its two stable positions; built both as a silicon MEMS device and as an FDM print for mesorobots.

Function. Engineered: a bistable module that holds a shuttle at one of two positions with a defined holding force, used as the elementary module of open-loop microrobots and mesorobots.

Mechanism. The curved beam snaps between two stable shapes; stop blocks placed in the linear part of its force-displacement curve fix the two positions and the holding force at each. The source compares the analytical snapping-force model with MEMS and FDM builds and lists where FDM prints depart from the model.

Scale: organism 5 to 60 mm; proposed brick 10 to 60 mm.

FDM evidence:
- Bistable curved-beam structures made by FDM additive manufacturing and compared with MEMS builds, Ben Salem 2019 (J. Micro-Bio Robotics)

References:
- Characterization of bistable mechanisms for microrobotics and mesorobotics (2019), doi:10.1007/s12213-019-00113-3

Notes. Opus escalation card for seed s020 (worker output failed the schema twice: cards without restricted), from the abstract and full text 02. The companion paper (10.1115/detc2019-97872, FDM on a Stratasys Fortus 400mc) is carded in batch 2 (blk_fdm_small_scale_bistable_arch_latch); this card adds the stop-block holding-force idea. The 2018 MARSS paper of the same group (hit 8) says the same and was not carded separately. No embedded instructions found.
