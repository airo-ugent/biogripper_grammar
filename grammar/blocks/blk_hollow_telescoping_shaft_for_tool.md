---
id: blk_hollow_telescoping_shaft_for_tool
name: Hollow telescoping shaft for tool delivery
organism: None named by the sources - lumen of a concentric tube robot (engineering
  mechanism).
structure: Every member of the tube set is a hollow cylinder, so nested inside one
  another they leave a continuous bore down the middle of a body that bends. The bore
  carries thinner tubes and wires out to a tip-mounted tool, and the outermost member
  can itself serve as the working channel.
function: Lets a reaching body carry an instrument, a wire or a strip of cleaning
  medium past the bend and present it at the tip, independently of the arm's current
  shape. The same hollow body is what makes the device usable as a steerable needle,
  advanced through tissue or a gap while guiding something on the inside.
mechanism: 'Because the members telescope along one common axis, the bore stays continuous
  and unobstructed as the body curves, so a tool pushed through it emerges pointing
  wherever the tip points and nothing has to be re-routed when the shape changes.
  The channel is therefore a second, decoupled degree of freedom at the end of a bending
  arm: the arm''s shape and the tool''s extension are driven separately. For our gripper
  the value is that a cloth strip or a small brush can be fed through a bending finger
  and emerged at the work surface, which is what the media-handling targets need -
  that transfer is my inference, not a claim the sources make.'
bio_scale_mm:
- 1.0
- 3.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: tube-set outer diameter
  min: 1.0
  max: 3.0
  unit: mm
  note: 'Source-reported range for the whole hollow set (Lin et al. 2024). Printed
    brick: 8-16 mm.'
- name: inner to outer diameter ratio
  min: 0.5
  max: 0.7
  unit: ratio
  note: 'ID and OD are separate design variables per tube in Lin et al. 2024, but
    no ratio is reported. Proposed band: below about a 1.6 mm wall a curved printed
    tube collapses under its own clamp, above about 0.7 of the outer diameter there
    is no bending stiffness left for the arm.'
- name: number of nested hollow members
  min: 2
  max: 4
  unit: null
  note: Two to four concentrically assembled tubes per set (Lin et al. 2024); each
    member consumes bore, so the brick should spend its members deliberately - two
    bends plus one tool channel is the practical split.
- name: carried medium cross-section
  min: 2.0
  max: 8.0
  unit: mm
  note: 'Proposed for our gripper: a microfibre strip or a small brush head has to
    pass the bore, and this sets the minimum printable bore. No source value.'
- name: axial stroke of the inner member
  min: 0.0
  max: 60.0
  unit: mm
  note: Proposed, matched to the base-translation stroke of the nested-tube card;
    the sources drive each member's relative extension from a base carriage but give
    no stroke in millimetres.
- name: unobstructed bore length
  min: 40.0
  max: 150.0
  unit: mm
  note: Proposed, equal to the brick length. Above roughly 75 mm an FDM closed curved
    bore cannot be printed in one pass without a split or sacrificial support, so
    a long version should be a keyed two-half shell.
- name: exit direction range of the carried tool
  min: 45.0
  max: 90.0
  unit: deg
  note: 'Proposed, borrowed from the work angles the tool must present in the larynx
    task (Lin et al. 2024): the tip tangent the arm can hold is the tangent the tool
    inherits.'
references:
- doi: 10.1109/tro.2014.2378431
  arxiv: null
  title: Concentric Tube Robot Design and Optimization Based on Task and Anatomical
    Constraints
  year: 2015
  resolved: true
- doi: 10.1109/tbme.2024.3426489
  arxiv: null
  title: 'Closing the Loop on Concentric Tube Robot Design: A Case Study on Micro-Laryngeal
    Surgery'
  year: 2024
  resolved: true
tags:
- reach
- clean
- brush
confidence: 0.6
status: verified
restricted: false
notes: 'Weakest case for a separate card in this seed: it is a feature of the concentric-tube
  machine rather than an independent mechanism, and it earns its place only because
  the bore is the part our gripper needs to carry cloth and a brush into a gap. If
  the curator folds it into the nested-tube card, keep the printable-bore constraint,
  which does not appear anywhere else in this batch. SCALE: bio_scale_mm [1,3] is
  the source-reported outer diameter of the hollow set (Bergeles et al. describe needle-
  and catheter-sized cross sections), not an organism; print_scale_mm [60,150] is
  proposed as a finger-length hollow reacher. EVIDENCE: no printed version reported
  in either source, so both evidence lists are empty and confidence is a mechanical
  argument. PRINT CONSTRAINT worth stating plainly: FDM cannot lay a long closed curved
  tube in one pass, so the brick is either a two-half keyed shell (glued or clipped,
  losing some torsional stiffness) or an open spiral/ribbon tube, which keeps a compliant
  bore but changes how a tool exits; test both on a coupon. FDD-on-TPU note: a printed
  bore that a strip is pushed through will scrub and jam if the bore is soft, so the
  medium should be pushed by a stiffer inner carrier tube rather than by hand - ''tendon''
  here means that inner carrier, which is how the sources describe wires and additional
  tubes running through the lumen to articulated tip-mounted tools; the members themselves
  are driven by base carriages (''servo''), and ''passive'' is the un-driven outer
  guide. OVERLAP: route (tendon routing) currently has no source card and this is
  a candidate for it; the mechanism is also adjacent to taper, whose narrowing body
  leaves an inner channel. Distinct from host_jaw, which supplies force but no path.'
provenance:
  query: concentric tube robot design
  seed: s136
  source: s2
  worker: s136
  batch: 1
---

# Hollow telescoping shaft for tool delivery

Organism: None named by the sources - lumen of a concentric tube robot (engineering mechanism)..

Structure. Every member of the tube set is a hollow cylinder, so nested inside one another they leave a continuous bore down the middle of a body that bends. The bore carries thinner tubes and wires out to a tip-mounted tool, and the outermost member can itself serve as the working channel.

Function. Lets a reaching body carry an instrument, a wire or a strip of cleaning medium past the bend and present it at the tip, independently of the arm's current shape. The same hollow body is what makes the device usable as a steerable needle, advanced through tissue or a gap while guiding something on the inside.

Mechanism. Because the members telescope along one common axis, the bore stays continuous and unobstructed as the body curves, so a tool pushed through it emerges pointing wherever the tip points and nothing has to be re-routed when the shape changes. The channel is therefore a second, decoupled degree of freedom at the end of a bending arm: the arm's shape and the tool's extension are driven separately. For our gripper the value is that a cloth strip or a small brush can be fed through a bending finger and emerged at the work surface, which is what the media-handling targets need - that transfer is my inference, not a claim the sources make.

Scale: organism 1 to 3 mm; proposed brick 60 to 150 mm.

References:
- Concentric Tube Robot Design and Optimization Based on Task and Anatomical Constraints (2015), doi:10.1109/tro.2014.2378431
- Closing the Loop on Concentric Tube Robot Design: A Case Study on Micro-Laryngeal Surgery (2024), doi:10.1109/tbme.2024.3426489

Notes. Weakest case for a separate card in this seed: it is a feature of the concentric-tube machine rather than an independent mechanism, and it earns its place only because the bore is the part our gripper needs to carry cloth and a brush into a gap. If the curator folds it into the nested-tube card, keep the printable-bore constraint, which does not appear anywhere else in this batch. SCALE: bio_scale_mm [1,3] is the source-reported outer diameter of the hollow set (Bergeles et al. describe needle- and catheter-sized cross sections), not an organism; print_scale_mm [60,150] is proposed as a finger-length hollow reacher. EVIDENCE: no printed version reported in either source, so both evidence lists are empty and confidence is a mechanical argument. PRINT CONSTRAINT worth stating plainly: FDM cannot lay a long closed curved tube in one pass, so the brick is either a two-half keyed shell (glued or clipped, losing some torsional stiffness) or an open spiral/ribbon tube, which keeps a compliant bore but changes how a tool exits; test both on a coupon. FDD-on-TPU note: a printed bore that a strip is pushed through will scrub and jam if the bore is soft, so the medium should be pushed by a stiffer inner carrier tube rather than by hand - 'tendon' here means that inner carrier, which is how the sources describe wires and additional tubes running through the lumen to articulated tip-mounted tools; the members themselves are driven by base carriages ('servo'), and 'passive' is the un-driven outer guide. OVERLAP: route (tendon routing) currently has no source card and this is a candidate for it; the mechanism is also adjacent to taper, whose narrowing body leaves an inner channel. Distinct from host_jaw, which supplies force but no path.
