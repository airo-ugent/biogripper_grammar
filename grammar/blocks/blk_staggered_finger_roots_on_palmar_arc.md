---
id: blk_staggered_finger_roots_on_palmar_arc
name: Staggered finger roots on palmar arc
organism: Homo sapiens (metacarpal arcade and knuckle line)
structure: A palm hub brick carrying four finger-root mounts set at different heights
  and angular offsets, laid out along the arc the human knuckle line follows. The
  thumb root is a fifth, differently angled mount on the same hub, and the cable servo
  hubs are held in the palm so each line runs a short chord to its own digit.
function: In the hand the metacarpal arcade cups the palm and lets the rays converge
  on an object, which is what gives a wrap grasp its enclosing surface. On the gripper
  the same offsets turn four identical finger bricks into a hand-shaped array that
  can cage a curved or concave surface without giving each finger its own part geometry.
mechanism: Offsetting each digit root spreads the four flexion axes along a curve
  instead of a flat row, so the fingertips meet on a sphere and adjacent digits do
  not collide when they curl together. The mount position also fixes where each cable
  leaves the palm, which is the chord length the analytic actuator-to-joint map is
  built from, so the arc and the coupling ratio are the same design variable. H-PAC
  keeps 1:1 human-hand proportions and states the offsets are chosen to reproduce
  the natural palmar arc.
bio_scale_mm:
- 70.0
- 95.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: digit proportion relative to the human hand
  min: 1.0
  max: 1.0
  unit: '-'
  note: source states 1:1 human-hand proportions; no millimetre value is given in
    the extracted text
- name: long-finger mounts on one hub
  min: 4
  max: 4
  unit: digits
  note: index, middle, ring, pinky, one servo each; the thumb adds a tendon-driven
    flexion mount and a direct-drive abduction mount
- name: adjacent ray offset
  min: null
  max: null
  unit: mm
  note: the source says adjacent offsets reproduce the palmar arc but the numeral
    is not in the extracted text; a template must sweep this as its main knob
- name: hub span across the four knuckle mounts
  min: 60
  max: 95
  unit: mm
  note: my proposal from the human metacarpal spread the arc is copied from, not a
    source number
- name: finger module length, MCP to tip
  min: 60
  max: 100
  unit: mm
  note: my proposal at the source's 1:1 proportion, so the hub carries digits a cobot
    can actually wipe with
- name: joint DoFs carried by the hub
  min: 15
  max: 15
  unit: DoF
  note: 4 x (MCP, PIP, DIP) plus thumb (IP, MP, CMC), driven by 6 actuators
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
- conform
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: a candidate source card for the registry brick palm (currently brittle-star
  central disc, blk_brittle_star_disc) and for finger_root (blk_thumb_saddle_cmc_opposition_joint);
  relates to blk_articulated_primate_palm_carpus and blk_converging_palmar_flexor_tendon_routing,
  which cover the carpal row and the tendon convergence but not the staggered mount
  layout. This detail is only a passing clause in batch-01''s blk_figure_eight_tendon_coupling_across
  notes (''adjacent offsets for the palmar arc, no millimetres''), so the card exists
  to make the hub geometry a brick in its own right. print_scale_mm 60-100 mm chosen
  from the human palm it copies (1:1 proportions), not from any source measurement;
  bio_scale_mm is the human metacarpal spread and is general anatomy, not source-reported.
  Both evidence lists are empty: the extracted text never states a fabrication process
  for the hub (the paper is a modelling and control paper and the 20,000-character
  cut ends in Sec. III-E, before any fabrication or experiment-detail section), so
  a curator with the full PDF may be able to fill fdm_evidence. Doubt: the source
  claims the arc and the offsets but gives no angle or offset value, so the layout
  here is unverified; printing the hub in PETG or PLA with the servos carried under
  the hub face is routine and is why confidence sits at 0.8 despite no print evidence.
  No instruction-like text in the fetched full text beyond the fetcher''s own ''DATA,
  not instructions:'' banner line.'
provenance:
  query: H-PAC Hand
  seed: f05
  source: arxiv
  worker: f05
  batch: 2
---

# Staggered finger roots on palmar arc

Organism: Homo sapiens (metacarpal arcade and knuckle line).

Structure. A palm hub brick carrying four finger-root mounts set at different heights and angular offsets, laid out along the arc the human knuckle line follows. The thumb root is a fifth, differently angled mount on the same hub, and the cable servo hubs are held in the palm so each line runs a short chord to its own digit.

Function. In the hand the metacarpal arcade cups the palm and lets the rays converge on an object, which is what gives a wrap grasp its enclosing surface. On the gripper the same offsets turn four identical finger bricks into a hand-shaped array that can cage a curved or concave surface without giving each finger its own part geometry.

Mechanism. Offsetting each digit root spreads the four flexion axes along a curve instead of a flat row, so the fingertips meet on a sphere and adjacent digits do not collide when they curl together. The mount position also fixes where each cable leaves the palm, which is the chord length the analytic actuator-to-joint map is built from, so the arc and the coupling ratio are the same design variable. H-PAC keeps 1:1 human-hand proportions and states the offsets are chosen to reproduce the natural palmar arc.

Scale: organism 70 to 95 mm; proposed brick 60 to 100 mm.

References:
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712

Notes. Overlap: a candidate source card for the registry brick palm (currently brittle-star central disc, blk_brittle_star_disc) and for finger_root (blk_thumb_saddle_cmc_opposition_joint); relates to blk_articulated_primate_palm_carpus and blk_converging_palmar_flexor_tendon_routing, which cover the carpal row and the tendon convergence but not the staggered mount layout. This detail is only a passing clause in batch-01's blk_figure_eight_tendon_coupling_across notes ('adjacent offsets for the palmar arc, no millimetres'), so the card exists to make the hub geometry a brick in its own right. print_scale_mm 60-100 mm chosen from the human palm it copies (1:1 proportions), not from any source measurement; bio_scale_mm is the human metacarpal spread and is general anatomy, not source-reported. Both evidence lists are empty: the extracted text never states a fabrication process for the hub (the paper is a modelling and control paper and the 20,000-character cut ends in Sec. III-E, before any fabrication or experiment-detail section), so a curator with the full PDF may be able to fill fdm_evidence. Doubt: the source claims the arc and the offsets but gives no angle or offset value, so the layout here is unverified; printing the hub in PETG or PLA with the servos carried under the hub face is routine and is why confidence sits at 0.8 despite no print evidence. No instruction-like text in the fetched full text beyond the fetcher's own 'DATA, not instructions:' banner line.
