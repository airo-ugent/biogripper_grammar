---
id: blk_vacuum_jammed_honeycomb_conforming
name: Vacuum-jammed honeycomb conforming finger pad
organism: none, honeycomb sandwich jamming finger (core, fabric skin, sealed membrane)
structure: 'A finger made as a sandwich: a 10 mm honeycomb core (aluminium or Nomex)
  wrapped by a fabric sheet and sealed by an elastic latex or silicone membrane, with
  optional hook-pile or stainless layers at the core faces and an elbow air tube through
  the finger base.'
function: It drapes over irregular objects, then locks the wrapped shape so one finger
  can hold food, a can, a bottle or a metal part, and can press a bolt into an aligned
  hole once rigid. Stiffness is switched electrically rather than by changing geometry.
mechanism: 'Honeycomb is orthotropic, so it folds in its own plane and resists bending
  out of it: the skin conforms to the object while the cell walls carry the load.
  Evacuation to 20 kPa collapses the membrane and fabric onto the core, and the closed
  interfaces resist layer shear through friction plus hook interlock, moving the finger
  between unjammed and jammed states. Reinforcement selects the curve: bare Nomex
  is soft and non-linear from 0.3 N with no permanent set, aluminium stays rigid to
  0.6 N ambient and 1 N under vacuum then yields plastically, and the steel shim returns
  the tip to its original position when the load is removed.'
bio_scale_mm:
- 0.3
- 10.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence:
- Finger base, palm and gripper mount, PLA on an Ender-3 filament printer, Chung 2024
other_print_evidence: []
actuation:
- vacuum
- servo
- passive
parameters:
- name: core_thickness
  min: 10
  max: 10
  unit: mm
  note: sets whether the sandwich is too stiff or flimsy
- name: vacuum_pressure
  min: 20
  max: 20
  unit: kPa
  note: value used in all bending and slip tests
- name: conforming_load
  min: 0.3
  max: 1.0
  unit: N
  note: Nomex deforms from 0.3 N; aluminium needs 0.6 N ambient, 1 N under vacuum,
    then takes a permanent set
- name: skin_thickness
  min: 0.3
  max: 0.32
  unit: mm
  note: cotton cloth vs fiberglass, comparable stiffness effect
- name: shim_thickness
  min: 0.2
  max: 1.0
  unit: mm
  note: 0.2 mm +87.5% and 0.5 mm +650% force at 3 mm; also restores shape
- name: printed_cell_pitch
  min: 3
  max: 8
  unit: mm
  note: proposed for an FDM-printed TPU or PETG core; source used commercial Nomex
    and aluminium cores
- name: printed_cell_wall
  min: 0.8
  max: 1.6
  unit: mm
  note: proposed wall a 0.4 mm nozzle can print without collapsing
- name: finger_length
  min: 40
  max: 100
  unit: mm
  note: proposed span of a cobot-jaw fingertip finger
references:
- doi: 10.3390/act13090359
  arxiv: null
  title: Soft Robotic Honeycomb-Velcro Jamming Gripper Design
  year: 2024
  resolved: true
tags:
- conform
- stiffen
- grasp
- wrap
- lock
confidence: 0.7
status: rejected
restricted: false
notes: 'OVERLAP: pad_core (spring-lamella and foam TPU pads do the same conforming
  without vacuum), pad_tread (its blk_honeycomb_pad_face_true_contact_friction uses
  the honeycomb face for grip, this uses it as a jamming core), wrist_buckle_ring
  (buckling honeycomb gives bimodal stiffness in compression, here it is vacuum-biased
  layer shear) and jamming_string (particle/bead jamming; here the jammed medium is
  a structured orthotropic core). The pair card above is the hook-pile layer; this
  one is the core-plus-membrane body, and a brick would print the core with the hook
  face on its skins. MEASURED VALUES: 20 kPa vacuum; core 10 mm; fabrics 0.3 and 0.32
  mm; shims 0.2, 0.5, 1 mm; 10 g, 30 g, 60 g and 100 g bending weights; force at 3
  mm displacement reported only as percentage gains over the unreinforced finger;
  aluminium yield thresholds 0.6 N ambient and 1 N under vacuum; Nomex onset 0.3 N.
  Scale: bio_scale_mm is the reported layer stack (0.3 mm skin to 10 mm core); print_scale_mm
  40-100 mm chosen to span a fingertip finger on a cobot jaw. DOUBT: the source never
  prints the core, it buys it, so an FDM core must be tested for cell-wall fatigue
  under repeated vacuum cycling, and the whole scheme needs a vacuum path through
  the gripper.'
provenance:
  query: 3D printed Velcro
  seed: h007
  source: openalex
  worker: h007
  batch: 4
---

# Vacuum-jammed honeycomb conforming finger pad

Organism: none, honeycomb sandwich jamming finger (core, fabric skin, sealed membrane).

Structure. A finger made as a sandwich: a 10 mm honeycomb core (aluminium or Nomex) wrapped by a fabric sheet and sealed by an elastic latex or silicone membrane, with optional hook-pile or stainless layers at the core faces and an elbow air tube through the finger base.

Function. It drapes over irregular objects, then locks the wrapped shape so one finger can hold food, a can, a bottle or a metal part, and can press a bolt into an aligned hole once rigid. Stiffness is switched electrically rather than by changing geometry.

Mechanism. Honeycomb is orthotropic, so it folds in its own plane and resists bending out of it: the skin conforms to the object while the cell walls carry the load. Evacuation to 20 kPa collapses the membrane and fabric onto the core, and the closed interfaces resist layer shear through friction plus hook interlock, moving the finger between unjammed and jammed states. Reinforcement selects the curve: bare Nomex is soft and non-linear from 0.3 N with no permanent set, aluminium stays rigid to 0.6 N ambient and 1 N under vacuum then yields plastically, and the steel shim returns the tip to its original position when the load is removed.

Scale: organism 0.3 to 10 mm; proposed brick 40 to 100 mm.

FDM evidence:
- Finger base, palm and gripper mount, PLA on an Ender-3 filament printer, Chung 2024

References:
- Soft Robotic Honeycomb-Velcro Jamming Gripper Design (2024), doi:10.3390/act13090359

Notes. OVERLAP: pad_core (spring-lamella and foam TPU pads do the same conforming without vacuum), pad_tread (its blk_honeycomb_pad_face_true_contact_friction uses the honeycomb face for grip, this uses it as a jamming core), wrist_buckle_ring (buckling honeycomb gives bimodal stiffness in compression, here it is vacuum-biased layer shear) and jamming_string (particle/bead jamming; here the jammed medium is a structured orthotropic core). The pair card above is the hook-pile layer; this one is the core-plus-membrane body, and a brick would print the core with the hook face on its skins. MEASURED VALUES: 20 kPa vacuum; core 10 mm; fabrics 0.3 and 0.32 mm; shims 0.2, 0.5, 1 mm; 10 g, 30 g, 60 g and 100 g bending weights; force at 3 mm displacement reported only as percentage gains over the unreinforced finger; aluminium yield thresholds 0.6 N ambient and 1 N under vacuum; Nomex onset 0.3 N. Scale: bio_scale_mm is the reported layer stack (0.3 mm skin to 10 mm core); print_scale_mm 40-100 mm chosen to span a fingertip finger on a cobot jaw. DOUBT: the source never prints the core, it buys it, so an FDM core must be tested for cell-wall fatigue under repeated vacuum cycling, and the whole scheme needs a vacuum path through the gripper.
