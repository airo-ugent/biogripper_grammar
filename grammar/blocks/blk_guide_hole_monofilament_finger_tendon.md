---
id: blk_guide_hole_monofilament_finger_tendon
name: Guide-hole monofilament finger tendon
organism: Homo sapiens (finger flexor sheath with annular pulleys over the phalanges)
structure: A single nylon monofilament line that runs inside the printed phalanges
  out to the fingertip and is knotted there, with guide holes through the finger and
  thumb shaping its path so the line cannot catch on a sharp printed edge.
function: Carries servo pull from the forearm or palm to the tip while keeping the
  finger light, and keeps the line tracking close to the joints so bending is predictable
  instead of bowstringing outward.
mechanism: 'The terminal knot fixes tendon displacement, so each joint bends according
  to how far the line passes from its centre of rotation; the guide holes set that
  offset and remove the sharp edges that fray monofilament. Because the same line
  is stiff in pull but slack in push, impacts on the back of the finger cannot damage
  the transmission, and the actuators can sit remotely in the palm or forearm to lighten
  the digits, which is why nylon thread in a printed sheath is the default low-cost
  transmission. Its limits are friction and underactuation: the authors name the friction
  coefficient of the contact surfaces, underactuation constraints and poor thumb opposition
  as the reasons these hands lose grasp stability.'
bio_scale_mm:
- 70.0
- 110.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- IMMA / Limbitless / Dextrus v2.0 / InMoov phalanges with 0.8 mm knotted nylon monofilament
  tendons, FDM on a Colido X3045 in PLA, PLA-Soft, NinjaFlex and Filaflex at 25-40
  per cent infill, Llop-Harillo 2020
- finger and thumb bodies with internal tendon guide holes, PLA, Desai 2022
other_print_evidence:
- 3D-printed phalanges with SG90-driven tendon system, process unstated, Kanani 2026
- 3D-printed prosthesis structures with tendon/servo actuation, process unstated,
  Cid 2025
actuation:
- servo
- tendon
parameters:
- name: tendon diameter
  min: 0.8
  max: 0.8
  unit: mm
  note: same fishing line used for every finger of all four hands
- name: tendon ultimate tensile strength
  min: 220.5
  max: 220.5
  unit: N
  note: far above the ~1 N working load of tendon fingers, so the print and the knot
    fail first
- name: tendon termination
  min: 1
  max: 1
  unit: count
  note: knotted at the distal end of the finger, per Llop-Harillo 2020
- name: joints per finger
  min: 3
  max: 4
  unit: count
  note: DIP, PIP, MCP; InMoov adds a CMC at ring and little fingers
- name: structural print infill
  min: 25
  max: 40
  unit: '%'
  note: PLA 25-30 per cent, NinjaFlex joints 25-40 per cent, Filaflex pads 20-30 per
    cent
- name: hand length served
  min: 184
  max: 200
  unit: mm
  note: anthropomorphic scale of the printed hands carrying the tendon path
- name: material cost per hand
  min: 6
  max: 11
  unit: USD
  note: printed-material cost only, Llop-Harillo 2020
- name: print time per hand
  min: 16
  max: 45
  unit: h
  note: Colido X3045, Llop-Harillo 2020
references:
- doi: 10.3389/fnbot.2020.00057
  arxiv: null
  title: Grasping Ability and Motion Synergies in Affordable Tendon-Driven Prosthetic
    Hands Controlled by Able-Bodied Subjects
  year: 2020
  resolved: true
- doi: 10.22214/ijraset.2022.40870
  arxiv: null
  title: Low Cost Design of 3D Printed Prosthetic Hand with IR Sensor
  year: 2022
  resolved: true
- doi: 10.69968/ijisem.2026v5i2260-268
  arxiv: null
  title: Design and Development of a 3D-Printed Gesture Controlled Robotic Hand Using
    EMG Signals
  year: 2026
  resolved: true
- doi: 10.1109/chilecon66915.2025.11476516
  arxiv: null
  title: 'Inexpensive Robotic Hand Prosthesis Controlled by EMG Signals: Design, Implementation
    and Functional Validation'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- reach
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: the mechanism itself is already in the library as ''Annular pulley
  tendon trochlea'', ''Center-of-rotation tendon routing guide'', ''Tendon routed
  through joint centres'' and the routing brick route (family tendon); this card is
  kept because it supplies the printed-evidence parameter set those cards lack (line
  gauge and strength, knot termination, infill, mass, cost, print time). Neither source
  gives a guide-hole diameter or the hole offset from the joint centre, so those must
  be drawn from the tendon line gauge with clearance, and that is the main open parameter
  for a template. bio_scale_mm is the digit carrying the sheath (estimated; the sources
  report hand length 184-200 mm, not finger length); print_scale_mm 40-90 mm is one
  printed finger brick.'
provenance:
  query: InMoov hand MG996R servo tendon printed
  seed: v024
  source: s2
  worker: v024
  batch: 2
---

# Guide-hole monofilament finger tendon

Organism: Homo sapiens (finger flexor sheath with annular pulleys over the phalanges).

Structure. A single nylon monofilament line that runs inside the printed phalanges out to the fingertip and is knotted there, with guide holes through the finger and thumb shaping its path so the line cannot catch on a sharp printed edge.

Function. Carries servo pull from the forearm or palm to the tip while keeping the finger light, and keeps the line tracking close to the joints so bending is predictable instead of bowstringing outward.

Mechanism. The terminal knot fixes tendon displacement, so each joint bends according to how far the line passes from its centre of rotation; the guide holes set that offset and remove the sharp edges that fray monofilament. Because the same line is stiff in pull but slack in push, impacts on the back of the finger cannot damage the transmission, and the actuators can sit remotely in the palm or forearm to lighten the digits, which is why nylon thread in a printed sheath is the default low-cost transmission. Its limits are friction and underactuation: the authors name the friction coefficient of the contact surfaces, underactuation constraints and poor thumb opposition as the reasons these hands lose grasp stability.

Scale: organism 70 to 110 mm; proposed brick 40 to 90 mm.

FDM evidence:
- IMMA / Limbitless / Dextrus v2.0 / InMoov phalanges with 0.8 mm knotted nylon monofilament tendons, FDM on a Colido X3045 in PLA, PLA-Soft, NinjaFlex and Filaflex at 25-40 per cent infill, Llop-Harillo 2020
- finger and thumb bodies with internal tendon guide holes, PLA, Desai 2022

Other print evidence (not FDM):
- 3D-printed phalanges with SG90-driven tendon system, process unstated, Kanani 2026
- 3D-printed prosthesis structures with tendon/servo actuation, process unstated, Cid 2025

References:
- Grasping Ability and Motion Synergies in Affordable Tendon-Driven Prosthetic Hands Controlled by Able-Bodied Subjects (2020), doi:10.3389/fnbot.2020.00057
- Low Cost Design of 3D Printed Prosthetic Hand with IR Sensor (2022), doi:10.22214/ijraset.2022.40870
- Design and Development of a 3D-Printed Gesture Controlled Robotic Hand Using EMG Signals (2026), doi:10.69968/ijisem.2026v5i2260-268
- Inexpensive Robotic Hand Prosthesis Controlled by EMG Signals: Design, Implementation and Functional Validation (2025), doi:10.1109/chilecon66915.2025.11476516

Notes. Overlap: the mechanism itself is already in the library as 'Annular pulley tendon trochlea', 'Center-of-rotation tendon routing guide', 'Tendon routed through joint centres' and the routing brick route (family tendon); this card is kept because it supplies the printed-evidence parameter set those cards lack (line gauge and strength, knot termination, infill, mass, cost, print time). Neither source gives a guide-hole diameter or the hole offset from the joint centre, so those must be drawn from the tendon line gauge with clearance, and that is the main open parameter for a template. bio_scale_mm is the digit carrying the sheath (estimated; the sources report hand length 184-200 mm, not finger length); print_scale_mm 40-90 mm is one printed finger brick.
