---
id: blk_per_actuator_layer_jamming_two_dof
name: Per-actuator layer-jamming two-DoF finger
organism: None reported (two opposed bending actuators, each with its own integrated
  layer-jamming unit; layer jamming's biological kin is overlapping dermal plates,
  already carded for Dasypus)
structure: A single printed finger with two DoF made from a top and a bottom bending
  actuator, and each actuator contains its own separate layer-jamming unit, so laminae
  are stacked inside the same chamber that inflates to bend it.
function: One finger gets four distinct motions from two pressure lines, and whichever
  side is jammed stops that direction of bending, so the finger can hold a chosen
  posture against an external force instead of collapsing when the load arrives.
mechanism: Inflation of one actuator curls the finger toward or away from that side;
  pulling the jamming unit of an actuator packs its internal laminae, which locks
  shear between the plies and raises the bending stiffness of that side, so stiffness
  increases with the aid of the layer jamming mechanism while the other side stays
  free. Because jamming is local to each actuator rather than global to the finger
  body, bending angle and stiffened direction are set by which unit is pressurised
  and which is jammed. The prototype was printed as one piece in multiple materials
  with no separate casting step, which is the fabrication point that matters for a
  brick library.
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Two-DoF variable-stiffness finger printed as one multi-material part on an Object350
  Connex (material jetting, no casting) (Zhu 2018)
actuation:
- pneumatic
- vacuum
parameters:
- name: DoF per finger
  min: 2
  max: 2
  unit: count
  note: top and bottom actuators
- name: distinct finger motions demonstrated
  min: 4
  max: 4
  unit: count
  note: the four combinations of inflating either actuator
- name: jamming units per finger
  min: 2
  max: 2
  unit: count
  note: one per actuator, so stiffening is directional
- name: lamina count inside a jamming unit
  min: null
  max: null
  unit: plies
  note: not given in the abstract; a printed template would span 3 to 9 plies
- name: ply thickness
  min: null
  max: null
  unit: mm
  note: not given; printed ply thickness is the natural template knob
references:
- doi: 10.1109/mecatronics.2018.8495838
  arxiv: null
  title: A 3D printed Two DoF Soft Robotic Finger With Variable Stiffness
  year: 2018
  resolved: true
- doi: 10.1109/lra.2026.3668999
  arxiv: null
  title: Sandwich Jamming-Based Variable Stiffness Structures With User-Defined Degrees
    of Freedom for Soft Wearable Devices
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- wrap
- grasp
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Abstract-only card for both sources. The evidence is material-jetting, not
  filament, so nothing goes in fdm_evidence and confidence reflects that only the
  concept transfers: an FDM version is TPU bending chambers with a PLA or PETG lamina
  stack and a strap or vacuum line per side. The transferable idea is per-direction
  jamming - a cleaning finger that can stiffen against the wall it pushes on while
  staying free to curl. Overlaps: blk_rotational_layer_jamming_printed_finger (whose
  own library note already points at the sandwich-jamming relative sized to human
  IP and MCP joints, i.e. Kim and Park 2026, cited here as that successor), blk_overlapping_laminate_layer_jamming,
  blk_cross_layer_jamming_finger_body, blk_armadillo_osteoderm_layer_jamming, blk_layer_jammed_printed_lamina_finger
  (status rejected in bricks.json - this card''s per-actuator variant may be the reason
  to revisit it). Al-Abeach 2018 (DOI 10.1007/s42235-018-0018-8, granular jamming
  plus biological pneumatic muscles) came back in these hits with an empty abstract
  and is therefore not cited. Sizes are not reported by either source: both scale
  fields are proposals for a cobot finger, not source measurements.'
provenance:
  query: variable stiffness soft finger mechanical jamming
  seed: j021
  source: openalex
  worker: j021
  batch: 3
---

# Per-actuator layer-jamming two-DoF finger

Organism: None reported (two opposed bending actuators, each with its own integrated layer-jamming unit; layer jamming's biological kin is overlapping dermal plates, already carded for Dasypus).

Structure. A single printed finger with two DoF made from a top and a bottom bending actuator, and each actuator contains its own separate layer-jamming unit, so laminae are stacked inside the same chamber that inflates to bend it.

Function. One finger gets four distinct motions from two pressure lines, and whichever side is jammed stops that direction of bending, so the finger can hold a chosen posture against an external force instead of collapsing when the load arrives.

Mechanism. Inflation of one actuator curls the finger toward or away from that side; pulling the jamming unit of an actuator packs its internal laminae, which locks shear between the plies and raises the bending stiffness of that side, so stiffness increases with the aid of the layer jamming mechanism while the other side stays free. Because jamming is local to each actuator rather than global to the finger body, bending angle and stiffened direction are set by which unit is pressurised and which is jammed. The prototype was printed as one piece in multiple materials with no separate casting step, which is the fabrication point that matters for a brick library.

Scale: organism 30 to 80 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Two-DoF variable-stiffness finger printed as one multi-material part on an Object350 Connex (material jetting, no casting) (Zhu 2018)

References:
- A 3D printed Two DoF Soft Robotic Finger With Variable Stiffness (2018), doi:10.1109/mecatronics.2018.8495838
- Sandwich Jamming-Based Variable Stiffness Structures With User-Defined Degrees of Freedom for Soft Wearable Devices (2026), doi:10.1109/lra.2026.3668999

Notes. Abstract-only card for both sources. The evidence is material-jetting, not filament, so nothing goes in fdm_evidence and confidence reflects that only the concept transfers: an FDM version is TPU bending chambers with a PLA or PETG lamina stack and a strap or vacuum line per side. The transferable idea is per-direction jamming - a cleaning finger that can stiffen against the wall it pushes on while staying free to curl. Overlaps: blk_rotational_layer_jamming_printed_finger (whose own library note already points at the sandwich-jamming relative sized to human IP and MCP joints, i.e. Kim and Park 2026, cited here as that successor), blk_overlapping_laminate_layer_jamming, blk_cross_layer_jamming_finger_body, blk_armadillo_osteoderm_layer_jamming, blk_layer_jammed_printed_lamina_finger (status rejected in bricks.json - this card's per-actuator variant may be the reason to revisit it). Al-Abeach 2018 (DOI 10.1007/s42235-018-0018-8, granular jamming plus biological pneumatic muscles) came back in these hits with an empty abstract and is therefore not cited. Sizes are not reported by either source: both scale fields are proposals for a cobot finger, not source measurements.
