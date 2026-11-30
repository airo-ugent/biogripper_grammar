---
id: blk_palm_touch_snap_through_granary_grasp
name: Palm-touch snap-through granary grasp
organism: none (granary is a shape analogy used by the authors; no organism is named
  in the source)
structure: 'A chamber palm with a palm cap and three curved fingers that taper thinner
  toward the contact point and the tip, moulded as one part from two hardnesses: firmer
  fingers and cap, softer palm. The thick joint on the inner palm-to-finger side is
  inextensible but flexible backwards and sideways.'
function: 'It grasps without any sensor or controller: the palm closing onto an object
  is itself the sensing event, and the fingers snap shut around it, in enveloping,
  pinching and caging modes, holding soft, brittle or irregular items up to about
  200 g and spheres up to about 54 mm.'
mechanism: The palm is a thin-walled elastic spherical shell with two stable states,
  modelled as a 2D arched beam whose ends are allowed to rotate. Contact force on
  the palm centre stores strain energy until the shell snaps through to the second
  minimum, which drives the finger roots past each other and closes the gripper, so
  the default rest state is closed and a light object is held with no power at all.
  Positive pressure in the palm chamber then raises holding force and negative pressure
  opens it, and the same threshold can be read as a pressure set-point, which makes
  the sensing switchable between passive and active.
bio_scale_mm:
- 54.0
- 54.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence: []
other_print_evidence:
- the granary gripper was cast as one part from silicone (Smooth Sil 960 Shore 60A
  fingers and cap, Dragon Skin 30 palm) poured into moulds 3D printed on a MakerBot
  Replicator 2, Dong 2021
actuation:
- passive
- pneumatic
parameters:
- name: maximum object diameter
  min: 20
  max: 54
  unit: mm
  note: 'source: spherical objects up to about 54 mm'
- name: maximum payload
  min: 50
  max: 200
  unit: g
  note: 'source: around 200 g in experiment, 0.2 kg design target'
- name: palm shell wall thickness
  min: 1.5
  max: 3
  unit: mm
  note: not stated by this source; 2 mm is what the equivalent bistable chambers use
    in Qin 2025
- name: finger taper (root to tip thickness)
  min: 1
  max: 6
  unit: mm
  note: 'source: gradual thinning from contact point to end, which also lets the palm
    touch before the fingers and seals when closed; values proposed'
- name: inner joint thickness
  min: 2
  max: 8
  unit: mm
  note: source names a thick inextensible inner joint that fixes the bending direction;
    value proposed
- name: finger count
  min: 2
  max: 3
  unit: count
  note: 'source: three fingers are sufficient for stable grasps and deform a delicate
    object less than two'
references:
- doi: null
  arxiv: '2111.04046'
  title: 'GSG: A Granary Soft Gripper with Mechanical Force Sensing via 3-Dimensional
    Snap-Through Structure'
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- lock
- capture
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'The transferable brick is the palm-touch trigger, not the air chamber: a normally-closed
  bistable shell that opens when its centre is pressed. That is a good fit for wiping
  - press the palm on the surface, the fingers release - and the source also notes
  the closed default seals better, which matters in a wet, dirty cleaning environment.
  Overlap: same family as blk_impact_latched_bistable_arch_gripper (impact-triggered
  bistable arch) and blk_tip_bistable / blk_venus_flytrap; what it adds is the palm-as-mechanical-sensor
  trigger, the three grasp modes in one part, and the co-rotational arched-beam model
  (its Eqs 1-7) which is a usable closed-form sizing route for a snap-through template
  - notably it permits end rotation, unlike the fixed-end model the earlier bistable
  grippers assumed. Not promotable as published (pneumatic), so a brick would be the
  passive half only, reset by the host jaw. bio_scale_mm carries [54, 54]: no organism,
  and 54 mm (max graspable sphere) is the only device size the extracted text gives.
  print_scale_mm 60-100 mm is the palm-plus-three-finger unit sized to sit on the
  library''s palm hub; the source never states the gripper''s own envelope. fdm_evidence
  is empty deliberately: the MakerBot printed the moulds, and the sentence about them
  is internally inconsistent (''moulds are 3D printed from a silicone elastomer by
  a MakerBot Replicator 2'', a filament machine), so I recorded it under casting in
  printed moulds and did not claim a filament print of the gripper.'
provenance:
  query: snap-through gripper
  seed: t005
  source: arxiv
  worker: t005
  batch: 2
---

# Palm-touch snap-through granary grasp

Organism: none (granary is a shape analogy used by the authors; no organism is named in the source).

Structure. A chamber palm with a palm cap and three curved fingers that taper thinner toward the contact point and the tip, moulded as one part from two hardnesses: firmer fingers and cap, softer palm. The thick joint on the inner palm-to-finger side is inextensible but flexible backwards and sideways.

Function. It grasps without any sensor or controller: the palm closing onto an object is itself the sensing event, and the fingers snap shut around it, in enveloping, pinching and caging modes, holding soft, brittle or irregular items up to about 200 g and spheres up to about 54 mm.

Mechanism. The palm is a thin-walled elastic spherical shell with two stable states, modelled as a 2D arched beam whose ends are allowed to rotate. Contact force on the palm centre stores strain energy until the shell snaps through to the second minimum, which drives the finger roots past each other and closes the gripper, so the default rest state is closed and a light object is held with no power at all. Positive pressure in the palm chamber then raises holding force and negative pressure opens it, and the same threshold can be read as a pressure set-point, which makes the sensing switchable between passive and active.

Scale: organism 54 to 54 mm; proposed brick 60 to 100 mm.

Other print evidence (not FDM):
- the granary gripper was cast as one part from silicone (Smooth Sil 960 Shore 60A fingers and cap, Dragon Skin 30 palm) poured into moulds 3D printed on a MakerBot Replicator 2, Dong 2021

References:
- GSG: A Granary Soft Gripper with Mechanical Force Sensing via 3-Dimensional Snap-Through Structure (2021), arXiv:2111.04046

Notes. The transferable brick is the palm-touch trigger, not the air chamber: a normally-closed bistable shell that opens when its centre is pressed. That is a good fit for wiping - press the palm on the surface, the fingers release - and the source also notes the closed default seals better, which matters in a wet, dirty cleaning environment. Overlap: same family as blk_impact_latched_bistable_arch_gripper (impact-triggered bistable arch) and blk_tip_bistable / blk_venus_flytrap; what it adds is the palm-as-mechanical-sensor trigger, the three grasp modes in one part, and the co-rotational arched-beam model (its Eqs 1-7) which is a usable closed-form sizing route for a snap-through template - notably it permits end rotation, unlike the fixed-end model the earlier bistable grippers assumed. Not promotable as published (pneumatic), so a brick would be the passive half only, reset by the host jaw. bio_scale_mm carries [54, 54]: no organism, and 54 mm (max graspable sphere) is the only device size the extracted text gives. print_scale_mm 60-100 mm is the palm-plus-three-finger unit sized to sit on the library's palm hub; the source never states the gripper's own envelope. fdm_evidence is empty deliberately: the MakerBot printed the moulds, and the sentence about them is internally inconsistent ('moulds are 3D printed from a silicone elastomer by a MakerBot Replicator 2', a filament machine), so I recorded it under casting in printed moulds and did not claim a filament print of the gripper.
