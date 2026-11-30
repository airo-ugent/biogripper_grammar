---
id: blk_switchable_slip_versus_fixed_two_joint
name: Switchable slip-versus-fixed two-joint finger coupling
organism: Homo sapiens (interphalangeal joints sharing one flexor digitorum profundus
  tendon)
structure: One tendon pulls both the middle and end finger joints of a finger, since
  in a human hand those joints are rarely driven independently. Ruka leaves the pair
  free, so friction, slack and wear decide how the curl splits between them; Ruka-v2
  adds an optional pair of fixed-length coupling strings routed through enlarged internal
  channels and anchored to the proximal and distal segments.
function: It turns a single pull into a natural finger curl, letting one forearm motor
  close a whole digit, while the distal joint still conforms to whatever it meets
  first.
mechanism: 'Without the add-on the tendon path behaves as a compliant differential:
  each joint can deflect independently under external load, which is good for wrapping
  awkward objects but makes the motor-to-joint map vary between builds. The add-on
  replaces that differential with a deterministic inextensible loop, so distal flexion
  tracks proximal flexion cycle after cycle at the cost of the passive conformity.
  Channels printed oversized around the string keep the routing adjustable while the
  string length, not the geometry, sets the ratio.'
bio_scale_mm:
- 25.0
- 45.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence:
- Finger joints (linkages that carry the coupled PIP and DIP tendons) of the Ruka
  hand, PLA on a Bambu Lab X1C filament printer, Zorin and Guzey 2025
other_print_evidence:
- Ruka-v2 finger segments with enlarged internal channels for the optional DIP/PIP
  coupling strings, 3D printed, process and filament unstated, Liu and Hu 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: proximal_interphalangeal_ROM
  min: 105
  max: 120
  unit: deg
  note: Human 105 deg, Ruka 120 deg (Table II, 2025 paper)
- name: distal_interphalangeal_ROM
  min: 85
  max: 120
  unit: deg
  note: Human 85 deg, Ruka 120 deg
- name: actuators_per_finger
  min: 1
  max: 2
  unit: count
  note: One tendon drives both interphalangeal joints in both versions
- name: coupling_ratio
  min: 1
  max: 1
  unit: '-'
  note: Add-on enforces equal distal-to-proximal flexion; stated as a deterministic
    relationship, not a tuned ratio
- name: coupling_string_anchors
  min: 2
  max: 2
  unit: count
  note: Proximal plus distal segment
- name: internal_channel_diameter
  min: null
  max: null
  unit: mm
  note: Reported only as enlarged relative to the string; no dimension given
- name: tendon_anchor_knot
  min: null
  max: null
  unit: '-'
  note: 'Slip knot onto printed bosses: adjustable length, no adhesive; no size given'
references:
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2504.13165'
  title: 'RUKA: Rethinking the Design of Humanoid Hands with Learning'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- stiffen
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: repeats the mechanism family of blk_human_finger_underactuated_tendon,
  blk_equal_displacement_tendon_coupling_slider, blk_figure_eight_tendon_coupling_across_finger_joints,
  blk_intertendinous_coupling_of_finger_synergy and blk_single_servo_linkage_coupled_finger.
  Its new value is the documented trade: the same printed finger is offered with slack
  coupling (compliant, build-to-build variable) or fixed-length strings through oversized
  internal channels (repeatable, less compliant), which is directly usable as two
  template variants of one brick, and the slip-knot-plus-PTFE tendon anchoring that
  avoids drilling and gluing. No millimetre dimensions in either source; scales estimated
  from human phalanges and a two-segment printed finger.'
provenance:
  query: RUKA tendon hand
  seed: v010
  source: arxiv
  worker: v010
  batch: 2
---

# Switchable slip-versus-fixed two-joint finger coupling

Organism: Homo sapiens (interphalangeal joints sharing one flexor digitorum profundus tendon).

Structure. One tendon pulls both the middle and end finger joints of a finger, since in a human hand those joints are rarely driven independently. Ruka leaves the pair free, so friction, slack and wear decide how the curl splits between them; Ruka-v2 adds an optional pair of fixed-length coupling strings routed through enlarged internal channels and anchored to the proximal and distal segments.

Function. It turns a single pull into a natural finger curl, letting one forearm motor close a whole digit, while the distal joint still conforms to whatever it meets first.

Mechanism. Without the add-on the tendon path behaves as a compliant differential: each joint can deflect independently under external load, which is good for wrapping awkward objects but makes the motor-to-joint map vary between builds. The add-on replaces that differential with a deterministic inextensible loop, so distal flexion tracks proximal flexion cycle after cycle at the cost of the passive conformity. Channels printed oversized around the string keep the routing adjustable while the string length, not the geometry, sets the ratio.

Scale: organism 25 to 45 mm; proposed brick 30 to 70 mm.

FDM evidence:
- Finger joints (linkages that carry the coupled PIP and DIP tendons) of the Ruka hand, PLA on a Bambu Lab X1C filament printer, Zorin and Guzey 2025

Other print evidence (not FDM):
- Ruka-v2 finger segments with enlarged internal channels for the optional DIP/PIP coupling strings, 3D printed, process and filament unstated, Liu and Hu 2026

References:
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660
- RUKA: Rethinking the Design of Humanoid Hands with Learning (2025), arXiv:2504.13165

Notes. Overlap: repeats the mechanism family of blk_human_finger_underactuated_tendon, blk_equal_displacement_tendon_coupling_slider, blk_figure_eight_tendon_coupling_across_finger_joints, blk_intertendinous_coupling_of_finger_synergy and blk_single_servo_linkage_coupled_finger. Its new value is the documented trade: the same printed finger is offered with slack coupling (compliant, build-to-build variable) or fixed-length strings through oversized internal channels (repeatable, less compliant), which is directly usable as two template variants of one brick, and the slip-knot-plus-PTFE tendon anchoring that avoids drilling and gluing. No millimetre dimensions in either source; scales estimated from human phalanges and a two-segment printed finger.
