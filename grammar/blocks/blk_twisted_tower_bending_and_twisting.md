---
id: blk_twisted_tower_bending_and_twisting
name: Twisted-tower bending and twisting finger
organism: None surveyed (Tachibana origami twisted tower; the paper's own analogy
  is an octopus-arm continuum)
structure: 'A finger is a column of stacked polygonal layers in which the faces stay
  rigid and only the creases flex: each layer is eight interconnected cells, each
  cell four congruent isosceles trapezoids whose non-parallel edges, extended, all
  meet at the layer''s centroid. An n-layer tower is 24 + 16(n-1) segments, and one
  cable runs along the column inside each of the three fingers.'
function: One cable pull makes the finger shorten, bend toward the object and twist
  passively at the same time, which let the printed three-finger hand grasp 36 objects
  of different shape, size, weight and texture, and keep working when the object's
  pose is uncertain.
mechanism: 'A layer can move only by twisting, and because every trapezoid edge points
  at the centroid, that twisting collapses the layer as a screw motion whose inter-plane
  height falls linearly with twist angle; the shortened layer then bends in any direction
  up to its geometric limit. Bending is actively controlled while twisting is passive,
  and the rotational symmetry means the contact patch on the object does not change
  as the finger twists, which is what makes fragile and irregular objects safe to
  grip. The chosen base polygon sets the range: an m-sided layer twists within plus
  or minus (2*pi/m - delta_theta), where delta_theta is the small dead angle left
  by wall thickness, and the ten-layer workspace is plotted for m = 4, 6 and 8.'
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- three-finger hand printed from two CAD conversions of the twisted tower in flexible
  and rigid polymer composites (TangoPlus and Agilus30, Model II plus Agilus30 being
  the toughest combination); the excerpt read names neither fused deposition nor a
  resin process, Lee 2020
actuation:
- tendon
- servo
- passive
parameters:
- name: layers_n
  min: 3
  max: 10
  unit: '-'
  note: workspace study uses a ten-layer tower; segment count 24 + 16(n-1), i.e. up
    to 168 for ten layers
- name: base_polygon_sides
  min: 4
  max: 8
  unit: '-'
  note: square, hexagon or octagon base; any regular polygon with m at least 3 is
    valid
- name: twist_range_per_layer
  min: 45
  max: 90
  unit: deg
  note: octagon 45, hexagon 60, square 90 degrees, each reduced by the wall-thickness
    dead angle
- name: linear_contraction_ratio
  min: 4
  max: 4
  unit: '-'
  note: extension-to-contraction can reach over 4:1
- name: layer_height
  min: 6
  max: 12
  unit: mm
  note: the paper sets layer height equal to the polygon side length; the 6-12 mm
    window is my proposal for FDM wall thickness, not a source value
- name: fingers
  min: 3
  max: 3
  unit: '-'
  note: radial three-finger layout on one chassis
- name: cables_and_motors
  min: 1
  max: 3
  unit: '-'
  note: one cable per finger, all three tied and driven by a single servo; alternating
    routing with more actuators is stated as feasible
- name: max_bend_per_layer
  min: null
  max: null
  unit: deg
  note: phi_max = 2 asin((l_i - delta_d) / (4 r1)), set by layer height and the inscribed-circle
    radius of the outer polygon
references:
- doi: 10.1109/tro.2019.2956870
  arxiv: null
  title: 'TWISTER Hand: Underactuated Robotic Gripper Inspired by Origami Twisted
    Tower'
  year: 2020
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.5
status: parked
restricted: false
notes: 'Closest existing bricks: blk_bend_and_shorten_cable_joint_column (also an
  origami contract-and-twist column, single-servo) is a near overlap, and blk_kresling_contract_twist_telescoping_column,
  blk_handed_shearing_auxetic_twist_column, blk_flared_vertebral_wings_for_axial_twist
  and blk_vertebral_axial_twist_rotator cover other twist-coupled columns; blk_monolithic_thickness_tiered_origami_fold
  already handles rigid-panel/soft-crease printing. What this card adds is a finger-level
  version with explicit geometry laws (twist range from the base polygon, 4:1 contraction,
  segment count) and the claim that passive twist plus rotational symmetry preserves
  the contact patch, which is the property a wiping finger needs. fdm_evidence is
  deliberately empty: the source names TangoPlus and Agilus30 but not the process
  in the 20k-character excerpt, and I refuse to label them PolyJet from material names
  alone. Both scale arrays are estimates, not source numbers: the excerpt contains
  no printed dimension, so bio_scale_mm is derived from the paper''s own rule that
  layer height equals polygon side length times the ten layers it plots (60-120 mm
  for 6-12 mm sides). Confidence is moderate-low because an all-filament version must
  get rigid faces and flexible creases from one TPU print, closed octagon cells trap
  support material, and the stacked layers rub, so inter-layer friction may do the
  stiffening nobody asked for. Also flag the reverse risk: that friction could be
  turned into a lock, since layer contact under cable tension is exactly the jamming
  brick''s mechanism.'
provenance:
  query: XL-320 servo gripper printed fingers
  seed: v022
  source: s2
  worker: v022
  batch: 2
---

# Twisted-tower bending and twisting finger

Organism: None surveyed (Tachibana origami twisted tower; the paper's own analogy is an octopus-arm continuum).

Structure. A finger is a column of stacked polygonal layers in which the faces stay rigid and only the creases flex: each layer is eight interconnected cells, each cell four congruent isosceles trapezoids whose non-parallel edges, extended, all meet at the layer's centroid. An n-layer tower is 24 + 16(n-1) segments, and one cable runs along the column inside each of the three fingers.

Function. One cable pull makes the finger shorten, bend toward the object and twist passively at the same time, which let the printed three-finger hand grasp 36 objects of different shape, size, weight and texture, and keep working when the object's pose is uncertain.

Mechanism. A layer can move only by twisting, and because every trapezoid edge points at the centroid, that twisting collapses the layer as a screw motion whose inter-plane height falls linearly with twist angle; the shortened layer then bends in any direction up to its geometric limit. Bending is actively controlled while twisting is passive, and the rotational symmetry means the contact patch on the object does not change as the finger twists, which is what makes fragile and irregular objects safe to grip. The chosen base polygon sets the range: an m-sided layer twists within plus or minus (2*pi/m - delta_theta), where delta_theta is the small dead angle left by wall thickness, and the ten-layer workspace is plotted for m = 4, 6 and 8.

Scale: organism 60 to 120 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- three-finger hand printed from two CAD conversions of the twisted tower in flexible and rigid polymer composites (TangoPlus and Agilus30, Model II plus Agilus30 being the toughest combination); the excerpt read names neither fused deposition nor a resin process, Lee 2020

References:
- TWISTER Hand: Underactuated Robotic Gripper Inspired by Origami Twisted Tower (2020), doi:10.1109/tro.2019.2956870

Notes. Closest existing bricks: blk_bend_and_shorten_cable_joint_column (also an origami contract-and-twist column, single-servo) is a near overlap, and blk_kresling_contract_twist_telescoping_column, blk_handed_shearing_auxetic_twist_column, blk_flared_vertebral_wings_for_axial_twist and blk_vertebral_axial_twist_rotator cover other twist-coupled columns; blk_monolithic_thickness_tiered_origami_fold already handles rigid-panel/soft-crease printing. What this card adds is a finger-level version with explicit geometry laws (twist range from the base polygon, 4:1 contraction, segment count) and the claim that passive twist plus rotational symmetry preserves the contact patch, which is the property a wiping finger needs. fdm_evidence is deliberately empty: the source names TangoPlus and Agilus30 but not the process in the 20k-character excerpt, and I refuse to label them PolyJet from material names alone. Both scale arrays are estimates, not source numbers: the excerpt contains no printed dimension, so bio_scale_mm is derived from the paper's own rule that layer height equals polygon side length times the ten layers it plots (60-120 mm for 6-12 mm sides). Confidence is moderate-low because an all-filament version must get rigid faces and flexible creases from one TPU print, closed octagon cells trap support material, and the stacked layers rub, so inter-layer friction may do the stiffening nobody asked for. Also flag the reverse risk: that friction could be turned into a lock, since layer contact under cable tension is exactly the jamming brick's mechanism.
