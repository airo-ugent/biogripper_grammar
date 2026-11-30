---
id: blk_sprung_bead_chain_that_tendon_jams
name: Sprung bead chain that tendon-jams
organism: Vertebrata spine (abstracted); Walker 2024 reports a robot chain, not an
  organism
structure: A stack of rigid FDM-printed PLA beads, each a circular frame whose base
  has a channel that interlocks with the top of the neighbour, consecutive beads offset
  90 degrees so each pair slides in two orthogonal planes. Two TPU hinges with a sprung
  centre slot into holes in each bead and hold the sliding faces apart, and the tendons
  run down the inside of the stack.
function: The chain bends freely in any direction while still carrying up to a kilogram
  at the tip, and locks into whatever posture it is in the moment all tendons are
  tensioned together. It gets a binary soft-to-stiff switch from cable tension alone,
  with no vacuum, granular bag or external clamp.
mechanism: While free, the sprung hinges keep the bead faces separated, which removes
  shear friction between beads and keeps the pulling force low. Tightening all the
  actuating cables compresses the sprung centres axially, the faces touch and jam,
  and friction across every interface resists relative rotation and sliding; the beads
  contact rather than scrape, so the locked state is set by normal load, not by a
  latch. Releasing the tension re-separates the beads, so the flexible state returns
  passively and the switch is repeatable.
bio_scale_mm:
- 26.0
- 38.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence:
- PLA beads, FDM, 15% infill, 26 mm long by 38 mm wide, 20 beads making a 400 mm chain,
  Walker 2024
- TPU Shore 95A sprung-centre hinges, FDM, 15% infill, 19 mm high, about 1 g each,
  Walker 2024
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: bead_length
  min: 15
  max: 40
  unit: mm
  note: source bead 26 mm, hinge socket to top of circular head
- name: bead_width
  min: 20
  max: 45
  unit: mm
  note: source 38 mm; the radial face that carries the jamming contact
- name: hinge_height
  min: 10
  max: 25
  unit: mm
  note: source 19 mm sprung-centre TPU 95A hinge; sets the free-state face gap
- name: bead_offset_angle
  min: 60
  max: 120
  unit: deg
  note: source uses 90 deg between consecutive beads to get spatial, not planar, mobility
- name: infill
  min: 10
  max: 30
  unit: '%'
  note: 15% used for both beads and hinges to cut mass
- name: tendon_locking_tension
  min: 10
  max: 30
  unit: N
  note: 30 N per tendon applied by the motors in the stiffening tests
- name: beads_per_segment
  min: 4
  max: 20
  unit: count
  note: 20 beads over 400 mm in the built manipulator, two independently driven segments
- name: tip_load_held_stiff
  min: 200
  max: 1000
  unit: g
  note: 500 g vertical and 200 g horizontal shown as examples; up to 1 kg claimed
    in the flexible-state reference
references:
- doi: 10.1109/icra57147.2024.10611527
  arxiv: '2405.01925'
  title: A Modular, Tendon Driven Variable Stiffness Manipulator with Internal Routing
    for Improved Stability and Increased Payload Capacity
  year: 2024
  resolved: true
tags:
- stiffen
- lock
- reach
- grasp
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: same family as jamming_string (blk_beaded_string, ''Beaded-string
  jamming joint''), ''Compliant-bead jamming hinge'', ''Human interphalangeal beaded-string
  joint'', ''Spring-spaced tendon disc stack'' and ''Tendon-driven finger with jamming
  sheath''. What this card adds is printed evidence and dimensions: an FDM PLA bead
  paired with an FDM TPU 95A hinge, i.e. a two-material brick where the spring is
  the printed part, plus the explicit rule that the free state must be frictionless
  (faces held apart) and the stiff state is reached by axial compression of that spring.
  The 90-degree alternating slide channels are the difference from a planar beaded
  string: the lock works out of plane as well. bio_scale_mm is not an organism measurement
  - it is the robot bead envelope (26 mm long x 38 mm wide, Walker 2024); print_scale_mm
  keeps that bead because it already sits in the cobot finger-segment band and printed
  directly. Confidence is high only because the source states FDM, material and infill
  for both parts.'
provenance:
  query: variable stiffness layer friction sliding tendon
  seed: j027
  source: openalex
  worker: j027
  batch: 3
---

# Sprung bead chain that tendon-jams

Organism: Vertebrata spine (abstracted); Walker 2024 reports a robot chain, not an organism.

Structure. A stack of rigid FDM-printed PLA beads, each a circular frame whose base has a channel that interlocks with the top of the neighbour, consecutive beads offset 90 degrees so each pair slides in two orthogonal planes. Two TPU hinges with a sprung centre slot into holes in each bead and hold the sliding faces apart, and the tendons run down the inside of the stack.

Function. The chain bends freely in any direction while still carrying up to a kilogram at the tip, and locks into whatever posture it is in the moment all tendons are tensioned together. It gets a binary soft-to-stiff switch from cable tension alone, with no vacuum, granular bag or external clamp.

Mechanism. While free, the sprung hinges keep the bead faces separated, which removes shear friction between beads and keeps the pulling force low. Tightening all the actuating cables compresses the sprung centres axially, the faces touch and jam, and friction across every interface resists relative rotation and sliding; the beads contact rather than scrape, so the locked state is set by normal load, not by a latch. Releasing the tension re-separates the beads, so the flexible state returns passively and the switch is repeatable.

Scale: organism 26 to 38 mm; proposed brick 20 to 40 mm.

FDM evidence:
- PLA beads, FDM, 15% infill, 26 mm long by 38 mm wide, 20 beads making a 400 mm chain, Walker 2024
- TPU Shore 95A sprung-centre hinges, FDM, 15% infill, 19 mm high, about 1 g each, Walker 2024

References:
- A Modular, Tendon Driven Variable Stiffness Manipulator with Internal Routing for Improved Stability and Increased Payload Capacity (2024), doi:10.1109/icra57147.2024.10611527

Notes. Overlap: same family as jamming_string (blk_beaded_string, 'Beaded-string jamming joint'), 'Compliant-bead jamming hinge', 'Human interphalangeal beaded-string joint', 'Spring-spaced tendon disc stack' and 'Tendon-driven finger with jamming sheath'. What this card adds is printed evidence and dimensions: an FDM PLA bead paired with an FDM TPU 95A hinge, i.e. a two-material brick where the spring is the printed part, plus the explicit rule that the free state must be frictionless (faces held apart) and the stiff state is reached by axial compression of that spring. The 90-degree alternating slide channels are the difference from a planar beaded string: the lock works out of plane as well. bio_scale_mm is not an organism measurement - it is the robot bead envelope (26 mm long x 38 mm wide, Walker 2024); print_scale_mm keeps that bead because it already sits in the cobot finger-segment band and printed directly. Confidence is high only because the source states FDM, material and infill for both parts.
