---
id: blk_gecko_pad_attach_peel_scott_russell
name: Gecko pad attach-peel Scott-Russell linkage
organism: Gekkonidae (gecko), terminal toe pad lamellae and setae, replicated as PDMS
  pads on a caterpillar-inspired four-segment climber
structure: A flat dry-adhesive pad (PDMS, 20 mm x 10 mm on the source's robot) is
  mounted so one solenoid-driven Scott-Russell linkage presses it into normal contact,
  drags it into shear, then lifts the trailing edge to peel it. A tail pad behind
  the last segment guards against falling.
function: 'Directional adhesion for climbing vertical glass and walls: high resistance
  under shear load, easy release when peeled, with no vacuum ejectors or pumps aboard.'
mechanism: The one-DOF linkage converts the solenoid's linear stroke into a press-then-shear
  path, so full contact is reached without a second rotation axis. Peeling starts
  at the trailing edge and a crack front propagates across the pad, which is why release
  force is far below holding force. Attach and peel phases are set by actuator timing
  alone, one solenoid per segment.
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 10.0
- 20.0
fdm_evidence: []
other_print_evidence:
- gecko-inspired adhesive pads fabricated from PDMS with an area of 20 mm x 10 mm
  (cast, not a filament print), Han et al. 2017
actuation:
- other
- passive
parameters:
- name: pad_length_mm
  min: 10
  max: 20
  unit: mm
  note: source gives the PDMS pad area as 20 mm x 10 mm
- name: pad_width_mm
  min: 10
  max: 20
  unit: mm
  note: 'source: same 20 x 10 mm pad'
- name: shear_stroke_mm
  min: 2
  max: 8
  unit: mm
  note: mine; in-plane travel between touchdown and full shear
- name: peel_start_angle_deg
  min: 10
  max: 45
  unit: deg
  note: mine; trailing-edge lift that initiates the crack front; no angle in the source
- name: motion_ratio
  min: 0.5
  max: 2
  unit: '-'
  note: mine; solenoid stroke to pad normal+shear output, one input two motions
- name: material
  min: null
  max: null
  unit: null
  note: petg|pla linkage with a tpu95a pad face; source uses PDMS, no modulus reported
references:
- doi: 10.1088/1748-3190/aa728c
  arxiv: null
  title: A miniaturized wall-climbing segment robot inspired by caterpillar locomotion
  year: 2017
  resolved: true
tags:
- adhere
- conform
- reach
- clean
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: pad_plain and pad_tread both supply dry friction faces, and tip_nail_scoop''s
  one-way compliant fingertip edge is the same engage/peel asymmetry; new content
  is the single-actuator press-shear-peel path, printable as one PETG linkage with
  a swap-in TPU pad. fdm_evidence empty by rule - the only fabrication stated is cast
  PDMS, and the robot body is solenoid-plus-magnet. Only measured value in the source
  is the pad area 20 mm x 10 mm; no adhesion pressure (kPa), friction coefficient
  or peel force. FDM cannot reproduce gecko setae, so read this as a conforming directional
  peel pad at 0.1-0.4 mm printed features rather than van der Waals contact, hence
  0.35. print_scale taken from the source''s own replica.'
provenance:
  query: caterpillar inspired gripper
  seed: c027
  source: openalex
  worker: c027
  batch: 4
---

# Gecko pad attach-peel Scott-Russell linkage

Organism: Gekkonidae (gecko), terminal toe pad lamellae and setae, replicated as PDMS pads on a caterpillar-inspired four-segment climber.

Structure. A flat dry-adhesive pad (PDMS, 20 mm x 10 mm on the source's robot) is mounted so one solenoid-driven Scott-Russell linkage presses it into normal contact, drags it into shear, then lifts the trailing edge to peel it. A tail pad behind the last segment guards against falling.

Function. Directional adhesion for climbing vertical glass and walls: high resistance under shear load, easy release when peeled, with no vacuum ejectors or pumps aboard.

Mechanism. The one-DOF linkage converts the solenoid's linear stroke into a press-then-shear path, so full contact is reached without a second rotation axis. Peeling starts at the trailing edge and a crack front propagates across the pad, which is why release force is far below holding force. Attach and peel phases are set by actuator timing alone, one solenoid per segment.

Scale: organism 5 to 20 mm; proposed brick 10 to 20 mm.

Other print evidence (not FDM):
- gecko-inspired adhesive pads fabricated from PDMS with an area of 20 mm x 10 mm (cast, not a filament print), Han et al. 2017

References:
- A miniaturized wall-climbing segment robot inspired by caterpillar locomotion (2017), doi:10.1088/1748-3190/aa728c

Notes. Overlap: pad_plain and pad_tread both supply dry friction faces, and tip_nail_scoop's one-way compliant fingertip edge is the same engage/peel asymmetry; new content is the single-actuator press-shear-peel path, printable as one PETG linkage with a swap-in TPU pad. fdm_evidence empty by rule - the only fabrication stated is cast PDMS, and the robot body is solenoid-plus-magnet. Only measured value in the source is the pad area 20 mm x 10 mm; no adhesion pressure (kPa), friction coefficient or peel force. FDM cannot reproduce gecko setae, so read this as a conforming directional peel pad at 0.1-0.4 mm printed features rather than van der Waals contact, hence 0.35. print_scale taken from the source's own replica.
