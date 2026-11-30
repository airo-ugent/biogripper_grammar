---
id: blk_spherical_four_bar_two_axis_knuckle_2
name: Spherical four-bar two-axis knuckle
organism: Homo sapiens (metacarpophalangeal knuckle of the four fingers)
structure: 'A spatial four-bar loop whose four revolute axes are tangent to one common
  sphere, packed inside the knuckle under the finger base. Two inputs reach it separately:
  a flexion/extension motor at the finger root and a lateral line, held by a worm-gear
  stage, that drives the sideways splay of index, ring and little fingers together;
  the four fingers are identical modules mounted at different heights on the palm.'
function: The human knuckle provides flexion/extension plus abduction/adduction inside
  a very short volume, so the fingers can splay to fit an object and press with their
  side as well as curl.
mechanism: With all axes through the same sphere centre, the loop turns one input
  into rotation about the flexion axis and the other into rotation about the abduction
  axis without cross-talk, so the two DOFs stay decoupled in the footprint of a single
  joint and one motor can be left out of the space. The worm gear holds the chosen
  splay angle without power. Because the lateral line is shared, one servo produces
  a whole-hand spread synergy.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Spherical four-bar MCP module inside a linkage-driven hand built with 3D-printed
  parts and five worm gears (process not stated), Wu et al. 2026
actuation:
- servo
- passive
parameters:
- name: pitch-sphere radius of the four axes
  min: 10.0
  max: 22.0
  unit: mm
  note: not given in the source; bounded by a knuckle of a 235 mm hand and proposed
    as a template span
- name: revolute axes in the spherical loop
  min: 4.0
  max: 4.0
  unit: axes
  note: all tangent to one sphere, which is what decouples Flex/Ext from Abd/Add
- name: height offset between adjacent finger bases
  min: 5.0
  max: 25.0
  unit: mm
  note: source mounts the four identical fingers at varying heights to match natural
    posture; numbers proposed
- name: fingers splayed by one lateral servo
  min: 3.0
  max: 3.0
  unit: fingers
  note: index, ring and little share one lateral actuator; 2 lateral motors in total
    in the hand
- name: hand width across the knuckle row
  min: 110.0
  max: 110.0
  unit: mm
  note: prototype width, the span a palm-mounted knuckle row must fit
- name: hand depth available for the joint stack
  min: 60.0
  max: 60.0
  unit: mm
  note: prototype depth; the source chose the spherical loop because differential
    bevel gears need two motors at once
references:
- doi: null
  arxiv: '2606.14250'
  title: 'SyLink Hand: A Synergy-Inspired Linkage-Driven Anthropomorphic Hand for
    Human-Like Dexterity'
  year: 2026
  resolved: true
tags:
- grasp
- conform
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: same anatomy as blk_human_metacarpophalangeal_knuckle_joint (merged)
  and blk_mammalian_digit_condylar_hinge_joint, and it competes directly with blk_four_bar_knuckle_with_tendon_phalanges;
  the new content is an FDM-sized spatial-linkage implementation that decouples two
  DOFs with one actuator per DOF and self-holds the splay through a worm gear, where
  prior knuckle bricks give a hinge or a tendon route. Print_scale_mm taken as a knuckle
  brick 25-45 mm across: the source''s hand is 235 mm long and 60 mm deep, so the
  knuckle occupies roughly an eighth of the hand length; a smaller cobot finger keeps
  that proportion. Confidence is below the planar card because four concurrent axes
  need printed pins, bushings and tight angular tolerances, and PLA/PETG creep at
  the joint is the main risk; the shared lateral line also means one finger''s splay
  drags its neighbours unless a detent is printed. Only ''3D-printed'' is stated by
  the source, so the evidence sits in other_print_evidence. No instruction found in
  the fetched text beyond arXiv page boilerplate.'
provenance:
  query: four-bar finger
  seed: k002
  source: arxiv
  worker: k002
  batch: 2
---

# Spherical four-bar two-axis knuckle

Organism: Homo sapiens (metacarpophalangeal knuckle of the four fingers).

Structure. A spatial four-bar loop whose four revolute axes are tangent to one common sphere, packed inside the knuckle under the finger base. Two inputs reach it separately: a flexion/extension motor at the finger root and a lateral line, held by a worm-gear stage, that drives the sideways splay of index, ring and little fingers together; the four fingers are identical modules mounted at different heights on the palm.

Function. The human knuckle provides flexion/extension plus abduction/adduction inside a very short volume, so the fingers can splay to fit an object and press with their side as well as curl.

Mechanism. With all axes through the same sphere centre, the loop turns one input into rotation about the flexion axis and the other into rotation about the abduction axis without cross-talk, so the two DOFs stay decoupled in the footprint of a single joint and one motor can be left out of the space. The worm gear holds the chosen splay angle without power. Because the lateral line is shared, one servo produces a whole-hand spread synergy.

Scale: organism 15 to 30 mm; proposed brick 25 to 45 mm.

Other print evidence (not FDM):
- Spherical four-bar MCP module inside a linkage-driven hand built with 3D-printed parts and five worm gears (process not stated), Wu et al. 2026

References:
- SyLink Hand: A Synergy-Inspired Linkage-Driven Anthropomorphic Hand for Human-Like Dexterity (2026), arXiv:2606.14250

Notes. Overlap: same anatomy as blk_human_metacarpophalangeal_knuckle_joint (merged) and blk_mammalian_digit_condylar_hinge_joint, and it competes directly with blk_four_bar_knuckle_with_tendon_phalanges; the new content is an FDM-sized spatial-linkage implementation that decouples two DOFs with one actuator per DOF and self-holds the splay through a worm gear, where prior knuckle bricks give a hinge or a tendon route. Print_scale_mm taken as a knuckle brick 25-45 mm across: the source's hand is 235 mm long and 60 mm deep, so the knuckle occupies roughly an eighth of the hand length; a smaller cobot finger keeps that proportion. Confidence is below the planar card because four concurrent axes need printed pins, bushings and tight angular tolerances, and PLA/PETG creep at the joint is the main risk; the shared lateral line also means one finger's splay drags its neighbours unless a detent is printed. Only '3D-printed' is stated by the source, so the evidence sits in other_print_evidence. No instruction found in the fetched text beyond arXiv page boilerplate.
