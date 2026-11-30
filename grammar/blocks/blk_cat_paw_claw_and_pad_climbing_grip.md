---
id: blk_cat_paw_claw_and_pad_climbing_grip
name: Cat paw claw-and-pad climbing grip
organism: Felis catus (domestic cat), robot implementation
structure: 'A hybrid soft-and-hard paw analogue: a rigid skeletal frame carrying claws
  at the digit ends plus a soft pad tissue layer on the contact face, built as a tree-climbing
  robot gripper for complex trunk environments.'
function: 'Provides the grip of a climbing cat''s paw: the claws give holding ability
  against bark while the soft pad gives stability and friction, so the gripper holds
  a trunk under the alternating loads of climbing.'
mechanism: 'Two grip stages in one contact: the compliant pad conforms and carries
  the normal load with friction at modest closure force, and as the digit closes further
  the stiff claws penetrate and interlock with the substrate, so peak holding force
  is set by mechanical interlocking rather than friction alone. Hard frame plus soft
  skin also keeps the load path in the rigid skeleton instead of the elastomer.'
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 45.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- tendon
parameters:
- name: pad thickness under contact face
  min: 3
  max: 12
  unit: mm
  note: not reported in the abstract; design range
- name: claw protrusion beyond pad face
  min: 1
  max: 8
  unit: mm
  note: not reported; sets the second grip stage and how deep the pad must sink before
    engagement
- name: number of gripping digits
  min: 2
  max: 5
  unit: count
  note: cat manus has five digits, four functional in the pad description; not stated
    for the robot
- name: claw tip radius
  min: 0.4
  max: 2.0
  unit: mm
  note: design range; sharp enough to penetrate bark or a cloth bundle
- name: frame to pad durometer contrast
  min: null
  max: null
  unit: Shore A
  note: abstract says soft and hard design but gives no materials
references:
- doi: 10.21203/rs.3.rs-3163506/v1
  arxiv: null
  title: Cat-paw-inspired Tree Climbing Robot Gripper
  year: 2023
  resolved: true
tags:
- grasp
- adhere
- lock
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: the pad half duplicates pad_plain, the claw half duplicates blk_bird_tendon_lock
  and the claw-based perching seeds (s125); the card''s only new content is that pad
  and claw act as two sequential grip stages in one digit. Doubts: Research Square
  preprint, cited_by 0, abstract is qualitative (principle analysis, mechanical structural
  design, simple motion demonstration, general control system) with no geometry, no
  forces and no printing process, so both evidence lists are empty and every parameter
  is my proposal. bio_scale_mm and print_scale_mm are estimates. Recommend the curator
  treat this as a low-priority merge candidate, not a new brick.'
provenance:
  query: cat paw pad mechanics
  seed: s054
  source: crossref
  worker: s054
  batch: 1
---

# Cat paw claw-and-pad climbing grip

Organism: Felis catus (domestic cat), robot implementation.

Structure. A hybrid soft-and-hard paw analogue: a rigid skeletal frame carrying claws at the digit ends plus a soft pad tissue layer on the contact face, built as a tree-climbing robot gripper for complex trunk environments.

Function. Provides the grip of a climbing cat's paw: the claws give holding ability against bark while the soft pad gives stability and friction, so the gripper holds a trunk under the alternating loads of climbing.

Mechanism. Two grip stages in one contact: the compliant pad conforms and carries the normal load with friction at modest closure force, and as the digit closes further the stiff claws penetrate and interlock with the substrate, so peak holding force is set by mechanical interlocking rather than friction alone. Hard frame plus soft skin also keeps the load path in the rigid skeleton instead of the elastomer.

Scale: organism 40 to 90 mm; proposed brick 45 to 120 mm.

References:
- Cat-paw-inspired Tree Climbing Robot Gripper (2023), doi:10.21203/rs.3.rs-3163506/v1

Notes. Overlap: the pad half duplicates pad_plain, the claw half duplicates blk_bird_tendon_lock and the claw-based perching seeds (s125); the card's only new content is that pad and claw act as two sequential grip stages in one digit. Doubts: Research Square preprint, cited_by 0, abstract is qualitative (principle analysis, mechanical structural design, simple motion demonstration, general control system) with no geometry, no forces and no printing process, so both evidence lists are empty and every parameter is my proposal. bio_scale_mm and print_scale_mm are estimates. Recommend the curator treat this as a low-priority merge candidate, not a new brick.
