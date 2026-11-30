---
id: blk_preloaded_scissor_grip_pads
name: Preloaded scissor grip pads
organism: none (pure mechanical scissor frame; this seed returned no biological source)
structure: Two opposed grip pads linked by a chained scissor frame, made of one full
  scissor-like element plus two half elements chained so the pivoting joint stays
  fixed while the pads close, with the pads given a curved profile to shorten the
  arms and torsion springs at the pivots.
function: Gives a passive tool a predictable, straight-line grasp interface that an
  underactuated parallel jaw can seize and hold without the tool skewing in the fingers,
  and keeps the tool's rotation centre fixed so a coaxial lock or driver stays on
  axis. On release the elastic elements push the pads back apart, so the tool re-strokes
  itself between jaw cycles.
mechanism: The chained half elements constrain the pads to a fixed linear path and
  a stationary pivot, removing the wandering rotation centre of a plain scissor pair.
  The torsion springs bias the frame open, so the jaws always grip against a known
  resisting force instead of a loose linkage, which is what makes the hold repeatable
  under contact disturbance. When the jaw opens the same springs stretch the frame
  back to its open stroke, so the antagonist return needs no actuator of its own.
bio_scale_mm:
- 60.0
- 140.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence:
- Prototypes of the parent tool fabricated, process unstated in the fetched text (Hu,
  Wan, Koyama, Harada 2020)
actuation:
- host_jaw
- passive
parameters:
- name: chained scissor elements
  min: 3
  max: 3
  unit: count
  note: 'source-given: one full and two half scissor-like elements chained to keep
    the pivoting joint fixed while the pads close'
- name: pad profile
  min: null
  max: null
  unit: curved
  note: 'source-given qualitative: holding pads optimised to a curved profile to reduce
    the length of the scissor arms and make the tool compact'
- name: arm length
  min: null
  max: null
  unit: mm
  note: not in the fetched text; the paper optimises dimensions and effective stroke
    lengths outside the 20k-character window
- name: spring resisting force at pads
  min: null
  max: null
  unit: N
  note: source states the elastic elements must provide enough resistant pressure
    to be held by the gripper and to stretch the tool; numeric value not in the fetched
    text
- name: pivot offset from pad line
  min: null
  max: null
  unit: mm
  note: held constant by the chained half elements; this fixed point is where the
    ratchet unit is mounted coaxially
- name: pad spacing at open stroke
  min: null
  max: null
  unit: mm
  note: not in the fetched text; must bracket the open width of the host two-finger
    jaw
references:
- doi: 10.1109/tro.2021.3091282
  arxiv: '2006.10366'
  title: A Mechanical Screwing Tool for 2-Finger Parallel Grippers -- Design, Optimization,
    and Manipulation Policies
  year: 2020
  resolved: true
tags:
- grasp
- lock
confidence: 0.75
status: verified
restricted: false
notes: 'Second card from the same single hit: the scissor mainframe of that tool,
  separated from its ratchet lock because it is the part that makes a passive tool
  grippable and self-returning. grasp is used for the tool being grasped by the host
  jaw (the paper studies contacts and forces for stable grasping of the tool), not
  for grasping an object. REGISTRY VALUE: candidate source card for return_strip (family
  antagonist, biology extensor ligaments), which the batch brief lists as having no
  source card; the torsion-spring bias is a printed-elastic analogue of an extensor
  return. It also relates to flexure (family segment, no biology) because a printed
  monolithic flexure can replace discrete torsion springs at the pivots, which the
  source does not explore. No overlap with any promoted batch-0 card. HONESTY FLAGS:
  organism none and bio_scale_mm set equal to print_scale_mm as a schema placeholder,
  not a measured biological dimension; print_scale_mm is my estimate for a frame that
  spans a two-finger parallel jaw, not a size reported by the source. fdm_evidence
  empty because the fetched text never names a printing process. VERIFY STEP SHOULD:
  read section III-A2 onward plus the prototype comparison for the actual link ratios,
  spring rates and pad curvature.'
provenance:
  query: ratchet robotic finger
  seed: s024
  source: arxiv
  worker: s024
  batch: 1
---

# Preloaded scissor grip pads

Organism: none (pure mechanical scissor frame; this seed returned no biological source).

Structure. Two opposed grip pads linked by a chained scissor frame, made of one full scissor-like element plus two half elements chained so the pivoting joint stays fixed while the pads close, with the pads given a curved profile to shorten the arms and torsion springs at the pivots.

Function. Gives a passive tool a predictable, straight-line grasp interface that an underactuated parallel jaw can seize and hold without the tool skewing in the fingers, and keeps the tool's rotation centre fixed so a coaxial lock or driver stays on axis. On release the elastic elements push the pads back apart, so the tool re-strokes itself between jaw cycles.

Mechanism. The chained half elements constrain the pads to a fixed linear path and a stationary pivot, removing the wandering rotation centre of a plain scissor pair. The torsion springs bias the frame open, so the jaws always grip against a known resisting force instead of a loose linkage, which is what makes the hold repeatable under contact disturbance. When the jaw opens the same springs stretch the frame back to its open stroke, so the antagonist return needs no actuator of its own.

Scale: organism 60 to 140 mm; proposed brick 60 to 140 mm.

Other print evidence (not FDM):
- Prototypes of the parent tool fabricated, process unstated in the fetched text (Hu, Wan, Koyama, Harada 2020)

References:
- A Mechanical Screwing Tool for 2-Finger Parallel Grippers -- Design, Optimization, and Manipulation Policies (2020), doi:10.1109/tro.2021.3091282

Notes. Second card from the same single hit: the scissor mainframe of that tool, separated from its ratchet lock because it is the part that makes a passive tool grippable and self-returning. grasp is used for the tool being grasped by the host jaw (the paper studies contacts and forces for stable grasping of the tool), not for grasping an object. REGISTRY VALUE: candidate source card for return_strip (family antagonist, biology extensor ligaments), which the batch brief lists as having no source card; the torsion-spring bias is a printed-elastic analogue of an extensor return. It also relates to flexure (family segment, no biology) because a printed monolithic flexure can replace discrete torsion springs at the pivots, which the source does not explore. No overlap with any promoted batch-0 card. HONESTY FLAGS: organism none and bio_scale_mm set equal to print_scale_mm as a schema placeholder, not a measured biological dimension; print_scale_mm is my estimate for a frame that spans a two-finger parallel jaw, not a size reported by the source. fdm_evidence empty because the fetched text never names a printing process. VERIFY STEP SHOULD: read section III-A2 onward plus the prototype comparison for the actual link ratios, spring rates and pad curvature.
