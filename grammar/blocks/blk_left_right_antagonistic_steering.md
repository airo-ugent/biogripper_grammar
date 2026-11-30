---
id: blk_left_right_antagonistic_steering
name: Left-right antagonistic steering metamere
organism: Lumbricidae (earthworm), the longitudinal muscle bands on the left and right
  flanks of one metamere
structure: The worm bends by contracting the longitudinal muscle on one flank more
  than the other, so each metamere carries two independently driven sides rather than
  one axial muscle. Zhou et al. make that into a segment of two rigid end plates with
  cords drawn by two servomotors and eight pre-bent spring-steel belts working antagonistically
  against them, and stack six such segments; Fang, He and Xu use the same cord-versus-pre-bent-belt
  antagonism for in-pipe crawling plus a silicone-rubber skin.
function: 'It turns a one-dimensional crawler into a planar one: with a phase program
  over the segments the animal can go straight, side-wind, or run in a circle, which
  is how a worm steers through branching soil and how a tool reaches around an obstacle.
  It also gives a segment that is extended and curved at the same time, instead of
  choosing one.'
mechanism: The left and right columns set the two side lengths of an isosceles trapezoid
  between successive rigid plates, so their difference fixes curvature and their sum
  fixes extension; the trapezoid relation gives the joint angle in closed form. Pre-bent
  spring belts store bending energy and pull the segment back when the cords relax,
  so both directions are driven by geometry rather than by two pressure lines. Because
  each segment is independently curved, a wave of curvature travels the body, and
  the full snake-like dynamic model with tangential and normal Coulomb friction per
  link predicts the resulting gait better than a kinematic model, which fails on side-winding
  slope and on circular speed.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: segment_count
  min: 6
  max: 6
  unit: segments
  note: six-segment prototype used to verify rectilinear, side-winding and circular
    gaits
- name: drives_per_segment
  min: 2
  max: 2
  unit: count
  note: one cord per flank, so left and right deform unequally
- name: antagonist_belts_per_segment
  min: 8
  max: 8
  unit: count
  note: pre-bent spring-steel belts working against the cords
- name: side_length_difference_over_plate_spacing
  min: null
  max: null
  unit: null
  note: curvature law is arccos of (8 r squared minus the squared difference of the
    two side lengths) over 8 r squared, signed by which side is longer; r is the rigid-body
    radius, no value reported
- name: rigid_body_radius_mm
  min: null
  max: null
  unit: mm
  note: symbol r only, no value in the text I read
- name: interplate_length_mm
  min: null
  max: null
  unit: mm
  note: symbol l only, no value in the text I read
- name: phase_lag_between_segments_deg
  min: null
  max: null
  unit: deg
  note: the gait figures plot actuation signals for rectilinear, side-winding and
    circular locomotion; the numeric phase values are not in the text I read
- name: rake_back_deg
  min: 45
  max: 45
  unit: deg
  note: same segment underside brush as the friction-diode card; needed here because
    lateral grip is what converts curvature into turning
references:
- doi: null
  arxiv: '2303.11846'
  title: Dynamic models for Planar Peristaltic Locomotion of a Metameric Earthworm-like
    Robot
  year: 2023
  resolved: true
- doi: null
  arxiv: '2108.05518'
  title: 'An Earthworm-Inspired Multi-Mode Underwater Locomotion Robot: Design, Modeling,
    and Experiments'
  year: 2021
  resolved: true
tags:
- reach
- conform
- wrap
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: strong overlap with vertebra and dxl_joint (pitched segment chains)
  and with route (its agonist-antagonist tendon graded finger and antagonist-tendon-termination
  picks joint already cover two-cord antagonism), plus return_strip, because the pre-bent
  belts are exactly a rest-return antagonist. The increment is the steering law: a
  printed segment whose two flank cords set length and curvature independently, with
  the closed-form isosceles-trapezoid relation available to size the template, which
  none of the existing segment bricks states. The gait set (straight, side-winding,
  circling) is the useful part for a cleaning tool that must scrub an arc inside a
  concave surface. MEASURED VALUES: the sources give nothing in N, mm or deg beyond
  the 45 degree brush rake, the six segments, two drives and eight belts per segment,
  and the observation that the dynamic model matches measured head displacement over
  25 s better than the kinematic model; the velocity numbers themselves sit in figures
  I do not have. No print evidence at all: acrylic plates, steel belts and cords,
  and the underwater variant''s body covering is silicone rubber, so both evidence
  lists are empty and confidence is held at 0.6. The printable analogue is a monolithic
  TPU segment with two printed tendon channels and printed pre-curved bands, untested
  here. bio_scale_mm [10, 40] is a flagged guess for the two-sided muscle band on
  one metamere; no source reports a size. print_scale_mm 40 to 120 mm is a two- or
  three-segment chain at the library''s dxl_joint pitch range, which is what it takes
  to visibly curve in a plane. Doubt: differential-side steering may be redundant
  with the existing abducting finger-root and tilted-finger bricks for a gripper;
  worth a brick only if a long-reach scrubbing neck is wanted.'
provenance:
  query: earthworm robot
  seed: c018
  source: arxiv
  worker: c018
  batch: 4
---

# Left-right antagonistic steering metamere

Organism: Lumbricidae (earthworm), the longitudinal muscle bands on the left and right flanks of one metamere.

Structure. The worm bends by contracting the longitudinal muscle on one flank more than the other, so each metamere carries two independently driven sides rather than one axial muscle. Zhou et al. make that into a segment of two rigid end plates with cords drawn by two servomotors and eight pre-bent spring-steel belts working antagonistically against them, and stack six such segments; Fang, He and Xu use the same cord-versus-pre-bent-belt antagonism for in-pipe crawling plus a silicone-rubber skin.

Function. It turns a one-dimensional crawler into a planar one: with a phase program over the segments the animal can go straight, side-wind, or run in a circle, which is how a worm steers through branching soil and how a tool reaches around an obstacle. It also gives a segment that is extended and curved at the same time, instead of choosing one.

Mechanism. The left and right columns set the two side lengths of an isosceles trapezoid between successive rigid plates, so their difference fixes curvature and their sum fixes extension; the trapezoid relation gives the joint angle in closed form. Pre-bent spring belts store bending energy and pull the segment back when the cords relax, so both directions are driven by geometry rather than by two pressure lines. Because each segment is independently curved, a wave of curvature travels the body, and the full snake-like dynamic model with tangential and normal Coulomb friction per link predicts the resulting gait better than a kinematic model, which fails on side-winding slope and on circular speed.

Scale: organism 10 to 40 mm; proposed brick 40 to 120 mm.

References:
- Dynamic models for Planar Peristaltic Locomotion of a Metameric Earthworm-like Robot (2023), arXiv:2303.11846
- An Earthworm-Inspired Multi-Mode Underwater Locomotion Robot: Design, Modeling, and Experiments (2021), arXiv:2108.05518

Notes. OVERLAP: strong overlap with vertebra and dxl_joint (pitched segment chains) and with route (its agonist-antagonist tendon graded finger and antagonist-tendon-termination picks joint already cover two-cord antagonism), plus return_strip, because the pre-bent belts are exactly a rest-return antagonist. The increment is the steering law: a printed segment whose two flank cords set length and curvature independently, with the closed-form isosceles-trapezoid relation available to size the template, which none of the existing segment bricks states. The gait set (straight, side-winding, circling) is the useful part for a cleaning tool that must scrub an arc inside a concave surface. MEASURED VALUES: the sources give nothing in N, mm or deg beyond the 45 degree brush rake, the six segments, two drives and eight belts per segment, and the observation that the dynamic model matches measured head displacement over 25 s better than the kinematic model; the velocity numbers themselves sit in figures I do not have. No print evidence at all: acrylic plates, steel belts and cords, and the underwater variant's body covering is silicone rubber, so both evidence lists are empty and confidence is held at 0.6. The printable analogue is a monolithic TPU segment with two printed tendon channels and printed pre-curved bands, untested here. bio_scale_mm [10, 40] is a flagged guess for the two-sided muscle band on one metamere; no source reports a size. print_scale_mm 40 to 120 mm is a two- or three-segment chain at the library's dxl_joint pitch range, which is what it takes to visibly curve in a plane. Doubt: differential-side steering may be redundant with the existing abducting finger-root and tilted-finger bricks for a gripper; worth a brick only if a long-reach scrubbing neck is wanted.
