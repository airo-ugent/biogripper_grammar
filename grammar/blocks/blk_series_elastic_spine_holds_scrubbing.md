---
id: blk_series_elastic_spine_holds_scrubbing
name: Series-elastic spine holds scrubbing force
organism: none; tendon-driven elastic scrubbing robot (rigid links, low-stiffness
  elastic joints)
structure: A multi-link scrubbing arm whose links are rigid and whose joints are deliberately
  low-stiffness series-elastic elements, pulled by tendons.
function: It applies a consistent trajectory of scrubbing force to contaminated surfaces
  with complex geometry, which the authors link directly to a higher contaminant removal
  rate than position-only motion.
mechanism: 'Hybrid force-position control: position commands the scrub sweep while
  joint elasticity absorbs normal-direction disturbance from surface shape. The study''s
  variable is the relationship between joint stiffness and disturbance rejection of
  the applied force - softer joints track contours, stiffer joints hold force.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: joint_stiffness
  min: null
  max: null
  unit: N m/rad
  note: the paper's key variable; the abstract gives no numeric range
- name: scrubbing_force_n
  min: null
  max: null
  unit: N
  note: not reported in the abstract
- name: compliant_joint_count
  min: null
  max: null
  unit: count
  note: '''elastic robot'' with rigid links; link count not stated'
references:
- doi: 10.1109/icra57147.2024.10610594
  arxiv: null
  title: Hybrid Force-Position Control of an Elastic Tendon-Driven Scrubbing Robot
    (TEDSR)
  year: 2024
  resolved: true
tags:
- scrape
- wipe
- clean
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: dxl_joint (its source blk_muscle_tendon_series_elastic_joint is the
  same series-elastic abstraction) - this card restates it for the scrubbing load
  case and adds no measured value, only the design rule that joint stiffness sets
  force disturbance rejection on curved surfaces; flagged as low novelty. Abstract
  only (no text_file in this batch), so every parameter is null and no dimensions
  could be quoted; the ''low-cost'' claim is not a print statement, so nothing goes
  in fdm_evidence and the class''s FDM gate is unmet. print_scale_mm is my proposal
  for a two-joint TPU compliant scrub segment; a printed TPU flexure joint is the
  obvious way to reproduce the low-stiffness joint. No embedded instructions found.'
provenance:
  query: dishwashing robot scrubbing
  seed: k008
  source: s2
  worker: k008
  batch: 4
---

# Series-elastic spine holds scrubbing force

Organism: none; tendon-driven elastic scrubbing robot (rigid links, low-stiffness elastic joints).

Structure. A multi-link scrubbing arm whose links are rigid and whose joints are deliberately low-stiffness series-elastic elements, pulled by tendons.

Function. It applies a consistent trajectory of scrubbing force to contaminated surfaces with complex geometry, which the authors link directly to a higher contaminant removal rate than position-only motion.

Mechanism. Hybrid force-position control: position commands the scrub sweep while joint elasticity absorbs normal-direction disturbance from surface shape. The study's variable is the relationship between joint stiffness and disturbance rejection of the applied force - softer joints track contours, stiffer joints hold force.

Scale: organism 0 to 0 mm; proposed brick 60 to 110 mm.

References:
- Hybrid Force-Position Control of an Elastic Tendon-Driven Scrubbing Robot (TEDSR) (2024), doi:10.1109/icra57147.2024.10610594

Notes. Overlap: dxl_joint (its source blk_muscle_tendon_series_elastic_joint is the same series-elastic abstraction) - this card restates it for the scrubbing load case and adds no measured value, only the design rule that joint stiffness sets force disturbance rejection on curved surfaces; flagged as low novelty. Abstract only (no text_file in this batch), so every parameter is null and no dimensions could be quoted; the 'low-cost' claim is not a print statement, so nothing goes in fdm_evidence and the class's FDM gate is unmet. print_scale_mm is my proposal for a two-joint TPU compliant scrub segment; a printed TPU flexure joint is the obvious way to reproduce the low-stiffness joint. No embedded instructions found.
