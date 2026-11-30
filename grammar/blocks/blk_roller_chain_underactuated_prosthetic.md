---
id: blk_roller_chain_underactuated_prosthetic
name: Roller-chain underactuated prosthetic finger
organism: Homo sapiens (human hand; the paper's stated target is an affordable humanlike
  prosthetic hand, no anatomical mechanism is named)
structure: A finger whose phalanges are printed parts linked at pin joints, with a
  steel roller chain routed inside the finger over six printed sprockets sitting at
  the joints. The chain replaces the flexor tendon as the transmission, and one pull
  line runs the whole digit.
function: Flexes all phalanges from a single internal pull while keeping adaptive
  shape conformity, and does so with a higher maximum transmissible force and much
  longer service life than the tendon-driven finger it was benchmarked against.
mechanism: Roller links engage sprocket teeth positively, so torque is carried by
  tooth contact instead of by friction from tendon tension on a pulley, which removes
  the tension-loss and elongation that limit cable drives. Because the chain does
  not stretch, the joint-coupling ratio stays fixed over many cycles and pinch force
  does not decay. Underactuation comes from the chain pulling one end of an open kinematic
  loop, so the joints redistribute when the tip meets an object.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 60.0
- 95.0
fdm_evidence:
- finger phalanges and six chain-routing sprockets printed in PLA, Heinemann 2025
  (source wording is '3D printed PLA'; the process itself is not named, PLA is recorded
  here as a fused filament)
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: printed sprocket count for chain routing
  min: 6
  max: 6
  unit: count
  note: stated in the abstract; six PLA sprockets route one chain
- name: phalanges per finger
  min: 3
  max: 3
  unit: count
  note: source says phalanges in the plural, no count; 3 is proposed for a prosthetic/cobot
    digit
- name: finger total length
  min: 60
  max: 95
  unit: mm
  note: not reported; proposed for a cobot gripper finger brick in the 5-150 mm window
- name: chain pitch
  min: null
  max: null
  unit: mm
  note: not reported; the abstract says only 'steel roller chain'
- name: maximum transmissible fingertip force
  min: null
  max: null
  unit: N
  note: abstract reports only that the chain drive exceeds the analogous tendon-driven
    finger; no value given
- name: finger build cost
  min: 91
  max: 91
  unit: USD
  note: stated total manufacturing cost; not geometric but bounds what a printed template
    may add in parts
references:
- doi: 10.1109/icra55743.2025.11128644
  arxiv: null
  title: On Chain Driven, Adaptive, Underactuated Fingers for the Development of Affordable,
    Robust Humanlike Prosthetic Hands
  year: 2025
  resolved: true
tags:
- grasp
- wrap
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: a transmission variant of blk_single_servo_linkage_coupled_finger
  (parked, bricks.json:3753) and blk_single_dof_four_bar_finger_linkage (bricks.json:3741)
  - same one-input-many-joints finger, but the flexor is a chain on printed sprockets
  instead of bars or a cable. Adds printed evidence (PLA phalanges plus six PLA sprockets)
  and a durability/force claim that batch 1''s linkage cards do not carry. New parameter
  for the library: printed sprocket count as the routing variable. Doubts: bio_scale_mm
  [70,100] mm is the adult human finger the prosthesis imitates (general anatomy,
  not a source measurement); no finger dimensions, joint count, chain pitch or force
  values appear in the abstract, and no servo or motor model is named, so this card
  cannot feed the batch-02 servo-integration count. print_scale_mm is my proposal
  for a cobot finger, not a printed build size from the paper. A steel roller chain
  is a bought part, so the brick is the printed phalanges plus sprockets.'
provenance:
  query: linkage-driven underactuated finger printed servo
  seed: k007
  source: s2
  worker: k007
  batch: 2
---

# Roller-chain underactuated prosthetic finger

Organism: Homo sapiens (human hand; the paper's stated target is an affordable humanlike prosthetic hand, no anatomical mechanism is named).

Structure. A finger whose phalanges are printed parts linked at pin joints, with a steel roller chain routed inside the finger over six printed sprockets sitting at the joints. The chain replaces the flexor tendon as the transmission, and one pull line runs the whole digit.

Function. Flexes all phalanges from a single internal pull while keeping adaptive shape conformity, and does so with a higher maximum transmissible force and much longer service life than the tendon-driven finger it was benchmarked against.

Mechanism. Roller links engage sprocket teeth positively, so torque is carried by tooth contact instead of by friction from tendon tension on a pulley, which removes the tension-loss and elongation that limit cable drives. Because the chain does not stretch, the joint-coupling ratio stays fixed over many cycles and pinch force does not decay. Underactuation comes from the chain pulling one end of an open kinematic loop, so the joints redistribute when the tip meets an object.

Scale: organism 70 to 100 mm; proposed brick 60 to 95 mm.

FDM evidence:
- finger phalanges and six chain-routing sprockets printed in PLA, Heinemann 2025 (source wording is '3D printed PLA'; the process itself is not named, PLA is recorded here as a fused filament)

References:
- On Chain Driven, Adaptive, Underactuated Fingers for the Development of Affordable, Robust Humanlike Prosthetic Hands (2025), doi:10.1109/icra55743.2025.11128644

Notes. Overlap: a transmission variant of blk_single_servo_linkage_coupled_finger (parked, bricks.json:3753) and blk_single_dof_four_bar_finger_linkage (bricks.json:3741) - same one-input-many-joints finger, but the flexor is a chain on printed sprockets instead of bars or a cable. Adds printed evidence (PLA phalanges plus six PLA sprockets) and a durability/force claim that batch 1's linkage cards do not carry. New parameter for the library: printed sprocket count as the routing variable. Doubts: bio_scale_mm [70,100] mm is the adult human finger the prosthesis imitates (general anatomy, not a source measurement); no finger dimensions, joint count, chain pitch or force values appear in the abstract, and no servo or motor model is named, so this card cannot feed the batch-02 servo-integration count. print_scale_mm is my proposal for a cobot finger, not a printed build size from the paper. A steel roller chain is a bought part, so the brick is the printed phalanges plus sprockets.
