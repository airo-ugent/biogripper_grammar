---
id: blk_inchworm_two_anchor_printed_pipe_wrap
name: Inchworm two-anchor printed pipe wrap
organism: Geometridae larvae (inchworms) - the stated inspiration for the robot's
  middle section
structure: 'A one-piece print in a single soft material: sequenced bending modules
  alternate with modular grippers, and an inchworm-inspired middle section lengthens
  and shortens between them. Finite-element modelling predicts each module''s maximum
  bending angle and a torque bench measures output and restoring torque before the
  whole body is assembled in line.'
function: 'One body climbs inside and outside tubes across a wide size range and holds
  position as well as moving: 18-36 mm diameters, 0 to 90 deg inclination including
  horizontal pipes, and pipe curvature down to a 19 mm radius. Static bearing reaches
  1000 g without climbing at 7 bar on a 22 mm vertical pipe, close to 80 times its
  own weight.'
mechanism: Large bending comes from small strains in thin printed walls, so a module
  curls onto a cylinder and holds by contact pressure spread over a long wrap arc
  instead of by hooks, spikes or suction cups. Anchoring alternates fore and aft as
  the middle section contracts, so the body pulls itself along the tube in an inching
  gait and the same modules work as grippers when pressurised. Because it is one material,
  strength comes from the layout of the modules and flexibility from their walls,
  so bending angle and restoring torque are set by geometry alone.
bio_scale_mm:
- 18.0
- 36.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence:
- One-piece 3D-printed modular pipe-climbing robot built from sequenced soft bending
  mechanisms in a single material; the abstract says 'one-piece 3D-printed' without
  naming FDM, filament or material, Xie 2021
actuation:
- pneumatic
- passive
parameters:
- name: pipe inner or outer diameter
  min: 18
  max: 36
  unit: mm
  note: reported adaptation range, inner and outer walls
- name: inclination
  min: 0
  max: 90
  unit: deg
  note: including horizontal pipes
- name: pipe radius of curvature
  min: 19
  max: null
  unit: mm
  note: minimum reported bend the body follows
- name: supply pressure
  min: 7
  max: 7
  unit: bar
  note: for the reported static hold
- name: static payload
  min: 1000
  max: 1000
  unit: g
  note: on a 22 mm vertical pipe, not climbing
- name: payload to body weight
  min: 80
  max: 80
  unit: ratio
  note: reported as almost 80 times its weight
- name: module bending angle
  min: null
  max: null
  unit: deg
  note: FEM-predicted per module in the paper; no value in the abstract I read
references:
- doi: 10.1109/lra.2020.3047795
  arxiv: null
  title: Fully 3D-Printed Modular Pipe-Climbing Robot
  year: 2021
  resolved: true
tags:
- wrap
- conform
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'Off the assigned class (compliant wrapping element, not a hook array); kept
  because it is the only hit that quantifies what a single-material printed conformer
  can carry on a concave surface, which is exactly the curved-surface wiping case.
  Overlap with blk_inchworm_anchor_and_extend_segment and blk_peristaltic_dual_anchor_segment_chain
  for the gait, and with the log-spiral and wrap family for the cylinder; the new
  content is the wrap envelope (18-36 mm diameter down to 19 mm curvature radius)
  and 1000 g at 7 bar. bio_scale_mm is the reported substrate wrap range, not a larva
  measurement - the source gives no animal dimension - and print_scale_mm is a finger
  or segment sized to bridge that same 18-36 mm envelope on a host jaw. Abstract only:
  this hit has no text_file, so wall thickness, module count, single material identity
  and the print process are all unverified, which is why confidence sits at 0.65 rather
  than higher.'
provenance:
  query: 3D printed microspine array climbing robot
  seed: p012
  source: s2
  worker: p012
  batch: 3
---

# Inchworm two-anchor printed pipe wrap

Organism: Geometridae larvae (inchworms) - the stated inspiration for the robot's middle section.

Structure. A one-piece print in a single soft material: sequenced bending modules alternate with modular grippers, and an inchworm-inspired middle section lengthens and shortens between them. Finite-element modelling predicts each module's maximum bending angle and a torque bench measures output and restoring torque before the whole body is assembled in line.

Function. One body climbs inside and outside tubes across a wide size range and holds position as well as moving: 18-36 mm diameters, 0 to 90 deg inclination including horizontal pipes, and pipe curvature down to a 19 mm radius. Static bearing reaches 1000 g without climbing at 7 bar on a 22 mm vertical pipe, close to 80 times its own weight.

Mechanism. Large bending comes from small strains in thin printed walls, so a module curls onto a cylinder and holds by contact pressure spread over a long wrap arc instead of by hooks, spikes or suction cups. Anchoring alternates fore and aft as the middle section contracts, so the body pulls itself along the tube in an inching gait and the same modules work as grippers when pressurised. Because it is one material, strength comes from the layout of the modules and flexibility from their walls, so bending angle and restoring torque are set by geometry alone.

Scale: organism 18 to 36 mm; proposed brick 25 to 70 mm.

Other print evidence (not FDM):
- One-piece 3D-printed modular pipe-climbing robot built from sequenced soft bending mechanisms in a single material; the abstract says 'one-piece 3D-printed' without naming FDM, filament or material, Xie 2021

References:
- Fully 3D-Printed Modular Pipe-Climbing Robot (2021), doi:10.1109/lra.2020.3047795

Notes. Off the assigned class (compliant wrapping element, not a hook array); kept because it is the only hit that quantifies what a single-material printed conformer can carry on a concave surface, which is exactly the curved-surface wiping case. Overlap with blk_inchworm_anchor_and_extend_segment and blk_peristaltic_dual_anchor_segment_chain for the gait, and with the log-spiral and wrap family for the cylinder; the new content is the wrap envelope (18-36 mm diameter down to 19 mm curvature radius) and 1000 g at 7 bar. bio_scale_mm is the reported substrate wrap range, not a larva measurement - the source gives no animal dimension - and print_scale_mm is a finger or segment sized to bridge that same 18-36 mm envelope on a host jaw. Abstract only: this hit has no text_file, so wall thickness, module count, single material identity and the print process are all unverified, which is why confidence sits at 0.65 rather than higher.
