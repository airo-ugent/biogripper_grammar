---
id: blk_link_ratio_tuned_four_bar_contact_force
name: Link-ratio tuned four-bar contact force
organism: Homo sapiens (index finger, three phalanges and three joints, as abstracted
  by the Ottobock hand this design develops)
structure: A three-phalanx finger whose joints are chained by one four-bar mechanism
  sized so that a single input makes all three phalanges press the object at once,
  with the loop dimensions treated as design variables rather than fixed anatomy.
function: 'In the human finger, coupling of MCP, PIP and DIP through tendons and ligaments
  spreads contact pressure along the finger as it wraps, which is what secures a grasp
  against slip. The printed chain plays the same role: how the links are proportioned
  decides how much of the closing force lands on each phalanx.'
mechanism: 'The four-bar makes the finger self-adaptive: where one joint is stopped
  by the object, the loop keeps driving the rest, so the wrap closes onto the contour.
  Link lengths set the mechanical advantage at each joint, so a genetic-algorithm
  search on the derived kinematic equations picks the proportions that maximise grasping
  force. Load-cell measurements of the normal force at each contact point came out
  close to the theoretical values, which is the check a printed template can reuse.'
bio_scale_mm:
- 23.25
- 39.6
print_scale_mm:
- 70.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Three-phalanx underactuated four-bar finger models printed in hard PLA, Mohammed
  2021 (process named only as a 3D printer with PLA printing material)
actuation:
- tendon
- servo
parameters:
- name: phalanges per finger
  min: 3
  max: 3
  unit: count
  note: development of the Ottobock index finger
- name: degrees of freedom per finger
  min: 3
  max: 3
  unit: count
  note: one actuator input still drives three joints through the loop
- name: bars in the adaptivity mechanism
  min: 4
  max: 4
  unit: count
  note: four-bar loop coupling the phalanges
- name: link length ratios (crank, coupler, follower)
  min: null
  max: null
  unit: mm
  note: the genetic algorithm's search variables; the abstract reports no bounds or
    optimum values
- name: phalanx length
  min: 23.25
  max: 39.6
  unit: mm
  note: not in this source; adult human values from Wahit 2020 Table 2 used as the
    scale anchor
- name: contact normal force per phalanx
  min: null
  max: null
  unit: N
  note: measured with a load cell and found close to theory; magnitudes not in the
    abstract
references:
- doi: 10.1088/1757-899x/1094/1/012070
  arxiv: null
  title: Kinematic Analysis of Underactuated Robotic Finger Design
  year: 2021
  resolved: true
- doi: 10.3390/s20154174
  arxiv: null
  title: 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic
    Application
  year: 2020
  resolved: true
tags:
- grasp
- conform
- wrap
confidence: 0.8
status: verified
restricted: false
notes: 'Same mechanism family as blk_single_dof_four_bar_finger_linkage and card ''Double-rocker
  finger phalanx chain''; kept as its own card because its contribution is a design
  rule - proportion the links to distribute normal force across all phalanges - not
  a new geometry, and it is the only seed hit that reports measuring per-phalanx contact
  force. Wahit 2020 is cited only as the source of the human phalanx lengths used
  for bio_scale_mm and print_scale_mm; no full text was supplied for this hit, so
  it is abstract-only and every numeric link ratio and force value is missing. That
  absence is the main risk: a template built from this card would need the optimisation
  re-run, not copied.'
provenance:
  query: four-bar linkage robotic finger 3D printed
  seed: k013
  source: openalex
  worker: k013
  batch: 2
---

# Link-ratio tuned four-bar contact force

Organism: Homo sapiens (index finger, three phalanges and three joints, as abstracted by the Ottobock hand this design develops).

Structure. A three-phalanx finger whose joints are chained by one four-bar mechanism sized so that a single input makes all three phalanges press the object at once, with the loop dimensions treated as design variables rather than fixed anatomy.

Function. In the human finger, coupling of MCP, PIP and DIP through tendons and ligaments spreads contact pressure along the finger as it wraps, which is what secures a grasp against slip. The printed chain plays the same role: how the links are proportioned decides how much of the closing force lands on each phalanx.

Mechanism. The four-bar makes the finger self-adaptive: where one joint is stopped by the object, the loop keeps driving the rest, so the wrap closes onto the contour. Link lengths set the mechanical advantage at each joint, so a genetic-algorithm search on the derived kinematic equations picks the proportions that maximise grasping force. Load-cell measurements of the normal force at each contact point came out close to the theoretical values, which is the check a printed template can reuse.

Scale: organism 23.25 to 39.6 mm; proposed brick 70 to 110 mm.

Other print evidence (not FDM):
- Three-phalanx underactuated four-bar finger models printed in hard PLA, Mohammed 2021 (process named only as a 3D printer with PLA printing material)

References:
- Kinematic Analysis of Underactuated Robotic Finger Design (2021), doi:10.1088/1757-899x/1094/1/012070
- 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic Application (2020), doi:10.3390/s20154174

Notes. Same mechanism family as blk_single_dof_four_bar_finger_linkage and card 'Double-rocker finger phalanx chain'; kept as its own card because its contribution is a design rule - proportion the links to distribute normal force across all phalanges - not a new geometry, and it is the only seed hit that reports measuring per-phalanx contact force. Wahit 2020 is cited only as the source of the human phalanx lengths used for bio_scale_mm and print_scale_mm; no full text was supplied for this hit, so it is abstract-only and every numeric link ratio and force value is missing. That absence is the main risk: a template built from this card would need the optimisation re-run, not copied.
