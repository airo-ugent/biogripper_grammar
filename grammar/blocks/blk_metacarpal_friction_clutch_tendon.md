---
id: blk_metacarpal_friction_clutch_tendon
name: Metacarpal friction clutch tendon
organism: Homo sapiens (finger reach-and-grasp coordination)
structure: A single tendon threaded through a slider seated inside the metacarpal
  bone, with friction at the slider tuned against the weight of the phalanges. No
  bulky per-joint actuation module and no complex tendon routing appears in the finger
  itself.
function: 'One line gives the finger two behaviours: a curl that is identical in any
  spatial posture while reaching, then an adaptive curl once the tip touches, switching
  between them by itself. The reported finger weighs 18.9 g and matches an adult middle
  finger in size.'
mechanism: Slider friction is set so it balances the gravity moment of each phalanx,
  which pins the tendon-excursion-to-joint-angle relation regardless of how the finger
  is oriented. When contact raises a joint torque above that balance the clutch slips
  at that joint, it stops, and the remaining stroke goes to the joints still free,
  so the finger conforms without sensing. Printed as a cord pinched in a tunable-nip
  sleeve inside a hollow metacarpal brick, the nip set screw is the single calibration
  knob.
bio_scale_mm:
- 80.0
- 110.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: finger mass
  min: 18.9
  max: 18.9
  unit: g
  note: reported total mass of the prosthetic finger, Yong 2023
- name: joints driven per tendon
  min: 3
  max: 3
  unit: joints
  note: single tendon acting through MCP, PIP and DIP via the clutch, Yong 2023
- name: clutch slip threshold
  min: null
  max: null
  unit: null
  note: tuned to balance the gravity moment of each phalanx; no value in the abstract
- name: size class
  min: null
  max: null
  unit: null
  note: stated only as the same size as an adult middle finger, Yong 2023
references:
- doi: 10.1109/tnsre.2023.3340790
  arxiv: null
  title: Highly Anthropomorphic Finger Design With a Novel Friction Clutch for Achieving
    Human-Like Reach-and-Grasp Movements
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- lock
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: brick `ratchet` (avian digital tendon-locking) also holds a tendon
  by friction, but the bird lock is a static perch lock whereas this is a tunable
  slip element that switches a whole motion programme; worth citing in the ratchet
  card''s notes rather than duplicating it. Also overlaps `dxl_joint` for placement:
  the clutch belongs in the metacarpal brick next to the actuator, which is where
  our own servo-integrated joint sits. Abstract only - no full text in this seed -
  and no print evidence at all, so both evidence lists are empty and confidence is
  the lowest of the set; verify slip-threshold repeatability on a printed prototype
  before templating. bio_scale_mm is an estimate from the stated ''same size as an
  adult middle finger'' plus the metacarpal that houses the clutch; the paper gives
  no absolute lengths in the abstract.'
provenance:
  query: anthropomorphic finger servo tendon combined actuation
  seed: s174
  source: s2
  worker: s174
  batch: 1
---

# Metacarpal friction clutch tendon

Organism: Homo sapiens (finger reach-and-grasp coordination).

Structure. A single tendon threaded through a slider seated inside the metacarpal bone, with friction at the slider tuned against the weight of the phalanges. No bulky per-joint actuation module and no complex tendon routing appears in the finger itself.

Function. One line gives the finger two behaviours: a curl that is identical in any spatial posture while reaching, then an adaptive curl once the tip touches, switching between them by itself. The reported finger weighs 18.9 g and matches an adult middle finger in size.

Mechanism. Slider friction is set so it balances the gravity moment of each phalanx, which pins the tendon-excursion-to-joint-angle relation regardless of how the finger is oriented. When contact raises a joint torque above that balance the clutch slips at that joint, it stops, and the remaining stroke goes to the joints still free, so the finger conforms without sensing. Printed as a cord pinched in a tunable-nip sleeve inside a hollow metacarpal brick, the nip set screw is the single calibration knob.

Scale: organism 80 to 110 mm; proposed brick 60 to 110 mm.

References:
- Highly Anthropomorphic Finger Design With a Novel Friction Clutch for Achieving Human-Like Reach-and-Grasp Movements (2023), doi:10.1109/tnsre.2023.3340790

Notes. Overlap: brick `ratchet` (avian digital tendon-locking) also holds a tendon by friction, but the bird lock is a static perch lock whereas this is a tunable slip element that switches a whole motion programme; worth citing in the ratchet card's notes rather than duplicating it. Also overlaps `dxl_joint` for placement: the clutch belongs in the metacarpal brick next to the actuator, which is where our own servo-integrated joint sits. Abstract only - no full text in this seed - and no print evidence at all, so both evidence lists are empty and confidence is the lowest of the set; verify slip-threshold repeatability on a printed prototype before templating. bio_scale_mm is an estimate from the stated 'same size as an adult middle finger' plus the metacarpal that houses the clutch; the paper gives no absolute lengths in the abstract.
