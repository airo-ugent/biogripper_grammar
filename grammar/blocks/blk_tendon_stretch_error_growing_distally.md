---
id: blk_tendon_stretch_error_growing_distally
name: Tendon stretch error growing distally
organism: Vertebrata (mammalian muscle-tendon series elasticity, human digit flexor
  run)
structure: 'Servo hub to fingertip is one continuous elastic line: a restoring spring
  at the digit loads the whole run, and every segment of cable between the hub and
  a joint stretches under that load. The segment ahead of the DIP is the longest,
  the one ahead of the MCP the shortest.'
function: In the animal, series elasticity buffers impact and shapes force delivery.
  In a servo-tendon finger it quietly consumes part of the commanded stroke, so the
  finger curls less than predicted and the shortfall depends on posture.
mechanism: Elongation goes with load times path length over axial stiffness, while
  the restoring spring force grows with excursion, so the deviation is configuration-dependent
  and largest at the distal joint; the MCP, nearest the actuator, barely moves off
  its geometric value. H-PAC predicts the deficit from routing geometry plus spring
  and cable stiffness and adds it back in software, taking the index DIP error from
  1.15 deg to 0.18 deg with all nine evaluated joints under 0.23 deg and no joint,
  displacement or tension sensor in the loop. Where no model is wanted, the mechanical
  levers are a short run, a low-stretch line, and a housing stop that keeps the spring
  from ever pulling the run to full excursion.
bio_scale_mm:
- 68.9
- 69.3
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- PLA-printed hand carrying nylon monofilament tendons with a passive elastic return,
  process unstated, Kohli et al. 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: posture error before compensation
  min: 1.15
  max: 1.15
  unit: deg
  note: mean absolute error of the index DIP over a monotonic servo sweep
- name: posture error after model compensation
  min: 0.18
  max: 0.23
  unit: deg
  note: 0.18 deg at the index DIP, below 0.23 deg for all nine evaluated joints -
    a usable acceptance target for a printed finger template
- name: tendon run length, MCP-PIP and PIP-DIP
  min: null
  max: null
  unit: mm
  note: the two spans whose cumulative compliance sets the deficit; H-PAC names them
    but the values were stripped in extraction
- name: restoring spring stiffness
  min: null
  max: null
  unit: N/m
  note: model input in H-PAC, value not recoverable
- name: tendon axial stiffness
  min: null
  max: null
  unit: N
  note: Young's modulus times cross-section; the paper defines it but the numbers
    are lost
- name: tendon gauge to buy low stretch
  min: 0.45
  max: 0.52
  unit: mm
  note: 'the two cable gauges actually specified in this seed: 0.45 mm braided aramid
    (Abdulhafiz 2021) and 0.52 mm nylon monofilament (Kohli 2026)'
- name: tendon breaking force
  min: 22
  max: 31.75
  unit: kg
  note: 0.52 mm monofilament at 22 kg, 0.45 mm braided aramid at 31.75 kg
- name: command clipping to the calibrated workspace
  min: null
  max: null
  unit: deg
  note: jointwise clipping to the measured admissible range, which is also what stops
    the spring over-loading the run
references:
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2608.25222'
  title: Development of a Voice-Controlled Tendon-Driven Bionic Hand
  year: 2026
  resolved: true
tags:
- grasp
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Split deliberately from the figure-eight card: that one is about the routing
  geometry, this one is about the elastic budget of the run. Overlaps blk_series_elastic_tendon_tension_block,
  blk_muscle_tendon_series_elastic_joint and blk_strain_stiffening_series_elastic_tendon
  (biology of series elasticity) and blk_non_stretch_branching_tendon_coupling (which
  argues for an inextensible run) - what it adds is the quantified servo-hand side:
  the error is posture-dependent, grows toward the tip, and can be cancelled by a
  geometry-plus-material model instead of sensors. Practical rule for the template
  library: a brick whose tendon span runs back through the palm to a remote servo
  needs either a compensation table or a low-stretch line, since even 0.52 mm monofilament
  was enough to cost over a degree at the DIP. Most of H-PAC''s numeric parameters
  are null here, not small - the arXiv HTML dropped every equation and table cell,
  so I refused to guess them.'
provenance:
  query: servo tendon hand
  seed: v011
  source: arxiv
  worker: v011
  batch: 2
---

# Tendon stretch error growing distally

Organism: Vertebrata (mammalian muscle-tendon series elasticity, human digit flexor run).

Structure. Servo hub to fingertip is one continuous elastic line: a restoring spring at the digit loads the whole run, and every segment of cable between the hub and a joint stretches under that load. The segment ahead of the DIP is the longest, the one ahead of the MCP the shortest.

Function. In the animal, series elasticity buffers impact and shapes force delivery. In a servo-tendon finger it quietly consumes part of the commanded stroke, so the finger curls less than predicted and the shortfall depends on posture.

Mechanism. Elongation goes with load times path length over axial stiffness, while the restoring spring force grows with excursion, so the deviation is configuration-dependent and largest at the distal joint; the MCP, nearest the actuator, barely moves off its geometric value. H-PAC predicts the deficit from routing geometry plus spring and cable stiffness and adds it back in software, taking the index DIP error from 1.15 deg to 0.18 deg with all nine evaluated joints under 0.23 deg and no joint, displacement or tension sensor in the loop. Where no model is wanted, the mechanical levers are a short run, a low-stretch line, and a housing stop that keeps the spring from ever pulling the run to full excursion.

Scale: organism 68.9 to 69.3 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- PLA-printed hand carrying nylon monofilament tendons with a passive elastic return, process unstated, Kohli et al. 2026

References:
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712
- Development of a Voice-Controlled Tendon-Driven Bionic Hand (2026), arXiv:2608.25222

Notes. Split deliberately from the figure-eight card: that one is about the routing geometry, this one is about the elastic budget of the run. Overlaps blk_series_elastic_tendon_tension_block, blk_muscle_tendon_series_elastic_joint and blk_strain_stiffening_series_elastic_tendon (biology of series elasticity) and blk_non_stretch_branching_tendon_coupling (which argues for an inextensible run) - what it adds is the quantified servo-hand side: the error is posture-dependent, grows toward the tip, and can be cancelled by a geometry-plus-material model instead of sensors. Practical rule for the template library: a brick whose tendon span runs back through the palm to a remote servo needs either a compensation table or a low-stretch line, since even 0.52 mm monofilament was enough to cost over a degree at the DIP. Most of H-PAC's numeric parameters are null here, not small - the arXiv HTML dropped every equation and table cell, so I refused to guess them.
