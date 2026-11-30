---
id: blk_differential_pressure_granule_jamming
name: Differential-pressure granule jamming chambers
organism: None reported (dual-chamber particle-jamming soft actuator; the compared
  biology is the human hand's grasp-then-stiffen sequence)
structure: 'One finger body with two side-by-side deformable chambers along its length:
  the outer chamber is plain air, the inner chamber is sealed and packed with granules,
  and each has its own pressure line. The chambers share the wall between them, so
  pressure in one loads the other.'
function: It decouples how much the finger curls from how stiff it is, so the same
  finger can wrap an irregular object gently at low stiffness and then carry load
  at high stiffness without changing its shape or moving to a new object.
mechanism: Inflating both chambers equally produces bending with almost no stiffening,
  because the granule chamber is simply displaced, not compressed. Raising the air
  chamber above the particle chamber drives the pressure difference across the shared
  wall, and that differential squeezes the granules into jamming, which is what multiplies
  the stiffness. The authors therefore treat bending angle and stiffness as two independently
  controllable outputs of one actuator rather than one trade-off, and confirm both
  theoretically and experimentally.
bio_scale_mm:
- 20.0
- 40.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- vacuum
parameters:
- name: number of chambers per finger
  min: 2
  max: 2
  unit: count
  note: one air chamber, one particle chamber, sharing a wall
- name: particle fill fraction of the granule chamber
  min: null
  max: null
  unit: null
  note: abstract gives no value; a printed template would span loose to over-full
- name: chamber pressure difference that triggers jamming
  min: null
  max: null
  unit: kPa
  note: not reported in the abstract - equal pressures bend, a positive differential
    jams
- name: bending pressure (matched chambers)
  min: null
  max: null
  unit: kPa
  note: not reported in the abstract
references:
- doi: 10.1088/1748-3190/ab04d1
  arxiv: null
  title: A variable stiffness gripper based on differential drive particle jamming
  year: 2019
  resolved: true
tags:
- stiffen
- conform
- grasp
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract-only card: I did not read the full text, so the parameter values
  the abstract omits are left null rather than invented. No printing is mentioned,
  so both evidence lists are empty - the FDM route I propose is two TPU chambers printed
  as one airtight part with a particle fill port, which is why confidence is capped
  at 0.5. The idea worth stealing for the brick library is control separation, not
  the granules: two inputs, one for shape and one for stiffness, so a cleaning finger
  can conform and then harden into a scraper without re-grasping. Overlaps: blk_soft_particle_bed_wraps_then_jams
  and blk_conform_then_lock_dual_layer_jamming_palm (both jam after conforming but
  with one shared pressure, so shape and stiffness are coupled); blk_particle_fibre_jamming_self_lock
  also jams in a single envelope. bio_scale_mm is an assumption (the human-hand-scale
  grippers the source compares against), stated here because no organism or dimension
  is reported; print_scale_mm is my proposal for a cobot finger segment.'
provenance:
  query: variable stiffness soft finger mechanical jamming
  seed: j021
  source: openalex
  worker: j021
  batch: 3
---

# Differential-pressure granule jamming chambers

Organism: None reported (dual-chamber particle-jamming soft actuator; the compared biology is the human hand's grasp-then-stiffen sequence).

Structure. One finger body with two side-by-side deformable chambers along its length: the outer chamber is plain air, the inner chamber is sealed and packed with granules, and each has its own pressure line. The chambers share the wall between them, so pressure in one loads the other.

Function. It decouples how much the finger curls from how stiff it is, so the same finger can wrap an irregular object gently at low stiffness and then carry load at high stiffness without changing its shape or moving to a new object.

Mechanism. Inflating both chambers equally produces bending with almost no stiffening, because the granule chamber is simply displaced, not compressed. Raising the air chamber above the particle chamber drives the pressure difference across the shared wall, and that differential squeezes the granules into jamming, which is what multiplies the stiffness. The authors therefore treat bending angle and stiffness as two independently controllable outputs of one actuator rather than one trade-off, and confirm both theoretically and experimentally.

Scale: organism 20 to 40 mm; proposed brick 30 to 90 mm.

References:
- A variable stiffness gripper based on differential drive particle jamming (2019), doi:10.1088/1748-3190/ab04d1

Notes. Abstract-only card: I did not read the full text, so the parameter values the abstract omits are left null rather than invented. No printing is mentioned, so both evidence lists are empty - the FDM route I propose is two TPU chambers printed as one airtight part with a particle fill port, which is why confidence is capped at 0.5. The idea worth stealing for the brick library is control separation, not the granules: two inputs, one for shape and one for stiffness, so a cleaning finger can conform and then harden into a scraper without re-grasping. Overlaps: blk_soft_particle_bed_wraps_then_jams and blk_conform_then_lock_dual_layer_jamming_palm (both jam after conforming but with one shared pressure, so shape and stiffness are coupled); blk_particle_fibre_jamming_self_lock also jams in a single envelope. bio_scale_mm is an assumption (the human-hand-scale grippers the source compares against), stated here because no organism or dimension is reported; print_scale_mm is my proposal for a cobot finger segment.
