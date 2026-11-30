---
id: blk_bearing_routing_point_for_tendon
name: Bearing routing point for tendon efficiency
organism: None reported in source (tendon routing over a two-phalanx gripper finger)
structure: Each two-DoF finger carries joint pulleys plus a few fixed routing points
  on the base, proximal and distal links, over which a braided polyethylene tendon
  is guided so it stays wrapped through the whole stroke.
function: Keeps tension mapped to a known joint torque at every angle, which is the
  precondition for co-contraction stiffness control, and wastes as little of the servo
  pull as possible on the way there.
mechanism: A bare guide slips, so its efficiency is the capstan term exp(minus mu
  theta) in the wrap angle; a bushing- or bearing-supported guide rolls instead and
  its loss is set by the ratio of pulley radius to the bearing friction radius, which
  is why the radius of a routing point is a design variable and not a detail. Feldbrugge
  2024 optimised the point locations for a real gripper and halved the loss of the
  worst tendon, mean efficiency from about 0.63 to about 0.83, and showed the routing
  points alone caused 50 to 90 percent of the friction. A routing point on the terminal
  link slides against nothing, so it costs nothing directly and only matters through
  the wrap angle it sets on the preceding pulley.
bio_scale_mm:
- 1.5
- 40.0
print_scale_mm:
- 10.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: routing point radius
  min: 0
  max: 1.5
  unit: mm
  note: the paper evaluates 0 mm and 1.5 mm and shows the difference in efficiency
    is significant, so this must be a swept parameter
- name: wrap angle limit
  min: 0
  max: 3.14
  unit: rad
  note: capped at pi so the tendon never wraps fully round a pulley and interferes
    with its neighbours
- name: sliding coefficient, braided tendon on steel dowel
  min: 0.15
  max: 0.25
  unit: '-'
  note: 0.2 used in the model
- name: bushing coefficient at a rolling guide
  min: 0.05
  max: 0.1
  unit: '-'
  note: 0.08 for a polymer bushing under load
- name: force transmission efficiency, worst tendon
  min: 0.61
  max: 0.86
  unit: '-'
  note: baseline 0.61-0.65 to optimised 0.79-0.86; best tendon reaches 0.94
- name: share of loss from routing points
  min: 50
  max: 90
  unit: '%'
  note: guides dominate the total friction in both baseline and optimised layouts
- name: tendons per two-DoF finger
  min: 2
  max: 3
  unit: cables
  note: three in the optimised design; compliant tendons let the two joint equilibria
    be controlled with coupled stiffness
references:
- doi: 10.1109/humanoids58906.2024.10769817
  arxiv: null
  title: Tendon Routing Optimisation of a Tendon-Driven Gripper to Maximise Force
    Transmission Efficiency
  year: 2024
  resolved: true
- doi: 10.1109/case56687.2023.10260297
  arxiv: null
  title: An Underactuated Tendon-Driven Gripper with Variable Stiffness for Deformable
    Agri-Food Objects
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- stiffen
confidence: 0.85
status: verified
restricted: false
notes: 'Overlaps the biology-side routing bricks ''Annular pulley tendon trochlea''
  and ''Finger flexor sheath annular pulleys'' and the engineered ''Center-of-rotation
  tendon routing guide'', ''Braked mid-path tendon pulley'', ''Cable wraps over phalangeal
  pulley bosses'' and ''Tendon routed through joint centres''. What it adds is accounting,
  not another guide shape: which guide geometry costs how much, the fact that a terminal
  routing point is free, and the number to print against (radius 1.5 mm, wrap under
  pi, printed bushing instead of a bare bore). This is the cheapest stiffness-switching
  win in the seed and it is pure printed geometry, so confidence is high; no source
  in the pair states a print process, so both evidence lists are empty. Bluiminck
  2023 is the parent gripper of the optimised routing and is the closest published
  task to ours, deformable food with independently regulated grasp force and joint
  stiffness. bio_scale_mm is the printed feature to sweep (1.5 mm guide radius) up
  to the phalanx it rides on, not an organism measurement.'
provenance:
  query: tendon-driven jamming gripper
  seed: j022
  source: openalex
  worker: j022
  batch: 3
---

# Bearing routing point for tendon efficiency

Organism: None reported in source (tendon routing over a two-phalanx gripper finger).

Structure. Each two-DoF finger carries joint pulleys plus a few fixed routing points on the base, proximal and distal links, over which a braided polyethylene tendon is guided so it stays wrapped through the whole stroke.

Function. Keeps tension mapped to a known joint torque at every angle, which is the precondition for co-contraction stiffness control, and wastes as little of the servo pull as possible on the way there.

Mechanism. A bare guide slips, so its efficiency is the capstan term exp(minus mu theta) in the wrap angle; a bushing- or bearing-supported guide rolls instead and its loss is set by the ratio of pulley radius to the bearing friction radius, which is why the radius of a routing point is a design variable and not a detail. Feldbrugge 2024 optimised the point locations for a real gripper and halved the loss of the worst tendon, mean efficiency from about 0.63 to about 0.83, and showed the routing points alone caused 50 to 90 percent of the friction. A routing point on the terminal link slides against nothing, so it costs nothing directly and only matters through the wrap angle it sets on the preceding pulley.

Scale: organism 1.5 to 40 mm; proposed brick 10 to 90 mm.

References:
- Tendon Routing Optimisation of a Tendon-Driven Gripper to Maximise Force Transmission Efficiency (2024), doi:10.1109/humanoids58906.2024.10769817
- An Underactuated Tendon-Driven Gripper with Variable Stiffness for Deformable Agri-Food Objects (2023), doi:10.1109/case56687.2023.10260297

Notes. Overlaps the biology-side routing bricks 'Annular pulley tendon trochlea' and 'Finger flexor sheath annular pulleys' and the engineered 'Center-of-rotation tendon routing guide', 'Braked mid-path tendon pulley', 'Cable wraps over phalangeal pulley bosses' and 'Tendon routed through joint centres'. What it adds is accounting, not another guide shape: which guide geometry costs how much, the fact that a terminal routing point is free, and the number to print against (radius 1.5 mm, wrap under pi, printed bushing instead of a bare bore). This is the cheapest stiffness-switching win in the seed and it is pure printed geometry, so confidence is high; no source in the pair states a print process, so both evidence lists are empty. Bluiminck 2023 is the parent gripper of the optimised routing and is the closest published task to ours, deformable food with independently regulated grasp force and joint stiffness. bio_scale_mm is the printed feature to sweep (1.5 mm guide radius) up to the phalanx it rides on, not an organism measurement.
