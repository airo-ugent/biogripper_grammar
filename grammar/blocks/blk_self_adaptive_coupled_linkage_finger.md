---
id: blk_self_adaptive_coupled_linkage_finger
name: Self-adaptive coupled linkage finger
organism: none surveyed (engineered underactuated finger; self-adaptive is the linkage
  literature's term, not a biological claim made in the record)
structure: 'Title-level record: an underactuated finger whose phalanges are driven
  by one coupled linkage train that is also self-adaptive, meaning the joints can
  re-sequence under contact load instead of holding a fixed angle ratio. In the same
  class of finger the parts are bars, shafts, driving wheels, return springs and limit
  blocks.'
function: 'No organism. The finger must wrap objects of unknown shape and size from
  a single input, so adaptivity is bought back inside a rigid chain: contact that
  stalls one segment sends the remaining input motion to the next joint, ending in
  an enveloping posture rather than the one fixed curve a hard four-bar chain traces.'
mechanism: 'Only the title is readable, so the mechanism is stated from the name it
  carries plus what the class of finger contains: coupling bars set a default angle
  ratio between phalanges, and a load-release element - a spring at a joint or a limit
  block that lets a link stop while its neighbour continues - changes which segment
  advances. That is the missing half of card 1, which is hard-coupled and therefore
  non-conforming. The MCG 2023 abstract (reference 2, same finger class) shows the
  parts count: four linkages, three springs, two limit blocks, two driving wheels,
  three phalanges.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: phalanges
  min: 3
  max: 3
  unit: count
  note: from the MCG 2023 abstract, reference 2; Yue 2023 reports no count
- name: coupling_links
  min: 3
  max: 4
  unit: count
  note: MCG lists four linkages; card 1's equivalent chain uses three four-bars, so
    a template can span three to four bars per finger
- name: release_springs
  min: 1
  max: 3
  unit: count
  note: MCG lists three springs; this is the parameter that buys back conformity,
    and a printed TPU leaf spring can replace a coil spring
- name: limit_blocks
  min: 2
  max: 2
  unit: count
  note: MCG lists two limit blocks - the joint stops that define which segment stalls
    first
- name: self_adaptive_joints
  min: 1
  max: 2
  unit: count
  note: 'which phalanx is allowed to adapt is a design choice: the class names middle-phalanx
    and distal-phalanx self-adaptive modes separately'
- name: input_dof
  min: 1
  max: 2
  unit: count
  note: 'honest flag: MCG uses two motors, so the published class is not strictly
    single-servo; the one-input claim comes from the underactuated-linkage framing
    of the abstract'
references:
- doi: 10.1109/irce59430.2023.10255048
  arxiv: null
  title: Design and Motion Analysis of an Underactuated Finger Based on the Coupled
    and Self-Adaptive Linkage Mechanism
  year: 2023
  resolved: true
- doi: 10.3390/app13095550
  arxiv: null
  title: Multi-Mode Compound Grasping Robot Finger Driven by Linkage
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'POINTER CARD - Yue 2023 has an empty abstract field and no text_file in this
  seed, so its title supplies the mechanism concept and every component count in parameters
  comes from reference 2, the MCG 2023 abstract, which is labelled per parameter;
  no print evidence exists in either record, so both evidence lists are empty and
  promotion criterion 1 is unmet. The MCG paper belongs to sibling seeds k010 and
  k014 (full text cached at experiments/scout/batch-02/hits/k014/02.txt), so the k014
  worker should produce the rich version of this card and the curator should merge
  mine into it rather than promote it. OVERLAP: closest to the parked blk_single_servo_linkage_coupled_finger
  (same single-input coupled-joint idea) and it is the complement of blk_single_dof_four_bar_finger_linkage,
  whose own notes complain that a rigid linkage traces one curve and will not conform
  over a curved or concave target - this brick is the fix for that objection. It also
  does the job of blk_buckling_planta_adaptive_finger (adaptive without linkages,
  by buckling) and of the auxetic orientation-tuned caging finger (conformity by structure),
  so three routes to adaptive wrap now exist and the curator should pick one or two.
  WHY WORTH THE FULL TEXT: the title promises a motion analysis, so the paper should
  give the coupling ratio and the stall condition - the two numbers a template needs
  - hence a recommended follow-up seed rather than a discard.'
provenance:
  query: coupled linkage finger mechanism 3D printed
  seed: k011
  source: crossref
  worker: k011
  batch: 2
---

# Self-adaptive coupled linkage finger

Organism: none surveyed (engineered underactuated finger; self-adaptive is the linkage literature's term, not a biological claim made in the record).

Structure. Title-level record: an underactuated finger whose phalanges are driven by one coupled linkage train that is also self-adaptive, meaning the joints can re-sequence under contact load instead of holding a fixed angle ratio. In the same class of finger the parts are bars, shafts, driving wheels, return springs and limit blocks.

Function. No organism. The finger must wrap objects of unknown shape and size from a single input, so adaptivity is bought back inside a rigid chain: contact that stalls one segment sends the remaining input motion to the next joint, ending in an enveloping posture rather than the one fixed curve a hard four-bar chain traces.

Mechanism. Only the title is readable, so the mechanism is stated from the name it carries plus what the class of finger contains: coupling bars set a default angle ratio between phalanges, and a load-release element - a spring at a joint or a limit block that lets a link stop while its neighbour continues - changes which segment advances. That is the missing half of card 1, which is hard-coupled and therefore non-conforming. The MCG 2023 abstract (reference 2, same finger class) shows the parts count: four linkages, three springs, two limit blocks, two driving wheels, three phalanges.

Scale: organism 0 to 0 mm; proposed brick 50 to 90 mm.

References:
- Design and Motion Analysis of an Underactuated Finger Based on the Coupled and Self-Adaptive Linkage Mechanism (2023), doi:10.1109/irce59430.2023.10255048
- Multi-Mode Compound Grasping Robot Finger Driven by Linkage (2023), doi:10.3390/app13095550

Notes. POINTER CARD - Yue 2023 has an empty abstract field and no text_file in this seed, so its title supplies the mechanism concept and every component count in parameters comes from reference 2, the MCG 2023 abstract, which is labelled per parameter; no print evidence exists in either record, so both evidence lists are empty and promotion criterion 1 is unmet. The MCG paper belongs to sibling seeds k010 and k014 (full text cached at experiments/scout/batch-02/hits/k014/02.txt), so the k014 worker should produce the rich version of this card and the curator should merge mine into it rather than promote it. OVERLAP: closest to the parked blk_single_servo_linkage_coupled_finger (same single-input coupled-joint idea) and it is the complement of blk_single_dof_four_bar_finger_linkage, whose own notes complain that a rigid linkage traces one curve and will not conform over a curved or concave target - this brick is the fix for that objection. It also does the job of blk_buckling_planta_adaptive_finger (adaptive without linkages, by buckling) and of the auxetic orientation-tuned caging finger (conformity by structure), so three routes to adaptive wrap now exist and the curator should pick one or two. WHY WORTH THE FULL TEXT: the title promises a motion analysis, so the paper should give the coupling ratio and the stall condition - the two numbers a template needs - hence a recommended follow-up seed rather than a discard.
