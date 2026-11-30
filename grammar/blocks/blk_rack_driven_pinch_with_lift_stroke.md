---
id: blk_rack_driven_pinch_with_lift_stroke
name: Rack-driven pinch with lift stroke
organism: none (engineered rack and linkage transmission; no organism named)
structure: A rack riding on the drive shaft at the finger root, in series with an
  adaptive linkage, so the finger travels linearly and gains a lifting component at
  the end of closure; the 2018 ancestor replaces the rack by two parallel pulleys
  and a cable feeding an active linkage.
function: Pinches an object and raises it off the surface in one actuator stroke,
  which is what lifts a flat cloth, a sponge or a dish brush out of a shallow tray
  without a separate wrist lift.
mechanism: The rack converts the servo's arc into straight finger travel, and the
  linkage riding on the same input keeps the pads parallel until a pad is blocked,
  then folds it around the object. Because the rack and the linkage share one input,
  the closing stroke and the lift stroke are geometrically coupled, so 'pinching and
  lifting' come from a single command in environmental constraints. In the pulley
  variant the one-input split is done by two parallel pulleys on a cable instead of
  by bars, which keeps the palm thinner at the cost of cable stretch.
bio_scale_mm:
- 100.0
- 200.0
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
- name: finger_travel_mm
  min: 20.0
  max: 60.0
  unit: mm
  note: proposed; straight-line travel per finger from the rack stroke, no value in
    the sources
- name: lift_stroke_mm
  min: 5.0
  max: 20.0
  unit: mm
  note: proposed; vertical rise superposed on the pinch, the quantity that distinguishes
    this from cards 1 and 4
- name: rack_module_mm
  min: 0.4
  max: 1.0
  unit: mm
  note: proposed; printable rack tooth size for PETG or PLA with a steel pinion
- name: pinion_teeth
  min: 8.0
  max: 14.0
  unit: null
  note: proposed; sets travel per servo degree against a Dynamixel horn
- name: pulley_split_ratio
  min: null
  max: null
  unit: :1
  note: the parallel-pulley variant of 2018 is where this parameter would come from;
    that record has no abstract
- name: min_transmission_angle_deg
  min: 40.0
  max: 90.0
  unit: deg
  note: proposed; keeps the adaptive linkage out of lock-up, as in blk_single_servo_linkage_coupled_finger
references:
- doi: 10.1109/biorob66782.2026.11681840
  arxiv: null
  title: 'PLR Gripper: An Underactuated Gripper with Rack-Linkage Mechanisms for Pinching
    and Lifting in Environmental Constraints'
  year: 2026
  resolved: true
- doi: 10.1109/icarm.2018.8610744
  arxiv: null
  title: A Linear-parallel and Self-adaptive Underactuated Hand with Parallel Pulleys
    and Active Linkage
  year: 2018
  resolved: true
tags:
- grasp
- capture
- reach
confidence: 0.4
status: verified
restricted: false
notes: 'Weakest card in the set and clearly labelled as such: BOTH references are
  this seed''s own hits but neither has an abstract or a full text anywhere in the
  batch, so the mechanism paragraph is read off the two titles (''rack-linkage mechanisms
  for pinching and lifting'', ''parallel pulleys and active linkage'') plus the rack-crank-slider
  linkage family that Guo & Zhang 2025 lists in its introduction as a route to parallel
  self-adaptive fingertip motion. Every parameter is proposed, no source number. Not
  to be promoted until the BioRob 2026 PDF is read. Overlap: blk_single_servo_linkage_coupled_finger
  (parked) already carries the PLR record as one of its five references and described
  it as ''a rack element turning servo rotation into a combined pinch plus lift stroke
  (useful for scooping a flat cloth, task M1)'', which is the same claim; this card
  gives that idea a home of its own with the 2018 pulley ancestor attached, and the
  curator may well prefer to fold it into that parked card. Target bricks dxl_joint
  and route (the cable split). Both evidence lists empty because no source here names
  a print.'
provenance:
  query: underactuated linkage gripper self-adaptive
  seed: k012
  source: crossref
  worker: k012
  batch: 2
---

# Rack-driven pinch with lift stroke

Organism: none (engineered rack and linkage transmission; no organism named).

Structure. A rack riding on the drive shaft at the finger root, in series with an adaptive linkage, so the finger travels linearly and gains a lifting component at the end of closure; the 2018 ancestor replaces the rack by two parallel pulleys and a cable feeding an active linkage.

Function. Pinches an object and raises it off the surface in one actuator stroke, which is what lifts a flat cloth, a sponge or a dish brush out of a shallow tray without a separate wrist lift.

Mechanism. The rack converts the servo's arc into straight finger travel, and the linkage riding on the same input keeps the pads parallel until a pad is blocked, then folds it around the object. Because the rack and the linkage share one input, the closing stroke and the lift stroke are geometrically coupled, so 'pinching and lifting' come from a single command in environmental constraints. In the pulley variant the one-input split is done by two parallel pulleys on a cable instead of by bars, which keeps the palm thinner at the cost of cable stretch.

Scale: organism 100 to 200 mm; proposed brick 60 to 150 mm.

References:
- PLR Gripper: An Underactuated Gripper with Rack-Linkage Mechanisms for Pinching and Lifting in Environmental Constraints (2026), doi:10.1109/biorob66782.2026.11681840
- A Linear-parallel and Self-adaptive Underactuated Hand with Parallel Pulleys and Active Linkage (2018), doi:10.1109/icarm.2018.8610744

Notes. Weakest card in the set and clearly labelled as such: BOTH references are this seed's own hits but neither has an abstract or a full text anywhere in the batch, so the mechanism paragraph is read off the two titles ('rack-linkage mechanisms for pinching and lifting', 'parallel pulleys and active linkage') plus the rack-crank-slider linkage family that Guo & Zhang 2025 lists in its introduction as a route to parallel self-adaptive fingertip motion. Every parameter is proposed, no source number. Not to be promoted until the BioRob 2026 PDF is read. Overlap: blk_single_servo_linkage_coupled_finger (parked) already carries the PLR record as one of its five references and described it as 'a rack element turning servo rotation into a combined pinch plus lift stroke (useful for scooping a flat cloth, task M1)', which is the same claim; this card gives that idea a home of its own with the 2018 pulley ancestor attached, and the curator may well prefer to fold it into that parked card. Target bricks dxl_joint and route (the cable split). Both evidence lists empty because no source here names a print.
