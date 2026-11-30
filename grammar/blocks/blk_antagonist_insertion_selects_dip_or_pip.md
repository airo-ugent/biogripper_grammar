---
id: blk_antagonist_insertion_selects_dip_or_pip
name: Antagonist insertion selects DIP or PIP
organism: 'Homo sapiens (finger: distal and proximal interphalangeal joints, flexor
  and extensor tendons)'
structure: A printed phalangeal chain with gear pairs at the joints and a connecting
  rod inside each joint that keeps the gears meshed. One agonist tendon loops through
  all fingers to give an adaptive synergy; a separate antagonist tendon runs the other
  way and its free end is anchored either on the distal phalanx or on the middle phalanx.
  The hand is 200 mm long with a 90 mm palm width and 26 mm palm depth; a finger is
  115 x 20 x 23 mm.
function: Lets a two-motor hand open as deliberately as it closes, and lets the designer
  choose which joint of the finger can be moved independently of the synergy - switching
  from an enclosing palm grasp to a fingertip grasp and manipulating with one fingertip
  - without adding an actuator per joint.
mechanism: The agonist closes all fingers together through the looping tendon and
  a differential; the antagonist, terminated at the DIP, opens that joint on its own,
  and the same tendon terminated at the PIP gives control of the proximal joint instead.
  Pulling both sets against each other co-contracts the chain, so posture and stiffness
  are controlled together. Deleting the passive elastic elements that normally reset
  the joints removes a constant closing resistance, which raises reactivity, load-bearing
  and grip strength; the gear pairs with their internal connecting rod carry the load
  in the direction a tendon alone cannot push.
bio_scale_mm:
- 70.0
- 110.0
print_scale_mm:
- 115.0
- 115.0
fdm_evidence: []
other_print_evidence:
- 'Entirely 3D-printed five-finger hand: phalanges, tactile fingertips and a fully
  printed vision-based tactile sensor, printed in multiple materials and hardnesses,
  including a step that mixes clear support material with the part materials to tune
  softness (the print process is not named in the text I could read), Li 2024'
actuation:
- tendon
- servo
parameters:
- name: printed finger length
  min: 115
  max: 115
  unit: mm
  note: stated for the D-type finger
- name: printed finger width
  min: 20
  max: 20
  unit: mm
  note: stated for the D-type finger
- name: printed finger height
  min: 23
  max: 23
  unit: mm
  note: stated for the D-type finger
- name: hand overall length
  min: 200
  max: 200
  unit: mm
  note: palm width 90 mm, palm-to-back-cover depth 26 mm
- name: antagonist tendon termination
  min: null
  max: null
  unit: null
  note: 'the design variable: DIP termination gives distal control, PIP termination
    gives proximal control'
- name: tendon motors per hand
  min: 2
  max: 2
  unit: count
  note: one agonist to close, one antagonist to open, replacing passive reset springs
    and rubber bands
- name: passive elastic elements in the return path
  min: 0
  max: 0
  unit: count
  note: deliberately zero; this is what buys the higher grip strength and faster response
references:
- doi: 10.1177/02783649251379516
  arxiv: '2406.12731'
  title: 'Tactile SoftHand-A: 3D-printed, tactile, highly underactuated, anthropomorphic
    robot hand with an antagonistic tendon mechanism'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- stiffen
- lock
- reach
confidence: 0.8
status: verified
restricted: false
notes: 'Strong overlap with blk_antagonistic_dual_tendon_underactuated and blk_gear_pair_phalanx_with_geometric
  (same SoftHand-A lineage), so this card is worth keeping only for two things: the
  design rule that the termination point of the antagonist tendon, not an extra actuator,
  selects which joint becomes independently controllable, and the published finger
  and palm dimensions with an open-source build. The full text was cut at 20k characters
  before the fabrication section, so I could not confirm FDM and the prints sit in
  other_print_evidence despite the paper being all-3D-printed - a reprint of the materials
  paragraph would move them. Separately worth logging for the library: the authors
  soften a printed tactile skin by mixing clear support filament into the part material
  in the same print, an FDM recipe for a graded skin without a second extruder.'
provenance:
  query: multistable 3D printed mechanism gripper tendon
  seed: j036
  source: s2
  worker: j036
  batch: 3
---

# Antagonist insertion selects DIP or PIP

Organism: Homo sapiens (finger: distal and proximal interphalangeal joints, flexor and extensor tendons).

Structure. A printed phalangeal chain with gear pairs at the joints and a connecting rod inside each joint that keeps the gears meshed. One agonist tendon loops through all fingers to give an adaptive synergy; a separate antagonist tendon runs the other way and its free end is anchored either on the distal phalanx or on the middle phalanx. The hand is 200 mm long with a 90 mm palm width and 26 mm palm depth; a finger is 115 x 20 x 23 mm.

Function. Lets a two-motor hand open as deliberately as it closes, and lets the designer choose which joint of the finger can be moved independently of the synergy - switching from an enclosing palm grasp to a fingertip grasp and manipulating with one fingertip - without adding an actuator per joint.

Mechanism. The agonist closes all fingers together through the looping tendon and a differential; the antagonist, terminated at the DIP, opens that joint on its own, and the same tendon terminated at the PIP gives control of the proximal joint instead. Pulling both sets against each other co-contracts the chain, so posture and stiffness are controlled together. Deleting the passive elastic elements that normally reset the joints removes a constant closing resistance, which raises reactivity, load-bearing and grip strength; the gear pairs with their internal connecting rod carry the load in the direction a tendon alone cannot push.

Scale: organism 70 to 110 mm; proposed brick 115 to 115 mm.

Other print evidence (not FDM):
- Entirely 3D-printed five-finger hand: phalanges, tactile fingertips and a fully printed vision-based tactile sensor, printed in multiple materials and hardnesses, including a step that mixes clear support material with the part materials to tune softness (the print process is not named in the text I could read), Li 2024

References:
- Tactile SoftHand-A: 3D-printed, tactile, highly underactuated, anthropomorphic robot hand with an antagonistic tendon mechanism (2024), doi:10.1177/02783649251379516

Notes. Strong overlap with blk_antagonistic_dual_tendon_underactuated and blk_gear_pair_phalanx_with_geometric (same SoftHand-A lineage), so this card is worth keeping only for two things: the design rule that the termination point of the antagonist tendon, not an extra actuator, selects which joint becomes independently controllable, and the published finger and palm dimensions with an open-source build. The full text was cut at 20k characters before the fabrication section, so I could not confirm FDM and the prints sit in other_print_evidence despite the paper being all-3D-printed - a reprint of the materials paragraph would move them. Separately worth logging for the library: the authors soften a printed tactile skin by mixing clear support filament into the part material in the same print, an FDM recipe for a graded skin without a second extruder.
