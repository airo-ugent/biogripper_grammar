---
id: blk_idle_stroke_stopper_four_bar_scoop
name: Idle-stroke stopper four-bar scoop switch
organism: none surveyed (engineered two-stage stopper; it reproduces the human move
  of pressing a fingertip flat on a table and letting the surplus travel tip the segment
  up)
structure: A stopper shoulder on the push link riding past a second stopper on a triangular
  block, backed by a tension spring, in series with a four-bar push-link pair that
  couples the rocker's rotation to the distal phalanx, plus a pre-tightened torsion
  spring and a chute limit setting the initial posture.
function: Turns one continuous linear input into two postures in sequence, a vertical
  pinch and then an outward-tilted scoop, with no sensor, no second motor and no controller.
  The mode change is decided by the reaction force of the surface the finger is pressed
  against.
mechanism: 'The first 16 mm of travel is an idle gap: the stoppers do not touch and
  the fingertip follows its original straight path. Once the pressing displacement
  closes the gap the stopper meets the trigger surface and the segment rotates about
  its joint, and because the four-bar maps a small rocker rotation onto a larger push-link
  rotation the phalanx tips outward well before the input finishes. In simulation
  the pushed path then ran out to 182 mm horizontally and rose 10 mm, with the X velocity
  stepping to 7.438 mm/s at 2.506 s for a 10 deg/s input; springs hold the vertical
  rest pose, so releasing the push resets the mode.'
bio_scale_mm:
- 40.0
- 130.0
print_scale_mm:
- 45.0
- 110.0
fdm_evidence:
- Hockens-A Hand push links, stoppered triangular block and phalanges, PLA printed
  on a Bamboo Lab A1 or P1S filament printer, Guo Wang Zhang 2025
other_print_evidence: []
actuation:
- passive
- other
- servo
parameters:
- name: idle_stroke
  min: 16.0
  max: 16.0
  unit: mm
  note: travel before the stopper engages the trigger surface; the fingertip paths
    coincide over this span
- name: trigger_displacement
  min: null
  max: null
  unit: mm
  note: displacement at which contact begins; the value sits in a sentence whose symbols
    were lost in extraction
- name: tip_tilt_amplification
  min: null
  max: null
  unit: deg
  note: the four-bar amplifies rocker rotation into a larger outward phalanx tilt;
    Table I numbers did not survive extraction
- name: grashof_ratio_s_plus_l_over_p_plus_q
  min: 0.0
  max: 1.0
  unit: ratio
  note: motion continuity requires s + l <= p + q; designs above 1 cross a dead centre
    and move discontinuously
- name: workspace_interference_limit
  min: null
  max: null
  unit: mm
  note: second stated validity constraint, bounding the workspace so links do not
    collide; value lost
- name: push_endpoint_reach
  min: 10.0
  max: 182.0
  unit: mm
  note: after the trigger the pushed path runs out horizontally to 182 mm and lifts
    10 mm vertically
- name: torsion_spring_shaft
  min: 4.0
  max: 4.0
  unit: mm
  note: steel shaft carrying the pre-tightened torsion spring; the pre-tightening
    angle itself was lost in extraction
- name: input_rate
  min: 10.0
  max: 10.0
  unit: deg/s
  note: rotation velocity used for the force and trajectory simulation, useful as
    a test-cycle rate
references:
- doi: null
  arxiv: '2510.13535'
  title: A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping
    and Self-Adaptive Grasping in Environmental Constraints
  year: 2025
  resolved: true
tags:
- grasp
- capture
- reach
confidence: 0.7
status: parked
restricted: false
notes: 'Overlap: this is the switching half of blk_human_fingertip_scoop_under_wedge
  (batch 1, merged into brick tip_nail_scoop); that card treated the whole descend-then-scoop
  sequence as one fingertip, so this card isolates the two-stage idle-stroke plus
  amplifier as a reusable mode-selector brick that could sit on any finger, and adds
  the numbers that card could not cite: 16 mm idle stroke, the Grashof validity condition,
  the 182 mm and 10 mm post-trigger endpoint, the 7.438 mm/s velocity step and the
  4 mm spring shaft. Also overlaps tip_bistable and blk_beetle_wing_over_centre_self_locking
  in behaviour, two stances from one input, but it latches by stopper contact plus
  spring rather than snap-through, so it is stroke-triggered instead of load-triggered
  and can be reset under power. The source''s asymmetric variant is worth copying
  as a pairing rule: one finger blocks the sheet while the other scoops it, which
  raised thin-sheet grasping past 88 percent success on a 0.5 mm polyethylene sheet.
  Confidence capped at 0.7 because the mechanism needs steel torsion and tension springs
  plus a shaft, printable links yes but the spring-and-pin set is assembly-heavy,
  and the tilt angles are unreported, so a first template must sweep idle-stroke gap
  and amplifier link ratio from scratch.'
provenance:
  query: Hoeckens linkages scooping
  seed: f03
  source: arxiv
  worker: f03
  batch: 2
---

# Idle-stroke stopper four-bar scoop switch

Organism: none surveyed (engineered two-stage stopper; it reproduces the human move of pressing a fingertip flat on a table and letting the surplus travel tip the segment up).

Structure. A stopper shoulder on the push link riding past a second stopper on a triangular block, backed by a tension spring, in series with a four-bar push-link pair that couples the rocker's rotation to the distal phalanx, plus a pre-tightened torsion spring and a chute limit setting the initial posture.

Function. Turns one continuous linear input into two postures in sequence, a vertical pinch and then an outward-tilted scoop, with no sensor, no second motor and no controller. The mode change is decided by the reaction force of the surface the finger is pressed against.

Mechanism. The first 16 mm of travel is an idle gap: the stoppers do not touch and the fingertip follows its original straight path. Once the pressing displacement closes the gap the stopper meets the trigger surface and the segment rotates about its joint, and because the four-bar maps a small rocker rotation onto a larger push-link rotation the phalanx tips outward well before the input finishes. In simulation the pushed path then ran out to 182 mm horizontally and rose 10 mm, with the X velocity stepping to 7.438 mm/s at 2.506 s for a 10 deg/s input; springs hold the vertical rest pose, so releasing the push resets the mode.

Scale: organism 40 to 130 mm; proposed brick 45 to 110 mm.

FDM evidence:
- Hockens-A Hand push links, stoppered triangular block and phalanges, PLA printed on a Bamboo Lab A1 or P1S filament printer, Guo Wang Zhang 2025

References:
- A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping and Self-Adaptive Grasping in Environmental Constraints (2025), arXiv:2510.13535

Notes. Overlap: this is the switching half of blk_human_fingertip_scoop_under_wedge (batch 1, merged into brick tip_nail_scoop); that card treated the whole descend-then-scoop sequence as one fingertip, so this card isolates the two-stage idle-stroke plus amplifier as a reusable mode-selector brick that could sit on any finger, and adds the numbers that card could not cite: 16 mm idle stroke, the Grashof validity condition, the 182 mm and 10 mm post-trigger endpoint, the 7.438 mm/s velocity step and the 4 mm spring shaft. Also overlaps tip_bistable and blk_beetle_wing_over_centre_self_locking in behaviour, two stances from one input, but it latches by stopper contact plus spring rather than snap-through, so it is stroke-triggered instead of load-triggered and can be reset under power. The source's asymmetric variant is worth copying as a pairing rule: one finger blocks the sheet while the other scoops it, which raised thin-sheet grasping past 88 percent success on a 0.5 mm polyethylene sheet. Confidence capped at 0.7 because the mechanism needs steel torsion and tension springs plus a shaft, printable links yes but the spring-and-pin set is assembly-heavy, and the tilt angles are unreported, so a first template must sweep idle-stroke gap and amplifier link ratio from scratch.
