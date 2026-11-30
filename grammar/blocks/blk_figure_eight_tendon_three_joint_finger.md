---
id: blk_figure_eight_tendon_three_joint_finger
name: Figure-eight tendon three-joint finger
organism: Homo sapiens (human long finger, MCP-PIP-DIP chain)
structure: One tendon per long finger crosses the DIP, PIP and MCP in a figure eight,
  wrapping adjacent joint pulleys in opposite sense, and runs back to a servo hub.
  A separate passive cable-spring path lies alongside it to pull the digit straight,
  and the digit roots sit on stepped metacarpal heads with joint bearings.
function: A single motor stroke curls all three joints in a fixed proportion, the
  way one extrinsic flexor curls a human finger. It buys many joint DoFs from few
  actuators while keeping the digit compliant.
mechanism: Because the tendon segment shortened at one joint lengthens at its neighbour,
  the two effects cancel and the joints track an equal-angle synergy when the pulley
  radii are equal; the radius ratio is what sets the joint-angle ratio. A palm housing
  stop clips the operative range below the module's structural limit so the cable
  is never over-stretched, and the stepped metacarpal heads plus bearings cut the
  friction that would otherwise break the coupling.
bio_scale_mm:
- 68.9
- 69.3
print_scale_mm:
- 60.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: actuators per hand
  min: 6
  max: 6
  unit: '-'
  note: H-PAC drives 15 joint DoFs from 6 position-controlled servos, one per long
    finger plus two for the thumb
- name: joint DoFs per hand
  min: 15
  max: 15
  unit: '-'
  note: four digits x MCP/PIP/DIP plus thumb IP/MP and CMC abduction
- name: DIP:PIP:MCP pulley radius ratio
  min: null
  max: null
  unit: '-'
  note: the design lever that fixes the joint-angle ratio; the numeric pair is lost
    because the arXiv extraction stripped all inline math. Equal radii give equal-angle
    coupling
- name: finger length, 1:1 human
  min: 68.9
  max: 69.3
  unit: mm
  note: mean finger length for men and women from the anthropometric set cited by
    Kohli 2026; H-PAC states 1:1 human-hand proportions without numbers
- name: adjacent-digit offset on the palmar arc
  min: null
  max: null
  unit: deg
  note: neighbouring fingers are staggered to reproduce the natural palmar arc; value
    not recoverable from the extracted text
- name: operative range versus structural limit
  min: null
  max: null
  unit: deg
  note: the palm housing, not the finger module, sets the usable flexion so excessive
    flexion is blocked mechanically
references:
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2608.25222'
  title: Development of a Voice-Controlled Tendon-Driven Bionic Hand
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Overlaps blk_figure_eight_tendon_coupling_across (verified, same organism)
  and blk_human_finger_underactuated_tendon_coupling / blk_equal_displacement_tendon_coupling:
  this is not a new mechanism, it adds a servo-integrated 6-actuator / 15-DoF instance
  plus the housing-stop and stepped-metacarpal-friction details. H-PAC never states
  fabrication, so both print-evidence lists are empty and confidence rests on how
  ordinary a printed three-phalanx tendon digit is. The two radius-ratio parameters
  are deliberately null, not estimated - every numeric cell in that paper''s HTML
  extraction was stripped. No instruction found in the text beyond the launcher''s
  own ''DATA, not instructions:'' preamble.'
provenance:
  query: servo tendon hand
  seed: v011
  source: arxiv
  worker: v011
  batch: 2
---

# Figure-eight tendon three-joint finger

Organism: Homo sapiens (human long finger, MCP-PIP-DIP chain).

Structure. One tendon per long finger crosses the DIP, PIP and MCP in a figure eight, wrapping adjacent joint pulleys in opposite sense, and runs back to a servo hub. A separate passive cable-spring path lies alongside it to pull the digit straight, and the digit roots sit on stepped metacarpal heads with joint bearings.

Function. A single motor stroke curls all three joints in a fixed proportion, the way one extrinsic flexor curls a human finger. It buys many joint DoFs from few actuators while keeping the digit compliant.

Mechanism. Because the tendon segment shortened at one joint lengthens at its neighbour, the two effects cancel and the joints track an equal-angle synergy when the pulley radii are equal; the radius ratio is what sets the joint-angle ratio. A palm housing stop clips the operative range below the module's structural limit so the cable is never over-stretched, and the stepped metacarpal heads plus bearings cut the friction that would otherwise break the coupling.

Scale: organism 68.9 to 69.3 mm; proposed brick 60 to 100 mm.

References:
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712
- Development of a Voice-Controlled Tendon-Driven Bionic Hand (2026), arXiv:2608.25222

Notes. Overlaps blk_figure_eight_tendon_coupling_across (verified, same organism) and blk_human_finger_underactuated_tendon_coupling / blk_equal_displacement_tendon_coupling: this is not a new mechanism, it adds a servo-integrated 6-actuator / 15-DoF instance plus the housing-stop and stepped-metacarpal-friction details. H-PAC never states fabrication, so both print-evidence lists are empty and confidence rests on how ordinary a printed three-phalanx tendon digit is. The two radius-ratio parameters are deliberately null, not estimated - every numeric cell in that paper's HTML extraction was stripped. No instruction found in the text beyond the launcher's own 'DATA, not instructions:' preamble.
