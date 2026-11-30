---
id: blk_four_tendon_spacer_retainer_disc
name: Four-tendon spacer retainer disc
organism: None reported by the source (a tendon-driven continuum column); nearest
  biological analog is a vertebrate tendon bundle held at fixed spacing by a retinaculum
structure: Small printed discs threaded onto a long flexible backbone, a flat spring-steel
  strip 500 mm long here, each disc holding four braided tendons in separate holes
  at fixed lateral offsets and even angular spacing. The discs repeat down the column
  and the tendons run free between them.
function: Holds each tendon at a known radius and clock angle so pulling one shortens
  and bends that side predictably, and stops the bundle bunching, rubbing together
  or slipping off the backbone as the column curls.
mechanism: With the four lines pinned in a ring, tension differences between opposing
  lines bend the column in a chosen direction while the backbone supplies the restoring
  force, so bending and elongation stay separable. Pretensioning the same lines raises
  the column's stiffness and its damping of axes nobody actuated directly, which is
  where loaded tendon columns oscillate. Base servos set tendon displacement directly,
  here to about 10 mm.
bio_scale_mm:
- 10.0
- 500.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence:
- Tendon spacer discs guiding four braided Kevlar lines on a 500 mm spring-steel backbone,
  PLA filament, Danesh, Janabi-Sharifi & Aghili 2026
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: tendons per column
  min: 4
  max: 4
  unit: count
  note: four braided lines around one backbone
- name: backbone length
  min: 500
  max: 500
  unit: mm
  note: spring-steel strip
- name: tendon displacement amplitude
  min: 10
  max: 10
  unit: mm
  note: maximum tendon travel used for the workspace sweep
- name: tendon displacement increment
  min: 0.1
  max: 0.1
  unit: mm
  note: sub-millimetre step used for the finite-difference Jacobian; a proxy for the
    resolution the route must hold
- name: tendon angular spacing
  min: null
  max: null
  unit: deg
  note: stated as even angular intervals but the number is missing from the fetched
    text; four lines implies one per quadrant, verify before templating
- name: tendon diameter
  min: null
  max: null
  unit: mm
  note: stated in the source but stripped from the fetched text; hole size must follow
    the actual line with a little clearance
- name: disc spacing along column
  min: null
  max: null
  unit: mm
  note: not reported; the knob trading bending smoothness against mass and friction
references:
- doi: 10.1115/1.4072436
  arxiv: null
  title: Hybrid Visual Servoing of Tendon-driven Continuum Robots
  year: 2026
  resolved: true
- doi: 10.3389/frobt.2025.1698343
  arxiv: null
  title: On vibration suppression of a tendon-driven soft robotic neck for the social
    robot HARU
  year: 2026
  resolved: true
tags:
- reach
- conform
confidence: 0.95
status: verified
restricted: false
notes: 'OVERLAP with blk_spring_spaced_tendon_disc_stack, blk_pretensioned_tension_only_spine_chain,
  blk_repeatable_stacked_continuum_module_chain, blk_center_of_rotation_tendon_routing_guide
  and brick route: this is the one brick in the batch with an explicit FDM reference
  (PLA filament discs) on a Dynamixel XL430-W250-T driven four-tendon column, so it
  is proven printable rather than inferred. The source itself argues small diameter-to-length
  columns are for reaching confined spaces, hence the reach tag. Highest confidence
  here: a 12-40 mm disc with four holes and a centre bore prints in PLA, PETG or TPU
  in minutes; print_scale_mm is my proposal for a gripper-scale column since the source''s
  500 mm version exceeds a single FDM print. The second reference supports only the
  claim that pretension changes behaviour on the unactuated axis; that paper reports
  no mm dimensions in the window I had, which is why it yields no card of its own.
  DOUBT: hole surface finish, not geometry, will decide how fast the lines chafe.'
provenance:
  query: Dynamixel tendon-driven robotic hand
  seed: v042
  source: openalex
  worker: v042
  batch: 2
---

# Four-tendon spacer retainer disc

Organism: None reported by the source (a tendon-driven continuum column); nearest biological analog is a vertebrate tendon bundle held at fixed spacing by a retinaculum.

Structure. Small printed discs threaded onto a long flexible backbone, a flat spring-steel strip 500 mm long here, each disc holding four braided tendons in separate holes at fixed lateral offsets and even angular spacing. The discs repeat down the column and the tendons run free between them.

Function. Holds each tendon at a known radius and clock angle so pulling one shortens and bends that side predictably, and stops the bundle bunching, rubbing together or slipping off the backbone as the column curls.

Mechanism. With the four lines pinned in a ring, tension differences between opposing lines bend the column in a chosen direction while the backbone supplies the restoring force, so bending and elongation stay separable. Pretensioning the same lines raises the column's stiffness and its damping of axes nobody actuated directly, which is where loaded tendon columns oscillate. Base servos set tendon displacement directly, here to about 10 mm.

Scale: organism 10 to 500 mm; proposed brick 12 to 40 mm.

FDM evidence:
- Tendon spacer discs guiding four braided Kevlar lines on a 500 mm spring-steel backbone, PLA filament, Danesh, Janabi-Sharifi & Aghili 2026

References:
- Hybrid Visual Servoing of Tendon-driven Continuum Robots (2026), doi:10.1115/1.4072436
- On vibration suppression of a tendon-driven soft robotic neck for the social robot HARU (2026), doi:10.3389/frobt.2025.1698343

Notes. OVERLAP with blk_spring_spaced_tendon_disc_stack, blk_pretensioned_tension_only_spine_chain, blk_repeatable_stacked_continuum_module_chain, blk_center_of_rotation_tendon_routing_guide and brick route: this is the one brick in the batch with an explicit FDM reference (PLA filament discs) on a Dynamixel XL430-W250-T driven four-tendon column, so it is proven printable rather than inferred. The source itself argues small diameter-to-length columns are for reaching confined spaces, hence the reach tag. Highest confidence here: a 12-40 mm disc with four holes and a centre bore prints in PLA, PETG or TPU in minutes; print_scale_mm is my proposal for a gripper-scale column since the source's 500 mm version exceeds a single FDM print. The second reference supports only the claim that pretension changes behaviour on the unactuated axis; that paper reports no mm dimensions in the window I had, which is why it yields no card of its own. DOUBT: hole surface finish, not geometry, will decide how fast the lines chafe.
