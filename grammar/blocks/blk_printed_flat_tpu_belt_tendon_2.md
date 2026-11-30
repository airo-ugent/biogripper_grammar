---
id: blk_printed_flat_tpu_belt_tendon_2
name: Printed flat TPU belt tendon
organism: None - engineered filament-printed flat tendon replacing a string tendon
structure: A closed tendon band printed in TPU, 6 mm wide and 1.5 mm thick, with moulded-in
  pins at its ends that push-fit into the servo pulley and the distal link. It runs
  over curved features printed into the rigid PLA parts instead of over metal dowel
  routing pins.
function: No organism; it transmits the servo pull from the base pulley to the fingertip
  so the finger curls, and because it is wide and soft it presses on the PLA links
  without cutting into them, which removes the tensioning, fastening and hole-drilling
  steps of a string tendon.
mechanism: 'The band is far more bendable in its own plane than stiff axially, so
  it wraps the printed curved features at a larger radius than a string would need.
  Being elastomeric it stretches a little under sudden load, which absorbs collisions
  instead of snapping as a string tendon would. Its cost is creep and abrasion against
  PLA: the authors still saw no noticeable stretch after 86,575 finger curls, and
  attributed the small drift in servo position to the joint weakening rather than
  the tendon.'
bio_scale_mm:
- 1.5
- 6.0
print_scale_mm:
- 6.0
- 130.0
fdm_evidence:
- TPU tendons (2 per gripper), flat band 6 mm wide by 1.5 mm thick, Amazon Basics
  TPU estimated Shore 90A-95A, Prusa i3 MK3S with no supports, Zhou & Spiers 2023
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: tendon_width
  min: 6
  max: 6
  unit: mm
  note: as built; the wide low-profile band is what lets it bear on PLA without cutting
    in
- name: tendon_thickness
  min: 1.5
  max: 2.5
  unit: mm
  note: 1.5 mm as built; thicker raises axial stiffness and cuts stretch at the cost
    of bendability
- name: mounting_pin_protrusion
  min: 3
  max: 3
  unit: mm
  note: proud pin length for removal with flat-nose pliers
- name: routing_feature_radius
  min: null
  max: null
  unit: mm
  note: not stated; curved PLA ridges sized to give the stiff TPU band a larger bending
    radius than a string would need, replacing metal dowel pins
- name: pulley_moment_arm
  min: 15
  max: 15
  unit: mm
  note: printed PLA servo pulley, matched to the joint arm
- name: cycles_without_notable_stretch
  min: 86575
  max: 86575
  unit: cycles
  note: performance bound reported for the printed tendon, useful as a template acceptance
    target rather than a geometry
references:
- doi: null
  arxiv: '2305.17029'
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
tags:
- grasp
- wrap
confidence: 0.85
status: verified
restricted: false
notes: 'Overlaps brick family `route` (sources blk_spider_monkey_prehensile_tail_chain,
  blk_split_tendon_chiasma_with_shared_sheath) and the tendon-coupling cluster (blk_four_bar_moment_arm_tendon_joint,
  blk_non_stretch_branching_tendon_coupling); the difference is that the tendon itself
  is the printed brick, and this is one of very few sources that reports a printed
  tendon''s durability. print_scale_mm is the 6 mm band cross-section up to a roughly
  130 mm loop around a 70 mm-spaced, two-link finger; no organism, so bio_scale_mm
  is the band''s own cross-section (1.5 x 6 mm). Doubt: the authors flag stretch and
  wear as the known downside versus string, so this suits force-and-adaptation tasks,
  not position accuracy; they also warn that Shore 85A TPU needs a direct-drive extruder,
  while their 90A-95A filament runs on Bowden machines.'
provenance:
  query: TPU flexure
  seed: t002
  source: arxiv
  worker: t002
  batch: 2
---

# Printed flat TPU belt tendon

Organism: None - engineered filament-printed flat tendon replacing a string tendon.

Structure. A closed tendon band printed in TPU, 6 mm wide and 1.5 mm thick, with moulded-in pins at its ends that push-fit into the servo pulley and the distal link. It runs over curved features printed into the rigid PLA parts instead of over metal dowel routing pins.

Function. No organism; it transmits the servo pull from the base pulley to the fingertip so the finger curls, and because it is wide and soft it presses on the PLA links without cutting into them, which removes the tensioning, fastening and hole-drilling steps of a string tendon.

Mechanism. The band is far more bendable in its own plane than stiff axially, so it wraps the printed curved features at a larger radius than a string would need. Being elastomeric it stretches a little under sudden load, which absorbs collisions instead of snapping as a string tendon would. Its cost is creep and abrasion against PLA: the authors still saw no noticeable stretch after 86,575 finger curls, and attributed the small drift in servo position to the joint weakening rather than the tendon.

Scale: organism 1.5 to 6 mm; proposed brick 6 to 130 mm.

FDM evidence:
- TPU tendons (2 per gripper), flat band 6 mm wide by 1.5 mm thick, Amazon Basics TPU estimated Shore 90A-95A, Prusa i3 MK3S with no supports, Zhou & Spiers 2023

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), arXiv:2305.17029

Notes. Overlaps brick family `route` (sources blk_spider_monkey_prehensile_tail_chain, blk_split_tendon_chiasma_with_shared_sheath) and the tendon-coupling cluster (blk_four_bar_moment_arm_tendon_joint, blk_non_stretch_branching_tendon_coupling); the difference is that the tendon itself is the printed brick, and this is one of very few sources that reports a printed tendon's durability. print_scale_mm is the 6 mm band cross-section up to a roughly 130 mm loop around a 70 mm-spaced, two-link finger; no organism, so bio_scale_mm is the band's own cross-section (1.5 x 6 mm). Doubt: the authors flag stretch and wear as the known downside versus string, so this suits force-and-adaptation tasks, not position accuracy; they also warn that Shore 85A TPU needs a direct-drive extruder, while their 90A-95A filament runs on Bowden machines.
