---
id: blk_follow_the_leader_telescoping_gap_entry
name: Follow-the-leader telescoping gap entry
organism: None named by the sources - insertion strategy of concentric tube robots
  through tortuous lumens (engineering mechanism).
structure: A slender body laid out as a telescoping stack of sections, some fixed-curvature
  and some variable-curvature, arranged so the proximal sections reproduce the shape
  of the access path and only the last one or two sections are shaped for the work
  at the target.
function: Runs a tool tip deep into a narrow, curved or tortuous passage without the
  shaft that follows it pressing sideways on the walls, then leaves the proximal body
  holding the path while only the distal sections move to do the work. In the sources
  this is what reaches an intracardiac or intraventricular target through one fixed
  entry point.
mechanism: 'The tube set is constrained so every cross section passes through the
  same 3D curve in turn: each section bends only while it is sliding, so the body
  does not have to be pulled back and re-shaped to advance, and lateral force against
  the passage stays low. The optimisation behind that layout minimises total length
  and total curvature and rejects designs whose required configurations are elastically
  unstable, because a precurved pair can snap to another branch and jump off the path.
  The same sources state the trade-off that governs a printed version: compliance
  added to limit contact forces also removes stiffness from the tip, so the fraction
  of length made soft caps what the tip can push with.'
bio_scale_mm:
- 1.0
- 3.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- other
parameters:
- name: number of sections m
  min: 2
  max: 4
  unit: null
  note: Bergeles et al. 2015 designs the body as m sections split into a navigation
    portion and a manipulation portion; their example robot is three curved telescoping
    sections, the first of them variable curvature and built from two tubes.
- name: number of variable-curvature sections v
  min: 1
  max: 2
  unit: null
  note: Which sections are variable is a binary design vector (V) in Bergeles et al.
    2015, and the arrangement of section types changes the workspace; their variable
    section is the distal one by design rule. One gives the reach, a second gives
    an elbow at the tip.
- name: max relative extension per section
  min: 0.0
  max: 100.0
  unit: '% of curved-section length'
  note: The extension variables phi_i with maxima Phi_i in Bergeles et al. 2015; full
    relative extension of a curved section is what walks the bend forward along the
    body.
- name: passage clearance allowance
  min: 0.5
  max: 8.0
  unit: mm
  note: Bergeles et al. 2015 keep the body clear of the anatomy by eroding the occupancy
    volume by the robot radius r before planning, so the design check is gap half-width
    minus brick radius. The lower bound is the printed tolerance the brick must survive
    (curvature and wall thickness scatter), the upper bound a proposed margin for
    a brush station or inside corner.
- name: entry path radius of curvature
  min: null
  max: null
  unit: mm
  note: A design input in both sources (the required 3D curve g_c(s)); no numeric
    band in the text I read. Template should take it as the primary input and solve
    the proximal sections to match it.
- name: section stiffness ratio D (distal over proximal)
  min: null
  max: null
  unit: null
  note: D is defined in Bergeles et al. 2015 as the stiffness ratio of a section with
    respect to the proximal section; no numeric band is given. A printed brick spans
    it with wall thickness and infill (e.g. 3 versus 8 perimeters), which is the practical
    knob for the tip-stiffness trade-off above.
- name: lateral force on the passage
  min: null
  max: null
  unit: N
  note: The objective the mechanism minimises is lateral force and tissue damage (a
    path risk value in Huang et al. 2023); none of the sources I read gives a number,
    so measure it on the coupon rather than trust a simulation.
- name: distal work-zone size
  min: 6.0
  max: 60.0
  unit: mm
  note: Source task volume is a 6 x 6 x 6 mm cube at the end of a laryngoscope (Lin
    et al. 2024); the upper bound is proposed for a printed brick whose tip has to
    cover a concave or cornered cleaning target.
references:
- doi: 10.1109/tro.2014.2378431
  arxiv: null
  title: Concentric Tube Robot Design and Optimization Based on Task and Anatomical
    Constraints
  year: 2015
  resolved: true
- doi: 10.1109/tro.2022.3180627
  arxiv: null
  title: A Generalized Framework for Concentric Tube Robot Design Using Gradient-Based
    Optimization
  year: 2022
  resolved: true
- doi: 10.1115/1.4063979
  arxiv: null
  title: Optimal Concentric Tube Robot Design for Safe Intracerebral Hemorrhage Removal
  year: 2023
  resolved: true
tags:
- reach
- conform
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Same machine as the nested precurved-tube card, but a different property,
  and this is the one that matters for our targets: the gap and the corner are entered
  without the shaft fighting the walls. If the curator merges the two cards, keep
  the clearance parameter, which is this card''s distinct contribution - eroding the
  passage volume by the brick''s own radius before planning is directly reusable as
  a printable design check. SCALE: bio_scale_mm [1,3] again means the source-reported
  body cross-section (needle/catheter sized), not an organism; the insertion lengths
  in these applications are hundreds of mm (the handheld device of Feizi et al. 2025
  is 322 mm long). print_scale_mm [60,150] is proposed as the longest slender shaft
  a fingertip brick can carry within the 5-150 mm band, with the bend zone in the
  distal third. EVIDENCE: nothing printed is reported in this seed, so both evidence
  lists are empty; confidence 0.5 reflects that follow-the-leader needs low sliding
  friction between nested members, which printed TPU does not deliver by default,
  so the coupon test is a friction question, not a geometry question. NEGATIVE RESULT
  WORTH KEEPING (Huang et al. 2023, from the abstract): adding inner curved tubes
  beyond a straight outer plus one planar-curved inner tube did not significantly
  reduce path risk, given the hardware, fabrication and control burden - so a two-tube
  planar bend is the brick, not a five-tube stack. Lin et al. 2022 (abstract seen)
  is the reference for treating the tube set AND the motion plan as one optimisation
  against several target geometries at once, which is the template''s argument for
  parameterising the path rather than the arm. HAZARD recorded truthfully: elastic
  instability is part of this mechanism (Bergeles et al. 2015 include stability in
  the design and note that unstable designs are usable only if the unstable configurations
  are avoided) - for a printed brick that reads as a snap to a second bent shape under
  load, which is a lock candidate but also a failure mode; overlaps tip_bistable (Venus
  flytrap) only in that it gives a second stable shape, and the route there is shell
  snap-through, not two interacting beams.'
provenance:
  query: concentric tube robot design
  seed: s136
  source: s2
  worker: s136
  batch: 1
---

# Follow-the-leader telescoping gap entry

Organism: None named by the sources - insertion strategy of concentric tube robots through tortuous lumens (engineering mechanism)..

Structure. A slender body laid out as a telescoping stack of sections, some fixed-curvature and some variable-curvature, arranged so the proximal sections reproduce the shape of the access path and only the last one or two sections are shaped for the work at the target.

Function. Runs a tool tip deep into a narrow, curved or tortuous passage without the shaft that follows it pressing sideways on the walls, then leaves the proximal body holding the path while only the distal sections move to do the work. In the sources this is what reaches an intracardiac or intraventricular target through one fixed entry point.

Mechanism. The tube set is constrained so every cross section passes through the same 3D curve in turn: each section bends only while it is sliding, so the body does not have to be pulled back and re-shaped to advance, and lateral force against the passage stays low. The optimisation behind that layout minimises total length and total curvature and rejects designs whose required configurations are elastically unstable, because a precurved pair can snap to another branch and jump off the path. The same sources state the trade-off that governs a printed version: compliance added to limit contact forces also removes stiffness from the tip, so the fraction of length made soft caps what the tip can push with.

Scale: organism 1 to 3 mm; proposed brick 60 to 150 mm.

References:
- Concentric Tube Robot Design and Optimization Based on Task and Anatomical Constraints (2015), doi:10.1109/tro.2014.2378431
- A Generalized Framework for Concentric Tube Robot Design Using Gradient-Based Optimization (2022), doi:10.1109/tro.2022.3180627
- Optimal Concentric Tube Robot Design for Safe Intracerebral Hemorrhage Removal (2023), doi:10.1115/1.4063979

Notes. Same machine as the nested precurved-tube card, but a different property, and this is the one that matters for our targets: the gap and the corner are entered without the shaft fighting the walls. If the curator merges the two cards, keep the clearance parameter, which is this card's distinct contribution - eroding the passage volume by the brick's own radius before planning is directly reusable as a printable design check. SCALE: bio_scale_mm [1,3] again means the source-reported body cross-section (needle/catheter sized), not an organism; the insertion lengths in these applications are hundreds of mm (the handheld device of Feizi et al. 2025 is 322 mm long). print_scale_mm [60,150] is proposed as the longest slender shaft a fingertip brick can carry within the 5-150 mm band, with the bend zone in the distal third. EVIDENCE: nothing printed is reported in this seed, so both evidence lists are empty; confidence 0.5 reflects that follow-the-leader needs low sliding friction between nested members, which printed TPU does not deliver by default, so the coupon test is a friction question, not a geometry question. NEGATIVE RESULT WORTH KEEPING (Huang et al. 2023, from the abstract): adding inner curved tubes beyond a straight outer plus one planar-curved inner tube did not significantly reduce path risk, given the hardware, fabrication and control burden - so a two-tube planar bend is the brick, not a five-tube stack. Lin et al. 2022 (abstract seen) is the reference for treating the tube set AND the motion plan as one optimisation against several target geometries at once, which is the template's argument for parameterising the path rather than the arm. HAZARD recorded truthfully: elastic instability is part of this mechanism (Bergeles et al. 2015 include stability in the design and note that unstable designs are usable only if the unstable configurations are avoided) - for a printed brick that reads as a snap to a second bent shape under load, which is a lock candidate but also a failure mode; overlaps tip_bistable (Venus flytrap) only in that it gives a second stable shape, and the route there is shell snap-through, not two interacting beams.
