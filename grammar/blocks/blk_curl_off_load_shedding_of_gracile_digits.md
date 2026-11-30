---
id: blk_curl_off_load_shedding_of_gracile_digits
name: Curl-off load shedding of gracile digits
organism: Daubentonia madagascariensis (aye-aye)
structure: 'The foraging hand carries exceptionally long, gracile fingers that the
  animal never flattens onto a support: on level ground and on a 30-degree runway
  the fingers stay curled up off the substrate, and the hand is lifted straight off
  the surface rather than pushed off with the digits.'
function: The aye-aye is among the largest primates that descend head-first, which
  loads the hand badly, yet it moves on branches without breaking the fingers that
  are its feeding tool. Curling the digits and shifting weight back keeps the manipulator
  fingers out of the load path while the palm and the foot digits carry the animal.
mechanism: 'Simultaneous video and pressure recording on five adults showed digit
  pressures that were negligible and significantly below palm and pedal-digit pressures,
  so the load path bypasses the slender fingers entirely. Two behaviours do this:
  passive curl, which turns a would-be axial load into a hook around the support,
  and normal-to-surface lift-off instead of toe-off, which removes the shear that
  would buckle a thin rod. The animal also descended head-first significantly slower
  than it moved on other slopes, i.e. it throttles speed to protect the digits.'
bio_scale_mm:
- 50.0
- 110.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: slope of the instrumented runway tested
  min: 0
  max: 30
  unit: deg
  note: 'Sourced: Kivell 2010 tested horizontal locomotion and ascent/descent on a
    30-degree runway.'
- name: passive curl angle of the unloaded finger
  min: 60
  max: 130
  unit: deg
  note: Proposed template; Kivell reports 'consistently curled' without an angle.
- name: withdrawal angle of the loaded hand from the surface
  min: 70
  max: 90
  unit: deg
  note: Proposed from 'lifted their hands vertically off the substrate instead of
    toe-off'.
- name: restoring stiffness of the curl spring
  min: 0.05
  max: 0.5
  unit: N/mm
  note: Proposed; the library's return_strip antagonist sets this range.
- name: tendon force to hold the finger straight under load
  min: null
  max: null
  unit: N
  note: Not in the abstract.
- name: digit pressure relative to palm pressure
  min: null
  max: null
  unit: '-'
  note: 'Sourced only qualitatively: digit pressures were negligible and significantly
    less than palm pressures.'
- name: approach speed ratio on the steepest descent
  min: null
  max: null
  unit: '-'
  note: Kivell reports significantly slower head-first descent; no value in the abstract.
references:
- doi: 10.1242/jeb.040014
  arxiv: null
  title: Hand and foot pressures in the aye-aye (Daubentonia madagascariensis) reveal
    novel biomechanical trade-offs required for walking on gracile digits
  year: 2010
  resolved: true
- doi: 10.1016/j.birob.2023.100134
  arxiv: null
  title: Aye-aye middle finger kinematic modeling and motion tracking during tap-scanning
  year: 2023
  resolved: true
tags:
- reach
- lock
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'The engineering content is a design rule rather than a shape: a very slender
  reach finger must be unloaded whenever it is not probing, so it is printed pre-curved
  and held curled by a return strip, extending only on a tendon pull, and it is withdrawn
  normal to the surface rather than dragged. Overlaps blk_return_strip (extensor ligament
  abstraction, family antagonist) and the hooked-toe/perch bricks blk_hooked_toes_for_dynamic_perch_capture
  and blk_perching_claw_hook_form_closure for the curled-hook load path; differs in
  that its purpose is protecting a thin probe, not gripping. Also pairs with blk_follow_the_leader_telescoping_gap_entry
  as the retreat half of a gap-entry cycle. bio_scale_mm [50,110] mm is the finger/hand
  functional unit and is my estimate - Kivell gives subjects as five adult aye-ayes
  and no dimension in the abstract; print_scale_mm [60,140] mm sized as a cobot reach
  finger on the existing root/flexure chain. No source printed this, so both evidence
  lists are empty. Highest-confidence card of the batch because the mechanism is geometry
  plus a passive spring, trivially reproduced in TPU.'
provenance:
  query: aye-aye third finger foraging
  seed: c013
  source: openalex
  worker: c013
  batch: 2
---

# Curl-off load shedding of gracile digits

Organism: Daubentonia madagascariensis (aye-aye).

Structure. The foraging hand carries exceptionally long, gracile fingers that the animal never flattens onto a support: on level ground and on a 30-degree runway the fingers stay curled up off the substrate, and the hand is lifted straight off the surface rather than pushed off with the digits.

Function. The aye-aye is among the largest primates that descend head-first, which loads the hand badly, yet it moves on branches without breaking the fingers that are its feeding tool. Curling the digits and shifting weight back keeps the manipulator fingers out of the load path while the palm and the foot digits carry the animal.

Mechanism. Simultaneous video and pressure recording on five adults showed digit pressures that were negligible and significantly below palm and pedal-digit pressures, so the load path bypasses the slender fingers entirely. Two behaviours do this: passive curl, which turns a would-be axial load into a hook around the support, and normal-to-surface lift-off instead of toe-off, which removes the shear that would buckle a thin rod. The animal also descended head-first significantly slower than it moved on other slopes, i.e. it throttles speed to protect the digits.

Scale: organism 50 to 110 mm; proposed brick 60 to 140 mm.

References:
- Hand and foot pressures in the aye-aye (Daubentonia madagascariensis) reveal novel biomechanical trade-offs required for walking on gracile digits (2010), doi:10.1242/jeb.040014
- Aye-aye middle finger kinematic modeling and motion tracking during tap-scanning (2023), doi:10.1016/j.birob.2023.100134

Notes. The engineering content is a design rule rather than a shape: a very slender reach finger must be unloaded whenever it is not probing, so it is printed pre-curved and held curled by a return strip, extending only on a tendon pull, and it is withdrawn normal to the surface rather than dragged. Overlaps blk_return_strip (extensor ligament abstraction, family antagonist) and the hooked-toe/perch bricks blk_hooked_toes_for_dynamic_perch_capture and blk_perching_claw_hook_form_closure for the curled-hook load path; differs in that its purpose is protecting a thin probe, not gripping. Also pairs with blk_follow_the_leader_telescoping_gap_entry as the retreat half of a gap-entry cycle. bio_scale_mm [50,110] mm is the finger/hand functional unit and is my estimate - Kivell gives subjects as five adult aye-ayes and no dimension in the abstract; print_scale_mm [60,140] mm sized as a cobot reach finger on the existing root/flexure chain. No source printed this, so both evidence lists are empty. Highest-confidence card of the batch because the mechanism is geometry plus a passive spring, trivially reproduced in TPU.
