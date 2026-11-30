---
id: blk_segmental_pressure_latch_behind_the_tip
name: Segmental pressure latch behind the tip
organism: Maturing plant axes and sclerotizing arthropod cuticle (shape fixation just
  behind a growing front)
structure: A small one-way valve on each actuator line, plus a magnetised tip mount
  that every valve passes through on its way out of the everting wall; the mount also
  carries rollers that grip the outer material and an interlocking mechanism.
function: Holds a bent shape once the actuator has been left behind by the growth
  front, so a long reaching organ keeps its aim without a live supply to every segment.
  In the biological analogue, tissue laid down behind the apex hardens and stops reverting.
mechanism: A permanent magnet in the mount opens a valve as that valve travels through
  the tip, connecting its pouch to the pressure supply line; once past the mount the
  valve closes and traps the pressure, locking that segment hydraulically. Later segments
  are then steered independently, giving piecewise-constant-curvature shapes that
  the prototype grew into and held with no continuous supply. The same mount meters
  eversion speed and permits controlled retraction.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
- other
parameters:
- name: valve pitch along body
  min: 20
  max: 60
  unit: mm
  note: one latch per pouch module; pouch lengths tested
- name: trapped pressure
  min: 10
  max: 40
  unit: kPa
  note: range at which these bodies were characterised
- name: shape retention
  min: null
  max: null
  unit: null
  note: prototype was able to repeatably grow into different shapes and hold these
    shapes; no hold-time or decay figure in the abstract
- name: bend per latched segment
  min: null
  max: null
  unit: deg
  note: piecewise constant curvature model; per-segment angle not stated in the abstract
- name: eversion speed
  min: null
  max: null
  unit: null
  note: motorised mount controls it; value not reported in the text available
references:
- doi: null
  arxiv: '2212.03951'
  title: A Multi-Segment, Soft Growing Robot with Selective Steering
  year: 2022
  resolved: true
- doi: null
  arxiv: '2305.00967'
  title: A Comparison of Pneumatic Actuators for Soft Growing Vine Robots
  year: 2023
  resolved: true
- doi: null
  arxiv: '2510.22504'
  title: On Steerability Factors for Growing Vine Robots
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: ratchet (avian tendon lock), intervertebral (boss-and-recess) and
  jamming_string all hold a shape; this card adds a per-segment pneumatic latch that
  is set once, from inside the passing tip, instead of by a tendon or granular jamming.
  Kuebler 2023 sec. 2.4 corroborates the mechanism (magnet in the tip mount opens
  valves that close and lock pressure behind it) and names an alternative - velcro
  straps fired through a tip mount (Jitosho et al.). McFarland 2025 warns that discrete
  latches and local magnets give sharp curvature at predefined spots but are hard
  to reverse, which is the reason to also keep the reversible pouch design. Doubt:
  printing the valve body is easy; getting a printed flexure valve to seal at 10-40
  kPa and be re-opened by a magnet travelling through an everting membrane is unverified
  here. ''other'' actuation = magnetically opened valve.'
provenance:
  query: everting vine robot
  seed: s135
  source: arxiv
  worker: s135
  batch: 1
---

# Segmental pressure latch behind the tip

Organism: Maturing plant axes and sclerotizing arthropod cuticle (shape fixation just behind a growing front).

Structure. A small one-way valve on each actuator line, plus a magnetised tip mount that every valve passes through on its way out of the everting wall; the mount also carries rollers that grip the outer material and an interlocking mechanism.

Function. Holds a bent shape once the actuator has been left behind by the growth front, so a long reaching organ keeps its aim without a live supply to every segment. In the biological analogue, tissue laid down behind the apex hardens and stops reverting.

Mechanism. A permanent magnet in the mount opens a valve as that valve travels through the tip, connecting its pouch to the pressure supply line; once past the mount the valve closes and traps the pressure, locking that segment hydraulically. Later segments are then steered independently, giving piecewise-constant-curvature shapes that the prototype grew into and held with no continuous supply. The same mount meters eversion speed and permits controlled retraction.

Scale: organism 20 to 60 mm; proposed brick 10 to 30 mm.

References:
- A Multi-Segment, Soft Growing Robot with Selective Steering (2022), arXiv:2212.03951
- A Comparison of Pneumatic Actuators for Soft Growing Vine Robots (2023), arXiv:2305.00967
- On Steerability Factors for Growing Vine Robots (2025), arXiv:2510.22504

Notes. Overlap: ratchet (avian tendon lock), intervertebral (boss-and-recess) and jamming_string all hold a shape; this card adds a per-segment pneumatic latch that is set once, from inside the passing tip, instead of by a tendon or granular jamming. Kuebler 2023 sec. 2.4 corroborates the mechanism (magnet in the tip mount opens valves that close and lock pressure behind it) and names an alternative - velcro straps fired through a tip mount (Jitosho et al.). McFarland 2025 warns that discrete latches and local magnets give sharp curvature at predefined spots but are hard to reverse, which is the reason to also keep the reversible pouch design. Doubt: printing the valve body is easy; getting a printed flexure valve to seal at 10-40 kPa and be re-opened by a magnet travelling through an everting membrane is unverified here. 'other' actuation = magnetically opened valve.
