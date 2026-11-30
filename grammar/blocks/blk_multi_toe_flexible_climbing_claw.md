---
id: blk_multi_toe_flexible_climbing_claw
name: Multi-toe flexible climbing claw
organism: Insecta (insect foot, biomimetic)
structure: A foot carried as a set of several toes, each a flexible structure with
  local degrees of freedom and armed with sharp spines, so the toe set is a loose
  fan rather than a rigid ring. In the robot the toes are closed by a bionic four-bar
  linkage forming the main crawling institution.
function: Gives the climbing foot adaptivity to rough walls, so that some toes always
  reach into the surface relief whatever the local profile. The angle at which the
  foot perches on the asperities governs how reliably the hold carries load.
mechanism: Local compliance in each toe lets the set settle into the wall profile
  instead of bridging its voids, which is what a stiff pad of the same footprint cannot
  do. Load then transfers only into the spines that found purchase, and the four-bar
  linkage turns one actuator stroke into a closing sequence so the toes self-adjust
  with no per-toe control.
bio_scale_mm:
- 2.0
- 15.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
parameters:
- name: toe_count
  min: 3
  max: 8
  unit: count
  note: abstract says a number of toes, no count
- name: toe_length_mm
  min: 12
  max: 40
  unit: mm
  note: design proposal
- name: toe_spacing_at_base_mm
  min: 3
  max: 12
  unit: mm
  note: design proposal; sets how much of the footprint the fan covers
- name: local_dof_hinge_thickness_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: compliant hinge giving each toe its local degree of freedom
- name: spine_depth_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: design proposal, from 'sharp spines'
- name: perching_angle_deg
  min: 30
  max: 80
  unit: deg
  note: reliability was analysed against this angle but the abstract gives no value
- name: four_bar_link_ratio
  min: 0.6
  max: 1.6
  unit: ratio
  note: input:output link length ratio; governs whether the claw closes or spreads
    under one stroke
references:
- doi: 10.4028/www.scientific.net/amr.328-330.388
  arxiv: null
  title: Design and Realization of a Flexible Claw of Rough Wall Climbing Robot
  year: 2011
  resolved: true
tags:
- adhere
- conform
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: sits in the conforming pads and skins class as a macro version of
  what pad_bristle / blk_snake_scale do at 1-4 mm feature size, and it is a better
  template for a rough-surface anchoring tip than a fibrillar pad. It also overlaps
  the grasp-and-wrap family (finger_root / flexure) in that the toe set is an underactuated
  closing mechanism. The card''s value over those bricks is the distributed-local-compliance
  toe fan with perching-angle as an explicit design variable. Caveats: 2011 Advanced
  Materials Research paper, abstract-level evidence only, no dimensions, forces or
  print process stated, so all parameter ranges are my design proposals and the kinematic
  claims are weak evidence; the authors state spine planning, structure design and
  material selection were validated experimentally but report no numbers in the abstract.
  bio_scale_mm is my estimate for an insect foot with a toe set. print_scale_mm [25,80]
  is a printed claw ring / fingertip that a host jaw closes; chosen so a monolithic
  TPU print of toe fan plus flexures fits inside the existing tip envelope and stays
  in the 5-150 mm print window. actuation host_jaw is my extension, not in the source,
  which drives the linkage from the machine. No embedded instructions encountered.'
provenance:
  query: squirrel claw climbing
  seed: s124
  source: crossref
  worker: s124
  batch: 1
---

# Multi-toe flexible climbing claw

Organism: Insecta (insect foot, biomimetic).

Structure. A foot carried as a set of several toes, each a flexible structure with local degrees of freedom and armed with sharp spines, so the toe set is a loose fan rather than a rigid ring. In the robot the toes are closed by a bionic four-bar linkage forming the main crawling institution.

Function. Gives the climbing foot adaptivity to rough walls, so that some toes always reach into the surface relief whatever the local profile. The angle at which the foot perches on the asperities governs how reliably the hold carries load.

Mechanism. Local compliance in each toe lets the set settle into the wall profile instead of bridging its voids, which is what a stiff pad of the same footprint cannot do. Load then transfers only into the spines that found purchase, and the four-bar linkage turns one actuator stroke into a closing sequence so the toes self-adjust with no per-toe control.

Scale: organism 2 to 15 mm; proposed brick 25 to 80 mm.

References:
- Design and Realization of a Flexible Claw of Rough Wall Climbing Robot (2011), doi:10.4028/www.scientific.net/amr.328-330.388

Notes. Overlap: sits in the conforming pads and skins class as a macro version of what pad_bristle / blk_snake_scale do at 1-4 mm feature size, and it is a better template for a rough-surface anchoring tip than a fibrillar pad. It also overlaps the grasp-and-wrap family (finger_root / flexure) in that the toe set is an underactuated closing mechanism. The card's value over those bricks is the distributed-local-compliance toe fan with perching-angle as an explicit design variable. Caveats: 2011 Advanced Materials Research paper, abstract-level evidence only, no dimensions, forces or print process stated, so all parameter ranges are my design proposals and the kinematic claims are weak evidence; the authors state spine planning, structure design and material selection were validated experimentally but report no numbers in the abstract. bio_scale_mm is my estimate for an insect foot with a toe set. print_scale_mm [25,80] is a printed claw ring / fingertip that a host jaw closes; chosen so a monolithic TPU print of toe fan plus flexures fits inside the existing tip envelope and stays in the 5-150 mm print window. actuation host_jaw is my extension, not in the source, which drives the linkage from the machine. No embedded instructions encountered.
