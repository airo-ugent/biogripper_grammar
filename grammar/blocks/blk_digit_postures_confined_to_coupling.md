---
id: blk_digit_postures_confined_to_coupling
name: Digit postures confined to coupling synergy
organism: Homo sapiens (intertendinous coupling of the long fingers; postural synergy
  abstraction)
structure: One cable per long digit, crossing itself between the pulleys of adjacent
  joints so three hinges follow one servo through a fixed relation; the whole hand
  is six such relations. Written as a matrix, only fifteen entries are non-zero and
  each is a function of a single commanded angle, so one column predicts one finger's
  three joint angles.
function: 'It means the hand can pose only the postures its routing allows: an arbitrary
  fifteen-joint target is not independently commandable, only the coupled curls the
  cables define. For a brick library that constraint is the product - a pair of coupled
  bricks ships with a small, checkable vocabulary of reproducible postures, so a template
  can publish the posture set it can actually hit.'
mechanism: 'Forward use predicts the reachable posture from the six commands; inverse
  use takes a desired posture, clips it to the calibrated envelope, and solves the
  single-servo relation blockwise, falling back to a least-squares pseudoinverse when
  the target sits off the coupling manifold. The relations are analytic functions
  of the routing geometry, so one parameter set drives every task with no task-specific
  retuning, and posture error after the elasticity correction stayed below a quarter
  of a degree on the tested joints. The block-sparse structure is what makes all of
  this cheap enough for an embedded controller: a host computer maps and compensates,
  a microcontroller ramps six position-controlled servos on one shared motion clock.'
bio_scale_mm:
- 55.0
- 100.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: actuators
  min: 6
  max: 6
  unit: servos
  note: four long fingers one each, thumb flexion one, thumb abduction one
- name: joint DoFs
  min: 15
  max: 15
  unit: DoF
  note: the underactuation ratio, 2.5 joint DoFs per actuator, is the point of the
    coupling
- name: non-zero entries in the actuator-joint map
  min: 15
  max: 15
  unit: terms
  note: block-sparse, each a function of one commanded angle only, which is what keeps
    the inverse cheap
- name: joints coupled per tendon actuator
  min: 3
  max: 3
  unit: joints
  note: long finger MCP, PIP and DIP; the thumb couples two (IP, MP) and leaves CMC
    direct-driven
- name: joint-angle ratio at matched pulley radii
  min: 1.0
  max: 1.0
  unit: '-'
  note: the equal-angle synergy case; the source's own DIP:PIP:MCP and thumb IP:MP
    ratios are stated but their numerals render blank in our scrape
- name: shared control parameter sets across tasks
  min: 1
  max: 1
  unit: sets
  note: the same protocol, motion-duration policy, actuator limits and command parameters
    are reused for every task with no retuning
- name: posture reproducibility after compensation
  min: 0.18
  max: 0.23
  unit: deg
  note: MAE on monotonic servo sweeps, index DIP 1.15 deg falling to 0.18 deg, all
    nine evaluated joints under 0.23 deg
references:
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
confidence: 0.7
status: rejected
restricted: false
notes: 'Overlap: closest existing cards are blk_figure_eight_tendon_coupling_across
  (which owns the routing geometry and the equal-angle synergy) and blk_human_finger_inter_joint_coupling
  plus blk_human_finger_underactuated_tendon; the bricks route and dxl_joint are the
  parts this would attach to. Deliberate non-duplication: this card is about the consequence
  of the coupling rather than the cable path - the reachable synergy manifold, the
  block-sparse 15-term map, blockwise or pseudoinverse inversion, jointwise clipping
  and one shared parameter set across all tasks - none of which the batch-01 cards
  treat as a brick-level spec. It also absorbs the synchronised shared motion duration
  (all six servos on one ramp time to avoid abrupt tendon-load steps), which batch-01
  lists only as a parameter under blk_coaxial_direct_driven_thumb_cmc; I fold it into
  the mechanism sentence rather than give it its own card because the paper reports
  no duration value. Caveats: the biological anchor is an abstraction - human intertendinous
  coupling produces soft, not fixed-angle, synergy - so the equal-ratio claim is engineering,
  not anatomy, and a real finger curls its joints through unequal angles. print_scale_mm
  60-110 mm follows the source''s 1:1 human proportion for one digit module plus its
  hub-side column; bio_scale_mm is general human finger anatomy, not source-reported.
  Both evidence lists empty: no fabrication process appears in the extracted text,
  which ends in Sec. III-E before any fabrication section. No instruction-like text
  found beyond the fetcher''s ''DATA, not instructions:'' banner.'
provenance:
  query: H-PAC Hand
  seed: f05
  source: arxiv
  worker: f05
  batch: 2
---

# Digit postures confined to coupling synergy

Organism: Homo sapiens (intertendinous coupling of the long fingers; postural synergy abstraction).

Structure. One cable per long digit, crossing itself between the pulleys of adjacent joints so three hinges follow one servo through a fixed relation; the whole hand is six such relations. Written as a matrix, only fifteen entries are non-zero and each is a function of a single commanded angle, so one column predicts one finger's three joint angles.

Function. It means the hand can pose only the postures its routing allows: an arbitrary fifteen-joint target is not independently commandable, only the coupled curls the cables define. For a brick library that constraint is the product - a pair of coupled bricks ships with a small, checkable vocabulary of reproducible postures, so a template can publish the posture set it can actually hit.

Mechanism. Forward use predicts the reachable posture from the six commands; inverse use takes a desired posture, clips it to the calibrated envelope, and solves the single-servo relation blockwise, falling back to a least-squares pseudoinverse when the target sits off the coupling manifold. The relations are analytic functions of the routing geometry, so one parameter set drives every task with no task-specific retuning, and posture error after the elasticity correction stayed below a quarter of a degree on the tested joints. The block-sparse structure is what makes all of this cheap enough for an embedded controller: a host computer maps and compensates, a microcontroller ramps six position-controlled servos on one shared motion clock.

Scale: organism 55 to 100 mm; proposed brick 60 to 110 mm.

References:
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712

Notes. Overlap: closest existing cards are blk_figure_eight_tendon_coupling_across (which owns the routing geometry and the equal-angle synergy) and blk_human_finger_inter_joint_coupling plus blk_human_finger_underactuated_tendon; the bricks route and dxl_joint are the parts this would attach to. Deliberate non-duplication: this card is about the consequence of the coupling rather than the cable path - the reachable synergy manifold, the block-sparse 15-term map, blockwise or pseudoinverse inversion, jointwise clipping and one shared parameter set across all tasks - none of which the batch-01 cards treat as a brick-level spec. It also absorbs the synchronised shared motion duration (all six servos on one ramp time to avoid abrupt tendon-load steps), which batch-01 lists only as a parameter under blk_coaxial_direct_driven_thumb_cmc; I fold it into the mechanism sentence rather than give it its own card because the paper reports no duration value. Caveats: the biological anchor is an abstraction - human intertendinous coupling produces soft, not fixed-angle, synergy - so the equal-ratio claim is engineering, not anatomy, and a real finger curls its joints through unequal angles. print_scale_mm 60-110 mm follows the source's 1:1 human proportion for one digit module plus its hub-side column; bio_scale_mm is general human finger anatomy, not source-reported. Both evidence lists empty: no fabrication process appears in the extracted text, which ends in Sec. III-E before any fabrication section. No instruction-like text found beyond the fetcher's 'DATA, not instructions:' banner.
