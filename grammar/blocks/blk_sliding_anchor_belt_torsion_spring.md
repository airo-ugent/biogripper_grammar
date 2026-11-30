---
id: blk_sliding_anchor_belt_torsion_spring
name: Sliding-anchor belt torsion spring
organism: Mammalia - limb muscle-tendon with task-changed compliance (abstracted;
  the source's stated biology is behavioural, that animals need variable stiffness
  for running, jumping, throwing and manipulation)
structure: A torsional spring whose output is taken off by a toothed belt running
  back toward the joint, so the assembly behaves as one linear spring, mounted antagonistically
  across the joint. Sliding the motor along the belt path, i.e. changing the distance
  between motor and joint, changes how much of the spring the belt works through.
function: It gives a series-elastic joint whose stiffness the controller picks at
  run time from a cheap, mechanically simple element instead of a complicated variable-stiffness
  actuator or a low-bandwidth software imitation, and it stores and returns energy
  for hopping while staying compliant on impact.
mechanism: 'The abstract states the two load-bearing facts: attaching torsional springs
  to timing belts creates a variable-stiffness linear spring, and in an antagonistic
  pair varying the distance between motor and joint varies the actuator stiffness.
  The mechanical reading is mine: moving the anchor changes the radius and belt length
  the spring works through, so the same spring is presented to the joint as a soft
  or a hard one while the position motor stays out of the stiffness change. The authors
  report the prototype''s measured behaviour matched the theory and demonstrate one-legged
  hopping; this is the same transmission-ratio principle as the spiral drum above,
  with a translating anchor instead of a shaped cam.'
bio_scale_mm:
- 40.0
- 150.0
print_scale_mm:
- 35.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: antagonistic spring pairs per joint
  min: 2
  max: 2
  unit: pairs
  note: the variable-stiffness linear spring is used antagonistically, which is also
    what makes co-contraction stiffening available
- name: motor-to-joint carriage travel
  min: null
  max: null
  unit: mm
  note: the commanded stiffness variable in the abstract; no travel, spring rate or
    stiffness ratio is recoverable from an abstract-only hit
- name: spring take-off spool radius
  min: null
  max: null
  unit: mm
  note: sets the working moment arm together with the belt line; value not in the
    abstract
- name: belt pitch
  min: null
  max: null
  unit: mm
  note: the source uses a commercial timing belt; my FDM analogue is a printed toothed
    pulley with a filament or cord loop, which the source does not test
references:
- doi: null
  arxiv: '2107.02892'
  title: 'SiMPLeR: A Series-Elastic Manipulator with Passive Variable Stiffness for
    Legged Robots'
  year: 2021
  resolved: true
tags:
- stiffen
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract-only hit (no text_file for this hit), so parameters are placeholders
  and both evidence lists are empty: a prototype was built and characterised but neither
  process nor material is stated in what I could read, and the rule is not to infer
  the process. OVERLAP with the spiral-moment-arm card in this same file - same physics
  (change stiffness by changing the spring-to-joint transmission), different structure
  (translating anchor plus spool versus grooved drum plus differential). If the curator
  wants one brick per principle, merge them and keep the resin evidence on the spiral
  card; this variant''s distinct virtue is needing no gear differential, so it should
  print and fit a 35-100 mm segment more easily. The title''s ''passive variable stiffness''
  is not unpacked in the abstract and must be checked before promotion. No biological
  structure appears in the source; organism says so.'
provenance:
  query: variable stiffness joint
  seed: s046
  source: arxiv
  worker: s046
  batch: 1
---

# Sliding-anchor belt torsion spring

Organism: Mammalia - limb muscle-tendon with task-changed compliance (abstracted; the source's stated biology is behavioural, that animals need variable stiffness for running, jumping, throwing and manipulation).

Structure. A torsional spring whose output is taken off by a toothed belt running back toward the joint, so the assembly behaves as one linear spring, mounted antagonistically across the joint. Sliding the motor along the belt path, i.e. changing the distance between motor and joint, changes how much of the spring the belt works through.

Function. It gives a series-elastic joint whose stiffness the controller picks at run time from a cheap, mechanically simple element instead of a complicated variable-stiffness actuator or a low-bandwidth software imitation, and it stores and returns energy for hopping while staying compliant on impact.

Mechanism. The abstract states the two load-bearing facts: attaching torsional springs to timing belts creates a variable-stiffness linear spring, and in an antagonistic pair varying the distance between motor and joint varies the actuator stiffness. The mechanical reading is mine: moving the anchor changes the radius and belt length the spring works through, so the same spring is presented to the joint as a soft or a hard one while the position motor stays out of the stiffness change. The authors report the prototype's measured behaviour matched the theory and demonstrate one-legged hopping; this is the same transmission-ratio principle as the spiral drum above, with a translating anchor instead of a shaped cam.

Scale: organism 40 to 150 mm; proposed brick 35 to 100 mm.

References:
- SiMPLeR: A Series-Elastic Manipulator with Passive Variable Stiffness for Legged Robots (2021), arXiv:2107.02892

Notes. Abstract-only hit (no text_file for this hit), so parameters are placeholders and both evidence lists are empty: a prototype was built and characterised but neither process nor material is stated in what I could read, and the rule is not to infer the process. OVERLAP with the spiral-moment-arm card in this same file - same physics (change stiffness by changing the spring-to-joint transmission), different structure (translating anchor plus spool versus grooved drum plus differential). If the curator wants one brick per principle, merge them and keep the resin evidence on the spiral card; this variant's distinct virtue is needing no gear differential, so it should print and fit a 35-100 mm segment more easily. The title's 'passive variable stiffness' is not unpacked in the abstract and must be checked before promotion. No biological structure appears in the source; organism says so.
