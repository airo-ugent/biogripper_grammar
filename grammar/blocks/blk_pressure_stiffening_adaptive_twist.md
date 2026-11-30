---
id: blk_pressure_stiffening_adaptive_twist
name: Pressure-stiffening adaptive-twist finger
organism: None stated in the source (soft pneumatic finger); its wrap-by-twist action
  matches an octopus arm coiling on its own axis (Octopoda)
structure: A monolithic soft finger whose cross-section is shaped by finite-element
  analysis so one pressure source drives in-plane bending and out-of-plane twist together,
  with a section whose resistance grows as pressure rises.
function: It screws into a limited gap among densely packed objects, then holds force
  normal to the contacted surface and wraps the object from the twisted posture, so
  a soft hand picks one item out of a crowded container.
mechanism: Pressure supplies both the twist that inserts the finger and the stiffening
  that maintains it, so the twisted shape survives the applied normal force instead
  of unwinding. Stiffness modulation and shape come from a single actuation source,
  which is the paper's route to out-of-plane adaptivity without extra actuators.
bio_scale_mm:
- 20.0
- 50.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: out-of-plane twist angle
  min: null
  max: null
  unit: deg
  note: key variable; abstract says the design parameter was set from FEA but gives
    no value
- name: in-plane bending angle
  min: null
  max: null
  unit: deg
  note: coupled to twist by the cross-section; not quantified in the abstract
- name: supply pressure
  min: null
  max: null
  unit: kPa
  note: stiffness is stated to rise with pressure; range not given
- name: stiffness ratio soft-to-locked
  min: null
  max: null
  unit: '-'
  note: needed to hold twist against normal force; no figure in the abstract
- name: insertable gap width
  min: null
  max: null
  unit: mm
  note: target application; no value in the abstract
- name: wall thickness
  min: null
  max: null
  unit: mm
  note: FEA-determined design parameter, value not in the abstract
references:
- doi: 10.1109/lra.2025.3621979
  arxiv: '2510.23963'
  title: Adaptive-twist Soft Finger Mechanism for Grasping by Wrapping
  year: 2025
  resolved: true
tags:
- wrap
- grasp
- reach
- stiffen
- conform
confidence: 0.4
status: verified
restricted: false
notes: Abstract only - this hit carried no text_file, so parameters are null and both
  evidence lists are empty rather than incomplete. Overlaps blk_twist_wrap_around_the_finger,
  blk_differential_gear_force_switched_twist and blk_twist_collapse_layered_continuum_finger.
  Its distinct claim is that one pressure source both imposes twist and stiffens the
  structure to hold it, which no twist card in the library states. Off class (pneumatic)
  but included because the stiffness-switching principle is the same and wrap-in-a-gap
  maps to brushing corners. Scales are my assumption for a cobot-scale soft finger;
  a printed version would be moulded or monolithic TPU, hence 0.4.
provenance:
  query: variable stiffness finger
  seed: j002
  source: arxiv
  worker: j002
  batch: 3
---

# Pressure-stiffening adaptive-twist finger

Organism: None stated in the source (soft pneumatic finger); its wrap-by-twist action matches an octopus arm coiling on its own axis (Octopoda).

Structure. A monolithic soft finger whose cross-section is shaped by finite-element analysis so one pressure source drives in-plane bending and out-of-plane twist together, with a section whose resistance grows as pressure rises.

Function. It screws into a limited gap among densely packed objects, then holds force normal to the contacted surface and wraps the object from the twisted posture, so a soft hand picks one item out of a crowded container.

Mechanism. Pressure supplies both the twist that inserts the finger and the stiffening that maintains it, so the twisted shape survives the applied normal force instead of unwinding. Stiffness modulation and shape come from a single actuation source, which is the paper's route to out-of-plane adaptivity without extra actuators.

Scale: organism 20 to 50 mm; proposed brick 40 to 70 mm.

References:
- Adaptive-twist Soft Finger Mechanism for Grasping by Wrapping (2025), doi:10.1109/lra.2025.3621979

Notes. Abstract only - this hit carried no text_file, so parameters are null and both evidence lists are empty rather than incomplete. Overlaps blk_twist_wrap_around_the_finger, blk_differential_gear_force_switched_twist and blk_twist_collapse_layered_continuum_finger. Its distinct claim is that one pressure source both imposes twist and stiffens the structure to hold it, which no twist card in the library states. Off class (pneumatic) but included because the stiffness-switching principle is the same and wrap-in-a-gap maps to brushing corners. Scales are my assumption for a cobot-scale soft finger; a printed version would be moulded or monolithic TPU, hence 0.4.
