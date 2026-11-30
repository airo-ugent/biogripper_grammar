---
id: blk_opposed_bearing_triangle_tendon_finger
name: Opposed bearing-triangle tendon finger
organism: 'Homo sapiens (human digit: flexor cords on the palmar face, extensor mechanism
  on the back)'
structure: A human finger has its pulling cords on opposite faces of each joint centre,
  held there by pulleys and retinacular bands so the line of action stays close to
  the axis. The printed finger carries three 5 mm U-groove bearings on each side of
  every phalanx, the palmar set arranged as an equilateral triangle and the dorsal
  set the same triangle inverted.
function: Two opposed cords per digit let one motor close the grasp and the other
  open it, so the finger can be stiffened by co-contraction and never has to work
  against a passive elastic return just to open. In the human digit the same arrangement
  gives graded, independent control of flexion and extension across three joints from
  cords that both start at the fingertip.
mechanism: 'Bearing a cord on the far side of a joint centre turns a straight pull
  into a moment, and moving the guide from the palmar to the dorsal side flips the
  sign of that moment, so identical phalanges give flexion and extension. The triangular
  guide spacing sets how the moment arm varies through flexion, and slotted covers
  over each side stop the cord jumping off the bearings at extreme postures. Grouping
  all palmar cords on one spool keeps the synergy: whatever the object, the finger
  conforms instead of being joint-for-joint programmed.'
bio_scale_mm:
- 159.0
- 205.0
print_scale_mm:
- 60.0
- 82.0
fdm_evidence:
- four phalanges per finger (distal, intermediate, proximal plus a fixed metacarpal)
  in PLA on a standard FDM printer, Merritt et al. 2026
other_print_evidence:
- bearing covers with locating pegs in SLA resin because they snapped when FDM-printed,
  Merritt et al. 2026
- five-finger hand with three-DoF fingers printed in PLA, process stated only as 3D
  printing, Saraf & Tabassum 2020
- monolithic soft-printed fingers with membrane-enclosed flexure joints, process not
  stated in the abstract, Mohammadi et al. 2020
- servomotors with pulleys and string driving printed fingers, print process not stated
  in the abstract, Jeethesh Pai et al. 2016
actuation:
- tendon
- servo
- passive
parameters:
- name: phalanges per finger
  min: 3
  max: 4
  unit: count
  note: three moving plus one fixed metacarpal segment tying the finger to the palm
- name: DoFs per finger
  min: 3
  max: 3
  unit: count
  note: MCP, PIP, DIP, gear-engaged aluminium links between segments
- name: routing bearing diameter
  min: 5
  max: 5
  unit: mm
  note: U-groove bearings, three per side per phalanx, M2 x 8 screws
- name: printed finger length
  min: 60
  max: 81.6
  unit: mm
  note: 81.6 mm as built; scale down for a gripper-mounted brick, this is the sweep
    range
- name: power grip force
  min: 21.5
  max: 21.5
  unit: N
  note: cable-driven monolithic soft hand, Mohammadi et al. 2020
- name: finger flexion time
  min: 1.3
  max: 1.3
  unit: s
  note: Mohammadi et al. 2020
- name: grasping cycles before loss of function
  min: 45000
  max: 45000
  unit: cycles
  note: monolithic soft printed fingers, Mohammadi et al. 2020; the durability number
    a cleaning gripper needs
- name: hand mass
  min: 253
  max: 531
  unit: g
  note: 253 g soft cable-driven hand, 261 g PLA servo hand, 531 g linear-actuator
    hand at 471.99 USD
references:
- doi: 10.1109/icra57385.2026.11697200
  arxiv: '2604.00738'
  title: 'SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand
    with Integrated Wrist and Carpal Tunnel'
  year: 2026
  resolved: true
- doi: 10.1371/journal.pone.0232766
  arxiv: null
  title: A practical 3D-printed soft robotic prosthetic hand with multi-articulating
    capabilities
  year: 2020
  resolved: true
- doi: 10.17577/ijertv9is070678
  arxiv: null
  title: A Low Cost Prosthetic Hand using Arduino and Servo Motors
  year: 2020
  resolved: true
- doi: 10.1109/raha.2016.7931904
  arxiv: null
  title: Design and manufacture of 3D printec myoelectric multi-fingered hand for
    prosthetic application
  year: 2016
  resolved: true
tags:
- grasp
- wrap
- stiffen
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps blk_antagonistic_flexor_extensor_tendon, blk_center_of_rotation_tendon_routing_guide,
  blk_finger_flexor_sheath_annular_pulleys, blk_bifurcated_tendon_wrap_cascade and
  blk_human_finger_underactuated_tendon_coupling; kept because it adds printed geometry
  nobody has yet: an equilateral guide triangle on one face and the same triangle
  inverted on the other, three 5 mm U-groove bearings per side per phalanx, with a
  resin cover as the cord-retention feature. Also adds the 45,000-cycle durability
  and 21.5 N numbers for a cable-driven monolithic printed finger, which is the argument
  for tendon drive over linkage drive in a gripper that will be cycled all day. The
  Saraf hand is a weak source (derivative, no measurements) but is the clearest statement
  of the one-servo-three-joint-per-finger budget at 180 x 85 x 50 mm and 261 g. Doubt:
  the printed cord is nylon thread and the source gives no diameter, breakload or
  stretch, so creep and slip are unquantified - measure before templating.'
provenance:
  query: low-cost anthropomorphic hand servo 3D printed
  seed: v046
  source: openalex
  worker: v046
  batch: 2
---

# Opposed bearing-triangle tendon finger

Organism: Homo sapiens (human digit: flexor cords on the palmar face, extensor mechanism on the back).

Structure. A human finger has its pulling cords on opposite faces of each joint centre, held there by pulleys and retinacular bands so the line of action stays close to the axis. The printed finger carries three 5 mm U-groove bearings on each side of every phalanx, the palmar set arranged as an equilateral triangle and the dorsal set the same triangle inverted.

Function. Two opposed cords per digit let one motor close the grasp and the other open it, so the finger can be stiffened by co-contraction and never has to work against a passive elastic return just to open. In the human digit the same arrangement gives graded, independent control of flexion and extension across three joints from cords that both start at the fingertip.

Mechanism. Bearing a cord on the far side of a joint centre turns a straight pull into a moment, and moving the guide from the palmar to the dorsal side flips the sign of that moment, so identical phalanges give flexion and extension. The triangular guide spacing sets how the moment arm varies through flexion, and slotted covers over each side stop the cord jumping off the bearings at extreme postures. Grouping all palmar cords on one spool keeps the synergy: whatever the object, the finger conforms instead of being joint-for-joint programmed.

Scale: organism 159 to 205 mm; proposed brick 60 to 82 mm.

FDM evidence:
- four phalanges per finger (distal, intermediate, proximal plus a fixed metacarpal) in PLA on a standard FDM printer, Merritt et al. 2026

Other print evidence (not FDM):
- bearing covers with locating pegs in SLA resin because they snapped when FDM-printed, Merritt et al. 2026
- five-finger hand with three-DoF fingers printed in PLA, process stated only as 3D printing, Saraf & Tabassum 2020
- monolithic soft-printed fingers with membrane-enclosed flexure joints, process not stated in the abstract, Mohammadi et al. 2020
- servomotors with pulleys and string driving printed fingers, print process not stated in the abstract, Jeethesh Pai et al. 2016

References:
- SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand with Integrated Wrist and Carpal Tunnel (2026), doi:10.1109/icra57385.2026.11697200
- A practical 3D-printed soft robotic prosthetic hand with multi-articulating capabilities (2020), doi:10.1371/journal.pone.0232766
- A Low Cost Prosthetic Hand using Arduino and Servo Motors (2020), doi:10.17577/ijertv9is070678
- Design and manufacture of 3D printec myoelectric multi-fingered hand for prosthetic application (2016), doi:10.1109/raha.2016.7931904

Notes. Overlaps blk_antagonistic_flexor_extensor_tendon, blk_center_of_rotation_tendon_routing_guide, blk_finger_flexor_sheath_annular_pulleys, blk_bifurcated_tendon_wrap_cascade and blk_human_finger_underactuated_tendon_coupling; kept because it adds printed geometry nobody has yet: an equilateral guide triangle on one face and the same triangle inverted on the other, three 5 mm U-groove bearings per side per phalanx, with a resin cover as the cord-retention feature. Also adds the 45,000-cycle durability and 21.5 N numbers for a cable-driven monolithic printed finger, which is the argument for tendon drive over linkage drive in a gripper that will be cycled all day. The Saraf hand is a weak source (derivative, no measurements) but is the clearest statement of the one-servo-three-joint-per-finger budget at 180 x 85 x 50 mm and 261 g. Doubt: the printed cord is nylon thread and the source gives no diameter, breakload or stretch, so creep and slip are unquantified - measure before templating.
