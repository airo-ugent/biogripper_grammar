---
id: blk_single_actuator_tendon_synchronised
name: Single-actuator tendon-synchronised expandable grasp cage
organism: None named by the source (a morphing-quadcopter arm-leg cage; the library's
  biological anchor for this class is Pythonidae constriction loops, which the source
  does not cite)
structure: Four hybrid arm-leg members ring a centrally mounted actuator and serve
  both as landing supports and as grasping fingers. A tendon-based morphing mechanism
  links them so the one actuator retracts or expands all four synchronously.
function: The cage opens, drops over a payload and cinches to fix the grasp footprint
  before transport, then reverses to release; in a narrow passage it retracts to cut
  its own cross-section. For a wiping head the same underactuated ring would settle
  over a sponge block or a rolled cloth and cinch once, carrying the medium without
  an actuator per finger.
mechanism: 'Because all members share one cable route, the payload itself sets the
  closed shape: the ring stops where the box face, rolling cylinder or sphere displaces
  it, so one footprint serves many geometries. Endpoint force feedback is the engagement
  signal that tells the controller the payload is captured. The source reports 0.09-0.21
  m2 compact grasp footprint and 75.0-89.7 percent footprint reduction, achieved in
  MuJoCo simulation only.'
bio_scale_mm:
- 300.0
- 460.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: compact grasp footprint area
  min: 0.09
  max: 0.21
  unit: m2
  note: reported result for box, cylinder and sphere payloads in simulation
- name: footprint reduction when retracted
  min: 75.0
  max: 89.7
  unit: percent
  note: reported; the narrow-passage mode
- name: number of cage members
  min: 4
  max: 4
  unit: count
  note: four hybrid arm-leg structures in the source
- name: number of actuators for the whole ring
  min: 1
  max: 1
  unit: count
  note: 'the point of the brick: one central actuator cinches all members'
- name: equivalent cage span across the compact footprint
  min: 300
  max: 460
  unit: mm
  note: DERIVED by me as the square root of the reported footprint area; the source
    gives no linear dimension
- name: payload contact class served
  min: null
  max: null
  unit: null
  note: flat-faced box, rolling curved cylinder, fully curved sphere; categorical,
    not numeric
references:
- doi: null
  arxiv: '2608.21879'
  title: Vision-Guided Morphing Quadcopter for Multi-Geometry Payload Transport through
    Narrow Passages
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- capture
- reach
confidence: 0.25
status: verified
restricted: false
notes: 'OVERLAP: sits with ''Drawstring cinch envelope pocket'', ''Constricting ring
  indexes grasper forward'', ''Snake constriction coil loops'', ''Constrictor loop
  against high-friction pad'' and ''Modular palm hooking an internal rim'', and its
  cable route is the existing ''route'' and ''spool'' bricks. What it adds is a control
  fact (force at the member tip is the engagement signal for a one-cable cinch) and
  a scaling rule (one ring footprint covers flat, rolling and doubly curved media;
  75-89.7 percent retraction range). EVIDENCE LEVEL: abstract only; the hits file
  points to a text_file that does not exist on disk, and the abstract states evaluation
  in MuJoCo with no prototype, so both evidence lists are empty and confidence is
  low. bio_scale_mm [300,460] is the derived device span, not an organism measurement,
  and it exceeds a single brick: only one member plus its cable guide prints at 60-140
  mm. WEAK CARD - the seed matched on ''rolling'' in ''rolling-curved contact'', which
  is not cloth holding; recommend a re-scout for a printed soft cage or compliant
  media carrier before this becomes a template.'
provenance:
  query: rolling gripper fabric pickup
  seed: m025
  source: s2
  worker: m025
  batch: 3
---

# Single-actuator tendon-synchronised expandable grasp cage

Organism: None named by the source (a morphing-quadcopter arm-leg cage; the library's biological anchor for this class is Pythonidae constriction loops, which the source does not cite).

Structure. Four hybrid arm-leg members ring a centrally mounted actuator and serve both as landing supports and as grasping fingers. A tendon-based morphing mechanism links them so the one actuator retracts or expands all four synchronously.

Function. The cage opens, drops over a payload and cinches to fix the grasp footprint before transport, then reverses to release; in a narrow passage it retracts to cut its own cross-section. For a wiping head the same underactuated ring would settle over a sponge block or a rolled cloth and cinch once, carrying the medium without an actuator per finger.

Mechanism. Because all members share one cable route, the payload itself sets the closed shape: the ring stops where the box face, rolling cylinder or sphere displaces it, so one footprint serves many geometries. Endpoint force feedback is the engagement signal that tells the controller the payload is captured. The source reports 0.09-0.21 m2 compact grasp footprint and 75.0-89.7 percent footprint reduction, achieved in MuJoCo simulation only.

Scale: organism 300 to 460 mm; proposed brick 60 to 140 mm.

References:
- Vision-Guided Morphing Quadcopter for Multi-Geometry Payload Transport through Narrow Passages (2026), arXiv:2608.21879

Notes. OVERLAP: sits with 'Drawstring cinch envelope pocket', 'Constricting ring indexes grasper forward', 'Snake constriction coil loops', 'Constrictor loop against high-friction pad' and 'Modular palm hooking an internal rim', and its cable route is the existing 'route' and 'spool' bricks. What it adds is a control fact (force at the member tip is the engagement signal for a one-cable cinch) and a scaling rule (one ring footprint covers flat, rolling and doubly curved media; 75-89.7 percent retraction range). EVIDENCE LEVEL: abstract only; the hits file points to a text_file that does not exist on disk, and the abstract states evaluation in MuJoCo with no prototype, so both evidence lists are empty and confidence is low. bio_scale_mm [300,460] is the derived device span, not an organism measurement, and it exceeds a single brick: only one member plus its cable guide prints at 60-140 mm. WEAK CARD - the seed matched on 'rolling' in 'rolling-curved contact', which is not cloth holding; recommend a re-scout for a printed soft cage or compliant media carrier before this becomes a template.
