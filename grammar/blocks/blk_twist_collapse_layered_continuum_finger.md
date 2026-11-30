---
id: blk_twist_collapse_layered_continuum_finger
name: Twist-collapse layered continuum finger
organism: None surveyed - the finger is derived from an origami twisted tower (Tachibana
  design), not from an organism; octopus/elephant-trunk hydrostat is only this scout's
  analogy
structure: Each finger is a column of stacked polygonal layers, every layer a ring
  of eight interconnected cells whose faces are four congruent isosceles trapezoids,
  so rigid facets are joined only by thin crease walls. Two CAD modellings of the
  same tower were printed (Model I with plain creases, Model II reinforced), each
  with a single cable routed along one side.
function: One servo motor ties the three finger cables and closes or opens the whole
  hand in a single stroke, adapting to objects of different shape, size, weight and
  texture (36-object test, including an egg). The spare passive twist takes up object-pose
  error, so the grasp still works when the object is offset or tilted.
mechanism: Pulling the cable twists each layer, and the twist geometry forces the
  top and bottom planes together on a screw path (li = h - (m h / 2 pi)|theta_i|),
  so the column shortens and bends at the same time. Bending is cable-driven while
  twisting is passive, and the rotationally symmetric section keeps the same contact
  patch whichever way a finger happens to twist. Stacked layers behave as a jointless
  continuum with a linear extension-to-contraction ratio over 4:1.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- 'TWISTER finger of the three-finger gripper printed from Model II in the flexible
  material Agilus30 with rigid polymer composite facets, author year: Lee, Wang and
  Zheng 2020 (process not named in the excerpt beyond ''3-D printed''; the two soft
  materials tried were TangoPlus and Agilus30, so this is a photopolymer-type print,
  not a filament print)'
- Single-layer twisted-tower sample structures printed in two CAD modellings x two
  soft materials (TangoPlus, Agilus30) and compared for structural stiffness and durability,
  Lee, Wang and Zheng 2020 (process unstated)
actuation:
- tendon
- servo
- passive
parameters:
- name: base polygon sides m
  min: 3
  max: 8
  unit: count
  note: any regular polygon with m >= 3 sets the twist range; octagon, hexagon and
    square are plotted for the workspace comparison
- name: layers per finger n
  min: 3
  max: 10
  unit: count
  note: workspace figure uses a ten-layer tower; the paper's folded original needs
    24 + 16(n-1) segments
- name: twist range per layer
  min: 45
  max: 90
  unit: deg
  note: 'computed from the source formula +/- (2 pi/m - delta theta): 45 deg octagon,
    60 deg hexagon, 90 deg square, each minus an unreachable angle'
- name: extension-to-contraction ratio
  min: 4
  max: 4.5
  unit: ratio
  note: '''can reach over 4:1'' for the stacked tower'
- name: wall height h (= polygon side length)
  min: null
  max: null
  unit: mm
  note: the parameter that scales the whole column; no absolute value in the first
    20,000 characters of the full text
- name: cables per finger
  min: 1
  max: 1
  unit: count
  note: one cable per finger, all three tied to one servo; higher DoF stated as feasible
    by alternating cable routing and more actuators
- name: unreachable angle delta theta from wall thickness
  min: null
  max: null
  unit: deg
  note: stated to exist and to be caused by wall/crease thickness; value not given
    in the excerpt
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
confidence: 0.7
status: verified
restricted: false
notes: 'Class: servo-integrated hands and grippers (also a full-text follow-up). Overlaps
  blk_kresling_contract_twist_telescoping, blk_bend_and_shorten_cable_joint_column
  and blk_log_spiral on continuum bend-and-shorten columns; what this card adds is
  (a) the closed-form link between base polygon, twist angle and bend limit, which
  gives a printable template its twist range dial, (b) a direct comparison of two
  rigid-facet / flexible-crease CAD modellings for durability (Model I too fragile
  for repeated impact, Model II plus the softer material won), and (c) a single-servo
  tied-cable drive of three such fingers. NO FDM EVIDENCE: the materials named (TangoPlus,
  Agilus30) are not filament and the paper does not state fused filament, so both
  are recorded under other_print_evidence only. bio_scale_mm is not an organism size
  - the source gives no absolute length, so I record the column length band implied
  by the objects it grasped (egg, Rubik''s cube, snack bag, lime); print_scale_mm
  [45, 90] mm is my own proposal for a cobot finger of this family, not a printed
  value from the source. FDM risk: the mechanism needs near-rigid facets against very
  compliant creases, which single-material FDM struggles to match (crease fatigue
  at the print anisotropy), hence 0.7 rather than higher. Related-work leads I did
  NOT card because only one clause each: tunable stiffness by pressure in double-sided
  chambers, and gecko-inspired adhesive arrays arranged on finger surfaces.'
provenance:
  query: open hardware robotic gripper servo
  seed: v044
  source: openalex
  worker: v044
  batch: 2
---

# Twist-collapse layered continuum finger

Organism: None surveyed - the finger is derived from an origami twisted tower (Tachibana design), not from an organism; octopus/elephant-trunk hydrostat is only this scout's analogy.

Structure. Each finger is a column of stacked polygonal layers, every layer a ring of eight interconnected cells whose faces are four congruent isosceles trapezoids, so rigid facets are joined only by thin crease walls. Two CAD modellings of the same tower were printed (Model I with plain creases, Model II reinforced), each with a single cable routed along one side.

Function. One servo motor ties the three finger cables and closes or opens the whole hand in a single stroke, adapting to objects of different shape, size, weight and texture (36-object test, including an egg). The spare passive twist takes up object-pose error, so the grasp still works when the object is offset or tilted.

Mechanism. Pulling the cable twists each layer, and the twist geometry forces the top and bottom planes together on a screw path (li = h - (m h / 2 pi)|theta_i|), so the column shortens and bends at the same time. Bending is cable-driven while twisting is passive, and the rotationally symmetric section keeps the same contact patch whichever way a finger happens to twist. Stacked layers behave as a jointless continuum with a linear extension-to-contraction ratio over 4:1.

Scale: organism 40 to 100 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- TWISTER finger of the three-finger gripper printed from Model II in the flexible material Agilus30 with rigid polymer composite facets, author year: Lee, Wang and Zheng 2020 (process not named in the excerpt beyond '3-D printed'; the two soft materials tried were TangoPlus and Agilus30, so this is a photopolymer-type print, not a filament print)
- Single-layer twisted-tower sample structures printed in two CAD modellings x two soft materials (TangoPlus, Agilus30) and compared for structural stiffness and durability, Lee, Wang and Zheng 2020 (process unstated)

References:
- TWISTER Hand: Underactuated Robotic Gripper Inspired by Origami Twisted Tower (2020), doi:10.1109/tro.2019.2956870

Notes. Class: servo-integrated hands and grippers (also a full-text follow-up). Overlaps blk_kresling_contract_twist_telescoping, blk_bend_and_shorten_cable_joint_column and blk_log_spiral on continuum bend-and-shorten columns; what this card adds is (a) the closed-form link between base polygon, twist angle and bend limit, which gives a printable template its twist range dial, (b) a direct comparison of two rigid-facet / flexible-crease CAD modellings for durability (Model I too fragile for repeated impact, Model II plus the softer material won), and (c) a single-servo tied-cable drive of three such fingers. NO FDM EVIDENCE: the materials named (TangoPlus, Agilus30) are not filament and the paper does not state fused filament, so both are recorded under other_print_evidence only. bio_scale_mm is not an organism size - the source gives no absolute length, so I record the column length band implied by the objects it grasped (egg, Rubik's cube, snack bag, lime); print_scale_mm [45, 90] mm is my own proposal for a cobot finger of this family, not a printed value from the source. FDM risk: the mechanism needs near-rigid facets against very compliant creases, which single-material FDM struggles to match (crease fatigue at the print anisotropy), hence 0.7 rather than higher. Related-work leads I did NOT card because only one clause each: tunable stiffness by pressure in double-sided chambers, and gecko-inspired adhesive arrays arranged on finger surfaces.
