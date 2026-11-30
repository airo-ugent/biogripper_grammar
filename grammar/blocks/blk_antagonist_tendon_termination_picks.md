---
id: blk_antagonist_tendon_termination_picks
name: Antagonist tendon termination picks joint
organism: Homo sapiens (finger flexor/extensor pairs across the DIP and PIP joints)
structure: Three-phalanx tendon finger whose joints pivot on printed gear pairs that
  are held in mesh by a connecting rod inside each joint. An agonist tendon runs through
  to the fingertip while a second, antagonistic tendon terminates on either the distal
  or the middle joint, giving two finger variants (D-type and P-type).
function: One motor closes the finger and a second opens it, so the hand resets under
  power and reacts to a disturbance instead of waiting on a rubber band. Where the
  antagonist ends decides whether the distal or proximal joint can be driven on its
  own, which is how a person shifts from an enclosing grasp to a fingertip grasp.
mechanism: Pulling the agonist curls the fingers and pulling the antagonist straightens
  them, so co-tensioning the two lines holds a joint still while unequal tension moves
  it. Because no passive elastic element fights the closing stroke, closing meets
  less resistance and the same motor effort gives more grip and faster reaction. Gear
  pairs plus their connecting rods keep the joint centre and tendon path fixed as
  the phalanges rotate.
bio_scale_mm:
- 20.0
- 115.0
print_scale_mm:
- 20.0
- 115.0
fdm_evidence: []
other_print_evidence:
- Whole five-finger hand, phalanges and in-fingertip sensors printed in multiple materials/hardnesses,
  with clear support blended with other material to soften it; process stated only
  as 3D-printing, Li 2024
- Phalanges printed from linkages, gear pairs and geometric restraint mechanisms for
  a home 3D printer; filament not stated, Li 2022
actuation:
- tendon
- servo
parameters:
- name: finger total length
  min: 115
  max: 115
  unit: mm
  note: printed D-type finger (distal antagonist termination)
- name: finger width
  min: 20
  max: 20
  unit: mm
  note: as reported for the printed finger
- name: finger height
  min: 23
  max: 23
  unit: mm
  note: as reported for the printed finger
- name: antagonist tendon termination
  min: null
  max: null
  unit: null
  note: DIP variant vs PIP variant selects which joint is actively controlled
- name: hand overall length
  min: 200
  max: 200
  unit: mm
  note: five-finger prototype
- name: palm width
  min: 90
  max: 90
  unit: mm
  note: null
- name: palm depth to back cover
  min: 26
  max: 26
  unit: mm
  note: null
- name: motors for open and close
  min: 2
  max: 2
  unit: null
  note: one agonist, one antagonist
references:
- doi: 10.1177/02783649251379516
  arxiv: '2406.12731'
  title: 'Tactile SoftHand-A: 3D-printed, tactile, highly underactuated, anthropomorphic
    robot hand with an antagonistic tendon mechanism'
  year: 2024
  resolved: true
- doi: 10.1109/lra.2022.3187876
  arxiv: '2206.12655'
  title: 'BRL/Pisa/IIT SoftHand: A Low-Cost, 3D-Printed, Underactuated, Tendon-Driven
    Hand With Soft and Adaptive Synergies'
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: repeats blk_antagonistic_dual_tendon_underactuated and blk_bidirectional_antagonistic_tendon_routing;
  the new content is the design rule that the antagonist''s termination (DIP vs PIP)
  picks the controllable joint, plus the measured gains over a SoftHand with only
  passive reset (reactivity, load-bearing, manipulability). Neither source names a
  filament, so both prints sit in other_print_evidence per the no-inference rule.
  20x23x115 mm are the printed anthropomorphic finger''s width/height/length; the
  sources report no cadaveric dimension, so bio_scale_mm is that proxy. Print scale
  kept at the reported 115 mm finger; a cobot finger brick could shorten it toward
  90 mm without changing the tendon geometry.'
provenance:
  query: open-source robot hand Dynamixel XC330 3D printed
  seed: v019
  source: s2
  worker: v019
  batch: 2
---

# Antagonist tendon termination picks joint

Organism: Homo sapiens (finger flexor/extensor pairs across the DIP and PIP joints).

Structure. Three-phalanx tendon finger whose joints pivot on printed gear pairs that are held in mesh by a connecting rod inside each joint. An agonist tendon runs through to the fingertip while a second, antagonistic tendon terminates on either the distal or the middle joint, giving two finger variants (D-type and P-type).

Function. One motor closes the finger and a second opens it, so the hand resets under power and reacts to a disturbance instead of waiting on a rubber band. Where the antagonist ends decides whether the distal or proximal joint can be driven on its own, which is how a person shifts from an enclosing grasp to a fingertip grasp.

Mechanism. Pulling the agonist curls the fingers and pulling the antagonist straightens them, so co-tensioning the two lines holds a joint still while unequal tension moves it. Because no passive elastic element fights the closing stroke, closing meets less resistance and the same motor effort gives more grip and faster reaction. Gear pairs plus their connecting rods keep the joint centre and tendon path fixed as the phalanges rotate.

Scale: organism 20 to 115 mm; proposed brick 20 to 115 mm.

Other print evidence (not FDM):
- Whole five-finger hand, phalanges and in-fingertip sensors printed in multiple materials/hardnesses, with clear support blended with other material to soften it; process stated only as 3D-printing, Li 2024
- Phalanges printed from linkages, gear pairs and geometric restraint mechanisms for a home 3D printer; filament not stated, Li 2022

References:
- Tactile SoftHand-A: 3D-printed, tactile, highly underactuated, anthropomorphic robot hand with an antagonistic tendon mechanism (2024), doi:10.1177/02783649251379516
- BRL/Pisa/IIT SoftHand: A Low-Cost, 3D-Printed, Underactuated, Tendon-Driven Hand With Soft and Adaptive Synergies (2022), doi:10.1109/lra.2022.3187876

Notes. Overlap: repeats blk_antagonistic_dual_tendon_underactuated and blk_bidirectional_antagonistic_tendon_routing; the new content is the design rule that the antagonist's termination (DIP vs PIP) picks the controllable joint, plus the measured gains over a SoftHand with only passive reset (reactivity, load-bearing, manipulability). Neither source names a filament, so both prints sit in other_print_evidence per the no-inference rule. 20x23x115 mm are the printed anthropomorphic finger's width/height/length; the sources report no cadaveric dimension, so bio_scale_mm is that proxy. Print scale kept at the reported 115 mm finger; a cobot finger brick could shorten it toward 90 mm without changing the tendon geometry.
