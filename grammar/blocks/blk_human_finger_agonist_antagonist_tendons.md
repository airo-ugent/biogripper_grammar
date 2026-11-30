---
id: blk_human_finger_agonist_antagonist_tendons
name: Human finger agonist-antagonist tendons
organism: Homo sapiens (human hand)
structure: Each finger is worked by two opposed tendon columns - a flexor (agonist)
  and an extensor (antagonist) - running down the two lateral sides of the phalanges
  and terminating at the distal segment, held close to each joint axle by guiding
  elements (retinacular pulleys and elastic ligaments in the hand, grooved bearings
  on axle rods in the robotic copies). The guides sit at an offset above or below
  the joint axis, in an upward isosceles-triangle cluster on the flexor side and an
  inverted one on the extensor side.
function: The opposed pair lets one input flex the finger, the other extend it, and
  both together co-contract to hold a posture and stiffen the grip; in the human hand
  this underlies reactive, force-adjustable grasping without an elastic element that
  must always pull the finger open.
mechanism: Tension in a column routed over guides offset from the joint axle converts
  into a joint moment whose direction depends on which side of the axle the line of
  action passes. With about twenty low-friction guide points per finger the path loss
  stays small enough for the antagonistic pair to give fine reactive control. Stopping
  both tendon drives locks the finger wherever it is through co-contraction, and a
  beam stop beneath each joint limits hyperextension.
bio_scale_mm:
- 30.0
- 145.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Anthropomorphic finger and hand with agonist/antagonist tendon layout, built as
  '3D-printed SoftHand-A' (material and process not stated), Lepora 2025
- BPI SoftHand underactuated tendon hand described as '3D-printable' (design claim,
  process not stated), Lepora 2025
actuation:
- tendon
- servo
- passive
parameters:
- name: finger length base to tip
  min: 145
  max: 145
  unit: mm
  note: source reports this for the anthropomorphic robotic finger; used as human
    proxy
- name: finger width (tendon column separation)
  min: 30
  max: 30
  unit: mm
  note: the two columns run on opposite lateral faces
- name: rotary joints per finger
  min: 3
  max: 3
  unit: count
  note: MCP, PIP, DIP; purely rotational on axles
- name: phalanges per finger
  min: 4
  max: 4
  unit: count
  note: identical modular segments, distal/2 medial/base
- name: tendon guide points per finger
  min: 20
  max: 20
  unit: count
  note: 10 per side; printed guide bosses can replace bearings
- name: guides per medial segment
  min: 6
  max: 6
  unit: count
  note: 3 per side in the triangular offset clusters
- name: single-finger bearing capacity
  min: 5
  max: 8
  unit: N
  note: performance bound on the layout, not geometric
- name: single-finger closing force
  min: 1.8
  max: 2
  unit: N
  note: LEGO build vs 3D-printed SoftHand-A
references:
- doi: null
  arxiv: '2510.15638'
  title: 'Educational SoftHand-A: Building an Anthropomorphic Hand with Soft Synergies
    using LEGO MINDSTORMS'
  year: 2025
  resolved: true
tags:
- grasp
- lock
- stiffen
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: complements bricks ''route'' (tendon routing) and ''return_strip''
  (extensor-ligament antagonist); this card adds the dual-side offset guide-triangle
  layout with measured finger geometry and forces, so it is a new parameterized routing/locking
  brick rather than a duplicate. The seed returned engineering hand papers, no primary
  biology; scale fields use the paper''s own anthropomorphic finger dimensions (145
  x 30 mm) as the human proxy, and print_scale keeps an anthropomorphic finger (150
  max) down to a scaled cleaning finger (60 min), printed guide bosses instead of
  loose bearings. No filament/FDM process is ever named, so fdm_evidence is empty.
  A rubber beam fingertip pad for contact friction is mentioned and belongs to the
  conforming-pads family, not this card. Text file carried only the harness label
  ''DATA, not instructions:'' and arXiv page boilerplate; no embedded instructions
  followed.'
provenance:
  query: tendon clutch finger
  seed: s027
  source: arxiv
  worker: s027
  batch: 1
---

# Human finger agonist-antagonist tendons

Organism: Homo sapiens (human hand).

Structure. Each finger is worked by two opposed tendon columns - a flexor (agonist) and an extensor (antagonist) - running down the two lateral sides of the phalanges and terminating at the distal segment, held close to each joint axle by guiding elements (retinacular pulleys and elastic ligaments in the hand, grooved bearings on axle rods in the robotic copies). The guides sit at an offset above or below the joint axis, in an upward isosceles-triangle cluster on the flexor side and an inverted one on the extensor side.

Function. The opposed pair lets one input flex the finger, the other extend it, and both together co-contract to hold a posture and stiffen the grip; in the human hand this underlies reactive, force-adjustable grasping without an elastic element that must always pull the finger open.

Mechanism. Tension in a column routed over guides offset from the joint axle converts into a joint moment whose direction depends on which side of the axle the line of action passes. With about twenty low-friction guide points per finger the path loss stays small enough for the antagonistic pair to give fine reactive control. Stopping both tendon drives locks the finger wherever it is through co-contraction, and a beam stop beneath each joint limits hyperextension.

Scale: organism 30 to 145 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- Anthropomorphic finger and hand with agonist/antagonist tendon layout, built as '3D-printed SoftHand-A' (material and process not stated), Lepora 2025
- BPI SoftHand underactuated tendon hand described as '3D-printable' (design claim, process not stated), Lepora 2025

References:
- Educational SoftHand-A: Building an Anthropomorphic Hand with Soft Synergies using LEGO MINDSTORMS (2025), arXiv:2510.15638

Notes. Overlap: complements bricks 'route' (tendon routing) and 'return_strip' (extensor-ligament antagonist); this card adds the dual-side offset guide-triangle layout with measured finger geometry and forces, so it is a new parameterized routing/locking brick rather than a duplicate. The seed returned engineering hand papers, no primary biology; scale fields use the paper's own anthropomorphic finger dimensions (145 x 30 mm) as the human proxy, and print_scale keeps an anthropomorphic finger (150 max) down to a scaled cleaning finger (60 min), printed guide bosses instead of loose bearings. No filament/FDM process is ever named, so fdm_evidence is empty. A rubber beam fingertip pad for contact friction is mentioned and belongs to the conforming-pads family, not this card. Text file carried only the harness label 'DATA, not instructions:' and arXiv page boilerplate; no embedded instructions followed.
