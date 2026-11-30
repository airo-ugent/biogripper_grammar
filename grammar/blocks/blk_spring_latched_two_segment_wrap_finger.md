---
id: blk_spring_latched_two_segment_wrap_finger
name: Spring-latched two-segment wrap finger
organism: Homo sapiens (finger joints; the source's own stated rationale for dropping
  the DIP joint is the lack of direct actuation in humans)
structure: 'A two-link underactuated finger: the proximal link carries a four-bar
  that rotates the distal link about the IP joint, and a spring holds the IP joint
  straight during free motion, so the finger behaves as a single rigid body about
  the MCP. The ground link of that four-bar is itself set by the palm transmission,
  its angle a constant offset from the transmission angle.'
function: The finger closes as one straight rigid body until its proximal segment
  meets the object, after which only the distal segment bends, so the finger closes
  around objects by wrapping outward from the first contact, with no sensing and no
  extra actuator.
mechanism: With the IP spring undeflected the linkage is held at its straight limit
  and the whole finger rotates rigidly about the MCP. Proximal contact stalls the
  proximal link, so continued input drives the four-bar coupler and rotates the distal
  link about the IP joint, wrapping the finger; the paper states this as a serial
  underactuated four-bar arrangement for adaptive wrapping. Because the MCP and IP
  angles are summed from the ground-link angle and the relative input angle, the closing
  order proximal-then-distal is fixed by the spring, not by control.
bio_scale_mm:
- 55.0
- 95.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Berkeley QUAD four-finger hand hardware prototype (fabrication process unstated
  in the text available), Davis 2026
actuation:
- servo
- passive
parameters:
- name: proximal link length
  min: 40
  max: 70
  unit: mm
  note: my brick range; the paper reports no finger segment lengths
- name: distal link length
  min: 25
  max: 50
  unit: mm
  note: my brick range; not a source value
- name: IP-hold spring preload
  min: null
  max: null
  unit: N
  note: sets the proximal contact force at which the distal segment starts to flex;
    not reported
- name: ground-link offset angle
  min: null
  max: null
  unit: deg
  note: constant offset between transmission angle and finger ground link; value not
    reported
- name: number of phalanges driven by one motor
  min: 2
  max: 3
  unit: count
  note: 2 in this source; GelLink (abstract only) optimises a planar linkage so one
    motor actuates three phalanges
references:
- doi: null
  arxiv: '2609.27240'
  title: A Quasi-Direct-Drive Underactuated Asymmetric Hand for Dexterous and Efficient
    Grasping and Manipulation
  year: 2026
  resolved: true
- doi: null
  arxiv: '2403.14887'
  title: 'GelLink: A Compact Multi-phalanx Finger with Vision-based Tactile Sensing
    and Proprioception'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: this is the batch-1 start point blk_single_dof_four_bar_finger_linkage
  plus a spring sequence rule, so the curator may want it as a merge/variant of that
  brick rather than a new brick; it is not a tendon card, so blk_bifurcated_tendon_wrap_cascade
  and blk_human_finger_underactuated_tendon_coupling are adjacent but different transmissions.
  New parameter worth keeping: the spring that holds the IP straight defines a contact-force
  threshold below which the finger is rigid, which is the cheapest printable version
  of staged wrapping. GelLink is cited here as the same single-motor multi-phalanx
  class (one motor, three phalanges, planar-linkage optimisation, one camera for tactile
  along the whole finger); I did not make it its own card because the abstract gives
  no geometry, and its real contribution is state estimation rather than a brick.
  Organism is human only in the source''s own design rationale. bio_scale_mm [55,95]
  is a stand-in reading of ''approximately human dimensions'' (no mm is reported for
  the finger); print_scale_mm [60,110] is my proposal for a two-phalanx printed finger.
  No print process or material appears in the text available to me.'
provenance:
  query: linkage underactuated hand
  seed: k003
  source: arxiv
  worker: k003
  batch: 2
---

# Spring-latched two-segment wrap finger

Organism: Homo sapiens (finger joints; the source's own stated rationale for dropping the DIP joint is the lack of direct actuation in humans).

Structure. A two-link underactuated finger: the proximal link carries a four-bar that rotates the distal link about the IP joint, and a spring holds the IP joint straight during free motion, so the finger behaves as a single rigid body about the MCP. The ground link of that four-bar is itself set by the palm transmission, its angle a constant offset from the transmission angle.

Function. The finger closes as one straight rigid body until its proximal segment meets the object, after which only the distal segment bends, so the finger closes around objects by wrapping outward from the first contact, with no sensing and no extra actuator.

Mechanism. With the IP spring undeflected the linkage is held at its straight limit and the whole finger rotates rigidly about the MCP. Proximal contact stalls the proximal link, so continued input drives the four-bar coupler and rotates the distal link about the IP joint, wrapping the finger; the paper states this as a serial underactuated four-bar arrangement for adaptive wrapping. Because the MCP and IP angles are summed from the ground-link angle and the relative input angle, the closing order proximal-then-distal is fixed by the spring, not by control.

Scale: organism 55 to 95 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- Berkeley QUAD four-finger hand hardware prototype (fabrication process unstated in the text available), Davis 2026

References:
- A Quasi-Direct-Drive Underactuated Asymmetric Hand for Dexterous and Efficient Grasping and Manipulation (2026), arXiv:2609.27240
- GelLink: A Compact Multi-phalanx Finger with Vision-based Tactile Sensing and Proprioception (2024), arXiv:2403.14887

Notes. Overlap: this is the batch-1 start point blk_single_dof_four_bar_finger_linkage plus a spring sequence rule, so the curator may want it as a merge/variant of that brick rather than a new brick; it is not a tendon card, so blk_bifurcated_tendon_wrap_cascade and blk_human_finger_underactuated_tendon_coupling are adjacent but different transmissions. New parameter worth keeping: the spring that holds the IP straight defines a contact-force threshold below which the finger is rigid, which is the cheapest printable version of staged wrapping. GelLink is cited here as the same single-motor multi-phalanx class (one motor, three phalanges, planar-linkage optimisation, one camera for tactile along the whole finger); I did not make it its own card because the abstract gives no geometry, and its real contribution is state estimation rather than a brick. Organism is human only in the source's own design rationale. bio_scale_mm [55,95] is a stand-in reading of 'approximately human dimensions' (no mm is reported for the finger); print_scale_mm [60,110] is my proposal for a two-phalanx printed finger. No print process or material appears in the text available to me.
