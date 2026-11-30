---
id: blk_low_vacuum_granular_pocket_pressed_into
name: Low-vacuum granular pocket pressed into contact
organism: None reported (particle jamming of a granule bag; no organism in the source)
structure: A detachable silicone membrane module filled with granules, seated on a
  printed gripper floor that carries the air path, a paper filter that keeps the grains
  out of the pump and a support frame, with two diaphragm pumps and two 2/1 valves
  in the base.
function: A universal gripper that is omnidirectional, tolerant of large position
  and tilt error, survives collision, and doubles as landing gear; it holds 15 N off
  an activation force of only 2.5 N.
mechanism: 'The holding force is the sum of geometric interlocking with the payload,
  suction across the sealed membrane and grain friction, and all three only engage
  once the bag has been pressed onto the object with the activation force. Jamming
  is done by pump-down, and the design deliberately runs on a weak pump, about 28
  kPa differential instead of the 80 kPa-plus of bench systems, so the press and the
  membrane have to carry the shortfall. Two things recovered the lost stiffness: tuning
  the fill ratio, and adding an additive to the silicone mixture, which raised holding
  force by up to 52 percent.'
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence:
- gripper base, gripper-floor and detachable membrane-module hardware printed on an
  FDM printer, filament not stated, Kremer 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
- vacuum
parameters:
- name: activation force
  min: 2.5
  max: 20
  unit: N
  note: 2.5 N in the reported design; the force the host jaw or approach stroke must
    supply
- name: holding force
  min: 15
  max: 15
  unit: N
  note: Kremer 2023 at 2.5 N activation and roughly 28 kPa
- name: vacuum differential
  min: 28
  max: 90
  unit: kPa
  note: lightweight pump pair versus the bench pumps used in earlier jamming grippers
- name: pneumatic power
  min: 7
  max: 14
  unit: W
  note: two 7 W diaphragm pumps, typically under 10 W total, and the valves let the
    state hold unpowered
- name: membrane mixture additive gain
  min: 0
  max: 52
  unit: '%'
  note: increase in holding force from the silicone additive (Kremer 2023)
- name: fill ratio
  min: null
  max: null
  unit: fraction
  note: studied against activation force; values are past the 20k-character text
- name: off-centre tolerance
  min: 0
  max: 60
  unit: '% of pocket radius'
  note: grasping offset up to 60% of the membrane radius without loss, quoted from
    earlier universal-gripper work
references:
- doi: 10.1109/access.2023.3276486
  arxiv: null
  title: 'TRIGGER: A Lightweight Universal Jamming Gripper for Aerial Grasping'
  year: 2023
  resolved: true
- doi: 10.3390/act13090359
  arxiv: null
  title: Soft Robotic Honeycomb-Velcro Jamming Gripper Design
  year: 2024
  resolved: true
- doi: 10.3390/s21093253
  arxiv: null
  title: Comparison of Different Technologies for Soft Robotics Grippers
  year: 2021
  resolved: true
tags:
- grasp
- conform
- lock
- capture
- clean
confidence: 0.6
status: rejected
restricted: false
notes: 'Overlaps ''Soft-particle bed wraps then jams'' and ''Particle-fibre jamming
  self-lock''; its contribution is the force budget for a jammed brick that a gripper
  jaw charges by itself, namely 2.5 N press for 15 N hold at only 28 kPa, which is
  what makes a jamming fingertip realistic on a cobot without a 500 W vacuum pump.
  Chung 2024 is cited because the same press-and-vacuum trick on a fabric-covered
  honeycomb core raises both stiffness and surface friction, the property a wiping
  pad needs, but that mechanism is already covered by the existing bricks ''Honeycomb
  core with jamming fabric plies'' and ''Vacuum-jammed interlocked printed fabric
  palm'', so no card was cut for it. Terrile 2021 is cited as the counterweight: against
  tendon and passive grippers tested in humid and dusty environments, the pneumatic
  and jamming options came out worse for robustness. bio_scale_mm is the source''s
  own assembly footprint (120 mm x 120 mm cargo bay anchor), not an organism measurement;
  the FDM claim is limited to the hardwear, and the granule bag itself is silicone,
  with no stated print or mould process, so it stays out of both evidence lists.'
provenance:
  query: tendon-driven jamming gripper
  seed: j022
  source: openalex
  worker: j022
  batch: 3
---

# Low-vacuum granular pocket pressed into contact

Organism: None reported (particle jamming of a granule bag; no organism in the source).

Structure. A detachable silicone membrane module filled with granules, seated on a printed gripper floor that carries the air path, a paper filter that keeps the grains out of the pump and a support frame, with two diaphragm pumps and two 2/1 valves in the base.

Function. A universal gripper that is omnidirectional, tolerant of large position and tilt error, survives collision, and doubles as landing gear; it holds 15 N off an activation force of only 2.5 N.

Mechanism. The holding force is the sum of geometric interlocking with the payload, suction across the sealed membrane and grain friction, and all three only engage once the bag has been pressed onto the object with the activation force. Jamming is done by pump-down, and the design deliberately runs on a weak pump, about 28 kPa differential instead of the 80 kPa-plus of bench systems, so the press and the membrane have to carry the shortfall. Two things recovered the lost stiffness: tuning the fill ratio, and adding an additive to the silicone mixture, which raised holding force by up to 52 percent.

Scale: organism 60 to 120 mm; proposed brick 60 to 130 mm.

FDM evidence:
- gripper base, gripper-floor and detachable membrane-module hardware printed on an FDM printer, filament not stated, Kremer 2023

References:
- TRIGGER: A Lightweight Universal Jamming Gripper for Aerial Grasping (2023), doi:10.1109/access.2023.3276486
- Soft Robotic Honeycomb-Velcro Jamming Gripper Design (2024), doi:10.3390/act13090359
- Comparison of Different Technologies for Soft Robotics Grippers (2021), doi:10.3390/s21093253

Notes. Overlaps 'Soft-particle bed wraps then jams' and 'Particle-fibre jamming self-lock'; its contribution is the force budget for a jammed brick that a gripper jaw charges by itself, namely 2.5 N press for 15 N hold at only 28 kPa, which is what makes a jamming fingertip realistic on a cobot without a 500 W vacuum pump. Chung 2024 is cited because the same press-and-vacuum trick on a fabric-covered honeycomb core raises both stiffness and surface friction, the property a wiping pad needs, but that mechanism is already covered by the existing bricks 'Honeycomb core with jamming fabric plies' and 'Vacuum-jammed interlocked printed fabric palm', so no card was cut for it. Terrile 2021 is cited as the counterweight: against tendon and passive grippers tested in humid and dusty environments, the pneumatic and jamming options came out worse for robustness. bio_scale_mm is the source's own assembly footprint (120 mm x 120 mm cargo bay anchor), not an organism measurement; the FDM claim is limited to the hardwear, and the granule bag itself is silicone, with no stated print or mould process, so it stays out of both evidence lists.
