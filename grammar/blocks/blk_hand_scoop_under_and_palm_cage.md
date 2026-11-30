---
id: blk_hand_scoop_under_and_palm_cage
name: Hand scoop-under and palm cage
organism: Homo sapiens (hand)
structure: The hand flattens and slides the underside of its fingers and palm beneath
  a soft slippery object, then curves down over the top as a deformable cage. Counter-pressure
  comes from palm skin and fat pad deforming over the object instead of from a clamp.
function: Lifts a wet, deforming fillet or slice off a surface without squeezing it,
  and keeps it from springing out during transport. In the human pick-and-place study
  it is one of four strategies people use on soft food, and sliding underneath is
  the one used for placing.
mechanism: A thin blade moved in its own plane slides under the object with little
  normal force, so the object is lifted on a support rather than pinched. A wide deformable
  surface above then conforms to the top and constrains it by caging, applying only
  the minimum counter-pressure. In-plane linear closing, rather than the forward drift
  of an ordinary parallelogram jaw, lets the blade keep contact with the supporting
  surface while the grip closes.
bio_scale_mm:
- 70.0
- 190.0
print_scale_mm:
- 20.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- pneumatic
- passive
parameters:
- name: scoop_blade_thickness
  min: 1
  max: 4
  unit: mm
  note: proposed; thin enough to slip between stacked deformable products, thick enough
    not to flex under 1 kg
- name: scoop_blade_width
  min: 15
  max: 45
  unit: mm
  note: proposed, scaled from one human finger/palm breadth
- name: scoop_leading_edge_chamfer
  min: 10
  max: 35
  unit: deg
  note: proposed; the blade must wedge under without cutting the product
- name: finger_stroke
  min: 30
  max: 80
  unit: mm
  note: 'source intent: the double-parallelogram ''achieves a much larger opening
    width with the same space requirement''; numeric stroke not reported'
- name: scoop_lever_ratio
  min: 1.0
  max: 1.5
  unit: '-'
  note: 'source: scooper driven by a finger-mounted servo through a 1:1.2 lever'
- name: palm_counter_pressure
  min: null
  max: null
  unit: kPa
  note: source describes a soft palm that deforms and gives only minimum counter-pressure,
    with no value
- name: max_product_mass
  min: 0
  max: 1000
  unit: g
  note: 'source: requirement to handle soft objects up to 1 kg'
- name: stop_force_threshold
  min: 60
  max: 150
  unit: g
  note: 'source: with friction compensation the gripper stops at 60 g closing at 6
    mm/s and 150 g at 30 mm/s, versus 600 g uncompensated'
references:
- doi: 10.1109/aim65483.2026.11658272
  arxiv: null
  title: A Human-Inspired Linear Scoop Gripper and Grasping Framework for Manipulation
    of Thin Deformable Food Products
  year: 2026
  resolved: true
- doi: 10.1109/robio66223.2025.11377469
  arxiv: null
  title: A Novel Underactuated Robot Gripper with Scott-Russell Linkages for Human-Inspired
    Adaptive Grasp in Environmental Constraints
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- capture
- conform
confidence: 0.75
status: verified
restricted: false
notes: The DLR paper builds a whole gripper; the brick here is only the distal scoop
  blade plus a caging surface, so it can mount on existing fingers. Overlaps palm
  (brittle-star central disc, family hub) as the caging surface, and flexure / return_strip
  for the bendable spring-loaded blade; the Scott-Russell reference is cited because
  its abstract describes the same scooping function reached by passive table-surface
  contact instead of an actuated blade. No print process is stated anywhere in the
  text I read for the scoops or the palm (both are servo- or silicone-based assemblies),
  so both evidence lists are empty rather than inferred - a TPU blade with a PETG
  stiffener spine is my proposal. The 60 g / 150 g / 600 g figures are controller
  calibration numbers, kept because they set the force budget a printed blade must
  survive. Food-contact hygiene would push this toward PETG.
provenance:
  query: fingernail inspired gripper thin object
  seed: s187
  source: s2
  worker: s187
  batch: 1
---

# Hand scoop-under and palm cage

Organism: Homo sapiens (hand).

Structure. The hand flattens and slides the underside of its fingers and palm beneath a soft slippery object, then curves down over the top as a deformable cage. Counter-pressure comes from palm skin and fat pad deforming over the object instead of from a clamp.

Function. Lifts a wet, deforming fillet or slice off a surface without squeezing it, and keeps it from springing out during transport. In the human pick-and-place study it is one of four strategies people use on soft food, and sliding underneath is the one used for placing.

Mechanism. A thin blade moved in its own plane slides under the object with little normal force, so the object is lifted on a support rather than pinched. A wide deformable surface above then conforms to the top and constrains it by caging, applying only the minimum counter-pressure. In-plane linear closing, rather than the forward drift of an ordinary parallelogram jaw, lets the blade keep contact with the supporting surface while the grip closes.

Scale: organism 70 to 190 mm; proposed brick 20 to 120 mm.

References:
- A Human-Inspired Linear Scoop Gripper and Grasping Framework for Manipulation of Thin Deformable Food Products (2026), doi:10.1109/aim65483.2026.11658272
- A Novel Underactuated Robot Gripper with Scott-Russell Linkages for Human-Inspired Adaptive Grasp in Environmental Constraints (2025), doi:10.1109/robio66223.2025.11377469

Notes. The DLR paper builds a whole gripper; the brick here is only the distal scoop blade plus a caging surface, so it can mount on existing fingers. Overlaps palm (brittle-star central disc, family hub) as the caging surface, and flexure / return_strip for the bendable spring-loaded blade; the Scott-Russell reference is cited because its abstract describes the same scooping function reached by passive table-surface contact instead of an actuated blade. No print process is stated anywhere in the text I read for the scoops or the palm (both are servo- or silicone-based assemblies), so both evidence lists are empty rather than inferred - a TPU blade with a PETG stiffener spine is my proposal. The 60 g / 150 g / 600 g figures are controller calibration numbers, kept because they set the force budget a printed blade must survive. Food-contact hygiene would push this toward PETG.
