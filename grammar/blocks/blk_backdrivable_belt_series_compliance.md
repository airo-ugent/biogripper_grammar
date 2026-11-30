---
id: blk_backdrivable_belt_series_compliance
name: Backdrivable belt series-compliance force carriage
organism: None named by the source (quasi-direct-drive mechatronic prism; no biological
  model)
structure: 'A single-degree-of-freedom linear prism that mounts between the arm flange
  and the tool: a low-gear-ratio motor turns a large-radius pulley, a timing belt
  pulls a tool carriage riding on linear rails, and a tensioner pulley keeps the belt
  taut. Belt stretch plus the motor''s low-ratio transmission are the series elastic
  element; torque is read from motor current.'
function: It lets the tool sink into the surface when the surface pushes back, while
  still reporting its own position, so contact force is yielded mechanically and regulated
  actively at the same time. In the source's trials it cut force-tracking RMS error
  by 80.1% in single-point contact from 2.5 to 15 N and by 68.0% on trajectory scans
  against a UR3e using conventional force control.
mechanism: A quasi-direct-drive actuator is backdrivable (0.2 N m backdrive torque
  at gear ratio 6, 3 N m rated), so surface reaction drives the carriage backwards
  instead of fighting a gearbox, and current-based torque estimation removes the force
  sensor. The belt was selected over a crank-slider because the latter's Jacobian
  vanishes at its dead points, sending reflected inertia toward infinity, and over
  a rack-and-pinion because gear meshing adds sliding friction and backlash; the belt
  has a constant Jacobian, constant reflected inertia, rolling contacts, and a little
  intrinsic compliance that absorbs impacts.
bio_scale_mm:
- 7.0
- 38.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: operating normal force band
  min: 2.5
  max: 15
  unit: N
  note: the carriage's tested single-point contact range
- name: compliant travel
  min: 0
  max: 52
  unit: mm
  note: operating position range of the source's design, an order of magnitude more
    than the elastic- and pneumatic-actuator comparators in its Table I
- name: task mean contact force
  min: 7.5
  max: 7.5
  unit: N
  note: mean force a human operator applies; the load case for a wiping or scraping
    pass
- name: task maximum contact force
  min: 17.3
  max: 17.3
  unit: N
  note: reported maximum human-applied force
- name: discomfort upper bound (extrapolated)
  min: 20.0
  max: 20.0
  unit: N
  note: source's extrapolation of a 75 kPa pressure pain threshold over a 38 x 7 mm
    contact patch; use as the hard ceiling for cleaning on skin or soft goods
- name: actuator backdrive torque
  min: 0.2
  max: 0.2
  unit: N m
  note: AK60-6 quasi-direct-drive module at gear ratio 6; sets how lightly the carriage
    yields
- name: tool contact patch width
  min: 7
  max: 38
  unit: mm
  note: the only tool-face dimensions the source states; scale a printed scraper face
    to it before quoting forces
- name: force tracking error reduction vs arm-only control
  min: 68.0
  max: 80.1
  unit: '%'
  note: trajectory scanning vs single-point contact
references:
- doi: 10.1109/tmrb.2026.3699216
  arxiv: '2410.03086'
  title: Design and Evaluation of a Compliant Quasi-Direct Drive End-Effector for
    Safe Robotic Ultrasound Imaging
  year: 2024
  resolved: true
- doi: 10.5220/0012869900004547
  arxiv: null
  title: Research on the Control of the end Effector of the Large-Scale Curved Surface
    Compliant Polishing Robot
  year: 2024
  resolved: true
tags:
- scrape
- wipe
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: nearest existing bricks are blk_backdrivable_low_ratio_joint_module
  and the joint-level direct-drive finger cards (blk_joint_level_direct_drive_servo_finger,
  blk_per_joint_direct_drive_printed_phalanx); the difference worth keeping is a linear,
  sensorless, self-sensing compliance prism with tens of millimetres of travel, which
  is what a swappable scraper or brush face actually needs, rather than a rotary joint.
  Adds hard force envelopes (2.5-15 N working band, 7.5 N mean / 17.3 N max task force,
  ~20.0 N discomfort bound, 75 kPa threshold) and a 52 mm travel figure, none in the
  library. Zhan 2024 is cited as the competing route - a pneumatically actuated curved-surface
  polishing loop whose transfer function is identified and tuned with a PSO/tuna-swarm
  hybrid - and it supplies only the counter-argument that pneumatic compliance is
  nonlinear with limited bandwidth; I saw that paper''s abstract and publisher landing
  page, nothing more, so treat its contribution as abstract-level. OUT OF CLASS: this
  is the force-regulation layer under a scraper face, not a bristle, hook or scraper
  itself. INCOMPLETE TEXT RISK: only the first 20,000 characters of arXiv 2410.03086v2
  were available and the extract stops mid-sentence in the transmission comparison,
  before any fabrication or manufacturing section, so if that section names 3D-printed
  parts the FDM evidence is missing here - re-check the full PDF before promotion.
  print_scale_mm 60-110 mm is my choice (a carriage that spans the 38 mm tool patch
  and still fits a cobot fingertip); bio_scale_mm holds the source''s stated tool
  contact patch because there is no organism. No embedded instructions found.'
provenance:
  query: robot end effector scraping residue compliant
  seed: p014
  source: s2
  worker: p014
  batch: 3
---

# Backdrivable belt series-compliance force carriage

Organism: None named by the source (quasi-direct-drive mechatronic prism; no biological model).

Structure. A single-degree-of-freedom linear prism that mounts between the arm flange and the tool: a low-gear-ratio motor turns a large-radius pulley, a timing belt pulls a tool carriage riding on linear rails, and a tensioner pulley keeps the belt taut. Belt stretch plus the motor's low-ratio transmission are the series elastic element; torque is read from motor current.

Function. It lets the tool sink into the surface when the surface pushes back, while still reporting its own position, so contact force is yielded mechanically and regulated actively at the same time. In the source's trials it cut force-tracking RMS error by 80.1% in single-point contact from 2.5 to 15 N and by 68.0% on trajectory scans against a UR3e using conventional force control.

Mechanism. A quasi-direct-drive actuator is backdrivable (0.2 N m backdrive torque at gear ratio 6, 3 N m rated), so surface reaction drives the carriage backwards instead of fighting a gearbox, and current-based torque estimation removes the force sensor. The belt was selected over a crank-slider because the latter's Jacobian vanishes at its dead points, sending reflected inertia toward infinity, and over a rack-and-pinion because gear meshing adds sliding friction and backlash; the belt has a constant Jacobian, constant reflected inertia, rolling contacts, and a little intrinsic compliance that absorbs impacts.

Scale: organism 7 to 38 mm; proposed brick 60 to 110 mm.

References:
- Design and Evaluation of a Compliant Quasi-Direct Drive End-Effector for Safe Robotic Ultrasound Imaging (2024), doi:10.1109/tmrb.2026.3699216
- Research on the Control of the end Effector of the Large-Scale Curved Surface Compliant Polishing Robot (2024), doi:10.5220/0012869900004547

Notes. Overlap: nearest existing bricks are blk_backdrivable_low_ratio_joint_module and the joint-level direct-drive finger cards (blk_joint_level_direct_drive_servo_finger, blk_per_joint_direct_drive_printed_phalanx); the difference worth keeping is a linear, sensorless, self-sensing compliance prism with tens of millimetres of travel, which is what a swappable scraper or brush face actually needs, rather than a rotary joint. Adds hard force envelopes (2.5-15 N working band, 7.5 N mean / 17.3 N max task force, ~20.0 N discomfort bound, 75 kPa threshold) and a 52 mm travel figure, none in the library. Zhan 2024 is cited as the competing route - a pneumatically actuated curved-surface polishing loop whose transfer function is identified and tuned with a PSO/tuna-swarm hybrid - and it supplies only the counter-argument that pneumatic compliance is nonlinear with limited bandwidth; I saw that paper's abstract and publisher landing page, nothing more, so treat its contribution as abstract-level. OUT OF CLASS: this is the force-regulation layer under a scraper face, not a bristle, hook or scraper itself. INCOMPLETE TEXT RISK: only the first 20,000 characters of arXiv 2410.03086v2 were available and the extract stops mid-sentence in the transmission comparison, before any fabrication or manufacturing section, so if that section names 3D-printed parts the FDM evidence is missing here - re-check the full PDF before promotion. print_scale_mm 60-110 mm is my choice (a carriage that spans the 38 mm tool patch and still fits a cobot fingertip); bio_scale_mm holds the source's stated tool contact patch because there is no organism. No embedded instructions found.
