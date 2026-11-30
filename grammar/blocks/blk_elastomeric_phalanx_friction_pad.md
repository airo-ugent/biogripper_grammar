---
id: blk_elastomeric_phalanx_friction_pad
name: Elastomeric phalanx friction pad
organism: Mammalia digital pulp (abstracted); human fingertip pulp as the archetype
structure: Each of the two phalanges of the underactuated finger carries a moulded
  high-friction pad of Vytaflex 30 silicone over its contact face, so the gripping
  surface is softer and tackier than the printed rigid link behind it.
function: It raises the friction available at the contact so the finger holds and
  drags objects at lower normal force, and it defines the local contact patch during
  a wrap. In the T-MO the pad on the distal link is exactly what had to be sacrificed
  to make room for the tactile tip.
mechanism: A low-modulus elastomer conforms to the object on both the macro and the
  micro scale, so real contact area and rubber hysteresis both grow, and that is where
  the grip comes from. The stiff link behind the pad carries the tendon route and
  the hinge loads, so the pad does the contact and nothing else.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 'Not printed: the pads are moulded from Vytaflex 30 silicone; no print process is
  stated for them - James et al. 2019 (arXiv 1907.07535)'
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: pads per finger
  min: 2
  max: 2
  unit: count
  note: one per phalanx; the distal one is displaced by the tactile tip in the T-MO
- name: pad elastomer
  min: null
  max: null
  unit: grade
  note: Vytaflex 30 named; no durometer number restated by this source
- name: pad thickness
  min: null
  max: null
  unit: mm
  note: not reported
- name: pad coverage
  min: null
  max: null
  unit: fraction of link face
  note: 'design rule from the sister TacTip card: a rectangular tip covers more potential
    contact area than a hemisphere of the same height'
references:
- doi: null
  arxiv: '1907.07535'
  title: 'Tactile Model O: Fabrication and testing of a 3D-printed, three-fingered
    tactile robot hand'
  year: 2019
  resolved: true
tags:
- grasp
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Weakest card of the set and offered mainly as an evidence reference: the library
  already carries pad_plain with blk_mammalian_fingertip_digital_pulp, blk_heel_pad_compartmented_lattice
  and blk_human_palmar_pad_with_foam_core, so this adds only a named silicone grade
  (Vytaflex 30) used as a per-phalanx grasp pad, plus the design rule that pads and
  a sensing tip compete for the same brick slot. Orchestrator may drop it without
  losing a mechanism. The allowed tag list has no friction term, so this card is tagged
  grasp/conform and the friction claim lives in mechanism and notes. bio_scale_mm
  is my estimate for a digital pulp, not source-reported; print_scale_mm assumes a
  printed TPU pad over one phalanx.'
provenance:
  query: OpenHand underactuated
  seed: v017
  source: arxiv
  worker: v017
  batch: 2
---

# Elastomeric phalanx friction pad

Organism: Mammalia digital pulp (abstracted); human fingertip pulp as the archetype.

Structure. Each of the two phalanges of the underactuated finger carries a moulded high-friction pad of Vytaflex 30 silicone over its contact face, so the gripping surface is softer and tackier than the printed rigid link behind it.

Function. It raises the friction available at the contact so the finger holds and drags objects at lower normal force, and it defines the local contact patch during a wrap. In the T-MO the pad on the distal link is exactly what had to be sacrificed to make room for the tactile tip.

Mechanism. A low-modulus elastomer conforms to the object on both the macro and the micro scale, so real contact area and rubber hysteresis both grow, and that is where the grip comes from. The stiff link behind the pad carries the tendon route and the hinge loads, so the pad does the contact and nothing else.

Scale: organism 10 to 25 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Not printed: the pads are moulded from Vytaflex 30 silicone; no print process is stated for them - James et al. 2019 (arXiv 1907.07535)

References:
- Tactile Model O: Fabrication and testing of a 3D-printed, three-fingered tactile robot hand (2019), arXiv:1907.07535

Notes. Weakest card of the set and offered mainly as an evidence reference: the library already carries pad_plain with blk_mammalian_fingertip_digital_pulp, blk_heel_pad_compartmented_lattice and blk_human_palmar_pad_with_foam_core, so this adds only a named silicone grade (Vytaflex 30) used as a per-phalanx grasp pad, plus the design rule that pads and a sensing tip compete for the same brick slot. Orchestrator may drop it without losing a mechanism. The allowed tag list has no friction term, so this card is tagged grasp/conform and the friction claim lives in mechanism and notes. bio_scale_mm is my estimate for a digital pulp, not source-reported; print_scale_mm assumes a printed TPU pad over one phalanx.
