---
id: blk_unbonded_counter_wound_armour_rod_sleeve
name: Unbonded counter-wound armour rod sleeve
organism: None named in the sources - unbonded flexible riser armour (offshore engineering).
  The armadillo banded carapace is my analogue only, not the papers'
structure: A sleeve of several separately wound, non-bonded layers of helical load-bearing
  elements lying in the grooves of the layer beneath, around a gas-tight flexible
  membrane. Each layer is an independent chain of rods or wires; nothing is glued
  to its neighbour.
function: In the pipe it takes internal pressure, end-cap load and tension in one
  set of layers and external pressure, clamping and crushing loads in the other, while
  the whole sleeve stays free to bend. For a finger it is a shell that is limp when
  unloaded and load-bearing on command, with the grip transmitted only through sliding
  contacts.
mechanism: Load crosses the sleeve by contact pressure and friction between wound
  elements, so bending stiffness is set by how hard the layers are pressed together,
  not by the modulus of a bonded wall; fibre-Bragg-grating measurement on a real armour
  wire separates the friction-induced axial stress from the bending stress about the
  wire's strong axis, and a shear-interaction model is fitted to that split. Pull
  the sleeve axially with a tendon or servo winch, or inflate the membrane behind
  the rods, and the rod-on-rod normal force rises until the layers stop slipping and
  the segment behaves like a stiff beam; release and it goes compliant again. The
  same knob that gives the stiffness switch also gives wear, so the useful print range
  is the one where slip is reversible.
bio_scale_mm:
- 178.0
- 229.0
print_scale_mm:
- 14.0
- 34.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- pneumatic
- passive
parameters:
- name: armour_layers
  min: 2
  max: 4
  unit: count
  note: the source's outer armour is two cross-wound layers
- name: wrap_angle_deg
  min: 45
  max: 75
  unit: deg
  note: proposed; the abstract gives no angle
- name: rod_diameter_mm
  min: 1.5
  max: 4
  unit: mm
  note: print proposal for 14-34 mm sleeve bore
- name: rod_pitch_mm
  min: 3
  max: 8
  unit: mm
  note: spacing along the helix; sets how far rods can slide before they butt
- name: interlayer_gap_mm
  min: 0.2
  max: 1
  unit: mm
  note: the sliding annulus; must stay open or the sleeve jams permanently
- name: axial_preload_N
  min: 5
  max: 80
  unit: N
  note: tendon/servo pull that switches the sleeve limp to stiff; proposed
- name: membrane_pressure_kPa
  min: 0
  max: 300
  unit: kPa
  note: pneumatic alternative drive; proposed
- name: contact_pair
  min: null
  max: null
  unit: null
  note: TPU-on-PETG or nylon-on-TPU rods; friction coefficient is the design variable
references:
- doi: 10.1115/omae2004-51175
  arxiv: null
  title: Qualification Approach to Unbonded Flexible Pipes With Fibre Reinforced Armour
    Layer
  year: 2004
  resolved: true
- doi: 10.1115/omae2002-28092
  arxiv: null
  title: Calibration of a Flexible Pipe Tensile Armour Stress Model Based on Fibre
    Optic Monitoring
  year: 2002
  resolved: true
- doi: 10.1002/jmor.10475
  arxiv: null
  title: Osteoderm morphology and development in the nine-banded armadillo, Dasypus
    novemcinctus (Mammalia, Xenarthra, Cingulata)
  year: 2006
  resolved: true
tags:
- stiffen
- lock
- wrap
- conform
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: the crossed-helical and jamming family already covers much of this
  geometry - blk_crossed_helical_fibre_expansion_sleeve, blk_crossed_helical_fibre_wrap_magic_angle,
  blk_counter_handed_helical_torsion_layer, blk_helical_electrostatic_layer_jamming,
  blk_overlapping_laminate_layer_jamming, blk_cross_layer_jamming_finger_body, blk_armadillo_osteoderm_layer_jamming,
  blk_vacuum_jammed_interlocked_printed_fabric. Two things are new: the switch is
  driven axially by a tendon or servo winch rather than by vacuum, layer rotation
  or electrostatics, and the elements are discrete loose rods running in each other''s
  grooves so the stiffness law is friction plus shear-lag, which the 2002 paper actually
  measures and separates into friction and bending components. That measured split
  is the reference a template designer can aim at. bio_scale_mm 178-229 mm is the
  source''s own structure scale (7 and 9 inch nominal risers), not an organism, chosen
  for transparency; the armadillo-banded-zone analogue is tens of mm and is carried
  by the 2006 reference. print_scale_mm 14-34 mm is the sleeve bore over a cobot finger.
  NO FDM EVIDENCE: both pipe sources work in steel wire and carbon/epoxy tow and name
  no printing at all, so confidence is capped at 0.5; the print route I assume is
  rods laid into a printed helical track, or a printed two-start helical groove with
  a second sliding band.'
provenance:
  query: armadillo osteoderm flexible armour mechanics
  seed: j034
  source: crossref
  worker: j034
  batch: 3
---

# Unbonded counter-wound armour rod sleeve

Organism: None named in the sources - unbonded flexible riser armour (offshore engineering). The armadillo banded carapace is my analogue only, not the papers'.

Structure. A sleeve of several separately wound, non-bonded layers of helical load-bearing elements lying in the grooves of the layer beneath, around a gas-tight flexible membrane. Each layer is an independent chain of rods or wires; nothing is glued to its neighbour.

Function. In the pipe it takes internal pressure, end-cap load and tension in one set of layers and external pressure, clamping and crushing loads in the other, while the whole sleeve stays free to bend. For a finger it is a shell that is limp when unloaded and load-bearing on command, with the grip transmitted only through sliding contacts.

Mechanism. Load crosses the sleeve by contact pressure and friction between wound elements, so bending stiffness is set by how hard the layers are pressed together, not by the modulus of a bonded wall; fibre-Bragg-grating measurement on a real armour wire separates the friction-induced axial stress from the bending stress about the wire's strong axis, and a shear-interaction model is fitted to that split. Pull the sleeve axially with a tendon or servo winch, or inflate the membrane behind the rods, and the rod-on-rod normal force rises until the layers stop slipping and the segment behaves like a stiff beam; release and it goes compliant again. The same knob that gives the stiffness switch also gives wear, so the useful print range is the one where slip is reversible.

Scale: organism 178 to 229 mm; proposed brick 14 to 34 mm.

References:
- Qualification Approach to Unbonded Flexible Pipes With Fibre Reinforced Armour Layer (2004), doi:10.1115/omae2004-51175
- Calibration of a Flexible Pipe Tensile Armour Stress Model Based on Fibre Optic Monitoring (2002), doi:10.1115/omae2002-28092
- Osteoderm morphology and development in the nine-banded armadillo, Dasypus novemcinctus (Mammalia, Xenarthra, Cingulata) (2006), doi:10.1002/jmor.10475

Notes. OVERLAP: the crossed-helical and jamming family already covers much of this geometry - blk_crossed_helical_fibre_expansion_sleeve, blk_crossed_helical_fibre_wrap_magic_angle, blk_counter_handed_helical_torsion_layer, blk_helical_electrostatic_layer_jamming, blk_overlapping_laminate_layer_jamming, blk_cross_layer_jamming_finger_body, blk_armadillo_osteoderm_layer_jamming, blk_vacuum_jammed_interlocked_printed_fabric. Two things are new: the switch is driven axially by a tendon or servo winch rather than by vacuum, layer rotation or electrostatics, and the elements are discrete loose rods running in each other's grooves so the stiffness law is friction plus shear-lag, which the 2002 paper actually measures and separates into friction and bending components. That measured split is the reference a template designer can aim at. bio_scale_mm 178-229 mm is the source's own structure scale (7 and 9 inch nominal risers), not an organism, chosen for transparency; the armadillo-banded-zone analogue is tens of mm and is carried by the 2006 reference. print_scale_mm 14-34 mm is the sleeve bore over a cobot finger. NO FDM EVIDENCE: both pipe sources work in steel wire and carbon/epoxy tow and name no printing at all, so confidence is capped at 0.5; the print route I assume is rods laid into a printed helical track, or a printed two-start helical groove with a second sliding band.
