---
id: blk_gecko_toe_peel_off_release_flap
name: Gecko toe peel-off release flap
organism: Gekko gecko (tokay gecko), toe lamellae peeled off by toe hyperextension
structure: The fibril mat sits on thin overlapping lamellae that roll away from the
  surface tip-first when the toe is hyperextended at the end of a step.
function: Turns detachment into a near-effortless event after a full-adhesion stance,
  which is what makes thousands of climbing steps cheap; the same rolling action also
  sheds debris.
mechanism: Release proceeds as a peeling crack at the pad edge rather than a uniform
  pull-off, so only the small zone at the peel front is stressed. A high peel angle
  minimises the force needed. Xu 2022 reports the foot leaving the substrate in 15
  ms with almost no disengaging force, an optimal setal peel angle of 130 deg, and
  a beam model in which one spatula takes about ten times more force to peel at 30
  deg than at 90 deg.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- host_jaw
- passive
parameters:
- name: peel_angle
  min: 90
  max: 130
  unit: deg
  note: 'Xu 2022: 130 deg optimal for setal detachment, with a tenfold force penalty
    cited at 30 deg'
- name: peel_flap_length
  min: 8
  max: 20
  unit: mm
  note: proposed; the unsupported pad length that must roll clear of the surface
- name: flap_thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; thin enough to curl under a tendon, thick enough for two or three
    beads
- name: hinge_offset_from_tip
  min: 0
  max: 4
  unit: mm
  note: proposed; sets whether peeling starts at the tip or the heel
- name: lamella_overlap
  min: 1
  max: 3
  unit: mm
  note: proposed; overlapping shingles so one flap peels without lifting its neighbour
references:
- doi: 10.1007/s11465-022-0699-x
  arxiv: null
  title: 'Learning from biological attachment devices: applications of bioinspired
    reversible adhesive methods in robotics'
  year: 2022
  resolved: true
tags:
- adhere
- grasp
- reach
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Measured values from Xu 2022: detachment in 15 ms with almost no disengaging
  force; optimal peel angle 130 deg; single-spatula peel force about ten times higher
  at 30 deg than at 90 deg (beam model). Robotic precedents in the same review, neither
  of them a print: a tendon-detaching foot (Unver, Geckobot) where a servo arm pulls
  cables to lift PDMS pads and compression springs reset the device, and Stickybot,
  where a two-stage differential drives the toes through attach and peel with load
  sharing. Print scale chosen as pad plus hinge flap, larger than the wedge card because
  the flap must roll clear. This is the most FDM-faithful card of the set: the mechanism
  is macroscopic, nothing below bead resolution is required, so a printed TPU flap
  on a printed hinge reproduces the release kinematics even when the attachment itself
  is only frictional. OVERLAP: the release half of pad_microspine (hinged spines lifting
  under reversed load) and the same tip family as the wedge card; adjacent to tip_nail_scoop
  only as a leading edge, different mechanism. Pairs with the wedge card - that one
  is how a pad sticks, this one is how it lets go.'
provenance:
  query: anisotropic microwedge low-cost fabrication
  seed: g012
  source: openalex
  worker: g012
  batch: 4
---

# Gecko toe peel-off release flap

Organism: Gekko gecko (tokay gecko), toe lamellae peeled off by toe hyperextension.

Structure. The fibril mat sits on thin overlapping lamellae that roll away from the surface tip-first when the toe is hyperextended at the end of a step.

Function. Turns detachment into a near-effortless event after a full-adhesion stance, which is what makes thousands of climbing steps cheap; the same rolling action also sheds debris.

Mechanism. Release proceeds as a peeling crack at the pad edge rather than a uniform pull-off, so only the small zone at the peel front is stressed. A high peel angle minimises the force needed. Xu 2022 reports the foot leaving the substrate in 15 ms with almost no disengaging force, an optimal setal peel angle of 130 deg, and a beam model in which one spatula takes about ten times more force to peel at 30 deg than at 90 deg.

Scale: organism 10 to 20 mm; proposed brick 25 to 45 mm.

References:
- Learning from biological attachment devices: applications of bioinspired reversible adhesive methods in robotics (2022), doi:10.1007/s11465-022-0699-x

Notes. Measured values from Xu 2022: detachment in 15 ms with almost no disengaging force; optimal peel angle 130 deg; single-spatula peel force about ten times higher at 30 deg than at 90 deg (beam model). Robotic precedents in the same review, neither of them a print: a tendon-detaching foot (Unver, Geckobot) where a servo arm pulls cables to lift PDMS pads and compression springs reset the device, and Stickybot, where a two-stage differential drives the toes through attach and peel with load sharing. Print scale chosen as pad plus hinge flap, larger than the wedge card because the flap must roll clear. This is the most FDM-faithful card of the set: the mechanism is macroscopic, nothing below bead resolution is required, so a printed TPU flap on a printed hinge reproduces the release kinematics even when the attachment itself is only frictional. OVERLAP: the release half of pad_microspine (hinged spines lifting under reversed load) and the same tip family as the wedge card; adjacent to tip_nail_scoop only as a leading edge, different mechanism. Pairs with the wedge card - that one is how a pad sticks, this one is how it lets go.
