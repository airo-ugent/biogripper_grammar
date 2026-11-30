---
id: blk_helically_wound_electrostatic_layer_2
name: Helically wound electrostatic layer-jamming sleeve
organism: No organism cited by the source (capstan / Euler belt-friction sleeve);
  nearest analogue a snake body coil on a branch (Serpentes)
structure: An insulating cylinder printed with a helical groove carries a fixed electrode
  (copper foil laminated with polyimide film) seated in the groove, with a second
  foil-and-PI strip wound helically over it so the dielectric faces stay in contact
  along the wrap. Pitch is set so turns do not overlap on the core.
function: 'It turns a thin sleeve into a continuously tunable joint or tendon sheath:
  voltage off, the wound strip slides free; voltage on, it transmits torque. Used
  as a voltage-driven variable-stiffness robotic finger with no vacuum line and no
  sealing problem.'
mechanism: Electrostatic attraction between the electrodes (parallel-plate, force
  proportional to V squared) adds normal pressure at the dielectric interface and
  raises interlayer friction. Winding the strip helically makes held tension grow
  exponentially with wrap angle through the capstan relation, so the same contact
  area stiffens far more than a flat stack at a smaller footprint. A small tension
  on the free end of the wound strip sets the baseline that voltage then modulates.
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Cylindrical core with helical guide grooves, described only as 3D printing technology
  with process and material unstated, Bai 2025
- Robotic finger prototype integrating the HWS-ELJ sleeve, fabrication process not
  stated, Bai 2025
actuation:
- other
- tendon
parameters:
- name: total wrap angle
  min: 450
  max: 450
  unit: deg
  note: fixed by the helical groove; friction and held tension grow exponentially
    with angle
- name: fixed-electrode width
  min: 8
  max: 8
  unit: mm
  note: copper foil adhered into the groove
- name: winding-electrode width
  min: 7
  max: 7
  unit: mm
  note: copper foil centred on the PI carrier
- name: dielectric film width
  min: 9
  max: 10
  unit: mm
  note: PI films overhanging the foil about 1 mm each side for insulation and edge
    protection
- name: winding-end preload
  min: 0.25
  max: 1.0
  unit: N
  note: specimens 1-3; suspended 25, 50 and 100 g weights
- name: PI-to-PI static friction coefficient
  min: 0.22
  max: 0.22
  unit: '-'
  note: spring-dynamometer pull-onset test under 50-200 g normal load, three repeats
- name: dielectric permittivity
  min: 7.0
  max: 7.0
  unit: F/m as printed in Table I
  note: value as typeset by the source; effective gap is the sum of the two film thicknesses
- name: helix core radius
  min: null
  max: null
  unit: mm
  note: kept symbolic as R in the model; no numeric value in the text available to
    me
references:
- doi: null
  arxiv: '2512.21534'
  title: A Novel Robotic Variable Stiffness Mechanism Based on Helically Wound Structured
    Electrostatic Layer Jamming
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Almost certainly the source already carried by blk_helical_electrostatic_layer_jamming
  (verified, Helical electrostatic layer-jamming sleeve); this card adds the fabrication
  parameter set above and the capstan scaling law. Also overlaps blk_overlapping_laminate_layer_jamming,
  blk_layer_jammed_printed_lamina_finger, blk_rotational_layer_jamming_printed_finger
  and, as a routing brick, blk_annular_pulley_tendon_trochlea. Off the seed class
  for the stiffening itself (voltage, not tendon/servo); the tendon entry refers only
  to the winding-end preload pulled by a motor. FDM doubt: the only printed part is
  the grooved core and the source never says filament extrusion, so fdm_evidence is
  empty; a brick needs a printed groove plus foil, polyimide and a high-voltage supply,
  hence 0.5. bio_scale_mm has no biological anchor - 8 mm is the printed fixed-electrode
  width and 15 mm my allowance for a finger-segment sleeve; no core diameter is given.'
provenance:
  query: variable stiffness finger
  seed: j002
  source: arxiv
  worker: j002
  batch: 3
---

# Helically wound electrostatic layer-jamming sleeve

Organism: No organism cited by the source (capstan / Euler belt-friction sleeve); nearest analogue a snake body coil on a branch (Serpentes).

Structure. An insulating cylinder printed with a helical groove carries a fixed electrode (copper foil laminated with polyimide film) seated in the groove, with a second foil-and-PI strip wound helically over it so the dielectric faces stay in contact along the wrap. Pitch is set so turns do not overlap on the core.

Function. It turns a thin sleeve into a continuously tunable joint or tendon sheath: voltage off, the wound strip slides free; voltage on, it transmits torque. Used as a voltage-driven variable-stiffness robotic finger with no vacuum line and no sealing problem.

Mechanism. Electrostatic attraction between the electrodes (parallel-plate, force proportional to V squared) adds normal pressure at the dielectric interface and raises interlayer friction. Winding the strip helically makes held tension grow exponentially with wrap angle through the capstan relation, so the same contact area stiffens far more than a flat stack at a smaller footprint. A small tension on the free end of the wound strip sets the baseline that voltage then modulates.

Scale: organism 8 to 15 mm; proposed brick 12 to 40 mm.

Other print evidence (not FDM):
- Cylindrical core with helical guide grooves, described only as 3D printing technology with process and material unstated, Bai 2025
- Robotic finger prototype integrating the HWS-ELJ sleeve, fabrication process not stated, Bai 2025

References:
- A Novel Robotic Variable Stiffness Mechanism Based on Helically Wound Structured Electrostatic Layer Jamming (2025), arXiv:2512.21534

Notes. Almost certainly the source already carried by blk_helical_electrostatic_layer_jamming (verified, Helical electrostatic layer-jamming sleeve); this card adds the fabrication parameter set above and the capstan scaling law. Also overlaps blk_overlapping_laminate_layer_jamming, blk_layer_jammed_printed_lamina_finger, blk_rotational_layer_jamming_printed_finger and, as a routing brick, blk_annular_pulley_tendon_trochlea. Off the seed class for the stiffening itself (voltage, not tendon/servo); the tendon entry refers only to the winding-end preload pulled by a motor. FDM doubt: the only printed part is the grooved core and the source never says filament extrusion, so fdm_evidence is empty; a brick needs a printed groove plus foil, polyimide and a high-voltage supply, hence 0.5. bio_scale_mm has no biological anchor - 8 mm is the printed fixed-electrode width and 15 mm my allowance for a finger-segment sleeve; no core diameter is given.
