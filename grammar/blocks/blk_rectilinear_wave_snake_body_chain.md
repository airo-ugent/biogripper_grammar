---
id: blk_rectilinear_wave_snake_body_chain
name: Rectilinear wave snake body chain
organism: Serpentes (snake body wall, rectilinear gait); discrete-link robot analogue
structure: A long, laterally narrow chain of rigid body links whose bending is concentrated
  at the joints, with flat link faces that ride on the ground and articulating joint
  regions carrying the friction elements underneath. Curvature can only be produced
  where the chain articulates; the flat link interiors span between them and merely
  drag.
function: Lets a snake or its robot analogue drive straight through a passage, debris
  field or collapse void without needing lateral swing room, and steer by holding
  one body curvature. For a gripper it means a pad or instrument on the head is delivered
  deep into a confined target and the body behind it follows the same cleared path.
mechanism: 'A sinusoidal traveling wave of lateral offset moves rostrally over an
  average body curvature that is held constant; only the joints lie inside the contact/activation
  profile, so they curve or roll and generate forward thrust through a rolling-friction
  interaction while link interiors contribute drag only. Averaged over a gait cycle
  the dynamics reduce to a non-holonomic unicycle: forward speed is nearly constant
  and turn rate is linear in the commanded body curvature, so one scalar steers. Because
  the footprint is long and laterally narrow, the swept corridor stays narrower than
  the animal, which is what buys access to gaps.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: average body curvature (steering input)
  min: 0.0
  max: 0.05
  unit: 1/mm
  note: the single control parameter of the reduced unicycle model; turn rate is a
    linear fit in it (source gives the relation, numerals stripped from text)
- name: traveling-wave amplitude
  min: 2
  max: 20
  unit: mm
  note: PROPOSED; source keeps it symbolic and reports it barely affects mean body
    velocity, so it is a fit/robustness dial rather than a speed dial
- name: traveling-wave spatial frequency
  min: 0.5
  max: 3.0
  unit: waves per link
  note: PROPOSED; sets how many joints sit in the contact profile at once
- name: contact duty fraction (joint regions loaded at once)
  min: 0.3
  max: 0.7
  unit: ratio
  note: 'PROPOSED; from the activation profile: pulses at joints, none over link interiors'
- name: link count in chain
  min: 6
  max: 16
  unit: count
  note: source states an N-link scaled snake but the numeral is lost in extraction
- name: link length
  min: 15
  max: 40
  unit: mm
  note: PROPOSED for a printed reach probe; joint-to-joint pitch
- name: lateral link width to target gap width
  min: 0.3
  max: 0.9
  unit: ratio
  note: PROPOSED; the laterally-narrow footprint is the whole point of the gait
- name: joint roll allowance
  min: 0
  max: 30
  unit: deg
  note: the model attributes propulsion to joints that can curve or roll, so a printed
    hinge should admit a little roll
references:
- doi: null
  arxiv: '1908.07101'
  title: Autonomous, Monocular, Vision-Based Snake Robot Navigation and Traversal
    of Cluttered Environments using Rectilinear Gait Motion
  year: 2019
  resolved: true
- doi: null
  arxiv: '2502.19690'
  title: Risk-aware Integrated Task and Motion Planning for Versatile Snake Robots
    under Localization Failures
  year: 2025
  resolved: true
tags:
- reach
- conform
confidence: 0.62
status: verified
restricted: false
notes: 'OVERLAP: repeats the friction element of blk_snake_scale (pad_scales) but
  adds a different brick-level fact - the body is rigid between joints and only articulates
  at them, so a printed reach segment should put its friction/curvature features at
  the joints and leave flat drag faces in between; useful to the curator as a merge
  candidate rather than a new brick if only the scale geometry is wanted. arXiv 2502.19690
  is cited for the confined-space framing only (snake bodies traverse crevasses and
  collapsed spaces; their sensor payload sits near the ground and clearance-vs-path-length
  is an explicit tradeoff) - it contains no mechanism geometry. SCALES: the source
  reports no millimetres; bio_scale_mm is my own reading of a rectilinear-moving snake''s
  rib/ventral-scale step and body width, and print_scale_mm was chosen as a 4-6 joint
  probe chain (15-40 mm link pitch, up to 150 mm deployed) that still fits a 5-150
  mm print bed and a dish- or pipe-sized cavity. PRINTING: no source in this seed
  prints anything, so both evidence lists are empty; a plain mechanical argument stands
  in its place - flat PETG links with printed PLA knuckle hinges and TPU scale inserts
  are ordinary geometry, and the same class of scaled snake robot is described as
  built hardware. Embedded-instruction check: the fetched text carries only arXiv
  HTML boilerplate, no directives.'
provenance:
  query: snake robot confined spaces
  seed: s138
  source: arxiv
  worker: s138
  batch: 1
---

# Rectilinear wave snake body chain

Organism: Serpentes (snake body wall, rectilinear gait); discrete-link robot analogue.

Structure. A long, laterally narrow chain of rigid body links whose bending is concentrated at the joints, with flat link faces that ride on the ground and articulating joint regions carrying the friction elements underneath. Curvature can only be produced where the chain articulates; the flat link interiors span between them and merely drag.

Function. Lets a snake or its robot analogue drive straight through a passage, debris field or collapse void without needing lateral swing room, and steer by holding one body curvature. For a gripper it means a pad or instrument on the head is delivered deep into a confined target and the body behind it follows the same cleared path.

Mechanism. A sinusoidal traveling wave of lateral offset moves rostrally over an average body curvature that is held constant; only the joints lie inside the contact/activation profile, so they curve or roll and generate forward thrust through a rolling-friction interaction while link interiors contribute drag only. Averaged over a gait cycle the dynamics reduce to a non-holonomic unicycle: forward speed is nearly constant and turn rate is linear in the commanded body curvature, so one scalar steers. Because the footprint is long and laterally narrow, the swept corridor stays narrower than the animal, which is what buys access to gaps.

Scale: organism 10 to 60 mm; proposed brick 40 to 150 mm.

References:
- Autonomous, Monocular, Vision-Based Snake Robot Navigation and Traversal of Cluttered Environments using Rectilinear Gait Motion (2019), arXiv:1908.07101
- Risk-aware Integrated Task and Motion Planning for Versatile Snake Robots under Localization Failures (2025), arXiv:2502.19690

Notes. OVERLAP: repeats the friction element of blk_snake_scale (pad_scales) but adds a different brick-level fact - the body is rigid between joints and only articulates at them, so a printed reach segment should put its friction/curvature features at the joints and leave flat drag faces in between; useful to the curator as a merge candidate rather than a new brick if only the scale geometry is wanted. arXiv 2502.19690 is cited for the confined-space framing only (snake bodies traverse crevasses and collapsed spaces; their sensor payload sits near the ground and clearance-vs-path-length is an explicit tradeoff) - it contains no mechanism geometry. SCALES: the source reports no millimetres; bio_scale_mm is my own reading of a rectilinear-moving snake's rib/ventral-scale step and body width, and print_scale_mm was chosen as a 4-6 joint probe chain (15-40 mm link pitch, up to 150 mm deployed) that still fits a 5-150 mm print bed and a dish- or pipe-sized cavity. PRINTING: no source in this seed prints anything, so both evidence lists are empty; a plain mechanical argument stands in its place - flat PETG links with printed PLA knuckle hinges and TPU scale inserts are ordinary geometry, and the same class of scaled snake robot is described as built hardware. Embedded-instruction check: the fetched text carries only arXiv HTML boilerplate, no directives.
