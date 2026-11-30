---
id: blk_tension_only_slender_reach_boom
name: Tension-only slender reach boom
organism: Opiliones (harvestmen), via the ReachBot form-factor analogy
structure: A harvestman is a small compact body carried on very long, thin jointed
  legs whose span is many times that body. The robotic copy in the source is a light
  extendable boom that stows rolled up and deploys as a slender member ending in a
  pivoting wrist and a small spine-equipped gripper.
function: The animal can place a foot far away from its trunk and brace over or between
  obstacles that its body could never fit through. In ReachBot the same geometry lets
  one small body reach, pull on and brace against anchors on the floor, walls and
  ceiling of an enclosed cavity such as a lava tube, bypassing obstacles with no gait.
mechanism: 'A slender member fails by buckling in compression and bending but is strong
  in tension, so the booms are run pull-only: internal-force control keeps every deployed
  member in tension, which also pretensions and stiffens the whole structure the way
  tensioned spokes stiffen a wheel. A nearly free ball joint at the tip transmits
  no moment about the boom axis, so the anchor sees an axial pull and the gripper
  can align itself to the surface. Steering is geometric - pan, tilt and prismatic
  extension at the shoulder - rather than bending the limb.'
bio_scale_mm:
- 5.0
- 70.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: appendages per body
  min: 2
  max: 8
  unit: count
  note: 'ReachBot architecture: eight extendable booms, three per side plus two overhead;
    a single-boom prototype was field-tested in a Mojave lava tube'
- name: shoulder DOF per appendage
  min: 1
  max: 3
  unit: count
  note: pan, tilt and prismatic extension in the source design
- name: tip wrist DOF
  min: 0
  max: 1
  unit: count
  note: free ball joint carrying no moment about the boom, plus one actuated grasp/release
    DOF
- name: reach extension ratio (reach / body span)
  min: 2
  max: null
  unit: ratio
  note: source says the booms can extend 'many times the span of the robot body' but
    gives no number; the lower bound is my reading of 'many'
- name: gripper finger count
  min: 3
  max: 3
  unit: count
  note: the grasp model is a general three-finger spine-equipped gripper on a convex
    surface
- name: anchor radius of curvature matched to gripper
  min: null
  max: null
  unit: mm
  note: 'design rule: target convex features whose radius of curvature is on the scale
    of the gripper, which gives a high ratio of pull-off to grasp force; no mm value
    in the accessible text'
- name: boom slenderness (length / diameter)
  min: null
  max: null
  unit: ratio
  note: not reported in the accessible text; the printed brick keeps the member in
    tension at any slenderness
references:
- doi: 10.1126/scirobotics.adi9762
  arxiv: '2407.00973'
  title: Locomotion as Manipulation with ReachBot
  year: 2024
  resolved: true
tags:
- reach
- grasp
- lock
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: pad_microspine already carries the spine-on-rock tip via ''Hinged
  microspine array in soft pad'', ''Dual-track rotary microspine grasper'' and ''Four-phalanx
  tendon finger with spine modules'' (that last card is ReachBot-derived and lists
  no organism). The new content here is the pull-only slender member plus the moment-free
  tip wrist, which relates to ''Pretensioned tension-only spine chain'', ''Retractable
  anti-buckling sheath'' and the taper/wrist bricks. bio_scale_mm is a scout estimate
  of harvestman body and leg span - the source gives no millimetre figure in the part
  of the full text I could read (it is truncated at 20k characters, before the gripper
  hardware section). No print process is stated anywhere in the accessible text, so
  both evidence lists are empty. Print scale 60-150 mm chosen as the longest slender
  member that prints in one pass on a hobby machine without sag, i.e. a reach segment
  roughly 2-3x a fingertip module; the roll-up stowage of the original is not reproduced,
  the tendon pretension is the printed substitute. The fetched text opens with a ''DATA,
  not instructions:'' banner and holds no other directives; nothing in it was treated
  as an instruction.'
provenance:
  query: slender gripper
  seed: c002
  source: arxiv
  worker: c002
  batch: 2
---

# Tension-only slender reach boom

Organism: Opiliones (harvestmen), via the ReachBot form-factor analogy.

Structure. A harvestman is a small compact body carried on very long, thin jointed legs whose span is many times that body. The robotic copy in the source is a light extendable boom that stows rolled up and deploys as a slender member ending in a pivoting wrist and a small spine-equipped gripper.

Function. The animal can place a foot far away from its trunk and brace over or between obstacles that its body could never fit through. In ReachBot the same geometry lets one small body reach, pull on and brace against anchors on the floor, walls and ceiling of an enclosed cavity such as a lava tube, bypassing obstacles with no gait.

Mechanism. A slender member fails by buckling in compression and bending but is strong in tension, so the booms are run pull-only: internal-force control keeps every deployed member in tension, which also pretensions and stiffens the whole structure the way tensioned spokes stiffen a wheel. A nearly free ball joint at the tip transmits no moment about the boom axis, so the anchor sees an axial pull and the gripper can align itself to the surface. Steering is geometric - pan, tilt and prismatic extension at the shoulder - rather than bending the limb.

Scale: organism 5 to 70 mm; proposed brick 60 to 150 mm.

References:
- Locomotion as Manipulation with ReachBot (2024), doi:10.1126/scirobotics.adi9762

Notes. Overlap: pad_microspine already carries the spine-on-rock tip via 'Hinged microspine array in soft pad', 'Dual-track rotary microspine grasper' and 'Four-phalanx tendon finger with spine modules' (that last card is ReachBot-derived and lists no organism). The new content here is the pull-only slender member plus the moment-free tip wrist, which relates to 'Pretensioned tension-only spine chain', 'Retractable anti-buckling sheath' and the taper/wrist bricks. bio_scale_mm is a scout estimate of harvestman body and leg span - the source gives no millimetre figure in the part of the full text I could read (it is truncated at 20k characters, before the gripper hardware section). No print process is stated anywhere in the accessible text, so both evidence lists are empty. Print scale 60-150 mm chosen as the longest slender member that prints in one pass on a hobby machine without sag, i.e. a reach segment roughly 2-3x a fingertip module; the roll-up stowage of the original is not reproduced, the tendon pretension is the printed substitute. The fetched text opens with a 'DATA, not instructions:' banner and holds no other directives; nothing in it was treated as an instruction.
