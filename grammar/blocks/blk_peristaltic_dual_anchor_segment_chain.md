---
id: blk_peristaltic_dual_anchor_segment_chain
name: Peristaltic dual-anchor segment chain
organism: Annelida (earthworms and polychaetes; Lumbricus terrestris, Thoracophelia
  mucronata)
structure: A chain of fluid-tight body segments, each ringed by circular and longitudinal
  muscle and sealed from its neighbours by internal septa, with stiff chaetae that
  can be pressed out through the wall. In the sand burrower a separately closable
  head chamber and a pair of protrusible lateral ridges behind the tenth segment act
  as two extra bulging zones.
function: 'It drives the animal through packed sand and soil without excavating a
  hole: anchored segments hold while the rest of the body is dragged forward. It also
  compacts and closes the burrow behind it, which keeps a loose granular path from
  collapsing onto the animal.'
mechanism: 'A constrictive wave travels along the chain so adjacent segments sit in
  opposite phases: a constricted segment lengthens, narrows and slides forward while
  an expanded neighbour stays put and presses normally on the wall. Only the bulged
  rings carry load, so most of the surface is in low-friction sliding contact, which
  is what keeps dilatant sand from jamming; the worm still slipped badly in loose
  low-density sand, showing that the scheme needs two anchor zones (anterior and posterior)
  that alternate rather than one. In a printed probe the same gait becomes an anchor
  pair that grips a bore or a gap, advances the front anchor, and releases the rear
  one.'
bio_scale_mm:
- 2.0
- 30.0
print_scale_mm:
- 25.0
- 150.0
fdm_evidence:
- monolithic segment-to-segment flexure joints for a confined-space tendon-driven
  arm, TPU filament printed by FDM, Kulasekera 2025
- monolithic underactuated tendon-driven actuator with elastic TPU passive return,
  TPU printed by FDM, Yang 2026
other_print_evidence:
- modular peristaltic bellows chain with passive ventral bristles and retractable
  setae, driven by integrated pneumatic logic gates, 3D-printed, process unstated,
  Das 2026
- worm-like bellows body traversing a four-inch corrugated pipe, TPU, process unstated,
  Luedtke 2025
- extending soft actuator sleeved in a bristled crawling skin, multi-material fabrication,
  process unstated, Tirado 2024
actuation:
- tendon
- passive
- pneumatic
parameters:
- name: modules in chain
  min: 3
  max: 6
  unit: count
  note: 3 and 4 module chains worked in the printed peristaltic robot (Das 2026);
    a 4th module driven outside the feedback loop also worked
- name: axial stroke per module
  min: 15
  max: 45
  unit: '% of module length'
  note: 15/30/45% tested on a bristled skin crawler; speed rose 0.5 to 0.9 then only
    1 mm/s, and 45% hurt durability (Tirado 2024)
- name: module pitch
  min: 20
  max: 40
  unit: mm
  note: proposed for a gripper-mounted probe; no source gives module size
- name: radial expansion ratio
  min: 1.1
  max: 1.4
  unit: bulged/thin diameter
  note: proposed; the sources report that segments alternate thin and expanded but
    never the ratio
- name: anchor band spacing
  min: 10
  max: 30
  unit: mm
  note: should be an integer multiple of the target's ridge or gap pitch, the trick
    that let the corrugated-pipe robot step a whole number of ridges per cycle and
    self-localise (Luedtke 2025)
- name: setae protrusion
  min: 1
  max: 4
  unit: mm
  note: proposed coarse FDM analogue of chaetae
- name: tendon bore
  min: 3
  max: 8
  unit: mm
  note: proposed; two antagonistic tendons routed through every module
- name: wave frequency
  min: 0.17
  max: 0.23
  unit: Hz
  note: ring-oscillator rates of the printed chain (Das 2026); only relevant if a
    pneumatic variant is kept
references:
- doi: 10.1242/jeb.167759
  arxiv: null
  title: Kinematics of burrowing by peristalsis in granular sands
  year: 2018
  resolved: true
- doi: 10.1242/jeb.203.18.2757
  arxiv: null
  title: Ontogenetic Scaling of Burrowing Forces in the Earthworm Lumbricus Terrestris
  year: 2000
  resolved: true
- doi: 10.1038/s44182-026-00100-4
  arxiv: null
  title: Locomotion analysis of a 3D printed electronics-free peristaltic soft robot
  year: 2026
  resolved: true
- doi: 10.1109/tmech.2025.3569475
  arxiv: null
  title: A 3D-Printed Worm-Like Robot for Corrugated Pipes Using Anisotropic Fins
  year: 2025
  resolved: true
- doi: 10.1109/mercon67903.2025.11217085
  arxiv: null
  title: Monolithic TPU Flexure Joints for Confined-Space Tendon-Driven Robotic Arms
  year: 2025
  resolved: true
- doi: 10.1109/robosoft67810.2026.11522943
  arxiv: null
  title: Design of a 3D-Printed Monolithic Underactuated Tendon-Driven Actuator (MUTA)
    for Biomimetic Finger Motion
  year: 2026
  resolved: true
- doi: 10.1002/advs.202400012
  arxiv: null
  title: Earthworm-Inspired Soft Skin Crawling Robot
  year: 2024
  resolved: true
- doi: 10.54612/a.5fhh1r6sg4
  arxiv: null
  title: Effects of soil compaction on burrowing and energy costs of different earthworm
    species
  year: 2023
  resolved: true
tags:
- reach
- lock
- conform
confidence: 0.62
status: verified
restricted: false
notes: 'Not in the existing library: the closest bricks are jamming_string/blk_beaded_string
  (a chain that stiffens as a whole, no alternating anchors and no gait) and blk_snake_scale
  (directional friction from fixed scale geometry, not from a normal force that is
  switched on and off). This card''s new content is the two-anchor alternation and
  the measured substrate window, plus the printed bellows and flexure precedents.
  Print scale chosen as 4-6 modules at 20-30 mm pitch so a chain fits a 150 mm print
  and reaches past a gripper pad. Two doubts the curator should weigh: (1) the biological
  gait is hydraulic, and the fluid-free version needs the local bulge of card 5 or
  card 3 to work, so this card is a gait and layout brick rather than a stand-alone
  mechanism; (2) every printed predecessor I read is pneumatic, so all three of them
  sit outside promotion criterion 2 and only the FDM flexure and actuator papers (Kulasekera
  2025, Yang 2026) are in-process evidence, and they printed joints, not peristalsis.
  Useful design numbers harvested from Das 2026: retrograde waves beat direct waves
  consistently, and the test media measured µ 0.48-0.52 (foam) against µ 1.00-1.02
  (textile), which is the friction band a gap-cleaning probe should be designed around.
  bio_scale_mm is derived from Quillin''s 0.012-8.9 g body masses, not reported.'
provenance:
  query: earthworm burrowing peristalsis
  seed: s137
  source: crossref
  worker: s137
  batch: 1
---

# Peristaltic dual-anchor segment chain

Organism: Annelida (earthworms and polychaetes; Lumbricus terrestris, Thoracophelia mucronata).

Structure. A chain of fluid-tight body segments, each ringed by circular and longitudinal muscle and sealed from its neighbours by internal septa, with stiff chaetae that can be pressed out through the wall. In the sand burrower a separately closable head chamber and a pair of protrusible lateral ridges behind the tenth segment act as two extra bulging zones.

Function. It drives the animal through packed sand and soil without excavating a hole: anchored segments hold while the rest of the body is dragged forward. It also compacts and closes the burrow behind it, which keeps a loose granular path from collapsing onto the animal.

Mechanism. A constrictive wave travels along the chain so adjacent segments sit in opposite phases: a constricted segment lengthens, narrows and slides forward while an expanded neighbour stays put and presses normally on the wall. Only the bulged rings carry load, so most of the surface is in low-friction sliding contact, which is what keeps dilatant sand from jamming; the worm still slipped badly in loose low-density sand, showing that the scheme needs two anchor zones (anterior and posterior) that alternate rather than one. In a printed probe the same gait becomes an anchor pair that grips a bore or a gap, advances the front anchor, and releases the rear one.

Scale: organism 2 to 30 mm; proposed brick 25 to 150 mm.

FDM evidence:
- monolithic segment-to-segment flexure joints for a confined-space tendon-driven arm, TPU filament printed by FDM, Kulasekera 2025
- monolithic underactuated tendon-driven actuator with elastic TPU passive return, TPU printed by FDM, Yang 2026

Other print evidence (not FDM):
- modular peristaltic bellows chain with passive ventral bristles and retractable setae, driven by integrated pneumatic logic gates, 3D-printed, process unstated, Das 2026
- worm-like bellows body traversing a four-inch corrugated pipe, TPU, process unstated, Luedtke 2025
- extending soft actuator sleeved in a bristled crawling skin, multi-material fabrication, process unstated, Tirado 2024

References:
- Kinematics of burrowing by peristalsis in granular sands (2018), doi:10.1242/jeb.167759
- Ontogenetic Scaling of Burrowing Forces in the Earthworm Lumbricus Terrestris (2000), doi:10.1242/jeb.203.18.2757
- Locomotion analysis of a 3D printed electronics-free peristaltic soft robot (2026), doi:10.1038/s44182-026-00100-4
- A 3D-Printed Worm-Like Robot for Corrugated Pipes Using Anisotropic Fins (2025), doi:10.1109/tmech.2025.3569475
- Monolithic TPU Flexure Joints for Confined-Space Tendon-Driven Robotic Arms (2025), doi:10.1109/mercon67903.2025.11217085
- Design of a 3D-Printed Monolithic Underactuated Tendon-Driven Actuator (MUTA) for Biomimetic Finger Motion (2026), doi:10.1109/robosoft67810.2026.11522943
- Earthworm-Inspired Soft Skin Crawling Robot (2024), doi:10.1002/advs.202400012
- Effects of soil compaction on burrowing and energy costs of different earthworm species (2023), doi:10.54612/a.5fhh1r6sg4

Notes. Not in the existing library: the closest bricks are jamming_string/blk_beaded_string (a chain that stiffens as a whole, no alternating anchors and no gait) and blk_snake_scale (directional friction from fixed scale geometry, not from a normal force that is switched on and off). This card's new content is the two-anchor alternation and the measured substrate window, plus the printed bellows and flexure precedents. Print scale chosen as 4-6 modules at 20-30 mm pitch so a chain fits a 150 mm print and reaches past a gripper pad. Two doubts the curator should weigh: (1) the biological gait is hydraulic, and the fluid-free version needs the local bulge of card 5 or card 3 to work, so this card is a gait and layout brick rather than a stand-alone mechanism; (2) every printed predecessor I read is pneumatic, so all three of them sit outside promotion criterion 2 and only the FDM flexure and actuator papers (Kulasekera 2025, Yang 2026) are in-process evidence, and they printed joints, not peristalsis. Useful design numbers harvested from Das 2026: retrograde waves beat direct waves consistently, and the test media measured µ 0.48-0.52 (foam) against µ 1.00-1.02 (textile), which is the friction band a gap-cleaning probe should be designed around. bio_scale_mm is derived from Quillin's 0.012-8.9 g body masses, not reported.
