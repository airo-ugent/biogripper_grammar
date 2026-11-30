---
id: blk_hook_and_loop_strap_joint_for_modules
name: Hook-and-loop strap joint for modules
organism: none (hook-and-loop closure between additively printed shells, segments
  and straps)
structure: A printed shell, housing or segment carrying hook tape on one mating face
  and loop, foam or fabric on the other, closed by a wrap-around strap instead of
  bolts; the same pairing appears as hook-and-loop tape plus foam sheets and cords
  on FDM-printed vertebrae, and as a fastener clamped around an inflated tube to pin
  a bend into it.
function: 'It lets a gripper be reconfigured on the bench: swap a brush tip for a
  wipe tip, change wrist stiffness, add or remove a segment, or re-set where a compliant
  finger bends, with no tools, adhesive or cure time, and re-open it as often as needed.'
mechanism: Hundreds of small hooks each take a tiny share of the load, so capacity
  scales with engaged area and with the wrap tension that presses the faces together,
  rather than with any single part; a pretensioned strap adds friction over its wrap
  arc, so the joint resists peel by shear and peels open only where the operator lifts
  an edge. In the tube case the fastener is the only constraint on the pressurised
  tube, so moving it moves the hinge, which is exactly a re-placeable joint on a printed
  finger.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- wheeled compliant soft-robotic housing printed from TPU filament and coupled to
  other modules with hook-and-loop strips, Midiri 2025
- cervical vertebrae and occiput printed on an FDM machine in PLA filament and made
  dynamic with hook-and-loop fasteners, foam sheets and cords as detachable ligament
  and disc analogues, Ciorciari 2023
other_print_evidence:
- patient-specific wrist splint shell made from polyamide by 3D printing (process
  not stated, probably not filament) and fixed with hook-and-loop straps, Tobler-Ammann
  2023
actuation:
- passive
- pneumatic
parameters:
- name: strap_length_mm
  min: 40
  max: 90
  unit: mm
  note: proposed; enough to wrap the 52-63 mm outer diameter of the library wrist
    bricks and overlap on itself
- name: strap_width_mm
  min: 15
  max: 25
  unit: mm
  note: proposed; tape shear capacity scales with width, no source value
- name: wrap_angle_deg
  min: 180
  max: 360
  unit: deg
  note: from the tube-constraint and splint-closure cases; sets friction hold
- name: joint_stiffness_Nm_per_deg
  min: 0.64
  max: 0.99
  unit: N*m/deg
  note: measured stiffness of the hook-and-loop closed splint, above both plaster
    cast and prefab splint
- name: closure_mass_g
  min: 0
  max: 90
  unit: g
  note: final printed prototype weighed less than 90 g
- name: loop_backing_thickness_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed stand-in for the foam sheets used as the compliant counter-face;
    source gives no thickness
- name: reconfiguration_cycles
  min: null
  max: null
  unit: cycles
  note: no source reports tape wear cycles; the main unmeasured risk
references:
- doi: 10.1115/imece2025-165301
  arxiv: null
  title: A Modular Educational Soft Robot for Integrating Machine Design and Soft
    Robotics in an Undergraduate Mechanical Engineering Curriculum
  year: 2025
  resolved: true
- doi: 10.46743/1540-580x/2023.2373
  arxiv: null
  title: The Use of Dynamic 3D Printed Cervical Spine Models in a Musculoskeletal
    Physical Therapy Course
  year: 2023
  resolved: true
- doi: 10.1055/s-0044-1779053
  arxiv: null
  title: Developing 3D-Printed Wrist Splints for Distal Radius and Scaphoid Fractures
  year: 2023
  resolved: true
- doi: 10.1145/3334480.3382904
  arxiv: null
  title: 'Reflatables: A Tube-based Reconfigurable Fabrication of Inflatable 3D Objects'
  year: 2020
  resolved: true
- doi: 10.67294/9tpmgw86
  arxiv: null
  title: Design and Construction of a Hand Rehabilitation Prototype and Development
    of Web and Mobile Interface Proposals for Rheumatoid Arthritis
  year: 2026
  resolved: true
tags:
- wrap
- lock
- conform
- reach
confidence: 0.7
status: rejected
restricted: false
notes: 'Overlap: this is the interface-family cousin of link_loop (printed TPU flat-belt
  tendon loop) and shares the tool-free swap intent of finger_root (swappable printed
  thumb-angle insert, rotatable thumb with swap-in base); it differs because it closes
  a structural joint over a wrap arc instead of transmitting a tendon pull. All five
  sources use commercial tape, so what is printed in every one of them is the part
  the tape is stuck to, not the hook face: that is why confidence is 0.7 for the brick
  as a printed shell-with-tape interface and much lower for an all-printed hook face.
  Counter-evidence worth flagging: the hand-rehabilitation build replaced 3D-printed
  finger rings with adjustable hook-and-loop fasteners (Vizcaino-Monroy 2026), i.e.
  printed catches lost to commercial tape under repeated donning; expect printed hooks
  to abrade loop fabric and tape glue to fail on TPU. Measured values carried: splint
  stiffness 0.64-0.99 Nm/deg, mass below 90 g, satisfaction 79% across 10 healthy
  volunteers; the educational module reports torque/speed design targets but no joint
  force; the tube paper reports no forces. print_scale_mm 40-90 mm is chosen from
  the library wrist outer diameter 52-63 mm so one strap brick closes over both wrist
  bricks; bio_scale_mm mirrors it because the reported device, not an organism, sets
  the size.'
provenance:
  query: 3D printed hook and loop fastener
  seed: h003
  source: s2
  worker: h003
  batch: 4
---

# Hook-and-loop strap joint for modules

Organism: none (hook-and-loop closure between additively printed shells, segments and straps).

Structure. A printed shell, housing or segment carrying hook tape on one mating face and loop, foam or fabric on the other, closed by a wrap-around strap instead of bolts; the same pairing appears as hook-and-loop tape plus foam sheets and cords on FDM-printed vertebrae, and as a fastener clamped around an inflated tube to pin a bend into it.

Function. It lets a gripper be reconfigured on the bench: swap a brush tip for a wipe tip, change wrist stiffness, add or remove a segment, or re-set where a compliant finger bends, with no tools, adhesive or cure time, and re-open it as often as needed.

Mechanism. Hundreds of small hooks each take a tiny share of the load, so capacity scales with engaged area and with the wrap tension that presses the faces together, rather than with any single part; a pretensioned strap adds friction over its wrap arc, so the joint resists peel by shear and peels open only where the operator lifts an edge. In the tube case the fastener is the only constraint on the pressurised tube, so moving it moves the hinge, which is exactly a re-placeable joint on a printed finger.

Scale: organism 40 to 90 mm; proposed brick 40 to 90 mm.

FDM evidence:
- wheeled compliant soft-robotic housing printed from TPU filament and coupled to other modules with hook-and-loop strips, Midiri 2025
- cervical vertebrae and occiput printed on an FDM machine in PLA filament and made dynamic with hook-and-loop fasteners, foam sheets and cords as detachable ligament and disc analogues, Ciorciari 2023

Other print evidence (not FDM):
- patient-specific wrist splint shell made from polyamide by 3D printing (process not stated, probably not filament) and fixed with hook-and-loop straps, Tobler-Ammann 2023

References:
- A Modular Educational Soft Robot for Integrating Machine Design and Soft Robotics in an Undergraduate Mechanical Engineering Curriculum (2025), doi:10.1115/imece2025-165301
- The Use of Dynamic 3D Printed Cervical Spine Models in a Musculoskeletal Physical Therapy Course (2023), doi:10.46743/1540-580x/2023.2373
- Developing 3D-Printed Wrist Splints for Distal Radius and Scaphoid Fractures (2023), doi:10.1055/s-0044-1779053
- Reflatables: A Tube-based Reconfigurable Fabrication of Inflatable 3D Objects (2020), doi:10.1145/3334480.3382904
- Design and Construction of a Hand Rehabilitation Prototype and Development of Web and Mobile Interface Proposals for Rheumatoid Arthritis (2026), doi:10.67294/9tpmgw86

Notes. Overlap: this is the interface-family cousin of link_loop (printed TPU flat-belt tendon loop) and shares the tool-free swap intent of finger_root (swappable printed thumb-angle insert, rotatable thumb with swap-in base); it differs because it closes a structural joint over a wrap arc instead of transmitting a tendon pull. All five sources use commercial tape, so what is printed in every one of them is the part the tape is stuck to, not the hook face: that is why confidence is 0.7 for the brick as a printed shell-with-tape interface and much lower for an all-printed hook face. Counter-evidence worth flagging: the hand-rehabilitation build replaced 3D-printed finger rings with adjustable hook-and-loop fasteners (Vizcaino-Monroy 2026), i.e. printed catches lost to commercial tape under repeated donning; expect printed hooks to abrade loop fabric and tape glue to fail on TPU. Measured values carried: splint stiffness 0.64-0.99 Nm/deg, mass below 90 g, satisfaction 79% across 10 healthy volunteers; the educational module reports torque/speed design targets but no joint force; the tube paper reports no forces. print_scale_mm 40-90 mm is chosen from the library wrist outer diameter 52-63 mm so one strap brick closes over both wrist bricks; bio_scale_mm mirrors it because the reported device, not an organism, sets the size.
