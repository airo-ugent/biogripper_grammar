---
id: blk_chameleon_tongue_prestressed_coil
name: Chameleon tongue prestressed coil actuator
organism: chameleon (Chamaeleonidae), projectile tongue, combined with the coiling
  tendril of a climbing plant
structure: A soft magnetic elastomer actuator formed as a round or helical shape,
  pre-stressed while it is made so the elastomer layer stores elastic energy and the
  magnetic phase is programmed by the direction and strength of the pre-stressing
  force.
function: In the animal the tongue is held coiled and then launched extremely fast
  to capture prey; in the device the programmed coil recovers its shape at high speed
  the moment the magnetic field is removed and closes around an object, then holds
  it with no field applied.
mechanism: Pre-stressing loads the elastomer so energy is stored in it and the shape
  it will snap back to is set; a magnetic field holds the deformed state, and release
  converts the stored elastic energy into rapid recovery, so a curling helix grasps.
  The paper gives analytical models tracing stored energy, coil radius and pitch,
  which together set recovery speed and grasping force, and the reported holding capacity
  at zero field reaches 20 times the gripper's own weight.
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: coil radius
  min: null
  max: null
  unit: mm
  note: the paper models radius and pitch but the abstract reports no values
- name: coil pitch
  min: null
  max: null
  unit: mm
  note: modelled quantity, value not in the abstract
- name: helix turns
  min: 2
  max: 8
  unit: count
  note: proposed for a 40-80 mm printed curling finger
- name: pre-stress level
  min: null
  max: null
  unit: '% strain'
  note: programming input in the source (direction and strength of the pre-stressing
    force), no range given
- name: activation field strength
  min: null
  max: null
  unit: mT
  note: source claims lower field strength than prior work, no number
- name: load-to-weight holding ratio
  min: 20
  max: 20
  unit: x
  note: 'measured: holding capacity at zero magnetic field, up to 20 times actuator
    weight'
- name: wall thickness
  min: 1
  max: 3
  unit: mm
  note: proposed for a printed TPU helix
references:
- doi: 10.1039/d3sm00266g
  arxiv: null
  title: Magnetically controlled bio-inspired elastomeric actuators with high mechanical
    energy storage
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- capture
- lock
confidence: 0.4
status: verified
restricted: false
notes: 'Only the abstract was available (no text file), and it never names a printing
  process, so both evidence lists are empty: the pre-stressed magnetic elastomer is
  almost certainly moulded/cured, not printed, and I did not put an unstated process
  into other_print_evidence. Confidence 0.4 because a filament printer can reproduce
  the pre-stored-elastic-energy curl (a pre-stressed TPU helix released into a coiled
  grasp) but not the magneto-active part without magnetic composite ink. Overlap:
  the energy-release idea sits next to tip_bistable (blk_prestressed_ribbon_snap_pinch_cloth_cusp)
  and the coiled closed shape next to log_spiral (blk_tapered_backbone_curling_to_log_spiral);
  this card''s distinct content is that pre-stress programming sets both recovery
  speed and holding capacity at zero input. Two organisms in one card because the
  source itself draws the round and helical shapes from the tendril plant and the
  chameleon tongue. bio_scale_mm [20, 100] and print_scale_mm [40, 80] are my estimates,
  no size is reported.'
provenance:
  query: mantis inspired gripper
  seed: c023
  source: openalex
  worker: c023
  batch: 4
---

# Chameleon tongue prestressed coil actuator

Organism: chameleon (Chamaeleonidae), projectile tongue, combined with the coiling tendril of a climbing plant.

Structure. A soft magnetic elastomer actuator formed as a round or helical shape, pre-stressed while it is made so the elastomer layer stores elastic energy and the magnetic phase is programmed by the direction and strength of the pre-stressing force.

Function. In the animal the tongue is held coiled and then launched extremely fast to capture prey; in the device the programmed coil recovers its shape at high speed the moment the magnetic field is removed and closes around an object, then holds it with no field applied.

Mechanism. Pre-stressing loads the elastomer so energy is stored in it and the shape it will snap back to is set; a magnetic field holds the deformed state, and release converts the stored elastic energy into rapid recovery, so a curling helix grasps. The paper gives analytical models tracing stored energy, coil radius and pitch, which together set recovery speed and grasping force, and the reported holding capacity at zero field reaches 20 times the gripper's own weight.

Scale: organism 20 to 100 mm; proposed brick 40 to 80 mm.

References:
- Magnetically controlled bio-inspired elastomeric actuators with high mechanical energy storage (2023), doi:10.1039/d3sm00266g

Notes. Only the abstract was available (no text file), and it never names a printing process, so both evidence lists are empty: the pre-stressed magnetic elastomer is almost certainly moulded/cured, not printed, and I did not put an unstated process into other_print_evidence. Confidence 0.4 because a filament printer can reproduce the pre-stored-elastic-energy curl (a pre-stressed TPU helix released into a coiled grasp) but not the magneto-active part without magnetic composite ink. Overlap: the energy-release idea sits next to tip_bistable (blk_prestressed_ribbon_snap_pinch_cloth_cusp) and the coiled closed shape next to log_spiral (blk_tapered_backbone_curling_to_log_spiral); this card's distinct content is that pre-stress programming sets both recovery speed and holding capacity at zero input. Two organisms in one card because the source itself draws the round and helical shapes from the tendril plant and the chameleon tongue. bio_scale_mm [20, 100] and print_scale_mm [40, 80] are my estimates, no size is reported.
