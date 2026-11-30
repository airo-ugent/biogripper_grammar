---
id: blk_lockable_differential_pose_hold
name: Lockable differential pose hold
organism: None reported - rope-and-pulley differential abstracted from human finger
  synergies in an anthropomorphic body-powered hand
structure: 'One input cable drives a differential element that splits the pull between
  two or more outputs, each running to a digit or a pair of digits; a selectively
  engaged lock arrests that differential element so all outputs freeze at their current
  payed-out length. Busby 2023 does not report the internal layout (wound drum, spool
  or planetary), and Karla 2023 shows the unlocked analogue: a single propeller-shaped
  bar pinned in 3-D space with one hole per digit group.'
function: It lets one pull flex the whole hand while the digits spread the force by
  the resistance each meets, and the lock then holds the resulting grasp pose so a
  user can carry things - the paper validates object grasping, total grasping strength
  and individual finger force, and targets cleaning and cooking items where waterproofness
  matters - without keeping the cable loaded.
mechanism: 'Unlocked, the differential equalises tension across its outputs, so a
  digit that hits the object stops paying out and the rest keep closing: force sharing,
  not position control, which is what makes the hand adaptive. Locking clamps the
  shared element, converting that compliant grasp into a fixed-geometry one whose
  load path runs through the lock rather than the user''s harness. Because the fingers
  stay underactuated behind the lock, contact compliance is preserved and the pose
  can be redistributed at any moment by releasing the lock.'
bio_scale_mm:
- 83.0
- 200.0
print_scale_mm:
- 35.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Karla force-distributor bar, palm, metacarpus parts and fingers printed in ABS (print
  process not stated in the text read), Satriawan 2023
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: digit_outputs_per_differential
  min: 2
  max: 5
  unit: count
  note: Karla 2023 routes one rope to five digits (thumb, index-middle pair, ring-little
    pair) from a single bar; Busby 2023 not reported
- name: distributor_pivot_count
  min: 3
  max: 6
  unit: count
  note: 'Karla 2023: one bar with holes 2A-2D plus one edge used as a pin; fewer pivots
    means fewer printed parts'
- name: distributor_span_mm
  min: 45
  max: 90
  unit: mm
  note: proposed; bounded by the 83 mm hand breadth used to scale the comparable printed
    hand (Park 2025)
- name: cable_dia_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: cord size not reported; prosthetic nylon/braided line, Karla 2023 ropes and
    Khalaf 2024 nylon cords
- name: actuation_tension_N
  min: 5
  max: 30
  unit: N
  note: comparable printed body-powered hands peaked at 28.1-30.0 N cable tension
    (Park 2025)
- name: lock_engagement_travel_mm
  min: 2
  max: 8
  unit: mm
  note: proposed; axial throw of the clutch into the differential element, not reported
    by the source
references:
- doi: 10.1109/embc40787.2023.10340500
  arxiv: null
  title: An Adaptive, Lightweight, Body-Powered System for Prosthetic Hands Equipped
    with a Selectively Lockable Differential Mechanism
  year: 2023
  resolved: true
- doi: 10.3390/designs7020037
  arxiv: null
  title: 'Karla: A Simple and Affordable 3-D Printed Body-Powered Prosthetic Hand
    with Versatile Gripping Technology'
  year: 2023
  resolved: true
- doi: 10.1109/robosoft63089.2025.11020905
  arxiv: '2503.01585'
  title: Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal
    Devices
  year: 2025
  resolved: true
tags:
- lock
- grasp
- wrap
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: the coupling half of this belongs to the registry''s empty route
  family (tendon routing, no source card yet) and the holding half to the ratchet
  family; Karla 2023 is cited as the unlocked version of the same force-sharing element,
  and it is the only one of the two with printed parts. It differs from blk_beaded_string
  and blk_log_spiral jamming, which stiffen along the whole chain by friction: here
  a single point in the routing is clamped and the fingers stay compliant. Doubt:
  the primary source is an 8-page conference abstract with no geometry, numbers or
  print process, so this card is a mechanism pointer with proposed parameters, not
  a parameter source. Karla''s own stated cost is that the 3-D-space whippletree needs
  more room and larger sockets, which is exactly the volume a gripper brick must budget
  for. Possible collision with seed s027 (tendon clutch finger, arXiv).'
provenance:
  query: prosthetic hand locking mechanism body-powered
  seed: s028
  source: s2
  worker: s028
  batch: 1
---

# Lockable differential pose hold

Organism: None reported - rope-and-pulley differential abstracted from human finger synergies in an anthropomorphic body-powered hand.

Structure. One input cable drives a differential element that splits the pull between two or more outputs, each running to a digit or a pair of digits; a selectively engaged lock arrests that differential element so all outputs freeze at their current payed-out length. Busby 2023 does not report the internal layout (wound drum, spool or planetary), and Karla 2023 shows the unlocked analogue: a single propeller-shaped bar pinned in 3-D space with one hole per digit group.

Function. It lets one pull flex the whole hand while the digits spread the force by the resistance each meets, and the lock then holds the resulting grasp pose so a user can carry things - the paper validates object grasping, total grasping strength and individual finger force, and targets cleaning and cooking items where waterproofness matters - without keeping the cable loaded.

Mechanism. Unlocked, the differential equalises tension across its outputs, so a digit that hits the object stops paying out and the rest keep closing: force sharing, not position control, which is what makes the hand adaptive. Locking clamps the shared element, converting that compliant grasp into a fixed-geometry one whose load path runs through the lock rather than the user's harness. Because the fingers stay underactuated behind the lock, contact compliance is preserved and the pose can be redistributed at any moment by releasing the lock.

Scale: organism 83 to 200 mm; proposed brick 35 to 90 mm.

Other print evidence (not FDM):
- Karla force-distributor bar, palm, metacarpus parts and fingers printed in ABS (print process not stated in the text read), Satriawan 2023

References:
- An Adaptive, Lightweight, Body-Powered System for Prosthetic Hands Equipped with a Selectively Lockable Differential Mechanism (2023), doi:10.1109/embc40787.2023.10340500
- Karla: A Simple and Affordable 3-D Printed Body-Powered Prosthetic Hand with Versatile Gripping Technology (2023), doi:10.3390/designs7020037
- Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal Devices (2025), doi:10.1109/robosoft63089.2025.11020905

Notes. OVERLAP: the coupling half of this belongs to the registry's empty route family (tendon routing, no source card yet) and the holding half to the ratchet family; Karla 2023 is cited as the unlocked version of the same force-sharing element, and it is the only one of the two with printed parts. It differs from blk_beaded_string and blk_log_spiral jamming, which stiffen along the whole chain by friction: here a single point in the routing is clamped and the fingers stay compliant. Doubt: the primary source is an 8-page conference abstract with no geometry, numbers or print process, so this card is a mechanism pointer with proposed parameters, not a parameter source. Karla's own stated cost is that the 3-D-space whippletree needs more room and larger sockets, which is exactly the volume a gripper brick must budget for. Possible collision with seed s027 (tendon clutch finger, arXiv).
