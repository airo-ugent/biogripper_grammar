---
id: blk_particle_entanglement_mail_jammed_at_its
name: Particle-entanglement mail jammed at its edges
organism: Homo sapiens (the thoracolumbar spine that an exosuit element of this kind
  braces); the jamming medium itself is engineered, not anatomical
structure: A soft cover filled with rod-like particles, built on the chain-mail jamming
  principle, from which negative pressure is drawn at the edges of the cover rather
  than over its whole face. The geometry the study tunes is the particle length and
  diameter, that is, the aspect ratio of the entangling elements.
function: It lets one element apply and adjust force as the muscle works, compliant
  while moving and splint-stiff while supporting, and the finished exosuit is measured
  against a standard fixed-stiffness support. For a gripper this is the bending case,
  which is what a wiping or scraping segment actually needs - the load is a moment
  about the joint, not a normal pressure.
mechanism: Confinement applied at the boundary presses the internal particles together
  until they entangle and stop sliding, so the loose layer behaves as one beam. Stiffness
  is tracked as the elastic bending modulus E, computed by finite elements across
  the particle length and diameter space, then response surface methodology picks
  the geometry that raises E while cutting weight. The optimised geometry was printed
  and put under three-point bending at several pressures, which is the cleanest measurement
  route I have seen for a jamming brick because it reads the same number the design
  optimises.
bio_scale_mm:
- 120.0
- 300.0
print_scale_mm:
- 70.0
- 150.0
fdm_evidence: []
other_print_evidence:
- optimised variable-stiffness element manufactured by 3D printing to validate the
  simulation, process and material not stated, Gaafar 2025
actuation:
- vacuum
- pneumatic
- passive
parameters:
- name: particle length
  min: null
  max: null
  unit: mm
  note: an explicit FEA variable in the abstract, no value given; the sweep is in
    the paper body
- name: particle diameter
  min: null
  max: null
  unit: mm
  note: the second FEA variable; with length it fixes the entangling aspect ratio
- name: particle aspect ratio
  min: null
  max: null
  unit: null
  note: my re-parameterisation of the two stated variables - the design knob for a
    printed granule, e.g. chopped filament or printed rods
- name: elastic bending modulus E
  min: null
  max: null
  unit: MPa
  note: the FEA objective; no value appears in what I read
- name: confinement pressure
  min: null
  max: null
  unit: kPa
  note: the bending tests run at different pressures; levels are not in the abstract
- name: element mass
  min: null
  max: null
  unit: g
  note: weight reduction was an optimisation target alongside stiffness; the 92 g
    whole-glove figure in blk_vacuum_jammed_mail_wrist_cuff is the wearable budget
    to stay near
- name: three-point bending span
  min: null
  max: null
  unit: mm
  note: rig geometry not stated; set it equal to the printed finger length so the
    measurement transfers to the brick
- name: edge port count and placement
  min: null
  max: null
  unit: count
  note: the distinctive feature - suction taken at the cover edges rather than the
    face; unreported, and it is precisely what a printed flange can control, so it
    is worth sweeping
references:
- doi: 10.1088/2631-8695/ae1888
  arxiv: null
  title: 'Chain mail jamming exosuit for spine rehabilitation: a comprehensive analysis
    and optimization'
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- conform
- wrap
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: nearest is blk_particle_fibre_jamming_self_lock (particles plus fibres,
  vacuum, self-locking after bending). This card''s difference is threefold - the
  confinement is applied at the cover edges, the target quantity is the elastic bending
  modulus rather than a tip load, and there is a stated FEA plus response-surface
  route to the geometry, which is a workflow our template generator can copy. Also
  touches blk_cross_layer_jamming_finger_body and blk_conform_then_lock_dual_layer_jamming.
  REAL DOUBT: the abstract calls the mechanism chain mail jamming but then describes
  particles entangling inside a cover, so it is not clear from what I read whether
  a mail fabric is present at all - it may be the container lining, a name for the
  principle, or an actual mesh. That decides whether this becomes a mail brick or
  a granular brick, and it is the first question for a full-text pull. No FDM claim:
  manufactured using 3D printing carries no process word, so it sits in other_print_evidence
  by the rule. bio_scale_mm 120-300 mm is my own estimate of a thoracolumbar brace
  span and is not reported; print_scale_mm 70-150 mm is a lockable finger or wrist
  segment long enough that a three-point bending test reads it directly. Confidence
  is capped mainly by the absence of any numeral in the material I could see.'
provenance:
  query: chain mail jamming structured fabric
  seed: j035
  source: crossref
  worker: j035
  batch: 3
---

# Particle-entanglement mail jammed at its edges

Organism: Homo sapiens (the thoracolumbar spine that an exosuit element of this kind braces); the jamming medium itself is engineered, not anatomical.

Structure. A soft cover filled with rod-like particles, built on the chain-mail jamming principle, from which negative pressure is drawn at the edges of the cover rather than over its whole face. The geometry the study tunes is the particle length and diameter, that is, the aspect ratio of the entangling elements.

Function. It lets one element apply and adjust force as the muscle works, compliant while moving and splint-stiff while supporting, and the finished exosuit is measured against a standard fixed-stiffness support. For a gripper this is the bending case, which is what a wiping or scraping segment actually needs - the load is a moment about the joint, not a normal pressure.

Mechanism. Confinement applied at the boundary presses the internal particles together until they entangle and stop sliding, so the loose layer behaves as one beam. Stiffness is tracked as the elastic bending modulus E, computed by finite elements across the particle length and diameter space, then response surface methodology picks the geometry that raises E while cutting weight. The optimised geometry was printed and put under three-point bending at several pressures, which is the cleanest measurement route I have seen for a jamming brick because it reads the same number the design optimises.

Scale: organism 120 to 300 mm; proposed brick 70 to 150 mm.

Other print evidence (not FDM):
- optimised variable-stiffness element manufactured by 3D printing to validate the simulation, process and material not stated, Gaafar 2025

References:
- Chain mail jamming exosuit for spine rehabilitation: a comprehensive analysis and optimization (2025), doi:10.1088/2631-8695/ae1888

Notes. OVERLAP: nearest is blk_particle_fibre_jamming_self_lock (particles plus fibres, vacuum, self-locking after bending). This card's difference is threefold - the confinement is applied at the cover edges, the target quantity is the elastic bending modulus rather than a tip load, and there is a stated FEA plus response-surface route to the geometry, which is a workflow our template generator can copy. Also touches blk_cross_layer_jamming_finger_body and blk_conform_then_lock_dual_layer_jamming. REAL DOUBT: the abstract calls the mechanism chain mail jamming but then describes particles entangling inside a cover, so it is not clear from what I read whether a mail fabric is present at all - it may be the container lining, a name for the principle, or an actual mesh. That decides whether this becomes a mail brick or a granular brick, and it is the first question for a full-text pull. No FDM claim: manufactured using 3D printing carries no process word, so it sits in other_print_evidence by the rule. bio_scale_mm 120-300 mm is my own estimate of a thoracolumbar brace span and is not reported; print_scale_mm 70-150 mm is a lockable finger or wrist segment long enough that a three-point bending test reads it directly. Confidence is capped mainly by the absence of any numeral in the material I could see.
