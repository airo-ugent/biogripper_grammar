---
id: blk_slot_adjustable_four_bar_flexure_rcc
name: Slot-adjustable four-bar flexure RCC mount
organism: None - engineered four-bar flexure mechanism (parallelogram linkage); the
  source cites no organism
structure: An upper plate and a base plate joined by printed compliant legs, each
  leg a serial chain of two flexure hinges (circular-notched for the small version,
  plain rectangular narrowing for the large one) separated by a straight beam set
  at an angle to the base. The top plate has a slotted hole and the base several leg
  positions, so the leg spacing and the workpoint can be moved after printing.
function: As compliance placed in the environment - a fixture, table, feeder or magazine
  - rather than in the robot, it absorbs lateral and angular misalignment during insertion
  and contact-rich moves while the arm stays a high-impedance machine with full payload,
  bandwidth and accuracy. In this library it is a bolt-on compliant mount for a pad,
  brush or tool holder.
mechanism: The angled legs act as a parallelogram whose hinge compliance gives easy
  translation plus rotation about a projected point in space, i.e. a passive remote
  center of compliance; the 6-DOF stiffness matrix is built by combining beam and
  hinge compliance matrices in series per leg and in parallel across legs. The measured
  center of rotation sits a fraction of a millimetre off the ideal 4-bar projection,
  and moving the legs to different base holes shifts the depth of the center of compliance
  in situ.
bio_scale_mm:
- 2.82
- 40.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence:
- Printed compliant legs and hinge joints of a small RCC fixture and a medium-scale
  RCC / vertical compliance table, DSM Arnitel Eco and Innofill Innoflex 45 (flexible)
  for the small flexures, Verbatim ABS, PLA and Ultimaker Tough PLA for the larger
  hinges, Hartisch & Haninger 2022
- Printed upper/lower RCC plates with slotted leg mounting, fused deposition modeling
  (fused filament fabrication), Cura slices at 0.15 mm layer height and 20% infill
  with gradual infill for high-load hinges, Hartisch & Haninger 2022
other_print_evidence: []
actuation:
- passive
parameters:
- name: hinge throat (thinnest notch) thickness
  min: 2.82
  max: 2.82
  unit: mm
  note: Source value for the modelled small flexure; the main lever on leg compliance
- name: hinge cutout radius
  min: null
  max: null
  unit: mm
  note: Circular cutouts define the small hinge; the numeric radius was stripped from
    the extracted text
- name: leg beam angle to base plane
  min: 20
  max: 75
  unit: deg
  note: Source uses a beam at 70 deg to the lower plane with 20 deg modelled offsets
    and 75 deg flexures in the small RCC; the angle sets where the remote center projects
- name: platform width
  min: 40
  max: 40
  unit: mm
  note: Width of the printed platform, comparable to the leg span, which is what makes
    the analytic stiffness matrix deviate
- name: stiffness in the soft (cross) direction per two-joint hinge
  min: 565
  max: 975
  unit: Nm/rad
  note: ABS narrow 6 mm 605, Tough PLA narrow 6 mm 565, Tough PLA wide 7 mm 975; PLA
    narrow 6 mm not measured
- name: stiffness in the joint direction per two-joint hinge
  min: 66
  max: 280
  unit: Nm/rad
  note: PLA narrow 6 mm 66.4, ABS 75.0, Tough PLA narrow 66-74.6, Tough PLA wide 280
    - a 4-9x directional ratio from geometry and material alone
- name: maximum joint load per two-joint hinge
  min: 6.25
  max: 22.95
  unit: Nm
  note: PLA narrow 6.25, ABS 8.6, Tough PLA narrow 10.5, Tough PLA wide 22.95; scale
    infill to load
- name: stress relaxation under sustained load
  min: 19
  max: 22
  unit: N
  note: 'Tough PLA flexure loaded to 22 N decayed exponentially to 19 N steady state
    (time constant stripped from text): hold force decays about 14% - plan for it
    in a wiping pad'
references:
- doi: null
  arxiv: '2203.07130'
  title: Flexure-based Environmental Compliance for High-speed Robotic Contact Tasks
  year: 2022
  resolved: true
tags:
- conform
- stiffen
- wipe
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: blk_mixed_translational_revolute_flexure_rcc and blk_isotropic_circular_periodic_rcc_ring
  (seed s146 ran this same query) - both are monolithic flexure RCC bodies. What this
  card adds: a printed multi-material FDM evidence list (Arnitel Eco / Innoflex 45
  / ABS / PLA / Tough PLA with 0.15 mm layers, 20% or gradual infill), a measured
  per-hinge stiffness and load table, and above all the two features the s146 cards
  do not carry - in-situ adjustability (slotted top plate, multiple leg holes in the
  base) and putting the compliance on the environment/fixture side so the arm keeps
  its bandwidth. For a cleaning gripper that second idea is worth stealing: a compliant
  fixture or compliant pad-holder keeps the cobot rigid for scrubbing. Also from the
  same paper as an alternative route: a linear compliance made of viscoelastic blocks
  (Sylomer SR 11-25 / SR 42-12) inside a box profile with a hand screw that switches
  the compliance off - a cheap switchable mount, but the elastomer is bought, not
  printed, so I did not make it its own card. bio_scale_mm here is the source-reported
  functional scale of the mechanism (notch throat 2.82 mm to 40 mm platform) because
  there is no organism; print_scale_mm 60-150 mm is my proposal for a gripper-side
  mount. Caveat from the paper: the printed part is not isotropic and the analytic
  stiffness missed the transverse direction by 68-74%.'
provenance:
  query: remote center compliance
  seed: t006
  source: arxiv
  worker: t006
  batch: 2
---

# Slot-adjustable four-bar flexure RCC mount

Organism: None - engineered four-bar flexure mechanism (parallelogram linkage); the source cites no organism.

Structure. An upper plate and a base plate joined by printed compliant legs, each leg a serial chain of two flexure hinges (circular-notched for the small version, plain rectangular narrowing for the large one) separated by a straight beam set at an angle to the base. The top plate has a slotted hole and the base several leg positions, so the leg spacing and the workpoint can be moved after printing.

Function. As compliance placed in the environment - a fixture, table, feeder or magazine - rather than in the robot, it absorbs lateral and angular misalignment during insertion and contact-rich moves while the arm stays a high-impedance machine with full payload, bandwidth and accuracy. In this library it is a bolt-on compliant mount for a pad, brush or tool holder.

Mechanism. The angled legs act as a parallelogram whose hinge compliance gives easy translation plus rotation about a projected point in space, i.e. a passive remote center of compliance; the 6-DOF stiffness matrix is built by combining beam and hinge compliance matrices in series per leg and in parallel across legs. The measured center of rotation sits a fraction of a millimetre off the ideal 4-bar projection, and moving the legs to different base holes shifts the depth of the center of compliance in situ.

Scale: organism 2.82 to 40 mm; proposed brick 60 to 150 mm.

FDM evidence:
- Printed compliant legs and hinge joints of a small RCC fixture and a medium-scale RCC / vertical compliance table, DSM Arnitel Eco and Innofill Innoflex 45 (flexible) for the small flexures, Verbatim ABS, PLA and Ultimaker Tough PLA for the larger hinges, Hartisch & Haninger 2022
- Printed upper/lower RCC plates with slotted leg mounting, fused deposition modeling (fused filament fabrication), Cura slices at 0.15 mm layer height and 20% infill with gradual infill for high-load hinges, Hartisch & Haninger 2022

References:
- Flexure-based Environmental Compliance for High-speed Robotic Contact Tasks (2022), arXiv:2203.07130

Notes. OVERLAP: blk_mixed_translational_revolute_flexure_rcc and blk_isotropic_circular_periodic_rcc_ring (seed s146 ran this same query) - both are monolithic flexure RCC bodies. What this card adds: a printed multi-material FDM evidence list (Arnitel Eco / Innoflex 45 / ABS / PLA / Tough PLA with 0.15 mm layers, 20% or gradual infill), a measured per-hinge stiffness and load table, and above all the two features the s146 cards do not carry - in-situ adjustability (slotted top plate, multiple leg holes in the base) and putting the compliance on the environment/fixture side so the arm keeps its bandwidth. For a cleaning gripper that second idea is worth stealing: a compliant fixture or compliant pad-holder keeps the cobot rigid for scrubbing. Also from the same paper as an alternative route: a linear compliance made of viscoelastic blocks (Sylomer SR 11-25 / SR 42-12) inside a box profile with a hand screw that switches the compliance off - a cheap switchable mount, but the elastomer is bought, not printed, so I did not make it its own card. bio_scale_mm here is the source-reported functional scale of the mechanism (notch throat 2.82 mm to 40 mm platform) because there is no organism; print_scale_mm 60-150 mm is my proposal for a gripper-side mount. Caveat from the paper: the printed part is not isotropic and the analytic stiffness missed the transverse direction by 68-74%.
