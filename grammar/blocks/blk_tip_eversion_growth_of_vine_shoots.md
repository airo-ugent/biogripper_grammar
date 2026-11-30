---
id: blk_tip_eversion_growth_of_vine_shoots
name: Tip eversion growth of vine shoots
organism: Climbing seed-plant shoot tips (vine stems, coleoptiles)
structure: A sleeve of thin inextensible film stored folded inward inside a closed
  tube, so the material that becomes the next length of body rides inside the already-deployed
  wall. The only free edge is the sealed tip, where the fold peels outward.
function: Advances a shoot or probe into a narrow, cluttered channel without dragging
  the deployed body along the walls, so insertion effort does not grow with how far
  it has reached. It also lets the tip pass a passage smaller than the body it leaves
  behind.
mechanism: Internal pressure loads the closed tip and the sleeve everts over its own
  rim, transferring wall material from the inner tail into the outer skin only at
  the tip. Nothing slides against the environment, so wall friction does not accumulate
  with depth, and the body can be retracted by reversing the flow. The everted wall
  doubles as an inflated beam, so the same pressure sets its bending stiffness.
bio_scale_mm:
- 20.0
- 130.0
print_scale_mm:
- 20.0
- 90.0
fdm_evidence: []
other_print_evidence:
- 3D printed pneumatic actuators used as an internal tip steering device in a vine
  robot (Auf der Maur et al. 2022, cited as such in Kuebler et al. 2023 sec. 2.1);
  filament vs resin process not stated
actuation:
- pneumatic
- hydraulic
parameters:
- name: everted body diameter
  min: 32
  max: 129
  unit: mm
  note: inflated diameters tested in McFarland 2025; the 32 mm robot collapsed under
    load, 81 mm is typical of field robots
- name: unconstrained deployed length
  min: 300
  max: 4800
  unit: mm
  note: 0.30-0.76 m characterised for steerability; 4.8 m demonstrated in an obstacle
    course
- name: growth (chamber) pressure
  min: 1.75
  max: 10.34
  unit: kPa
  note: 1.75 kPa everted every tested body with uninflated actuators; 10.34 kPa is
    near the heat-seal burst limit
- name: wall material class
  min: 30
  max: 70
  unit: Denier
  note: TPU- or silicone-coated ripstop nylon used for body and actuators
- name: passage size vs body diameter
  min: null
  max: null
  unit: null
  note: growth through a passage smaller than the body diameter is demonstrated; the
    source gives no ratio
- name: printed single-wall thickness
  min: 1.5
  max: 4
  unit: mm
  note: my proposal for an FDM tube that holds ~5 kPa; no printed everting sleeve
    appears in these sources
references:
- doi: null
  arxiv: '2305.00967'
  title: A Comparison of Pneumatic Actuators for Soft Growing Vine Robots
  year: 2023
  resolved: true
- doi: null
  arxiv: '2510.22504'
  title: On Steerability Factors for Growing Vine Robots
  year: 2025
  resolved: true
- doi: null
  arxiv: '2409.10000'
  title: Development and Testing of a Vine Robot for Urban Search and Rescue in Confined
    Rubble Environments
  year: 2024
  resolved: true
- doi: null
  arxiv: '2609.03758'
  title: A Multi-Vine Soft Robot Enabling Accessible Working Channel and Steering
  year: 2026
  resolved: true
- doi: null
  arxiv: '2607.20392'
  title: Distributed Acoustic Localization Array Deployed Using a Soft Everting Vine
    Robot
  year: 2026
  resolved: true
- doi: 10.1109/robosoft51838.2021.9479192
  arxiv: '2203.15145'
  title: 'RoBoa: Construction and Evaluation of a Steerable Vine Robot for Search
    and Rescue Applications'
  year: 2022
  resolved: true
tags:
- reach
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: no existing brick extends by growth; nearest are log_spiral and taper
  (continuum reach without eversion). Honest caveats: (1) these sources describe robots,
  not measured organisms - the only biological claim in the hits is Zhou 2024''s ''inspiration
  from natural growth mechanisms found in plants'' - so bio_scale_mm here is the robot''s
  own functional scale (everted diameter 32-129 mm, actuator module 20-60 mm), not
  a plant measurement; (2) low confidence because a filament tube will not repeatedly
  evert without tearing, so the printable brick is the tip cone, the base seal and
  the mount, while the everting sleeve would have to be fabric or a printed thin-wall
  TPU liner that remains untested in these papers. print_scale_mm chosen as a fingertip-scale
  probe (20 mm body entering a gap, up to 90 mm exposed) an order of magnitude below
  the 81 mm field robots, since the gripper payload and printed wall thickness are
  much smaller.'
provenance:
  query: everting vine robot
  seed: s135
  source: arxiv
  worker: s135
  batch: 1
---

# Tip eversion growth of vine shoots

Organism: Climbing seed-plant shoot tips (vine stems, coleoptiles).

Structure. A sleeve of thin inextensible film stored folded inward inside a closed tube, so the material that becomes the next length of body rides inside the already-deployed wall. The only free edge is the sealed tip, where the fold peels outward.

Function. Advances a shoot or probe into a narrow, cluttered channel without dragging the deployed body along the walls, so insertion effort does not grow with how far it has reached. It also lets the tip pass a passage smaller than the body it leaves behind.

Mechanism. Internal pressure loads the closed tip and the sleeve everts over its own rim, transferring wall material from the inner tail into the outer skin only at the tip. Nothing slides against the environment, so wall friction does not accumulate with depth, and the body can be retracted by reversing the flow. The everted wall doubles as an inflated beam, so the same pressure sets its bending stiffness.

Scale: organism 20 to 130 mm; proposed brick 20 to 90 mm.

Other print evidence (not FDM):
- 3D printed pneumatic actuators used as an internal tip steering device in a vine robot (Auf der Maur et al. 2022, cited as such in Kuebler et al. 2023 sec. 2.1); filament vs resin process not stated

References:
- A Comparison of Pneumatic Actuators for Soft Growing Vine Robots (2023), arXiv:2305.00967
- On Steerability Factors for Growing Vine Robots (2025), arXiv:2510.22504
- Development and Testing of a Vine Robot for Urban Search and Rescue in Confined Rubble Environments (2024), arXiv:2409.10000
- A Multi-Vine Soft Robot Enabling Accessible Working Channel and Steering (2026), arXiv:2609.03758
- Distributed Acoustic Localization Array Deployed Using a Soft Everting Vine Robot (2026), arXiv:2607.20392
- RoBoa: Construction and Evaluation of a Steerable Vine Robot for Search and Rescue Applications (2022), doi:10.1109/robosoft51838.2021.9479192

Notes. Overlap: no existing brick extends by growth; nearest are log_spiral and taper (continuum reach without eversion). Honest caveats: (1) these sources describe robots, not measured organisms - the only biological claim in the hits is Zhou 2024's 'inspiration from natural growth mechanisms found in plants' - so bio_scale_mm here is the robot's own functional scale (everted diameter 32-129 mm, actuator module 20-60 mm), not a plant measurement; (2) low confidence because a filament tube will not repeatedly evert without tearing, so the printable brick is the tip cone, the base seal and the mount, while the everting sleeve would have to be fabric or a printed thin-wall TPU liner that remains untested in these papers. print_scale_mm chosen as a fingertip-scale probe (20 mm body entering a gap, up to 90 mm exposed) an order of magnitude below the 81 mm field robots, since the gripper payload and printed wall thickness are much smaller.
