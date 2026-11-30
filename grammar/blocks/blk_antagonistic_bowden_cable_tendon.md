---
id: blk_antagonistic_bowden_cable_tendon
name: Antagonistic Bowden-cable tendon stiffness co-contraction
organism: Homo sapiens (finger flexor and extensor tendons; realised in a customisable
  transradial prosthesis)
structure: Motors, batteries and controller sit remotely on the body and drive the
  hand only through Bowden cables; two tendon sets run antagonistically across each
  finger through nonlinear springs housed inside the forearm, and the fingers are
  tendon-driven and underactuated.
function: 'It lets one hand change both shape and compliance: soft enough to wrap
  widely varying geometries and absorb impacts, stiff enough for dexterous forceful
  tasks. Stiffness is set from the same commands that set posture, through an sEMG
  interface.'
mechanism: Co-contraction raises tension in both antagonistic tendons without changing
  net joint torque, and the series nonlinear springs convert that pretension into
  a stiffness that varies with deflection. Routing through cable sheaths keeps actuators
  away from the hand, so digit mass stays low while stiffness is still regulated independently.
  Underactuation lets contact with the object distribute force along the tendon path,
  so conforming wrap needs no per-joint control.
bio_scale_mm:
- 70.0
- 100.0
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
- name: antagonistic pretension split
  min: null
  max: null
  unit: '-'
  note: equal co-contraction sets stiffness while holding position; ratio not quantified
    in the abstract
- name: series spring nonlinearity
  min: null
  max: null
  unit: N/mm
  note: forearm springs define how stiffness grows with deflection; curve not given
- name: Bowden cable length
  min: null
  max: null
  unit: mm
  note: remote actuators trade stiffness fidelity for cable friction and compliance;
    values not given
- name: sheath friction
  min: null
  max: null
  unit: '-'
  note: the loss mechanism limiting how well pretension transmits; not quantified
- name: tendons per finger
  min: null
  max: null
  unit: '-'
  note: antagonistic pair plus underactuated routing; exact count not given
- name: wrist cable pass-through
  min: null
  max: null
  unit: deg
  note: forearm-mounted springs imply routing across a moving joint; no angle in the
    abstract
references:
- doi: null
  arxiv: '1910.12569'
  title: Design, Implementation and Evaluation of a Variable Stiffness Transradial
    Hand Prosthesis
  year: 2019
  resolved: true
tags:
- stiffen
- wrap
- grasp
- conform
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract only - this hit carried no text_file, so parameters are null and
  both evidence lists empty even though a low-cost customisable prosthesis is very
  likely FDM printed; I did not infer it. Overlaps blk_antagonistic_bowden_cable_stiffness_co
  (probably the same paper), blk_balanced_two_tendon_stiffness_control, blk_series_elastic_tendon_tension_block,
  blk_strain_stiffening_series_elastic_tendon and blk_one_way_tendon_clutch_isometric_hold
  (also a transradial prosthesis on human flexor tendons). Distinct for a brick: stiffness
  from remote servo pretension through cable plus a nonlinear series spring, which
  is the tendon/servo route the seed asked for and needs no onboard air or high voltage.
  Scales assumed - 70-100 mm adult digit-plus-metacarpal, 60-110 mm printed finger
  and forearm block; the source reports none.'
provenance:
  query: variable stiffness finger
  seed: j002
  source: arxiv
  worker: j002
  batch: 3
---

# Antagonistic Bowden-cable tendon stiffness co-contraction

Organism: Homo sapiens (finger flexor and extensor tendons; realised in a customisable transradial prosthesis).

Structure. Motors, batteries and controller sit remotely on the body and drive the hand only through Bowden cables; two tendon sets run antagonistically across each finger through nonlinear springs housed inside the forearm, and the fingers are tendon-driven and underactuated.

Function. It lets one hand change both shape and compliance: soft enough to wrap widely varying geometries and absorb impacts, stiff enough for dexterous forceful tasks. Stiffness is set from the same commands that set posture, through an sEMG interface.

Mechanism. Co-contraction raises tension in both antagonistic tendons without changing net joint torque, and the series nonlinear springs convert that pretension into a stiffness that varies with deflection. Routing through cable sheaths keeps actuators away from the hand, so digit mass stays low while stiffness is still regulated independently. Underactuation lets contact with the object distribute force along the tendon path, so conforming wrap needs no per-joint control.

Scale: organism 70 to 100 mm; proposed brick 60 to 110 mm.

References:
- Design, Implementation and Evaluation of a Variable Stiffness Transradial Hand Prosthesis (2019), arXiv:1910.12569

Notes. Abstract only - this hit carried no text_file, so parameters are null and both evidence lists empty even though a low-cost customisable prosthesis is very likely FDM printed; I did not infer it. Overlaps blk_antagonistic_bowden_cable_stiffness_co (probably the same paper), blk_balanced_two_tendon_stiffness_control, blk_series_elastic_tendon_tension_block, blk_strain_stiffening_series_elastic_tendon and blk_one_way_tendon_clutch_isometric_hold (also a transradial prosthesis on human flexor tendons). Distinct for a brick: stiffness from remote servo pretension through cable plus a nonlinear series spring, which is the tendon/servo route the seed asked for and needs no onboard air or high voltage. Scales assumed - 70-100 mm adult digit-plus-metacarpal, 60-110 mm printed finger and forearm block; the source reports none.
