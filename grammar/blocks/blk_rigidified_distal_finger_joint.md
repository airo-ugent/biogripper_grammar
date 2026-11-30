---
id: blk_rigidified_distal_finger_joint
name: Rigidified distal finger joint
organism: Homo sapiens (three-hinge finger chain MCP-PIP-DIP; the DIP left unactuated
  and fixed in the ORCA digit)
structure: A three-segment finger in which the distal hinge is printed solid or hard-coupled
  to the middle segment, so tendons serve only the MCP, the PIP and an abduction joint,
  and the distal segment becomes a closed box for fingertip sensing.
function: Human distal hinge motion is largely tied to the middle hinge during ordinary
  grasping, so fixing it costs little prehensile function. In a printed finger the
  fixed tip instead removes the slack-prone cable loop and frees internal volume at
  the tip.
mechanism: With no tendon pair to lead around the distal hinge, that segment is driven
  directly by the middle-joint motor, which eliminates slack accumulation there, shortens
  the transmission and leaves the distal joint predictable; the reclaimed space holds
  the tactile stack. The trade is one lost DoF and a tip that cannot conform independently
  to a curved surface.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- ORCA digits 2-5 with fixed DIP joints, 3D-printed, PLA named as the printed structural
  material, process not stated, Christoph 2025
actuation:
- tendon
- servo
- passive
parameters:
- name: actuated joints per finger 2-5
  min: 3
  max: 3
  unit: count
  note: PIP, MCP and ABD actuated; DIP fixed
- name: actuated joints per thumb
  min: 4
  max: 4
  unit: count
  note: IP, MCP, ABD and CMC
- name: PIP flexion travel
  min: 130
  max: 130
  unit: deg
  note: ORCA Table I, drives the coupled distal segment
- name: tendon diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: braided nylon, one pair per actuated hinge
- name: sensing fingertips enabled
  min: 5
  max: 5
  unit: count
  note: tip volume freed by removing the distal tendon route
- name: hand mass
  min: 1200
  max: 1200
  unit: g
  note: whole ORCA hand including palm, wrist and tower-side routing
references:
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
tags:
- grasp
- conform
- clean
confidence: 0.9
status: verified
restricted: false
notes: 'Overlap: contrasts with blk_interphalangeal_tendon_coupled_hinge and blk_bifurcated_tendon_wrap_cascade,
  which couple PIP and DIP through tendons; this card is a rigid fusion instead, and
  adds a printed instance with sourced ranges. Fit for the library: a segment brick
  (vertebra or flexure family) or the tip mount that carries the tactile pad. Doubt
  to carry forward: the paper states that the DIP is not directly actuated in the
  human hand, which is wrong, the flexor digitorum profundus inserts on the distal
  phalanx; the engineering rationale (no slack loop, more tip volume, direct motor
  control) stands, the anatomy claim does not, so do not cite this card as biology.
  bio_scale_mm and print_scale_mm are inferred from the paper statement that the hand
  matches average human hand size, not reported figures. fdm_evidence empty under
  the strict rule: only the fingertip backplate is explicitly called FDM-printed in
  the readable text.'
provenance:
  query: ORCA hand tendon
  seed: v004
  source: arxiv
  worker: v004
  batch: 2
---

# Rigidified distal finger joint

Organism: Homo sapiens (three-hinge finger chain MCP-PIP-DIP; the DIP left unactuated and fixed in the ORCA digit).

Structure. A three-segment finger in which the distal hinge is printed solid or hard-coupled to the middle segment, so tendons serve only the MCP, the PIP and an abduction joint, and the distal segment becomes a closed box for fingertip sensing.

Function. Human distal hinge motion is largely tied to the middle hinge during ordinary grasping, so fixing it costs little prehensile function. In a printed finger the fixed tip instead removes the slack-prone cable loop and frees internal volume at the tip.

Mechanism. With no tendon pair to lead around the distal hinge, that segment is driven directly by the middle-joint motor, which eliminates slack accumulation there, shortens the transmission and leaves the distal joint predictable; the reclaimed space holds the tactile stack. The trade is one lost DoF and a tip that cannot conform independently to a curved surface.

Scale: organism 15 to 30 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- ORCA digits 2-5 with fixed DIP joints, 3D-printed, PLA named as the printed structural material, process not stated, Christoph 2025

References:
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259

Notes. Overlap: contrasts with blk_interphalangeal_tendon_coupled_hinge and blk_bifurcated_tendon_wrap_cascade, which couple PIP and DIP through tendons; this card is a rigid fusion instead, and adds a printed instance with sourced ranges. Fit for the library: a segment brick (vertebra or flexure family) or the tip mount that carries the tactile pad. Doubt to carry forward: the paper states that the DIP is not directly actuated in the human hand, which is wrong, the flexor digitorum profundus inserts on the distal phalanx; the engineering rationale (no slack loop, more tip volume, direct motor control) stands, the anatomy claim does not, so do not cite this card as biology. bio_scale_mm and print_scale_mm are inferred from the paper statement that the hand matches average human hand size, not reported figures. fdm_evidence empty under the strict rule: only the fingertip backplate is explicitly called FDM-printed in the readable text.
