---
id: blk_teleost_jaw_four_bar_linkage
name: Teleost jaw four-bar linkage
organism: Teleostei (ray-finned fishes, perciform feeding apparatus)
structure: A closed chain of four skeletal elements - quadrate, articular, maxilla
  and premaxilla - joined by rotating articulations and pulled by one elevator muscle,
  so the prey-gripping jaw tips are carried on a fixed geometric path.
function: One input opens and simultaneously protrudes the jaws, extending the reach
  of the grip and expanding the mouth cavity, without a second actuator. In a gripper
  it is how one servo per finger yields pure parallel jaw motion and stable surface
  contact.
mechanism: A single driver link closes a loop, so the output link's pose is determined
  by the four link lengths instead of a second motor; the transmission angle sets
  how much of the input force becomes grip force versus motion at each pose. A four-bar
  held against its stops is kinematically constrained, so the jaws stay parallel as
  the opening changes.
bio_scale_mm:
- 8.0
- 45.0
print_scale_mm:
- 45.0
- 80.0
fdm_evidence:
- Two-finger gripper body with four-bar parallel-motion linkage and V-shaped tips,
  PLA, printed on a desktop filament printer, Habibi 2025
other_print_evidence:
- Custom 3D-printed rack-and-pinion vertical drive in a servo-driven underwater gripper,
  process not stated, Gupta 2025
actuation:
- servo
parameters:
- name: links_per_side
  min: 4
  max: 4
  unit: count
  note: Four-bar linkage giving parallel jaw motion from one servo (Habibi 2025)
- name: maximum_opening
  min: 71.5
  max: 71.5
  unit: mm
  note: Habibi 2025; sized for common cylindrical waste items, i.e. bottles and cups
- name: tip_included_angle
  min: 135
  max: 135
  unit: deg
  note: V-shaped fingertip profile for surface contact on cylinders (Habibi 2025)
- name: design_load
  min: 5.9
  max: 5.9
  unit: N
  note: 0.6 kg FEA load case (Habibi 2025)
- name: safety_factor
  min: 3.5
  max: 3.5
  unit: ratio
  note: Peak von Mises 12.75 MPa against the PLA yield limit (Habibi 2025)
- name: transmission_angle
  min: 40
  max: 140
  unit: deg
  note: 'My proposal, no source number: keep away from the toggle poses so the linkage
    neither binds nor becomes force-reversing'
- name: servo_input_sweep
  min: null
  max: null
  unit: deg
  note: Not reported; the template should sweep the crank length and input range together
references:
- doi: 10.3390/robotics14070087
  arxiv: null
  title: Design and Experimental Validation of a 3D-Printed Two-Finger Gripper with
    a V-Shaped Profile for Lightweight Waste Collection
  year: 2025
  resolved: true
- doi: 10.1145/3787370.3787430
  arxiv: null
  title: Design and Control of a Single-Link Underwater Manipulator with Servo-Driven
    Gripper for Precise Pick-and-Place Operations
  year: 2025
  resolved: true
tags:
- grasp
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: the linkage is a base/jaw element, so it competes with finger_root
  and host_jaw rather than with a segment brick; the 135 deg V tip is also a candidate
  tip for pad_plain / dg2f_tip. Worth keeping because it is the cleanest printed evidence
  in the batch for a PLA gripper body sized by FEA (SF 3.5 at 12.75 MPa, 10 h print,
  USD 20-40 material) and because parallel motion is what the wiping tasks need. Caveats:
  the source''s own limits are that highly deformable thin films and soft bags slip
  out, i.e. a rigid PLA four-bar is a poor medium gripper - relevant since our targets
  include a crumpled cloth and a sponge. A four-bar also reacts side load into the
  servo horn, unlike a bearing joint (see the XM430 40 N radial rating). Teleost linkage
  framing is from my own knowledge; no hit in this seed is a biology paper. Gupta
  2025 is cited only as a second printed servo-to-motion transmission (rack-and-pinion,
  encoder feedback, water-ingress focus), which is weakly related to this card''s
  mechanism claim.'
provenance:
  query: Dynamixel servo gripper design 3D printed
  seed: s163
  source: s2
  worker: s163
  batch: 1
---

# Teleost jaw four-bar linkage

Organism: Teleostei (ray-finned fishes, perciform feeding apparatus).

Structure. A closed chain of four skeletal elements - quadrate, articular, maxilla and premaxilla - joined by rotating articulations and pulled by one elevator muscle, so the prey-gripping jaw tips are carried on a fixed geometric path.

Function. One input opens and simultaneously protrudes the jaws, extending the reach of the grip and expanding the mouth cavity, without a second actuator. In a gripper it is how one servo per finger yields pure parallel jaw motion and stable surface contact.

Mechanism. A single driver link closes a loop, so the output link's pose is determined by the four link lengths instead of a second motor; the transmission angle sets how much of the input force becomes grip force versus motion at each pose. A four-bar held against its stops is kinematically constrained, so the jaws stay parallel as the opening changes.

Scale: organism 8 to 45 mm; proposed brick 45 to 80 mm.

FDM evidence:
- Two-finger gripper body with four-bar parallel-motion linkage and V-shaped tips, PLA, printed on a desktop filament printer, Habibi 2025

Other print evidence (not FDM):
- Custom 3D-printed rack-and-pinion vertical drive in a servo-driven underwater gripper, process not stated, Gupta 2025

References:
- Design and Experimental Validation of a 3D-Printed Two-Finger Gripper with a V-Shaped Profile for Lightweight Waste Collection (2025), doi:10.3390/robotics14070087
- Design and Control of a Single-Link Underwater Manipulator with Servo-Driven Gripper for Precise Pick-and-Place Operations (2025), doi:10.1145/3787370.3787430

Notes. Overlap: the linkage is a base/jaw element, so it competes with finger_root and host_jaw rather than with a segment brick; the 135 deg V tip is also a candidate tip for pad_plain / dg2f_tip. Worth keeping because it is the cleanest printed evidence in the batch for a PLA gripper body sized by FEA (SF 3.5 at 12.75 MPa, 10 h print, USD 20-40 material) and because parallel motion is what the wiping tasks need. Caveats: the source's own limits are that highly deformable thin films and soft bags slip out, i.e. a rigid PLA four-bar is a poor medium gripper - relevant since our targets include a crumpled cloth and a sponge. A four-bar also reacts side load into the servo horn, unlike a bearing joint (see the XM430 40 N radial rating). Teleost linkage framing is from my own knowledge; no hit in this seed is a biology paper. Gupta 2025 is cited only as a second printed servo-to-motion transmission (rack-and-pinion, encoder feedback, water-ingress focus), which is weakly related to this card's mechanism claim.
