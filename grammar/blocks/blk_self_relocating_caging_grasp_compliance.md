---
id: blk_self_relocating_caging_grasp_compliance
name: Self-relocating caging grasp compliance
organism: None reported (energy model of an underactuated Yale T42 / Model O hand;
  no biological structure claimed by the sources)
structure: A finger set whose only elastic elements are the joints, whose deflection-versus-load
  behaviour is modelled, so that at any given actuation input the hand stores a predictable
  amount of elastic energy for each relative position of the grasped object. Operationally
  the design variable is a monotonic joint moment-deflection curve, not a particular
  link shape.
function: 'Turns a bad first contact into a held grasp: when the fingers touch an
  object off-centre, continuing to close moves and rotates the object inside the hand
  into a caging configuration instead of knocking it away or jamming. It also gives
  an in-hand way to walk an object to a wanted pose by sequencing actuation inputs.'
mechanism: Stored elastic energy varies smoothly over hand-object configurations,
  and because the system rolls downhill on that surface, the object's post-contact
  motion is the local gradient of a precomputed energy map. Mapping the energy over
  a discretised workspace for a range of inputs and linking neighbouring gradients
  into a graph yields the actuation sequence that carries the object to a goal pose,
  with no tactile sensing and no joint encoders. A learned action-reaction regression
  of the same energy model transfers from simulation to the physical hand without
  adaptation, so the model tolerates parameter error; for a printed brick this means
  the joint compliance must be repeatable part to part more than it must be precise
  in absolute terms.
bio_scale_mm:
- 60.0
- 100.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: actuation input levels in the energy map
  min: null
  max: null
  unit: count
  note: a range of inputs is precomputed; the abstract gives no count
- name: workspace grid resolution
  min: null
  max: null
  unit: null
  note: workspace discretised into a grid; cell size not reported
- name: object geometry tested
  min: null
  max: null
  unit: null
  note: simple cylindrical object in the evaluation
- name: joint energy model
  min: null
  max: null
  unit: null
  note: energy-based, identified from actuation-response pairs; monotonic curve is
    the requirement
- name: sensing
  min: 0
  max: 0
  unit: count
  note: no tactile sensors and no joint encoders needed
references:
- doi: 10.1109/icra.2019.8794411
  arxiv: null
  title: Energy Gradient-Based Graphs for Planning Within-Hand Caging Manipulation
  year: 2019
  resolved: true
- doi: 10.1109/iros40897.2019.8968458
  arxiv: null
  title: A Data-Driven Framework for Learning Dexterous Manipulation of Unknown Objects
  year: 2019
  resolved: true
- doi: 10.1109/lra.2019.2892591
  arxiv: null
  title: Pre-Grasp Sliding Manipulation of Thin Objects Using Soft, Compliant, or
    Underactuated Hands
  year: 2019
  resolved: true
tags:
- grasp
- conform
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: blk_auxetic_lattice_orientation_tuned_caging (caging geometry), blk_hand_scoop_under_and_palm_cage,
  and the lock family (blk_brittle_star_lock, blk_particle_fibre_jamming_self_lock)
  in purpose though not in mechanism. New contribution: a design rule for caging fingers
  expressed as an energy/deflection curve rather than a shape, which is what a printed
  template family can actually sweep (wall thickness, flexure count, TPU shore). Doubt:
  all three sources are planning and modelling papers and none reports a printed version
  of the mechanism, so both evidence lists are empty and the confidence is about reproducing
  predictable joint elasticity in PETG/TPU, not about a demonstrated print. The compliant
  Yale T42 hand''s inherent compliance is what relaxed the motion constraints in the
  sliding-manipulation planner, which is the same tolerance a printed compliant wrist
  or finger brick buys. bio_scale_mm is set equal to print_scale_mm and is not an
  organism measurement: no source in this card gives any dimension; [60-100] is my
  proposal for a two-phalanx cobot finger.'
provenance:
  query: Yale OpenHand Model T42 Dynamixel underactuated
  seed: v020
  source: s2
  worker: v020
  batch: 2
---

# Self-relocating caging grasp compliance

Organism: None reported (energy model of an underactuated Yale T42 / Model O hand; no biological structure claimed by the sources).

Structure. A finger set whose only elastic elements are the joints, whose deflection-versus-load behaviour is modelled, so that at any given actuation input the hand stores a predictable amount of elastic energy for each relative position of the grasped object. Operationally the design variable is a monotonic joint moment-deflection curve, not a particular link shape.

Function. Turns a bad first contact into a held grasp: when the fingers touch an object off-centre, continuing to close moves and rotates the object inside the hand into a caging configuration instead of knocking it away or jamming. It also gives an in-hand way to walk an object to a wanted pose by sequencing actuation inputs.

Mechanism. Stored elastic energy varies smoothly over hand-object configurations, and because the system rolls downhill on that surface, the object's post-contact motion is the local gradient of a precomputed energy map. Mapping the energy over a discretised workspace for a range of inputs and linking neighbouring gradients into a graph yields the actuation sequence that carries the object to a goal pose, with no tactile sensing and no joint encoders. A learned action-reaction regression of the same energy model transfers from simulation to the physical hand without adaptation, so the model tolerates parameter error; for a printed brick this means the joint compliance must be repeatable part to part more than it must be precise in absolute terms.

Scale: organism 60 to 100 mm; proposed brick 60 to 100 mm.

References:
- Energy Gradient-Based Graphs for Planning Within-Hand Caging Manipulation (2019), doi:10.1109/icra.2019.8794411
- A Data-Driven Framework for Learning Dexterous Manipulation of Unknown Objects (2019), doi:10.1109/iros40897.2019.8968458
- Pre-Grasp Sliding Manipulation of Thin Objects Using Soft, Compliant, or Underactuated Hands (2019), doi:10.1109/lra.2019.2892591

Notes. Overlap: blk_auxetic_lattice_orientation_tuned_caging (caging geometry), blk_hand_scoop_under_and_palm_cage, and the lock family (blk_brittle_star_lock, blk_particle_fibre_jamming_self_lock) in purpose though not in mechanism. New contribution: a design rule for caging fingers expressed as an energy/deflection curve rather than a shape, which is what a printed template family can actually sweep (wall thickness, flexure count, TPU shore). Doubt: all three sources are planning and modelling papers and none reports a printed version of the mechanism, so both evidence lists are empty and the confidence is about reproducing predictable joint elasticity in PETG/TPU, not about a demonstrated print. The compliant Yale T42 hand's inherent compliance is what relaxed the motion constraints in the sliding-manipulation planner, which is the same tolerance a printed compliant wrist or finger brick buys. bio_scale_mm is set equal to print_scale_mm and is not an organism measurement: no source in this card gives any dimension; [60-100] is my proposal for a two-phalanx cobot finger.
