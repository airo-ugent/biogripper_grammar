---
id: blk_bolted_cable_guide_nodes_on_tendon
name: Bolted cable-guide nodes on tendon finger
organism: Homo sapiens (thumb opposition against a cable-driven finger chain; abstraction
  of the human digit)
structure: Two compliant fingers, each four printed segments joined by hinge regions
  of reduced wall thickness, the phalanges getting progressively smaller toward the
  tip. Rather than burying the cord in an internal channel, seven separate guide pieces
  are screwed onto the outside of each segment and a last guide at the fingertip fixes
  the cord path; opposite them sits a rigid monolithic thumb carrying a bar-type load
  cell.
function: The tapered chain wraps irregular objects and still generates enough restoring
  force to release cleanly, while concentrating all cyclic strain in the thin hinges
  so the rest of the body does not fatigue. The rigid thumb gives a stable, repeatable
  surface for the force read that the controller thresholds to stop the motor, and
  the exposed guides can be swapped without reprinting the finger.
mechanism: Cord traction loads the thin hinge regions so bending localises there;
  the decreasing segment size lowers the bending resistance of the distal links, so
  the chain curls smoothly instead of catching at the tip. Compliance and sensing
  are decoupled - the soft fingers absorb shock, the stiff element takes the load
  cell - which is what makes a simple threshold or PID force loop enough in place
  of variable structural stiffness.
bio_scale_mm:
- 70.0
- 110.0
print_scale_mm:
- 80.0
- 140.0
fdm_evidence:
- Nylon cord on externally mounted cable guides printed in PLA, gripper components
  consumer 3D-printed, Al-Hadithi 2026
- Rigid mechanical parts in PLA with flexible TPU membranes that distribute contact
  pressure onto resistive force sensors, three-finger adaptive gripper, Yumbla 2025
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: segments per compliant finger
  min: 4
  max: 4
  unit: count
  note: four sequential printed segments per finger
- name: external guide pieces per segment
  min: 7
  max: 7
  unit: count
  note: seven independent guiding elements mounted externally, each screwed on and
    individually replaceable
- name: hinge wall thickness
  min: null
  max: null
  unit: mm
  note: reduced-thickness hinge regions set joint compliance; the number is in Table
    1, past the 20k-character extract
- name: distal taper ratio of the phalanges
  min: null
  max: null
  unit: null
  note: phalanges decrease in size toward the fingertip to cut distal bending resistance
- name: cord path anchor at the fingertip
  min: 1
  max: 1
  unit: count
  note: a final guide locks the cable path so the stroke stays repeatable
- name: guide material
  min: null
  max: null
  unit: null
  note: PLA guides against a nylon cord, chosen for wear resistance at the low actuation
    loads reported
references:
- doi: 10.3390/electronics15040848
  arxiv: null
  title: Design and Experimental Validation of a 3D-Printed Hybrid Soft Robotic Gripper
    for Delicate Object Manipulation
  year: 2026
  resolved: true
- doi: 10.3390/biomimetics10010026
  arxiv: null
  title: An Open-Source 3D Printed Three-Fingered Robotic Gripper for Adaptable and
    Effective Grasping
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- clean
confidence: 0.85
status: merged
restricted: false
notes: 'Overlaps the route family (blk_annular_ligament_tendon_guides, blk_cable_wraps_over_phalangeal_pulley,
  blk_guide_hole_monofilament_finger_tendon) and blk_monolithic_tpu_tendon_finger.
  The distinct content is serviceability: routing points are separate screwed-on printed
  parts, so a worn guide does not scrap the finger - relevant for a gripper that will
  chew through cord guides while wiping. Yumbla 2025 is abstract-only and is carried
  here for its PLA-plus-TPU filament evidence and the printed TPU membrane spreading
  pressure onto a force sensor, which also speaks to blk_mammalian_fingertip_digital_pulp
  and the pad_plain family. Neither print scale nor bio scale is reported by these
  sources; both are proposals for a cobot fingertip and finger.'
provenance:
  query: multistable 3D printed mechanism gripper tendon
  seed: j036
  source: s2
  worker: j036
  batch: 3
---

# Bolted cable-guide nodes on tendon finger

Organism: Homo sapiens (thumb opposition against a cable-driven finger chain; abstraction of the human digit).

Structure. Two compliant fingers, each four printed segments joined by hinge regions of reduced wall thickness, the phalanges getting progressively smaller toward the tip. Rather than burying the cord in an internal channel, seven separate guide pieces are screwed onto the outside of each segment and a last guide at the fingertip fixes the cord path; opposite them sits a rigid monolithic thumb carrying a bar-type load cell.

Function. The tapered chain wraps irregular objects and still generates enough restoring force to release cleanly, while concentrating all cyclic strain in the thin hinges so the rest of the body does not fatigue. The rigid thumb gives a stable, repeatable surface for the force read that the controller thresholds to stop the motor, and the exposed guides can be swapped without reprinting the finger.

Mechanism. Cord traction loads the thin hinge regions so bending localises there; the decreasing segment size lowers the bending resistance of the distal links, so the chain curls smoothly instead of catching at the tip. Compliance and sensing are decoupled - the soft fingers absorb shock, the stiff element takes the load cell - which is what makes a simple threshold or PID force loop enough in place of variable structural stiffness.

Scale: organism 70 to 110 mm; proposed brick 80 to 140 mm.

FDM evidence:
- Nylon cord on externally mounted cable guides printed in PLA, gripper components consumer 3D-printed, Al-Hadithi 2026
- Rigid mechanical parts in PLA with flexible TPU membranes that distribute contact pressure onto resistive force sensors, three-finger adaptive gripper, Yumbla 2025

References:
- Design and Experimental Validation of a 3D-Printed Hybrid Soft Robotic Gripper for Delicate Object Manipulation (2026), doi:10.3390/electronics15040848
- An Open-Source 3D Printed Three-Fingered Robotic Gripper for Adaptable and Effective Grasping (2025), doi:10.3390/biomimetics10010026

Notes. Overlaps the route family (blk_annular_ligament_tendon_guides, blk_cable_wraps_over_phalangeal_pulley, blk_guide_hole_monofilament_finger_tendon) and blk_monolithic_tpu_tendon_finger. The distinct content is serviceability: routing points are separate screwed-on printed parts, so a worn guide does not scrap the finger - relevant for a gripper that will chew through cord guides while wiping. Yumbla 2025 is abstract-only and is carried here for its PLA-plus-TPU filament evidence and the printed TPU membrane spreading pressure onto a force sensor, which also speaks to blk_mammalian_fingertip_digital_pulp and the pad_plain family. Neither print scale nor bio scale is reported by these sources; both are proposals for a cobot fingertip and finger.
