---
id: blk_positive_pressure_layer_jamming_as_joint
name: Positive-pressure layer jamming as joint clutch
organism: No organism named (inflated-beam robot with embedded layer jamming); the
  same positive-pressure shape fixation in our library is turgor-stiffened plant axes
structure: 'Small airtight pockets holding a few overlapping strips, embedded in the
  wall of an inflated beam robot, one pocket per candidate joint line, each with its
  own air channel run back to the base. Distinct from a vacuum jacket: the pocket
  is pressurised above ambient rather than evacuated.'
function: Pressurising one pocket freezes that joint line, so the output of a single
  actuator is routed into one chosen bend instead of spreading along the whole arm;
  deflating releases it again. One degree of actuation then controls many controllable
  degrees of freedom, which is the point when a gripper wrist has one motor and several
  shapes.
mechanism: 'Do et al. use embedded positive-pressure layer jamming as a stiffness-change
  element: inflating the pocket clamps its laminate so the wall behaves as a discrete
  hinge rather than a distributed bend, activating that joint. Changing which joints
  are activated reconfigures what a single actuator does, and the authors show the
  stiffening survives growth through tip eversion and enlarges workspace. They characterise
  the stiffness change experimentally and with finite-element models offered as design
  guides for the pockets.'
bio_scale_mm:
- 30.0
- 100.0
print_scale_mm:
- 30.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
parameters:
- name: number of jamming pockets per arm
  min: 2
  max: 4
  unit: '-'
  note: the clutch idea needs at least one pocket per joint line to be switched; count
    not stated in the abstract
- name: pocket patch length along the backbone
  min: 15
  max: 40
  unit: mm
  note: my estimate for a printable patch; the source gives none
- name: pocket spacing (segment pitch)
  min: 20
  max: 60
  unit: mm
  note: my estimate; spacing decides which discrete shapes the single actuator can
    produce
- name: strips per pocket
  min: null
  max: null
  unit: '-'
  note: not reported; same lever as layer count in the vacuum version
- name: pocket gauge pressure
  min: null
  max: null
  unit: kPa
  note: the paper reports stiffness change versus pressure only in figures beyond
    the abstract
- name: backbone (beam) diameter
  min: 10
  max: 30
  unit: mm
  note: my estimate for a gripper-scale everting beam
- name: degrees of actuation held constant
  min: 1
  max: 1
  unit: '-'
  note: 'the design target: many controllable DOFs from one actuator, per the paper''s
    DOF/DOA argument'
references:
- doi: null
  arxiv: '2307.03247'
  title: Stiffness Change for Reconfiguration of Inflated Beam Robots
  year: 2023
  resolved: true
- doi: null
  arxiv: '2309.04154'
  title: Modeling, control, and stiffness regulation of layer jamming-based continuum
    robots
  year: 2023
  resolved: true
tags:
- stiffen
- lock
- conform
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'No print evidence at all for this hit (abstract only; the paper says the multi-segment
  everting robot was fabricated but names no process, so per the rules both evidence
  lists stay empty rather than guessing at a printed or welded film shell). Overlaps
  blk_helical_electrostatic_layer_jamming (pump-free jamming), blk_pressure_stiffened_self_supporting_stem
  and blk_segmental_pressure_latch_behind_the_tip (positive-pressure shape fixation),
  blk_buckling_honeycomb_bimodal_stiffness (two-state wrist). The genuinely new content
  is jamming used as a clutch that re-routes one actuator to different joints, which
  is a way to give a printed wiping wrist several shapes on one servo, and its compatibility
  with tip growth. Main doubt: airtightness of a printed pocket wall, and the fact
  that the class asked for tendon or servo switching, so a tendon-pulled clamp version
  of the pocket is the variant I would actually print first; the pneumatic reading
  is what the source did. Sizes are estimates, sources give none.'
provenance:
  query: variable stiffness continuum
  seed: j009
  source: arxiv
  worker: j009
  batch: 3
---

# Positive-pressure layer jamming as joint clutch

Organism: No organism named (inflated-beam robot with embedded layer jamming); the same positive-pressure shape fixation in our library is turgor-stiffened plant axes.

Structure. Small airtight pockets holding a few overlapping strips, embedded in the wall of an inflated beam robot, one pocket per candidate joint line, each with its own air channel run back to the base. Distinct from a vacuum jacket: the pocket is pressurised above ambient rather than evacuated.

Function. Pressurising one pocket freezes that joint line, so the output of a single actuator is routed into one chosen bend instead of spreading along the whole arm; deflating releases it again. One degree of actuation then controls many controllable degrees of freedom, which is the point when a gripper wrist has one motor and several shapes.

Mechanism. Do et al. use embedded positive-pressure layer jamming as a stiffness-change element: inflating the pocket clamps its laminate so the wall behaves as a discrete hinge rather than a distributed bend, activating that joint. Changing which joints are activated reconfigures what a single actuator does, and the authors show the stiffening survives growth through tip eversion and enlarges workspace. They characterise the stiffness change experimentally and with finite-element models offered as design guides for the pockets.

Scale: organism 30 to 100 mm; proposed brick 30 to 100 mm.

References:
- Stiffness Change for Reconfiguration of Inflated Beam Robots (2023), arXiv:2307.03247
- Modeling, control, and stiffness regulation of layer jamming-based continuum robots (2023), arXiv:2309.04154

Notes. No print evidence at all for this hit (abstract only; the paper says the multi-segment everting robot was fabricated but names no process, so per the rules both evidence lists stay empty rather than guessing at a printed or welded film shell). Overlaps blk_helical_electrostatic_layer_jamming (pump-free jamming), blk_pressure_stiffened_self_supporting_stem and blk_segmental_pressure_latch_behind_the_tip (positive-pressure shape fixation), blk_buckling_honeycomb_bimodal_stiffness (two-state wrist). The genuinely new content is jamming used as a clutch that re-routes one actuator to different joints, which is a way to give a printed wiping wrist several shapes on one servo, and its compatibility with tip growth. Main doubt: airtightness of a printed pocket wall, and the fact that the class asked for tendon or servo switching, so a tendon-pulled clamp version of the pocket is the variant I would actually print first; the pneumatic reading is what the source did. Sizes are estimates, sources give none.
