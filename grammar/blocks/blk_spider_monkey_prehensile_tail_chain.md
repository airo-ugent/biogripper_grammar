---
id: blk_spider_monkey_prehensile_tail_chain
name: Spider monkey prehensile tail chain
organism: Ateles (spider monkey; A. hybridus, A. belzebuth, A. geoffroyi vellerasus)
structure: A meter-long caudal chain of typically 33 vertebrae that shrink toward
  the tip, the smallest about the size of a grain of barley. Vertebrae 1-8 are stout
  with well-developed tendon-attachment processes, 9-17 are longer and slenderer,
  and the distal ones are small and more freely articulated, with muscles distributed
  radially around the column and a hairless ventral pad near the tip.
function: 'The tail works as a fifth limb: brachiation, suspension, balance, extended
  reach and retrieval of food from openings that admit a tail but not a hand. It wraps
  around branches and around objects of very different sizes to grasp, move and release
  them.'
mechanism: Segment-by-segment pin-like bending of a tapering chain, pulled by tendons
  of three different lengths routed through the bony processes, closes the arm around
  an object with no separate gripper. Because bending stiffness falls toward the tip,
  a long distal tendon curls only the compliant end while the base stays put, so five
  wires generate many enclosing shapes (loops, hooks, C-forms). Measured on the life-size
  robot, the force to pull an object out of the wrap rose roughly linearly with enclosed
  object diameter and also with the number of edges of a polygonal object, i.e. contact
  area and edge interlock both add hold.
bio_scale_mm:
- 5.0
- 1000.0
print_scale_mm:
- 10.0
- 150.0
fdm_evidence:
- 29 pin-jointed tail vertebrae with tendon-routing processes, Tough PLA printed on
  an Ultimaker S5, Doerfler 2023
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: vertebra_length
  min: 12
  max: 42
  unit: mm
  note: 'printed robot: ~32 mm proximal (190 mm / 6), ~42 mm middle (420 mm / 10),
    ~16 mm distal (210 mm / 13), ~12 mm tip (110 mm / 9); length falls toward the
    tip'
- name: n_vertebrae
  min: 4
  max: 33
  unit: count
  note: biology ~33; robot 29 printed + 9 loose tip beads; a 150 mm brick spans 4-8
- name: joint_pin_diameter
  min: 4.76
  max: 4.76
  unit: mm
  note: 3/16 in steel clevis pin in the robot; printed hinge or inserted rod equivalent
- name: tendon_diameter
  min: 1.2
  max: 1.2
  unit: mm
  note: 0.047 in nylon-coated 7x7 galvanised wire rope; Dyneema cord analogue
- name: n_control_tendons
  min: 3
  max: 5
  unit: count
  note: two antagonistic dorsal/ventral pairs plus one extra mid-length ventral wire,
    in three distinct run lengths (proximal-only, to middle, to tip)
- name: grasp_object_diameter
  min: 49
  max: 70
  unit: mm
  note: pull-out force roughly linear over this range; higher for polygonal than round
    objects
- name: process_protrusion_height
  min: null
  max: null
  unit: mm
  note: processes carry and anchor the tendons, wider in the proximal region; the
    source gives no dimension
- name: region_length
  min: 190
  max: 420
  unit: mm
  note: life-size robot regions (proximal 190, middle 420, distal 210 + 110 flexible);
    a brick is a scaled section, not a whole tail
references:
- doi: 10.1109/robosoft55895.2023.10122106
  arxiv: '2306.11878'
  title: Hybrid Soft-Rigid Continuum Robot Inspired by Spider Monkey Tail
  year: 2023
  resolved: true
- doi: 10.1109/robosoft54090.2022.9762183
  arxiv: '2202.06605'
  title: Hybrid Soft Robots Incorporating Soft and Stiff Elements
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: merged
restricted: false
notes: 'Primary card of the seed. OVERLAP: same family as blk_log_spiral / taper (octopus-trunk
  spiral chain) and blk_brittle_star_ossicle (vertebra segment) - what it adds is
  a resolved FDM reference (Tough PLA, Ultimaker S5) with whole-arm wrap grasp data,
  plus the multi-length tendon programme. Also supports the empty `route` brick: the
  printed processes are tendon guides/anchors on a segment chain (source reports the
  geometry, not its dimensions). print_scale_mm chosen from the printed robot''s own
  segment lengths (12-42 mm) up to a 4-8 segment chain at the 150 mm brick cap; the
  biological tail is ~1 m, so the brick is a scaled section, and the 5 mm tip beads
  were cut from 6.4 mm OD PVC tubing (stock, not printed), so the tip joint is better
  printed as a flexure than reproduced as tubing. Arachchige and Godage 2022 is cited
  for the comparison in Doerfler''s Table I (rigid-linked backbone plus McKibben muscles,
  gripper at the tip rather than whole-arm) and is abstract-only for me. Pull-out
  force is the metric the curator can target for M1-M4 (cloth, sponge, brush).'
provenance:
  query: monkey tail inspired soft gripper
  seed: s011
  source: s2
  worker: s011
  batch: 1
---

# Spider monkey prehensile tail chain

Organism: Ateles (spider monkey; A. hybridus, A. belzebuth, A. geoffroyi vellerasus).

Structure. A meter-long caudal chain of typically 33 vertebrae that shrink toward the tip, the smallest about the size of a grain of barley. Vertebrae 1-8 are stout with well-developed tendon-attachment processes, 9-17 are longer and slenderer, and the distal ones are small and more freely articulated, with muscles distributed radially around the column and a hairless ventral pad near the tip.

Function. The tail works as a fifth limb: brachiation, suspension, balance, extended reach and retrieval of food from openings that admit a tail but not a hand. It wraps around branches and around objects of very different sizes to grasp, move and release them.

Mechanism. Segment-by-segment pin-like bending of a tapering chain, pulled by tendons of three different lengths routed through the bony processes, closes the arm around an object with no separate gripper. Because bending stiffness falls toward the tip, a long distal tendon curls only the compliant end while the base stays put, so five wires generate many enclosing shapes (loops, hooks, C-forms). Measured on the life-size robot, the force to pull an object out of the wrap rose roughly linearly with enclosed object diameter and also with the number of edges of a polygonal object, i.e. contact area and edge interlock both add hold.

Scale: organism 5 to 1000 mm; proposed brick 10 to 150 mm.

FDM evidence:
- 29 pin-jointed tail vertebrae with tendon-routing processes, Tough PLA printed on an Ultimaker S5, Doerfler 2023

References:
- Hybrid Soft-Rigid Continuum Robot Inspired by Spider Monkey Tail (2023), doi:10.1109/robosoft55895.2023.10122106
- Hybrid Soft Robots Incorporating Soft and Stiff Elements (2022), doi:10.1109/robosoft54090.2022.9762183

Notes. Primary card of the seed. OVERLAP: same family as blk_log_spiral / taper (octopus-trunk spiral chain) and blk_brittle_star_ossicle (vertebra segment) - what it adds is a resolved FDM reference (Tough PLA, Ultimaker S5) with whole-arm wrap grasp data, plus the multi-length tendon programme. Also supports the empty `route` brick: the printed processes are tendon guides/anchors on a segment chain (source reports the geometry, not its dimensions). print_scale_mm chosen from the printed robot's own segment lengths (12-42 mm) up to a 4-8 segment chain at the 150 mm brick cap; the biological tail is ~1 m, so the brick is a scaled section, and the 5 mm tip beads were cut from 6.4 mm OD PVC tubing (stock, not printed), so the tip joint is better printed as a flexure than reproduced as tubing. Arachchige and Godage 2022 is cited for the comparison in Doerfler's Table I (rigid-linked backbone plus McKibben muscles, gripper at the tip rather than whole-arm) and is abstract-only for me. Pull-out force is the metric the curator can target for M1-M4 (cloth, sponge, brush).
