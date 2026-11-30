---
id: blk_diameter_graded_bristle_response_band
name: Diameter-graded bristle response band
organism: None in sources (one circular cylinder on a cantilever beam in airflow;
  the library's analogue is a diameter-graded bristle-bot leg array)
structure: A single cantilever beam with a cylinder at its free end, where beam stiffness,
  tip cylinder diameter and added mass are each varied independently - the mechanical
  stand-in for a row of bristles that differ only in shaft diameter and root compliance.
function: 'For the source the response is the thing being harvested: the beam-shake
  driven by shed vortices grows, locks on over a band of flow speed, then stops. Read
  the other way it is the evidence that a bristle''s useful operating band - the stroke
  speeds at which it actually moves rather than just transmits - is set by its diameter
  and root stiffness together, and that stiffening it pushes that band to higher speeds.'
mechanism: 'Vortex shedding excites the beam''s natural frequency across a lock-in
  band: lock-in started at a Strouhal number of 0.175-0.197 and peak amplitude came
  at St about 0.16, within 5% for every model tested, so diameter does not move the
  non-dimensional onset, it moves the speed at which a given bristle reaches it. Bigger
  cylinder diameter gave both larger amplitude and a wider band; higher beam stiffness
  also gave larger amplitude and wider band but shifted both to higher flow velocities;
  added mass narrowed the band. Since a solid round bristle has stiffness going as
  d^4/L^3 and wetted mass as d^2, choosing bristle diameter and length is choosing
  which stroke rates the brush answers to.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: Reynolds number range
  min: 400
  max: 7500
  unit: dimensionless
  note: the wind-tunnel regime the source swept
- name: Strouhal at lock-in onset
  min: 0.175
  max: 0.197
  unit: dimensionless
  note: source-reported start of the lock-in regime
- name: Strouhal at peak amplitude
  min: 0.152
  max: 0.168
  unit: dimensionless
  note: St about 0.16 with fluctuations under 5% across all models
- name: cylinder (bristle) diameter
  min: null
  max: null
  unit: mm
  note: varied by the authors but not given in the abstract; larger diameter -> larger
    amplitude and wider band
- name: beam (bristle) stiffness
  min: null
  max: null
  unit: null
  note: higher stiffness -> larger amplitude and wider band, both shifted to higher
    flow velocity
- name: tip mass
  min: null
  max: null
  unit: null
  note: adding mass reduced the bandwidth
references:
- doi: 10.1063/5.0260317
  arxiv: null
  title: Harvesting sustainable energy through vortex-induced vibrations of finite
    length cylinder
  year: 2025
  resolved: true
tags:
- brush
- clean
- wipe
confidence: 0.3
status: verified
restricted: false
notes: Pure overlap in mechanism terms with blk_diameter_graded_bristle_sets_steer_by
  (diameter-graded bristle legs steered by frequency); it survives only as a parameter
  note adding a measured stiffness/diameter -> response-band relationship, and it
  is a fluid-excited energy-harvesting result, not a contact-brushing one. No print
  evidence of any kind, FDM or otherwise, so it fails the class rule twice over. Both
  scale arrays are my proposed printed-bristle-row scale (10-40 mm bristles), NOT
  source measurements - the abstract reports no dimensions in mm, only Reynolds and
  Strouhal numbers. Lowest-value card of the three; recommend the orchestrator fold
  it into the existing brick's parameter table rather than open a new brick. The d^4/L^3
  and d^2 scalings in the mechanism line are my arithmetic on a solid round cantilever,
  not statements from the source.
provenance:
  query: printed cantilever bristle stiffness length diameter
  seed: p029
  source: s2
  worker: p029
  batch: 3
---

# Diameter-graded bristle response band

Organism: None in sources (one circular cylinder on a cantilever beam in airflow; the library's analogue is a diameter-graded bristle-bot leg array).

Structure. A single cantilever beam with a cylinder at its free end, where beam stiffness, tip cylinder diameter and added mass are each varied independently - the mechanical stand-in for a row of bristles that differ only in shaft diameter and root compliance.

Function. For the source the response is the thing being harvested: the beam-shake driven by shed vortices grows, locks on over a band of flow speed, then stops. Read the other way it is the evidence that a bristle's useful operating band - the stroke speeds at which it actually moves rather than just transmits - is set by its diameter and root stiffness together, and that stiffening it pushes that band to higher speeds.

Mechanism. Vortex shedding excites the beam's natural frequency across a lock-in band: lock-in started at a Strouhal number of 0.175-0.197 and peak amplitude came at St about 0.16, within 5% for every model tested, so diameter does not move the non-dimensional onset, it moves the speed at which a given bristle reaches it. Bigger cylinder diameter gave both larger amplitude and a wider band; higher beam stiffness also gave larger amplitude and wider band but shifted both to higher flow velocities; added mass narrowed the band. Since a solid round bristle has stiffness going as d^4/L^3 and wetted mass as d^2, choosing bristle diameter and length is choosing which stroke rates the brush answers to.

Scale: organism 10 to 40 mm; proposed brick 10 to 40 mm.

References:
- Harvesting sustainable energy through vortex-induced vibrations of finite length cylinder (2025), doi:10.1063/5.0260317

Notes. Pure overlap in mechanism terms with blk_diameter_graded_bristle_sets_steer_by (diameter-graded bristle legs steered by frequency); it survives only as a parameter note adding a measured stiffness/diameter -> response-band relationship, and it is a fluid-excited energy-harvesting result, not a contact-brushing one. No print evidence of any kind, FDM or otherwise, so it fails the class rule twice over. Both scale arrays are my proposed printed-bristle-row scale (10-40 mm bristles), NOT source measurements - the abstract reports no dimensions in mm, only Reynolds and Strouhal numbers. Lowest-value card of the three; recommend the orchestrator fold it into the existing brick's parameter table rather than open a new brick. The d^4/L^3 and d^2 scalings in the mechanism line are my arithmetic on a solid round cantilever, not statements from the source.
