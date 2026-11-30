---
id: blk_tendril_spring_buffered_tether
name: Tendril spring buffered tether
organism: climbing-plant tendrils (biomimicked as fused conductive yarn)
structure: 'Conductive yarns fused into a tendril-like helical configuration: a coiled
  tether, rather than a straight wire, that is the connection between two parts which
  move apart.'
function: In the plant, the coil is the buffering connection between the shoot body
  and its support, taking extension up as uncoiling. In the mimicked yarn version
  it keeps electrical conductance almost unchanged under extreme stretching while
  also acting as a contractile element that shortens axially when driven, giving mobility,
  actuation and sensing in one compliant part.
mechanism: Axial load first uncoils the helix, which is a low-force, large-displacement
  deformation, so strain never reaches the conductor itself and its resistance stays
  stable. Reversing the effect, a helix driven to change its winding pulls along its
  axis. The geometry therefore decouples the appendage's stretch from the tether's
  stretch, which is what a wrapping finger needs to keep wiring alive through repeated
  coil and straighten cycles.
bio_scale_mm:
- 1.0
- 120.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: coil_mean_diameter
  min: 3
  max: 20
  unit: mm
  note: Not reported in the abstract; proposed for a strain-relief loop or a helical
    wire channel inside a segment.
- name: coil_length
  min: 20
  max: 120
  unit: mm
  note: Not reported; matched to the 120 mm tendril-mimic strip Meder 2022 built.
- name: turns
  min: 3
  max: 12
  unit: count
  note: Proposed; sets how much extension the coil absorbs before it tightens.
- name: tether_diameter
  min: 0.04
  max: 0.6
  unit: mm
  note: Lower bound is the 40 um CuNi44 resistive wire Meder 2022 wound around their
    core; upper is a printable-overmouldable insulated strand.
- name: axial_prestrain_absorbed
  min: 100
  max: 500
  unit: '%'
  note: Abstract says exceptional conductance retention against extreme stretching
    but gives no stretch ratio; span is my proposal and needs measurement.
references:
- doi: 10.1021/acsnano.8b01372
  arxiv: null
  title: A Biomimetic Conductive Tendril for Ultrastretchable and Integratable Electronics,
    Muscles, and Sensors
  year: 2018
  resolved: true
- doi: 10.1109/lra.2022.3153713
  arxiv: null
  title: A Plant Tendril-Like Soft Robot That Grasps and Anchors by Exploiting its
    Material Arrangement
  year: 2022
  resolved: true
tags:
- wrap
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Weakest card of the set and clearly labelled: ACS Nano 2018 is abstract-only,
  gives no dimensions and no fabrication detail (yarn fusion, not printing, so both
  evidence lists are empty), and its conductive/contractile behaviour is electronics
  rather than a mechanical brick. Kept because the transferable, printable mechanism
  is real and no existing brick covers it: a helical coil as strain relief for wiring
  that must survive a wrapping finger, and equally as a helical channel that a tendon
  or cable sits in. That makes it a companion to route (tendon routing, no source
  card yet) and to dxl_joint / dxl_wrist, which have no source card either and where
  cable management through a printed joint is the practical failure mode. bio_scale_mm
  1-120 mm is imported from the other tendril sources, not from this paper, and is
  flagged as such. Confidence 0.45 reflects that the coil geometry prints trivially
  in PLA/TPU, not that the conductive yarn prints.'
provenance:
  query: plant tendril coiling mechanics
  seed: s008
  source: openalex
  worker: s008
  batch: 1
---

# Tendril spring buffered tether

Organism: climbing-plant tendrils (biomimicked as fused conductive yarn).

Structure. Conductive yarns fused into a tendril-like helical configuration: a coiled tether, rather than a straight wire, that is the connection between two parts which move apart.

Function. In the plant, the coil is the buffering connection between the shoot body and its support, taking extension up as uncoiling. In the mimicked yarn version it keeps electrical conductance almost unchanged under extreme stretching while also acting as a contractile element that shortens axially when driven, giving mobility, actuation and sensing in one compliant part.

Mechanism. Axial load first uncoils the helix, which is a low-force, large-displacement deformation, so strain never reaches the conductor itself and its resistance stays stable. Reversing the effect, a helix driven to change its winding pulls along its axis. The geometry therefore decouples the appendage's stretch from the tether's stretch, which is what a wrapping finger needs to keep wiring alive through repeated coil and straighten cycles.

Scale: organism 1 to 120 mm; proposed brick 10 to 60 mm.

References:
- A Biomimetic Conductive Tendril for Ultrastretchable and Integratable Electronics, Muscles, and Sensors (2018), doi:10.1021/acsnano.8b01372
- A Plant Tendril-Like Soft Robot That Grasps and Anchors by Exploiting its Material Arrangement (2022), doi:10.1109/lra.2022.3153713

Notes. Weakest card of the set and clearly labelled: ACS Nano 2018 is abstract-only, gives no dimensions and no fabrication detail (yarn fusion, not printing, so both evidence lists are empty), and its conductive/contractile behaviour is electronics rather than a mechanical brick. Kept because the transferable, printable mechanism is real and no existing brick covers it: a helical coil as strain relief for wiring that must survive a wrapping finger, and equally as a helical channel that a tendon or cable sits in. That makes it a companion to route (tendon routing, no source card yet) and to dxl_joint / dxl_wrist, which have no source card either and where cable management through a printed joint is the practical failure mode. bio_scale_mm 1-120 mm is imported from the other tendril sources, not from this paper, and is flagged as such. Confidence 0.45 reflects that the coil geometry prints trivially in PLA/TPU, not that the conductive yarn prints.
