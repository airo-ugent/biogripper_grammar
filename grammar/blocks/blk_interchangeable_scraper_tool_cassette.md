---
id: blk_interchangeable_scraper_tool_cassette
name: Interchangeable scraper tool cassette
organism: none (interchangeable cutting, chipping and grinding tips on a bore-cleaning
  robot arm)
structure: A spindle nose on a high-speed waterproof motor at the end of a 3-DoF arm,
  carrying swap-in tips selected before deployment; two pitch joints driven by double
  linear actuators and one roll joint present any tip at any attitude inside the bore.
  The same arm carries the vehicle's forward and rear camera gimbals.
function: 'It matches edge geometry to deposit type, since roots and cement slabs
  need different lands, so the machine removes obstacles instead of only inspecting
  them. The source states its own weakness: the robot carries a single-purpose end-effector,
  so a different obstacle means hauling the whole vehicle out to change tools.'
mechanism: Scraping a hard deposit concentrates load on a short edge, and the wedge
  angle plus protrusion decide whether it digs, chips or skims, with a backing behind
  the thin edge keeping it from peeling back under load. A printed version is a push-fit
  or snap-in lip on a TPU or PLA shank so the gripper's own jaws perform the tool
  change the source has to do by recovery. No edge force, torque or removal fraction
  is reported, so a printed wedge must be characterised before it is trusted on cured
  grout.
bio_scale_mm:
- 100.0
- 300.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- host_jaw
- other
parameters:
- name: wedge_angle_deg
  min: 10
  max: 45
  unit: deg
  note: carried from the library tip_nail_scoop wedge range; the source gives no edge
    angle
- name: protrusion_mm
  min: 0.5
  max: 6
  unit: mm
  note: carried from tip_nail_scoop protrusion range
- name: edge_radius_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; sharp for grout and cement skin, blunt for wear
- name: shank_length_mm
  min: 15
  max: 60
  unit: mm
  note: proposed print scale to reach into a bore ahead of the jaw
- name: swap_cycles
  min: 10
  max: 100
  unit: cycles
  note: proposed target for a printed push-fit lip; no source evidence for printed
    reuse
- name: spindle_power_w
  min: 1400
  max: 1400
  unit: W
  note: source continuous motor power at the tool
- name: tool_speed_rpm
  min: 0
  max: 3000
  unit: rpm
  note: source maximum speed
references:
- doi: 10.3390/app15073426
  arxiv: null
  title: 'Sewer Cleaning Robot: A Visually Assisted Cleaning Robot for Sewers'
  year: 2025
  resolved: true
tags:
- scrape
- clean
- reach
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Same source as the pressing-brace card but a different mechanism, tool geometry
  and tool change rather than bracing. No FDM or any printing evidence exists anywhere
  in this seed, so the class criterion FDM evidence decides is unmet. Reported numbers
  reused here: 1400 W continuous and 3000 rpm maximum at the end-effector, +/-180
  deg roll, arm working range covering any position within a 780 mm sewer, a detection-localization-cleaning
  mode with six defect classes and monocular localisation from two images across a
  70 deg field of view, and robot mass 42-43 kg over a 1210 mm frame. bio_scale_mm
  is an estimate of the tool-plus-arm envelope; the paper reports no tip dimensions.
  print_scale_mm chosen as a fingertip-mounted wedge. Overlap: restates tip_nail_scoop
  (its wedge_deg and protrusion ranges and its replaceable-nail-lip entry) and adds
  the industrial precedent that single-purpose scraper tips are a recognised operational
  bottleneck; the push-fit shank touches pad_tread only through its knurl. It is not
  a snap-through mechanism, so it does not duplicate the four snap bricks in the library.'
provenance:
  query: grout cleaning robot
  seed: k007
  source: s2
  worker: k007
  batch: 4
---

# Interchangeable scraper tool cassette

Organism: none (interchangeable cutting, chipping and grinding tips on a bore-cleaning robot arm).

Structure. A spindle nose on a high-speed waterproof motor at the end of a 3-DoF arm, carrying swap-in tips selected before deployment; two pitch joints driven by double linear actuators and one roll joint present any tip at any attitude inside the bore. The same arm carries the vehicle's forward and rear camera gimbals.

Function. It matches edge geometry to deposit type, since roots and cement slabs need different lands, so the machine removes obstacles instead of only inspecting them. The source states its own weakness: the robot carries a single-purpose end-effector, so a different obstacle means hauling the whole vehicle out to change tools.

Mechanism. Scraping a hard deposit concentrates load on a short edge, and the wedge angle plus protrusion decide whether it digs, chips or skims, with a backing behind the thin edge keeping it from peeling back under load. A printed version is a push-fit or snap-in lip on a TPU or PLA shank so the gripper's own jaws perform the tool change the source has to do by recovery. No edge force, torque or removal fraction is reported, so a printed wedge must be characterised before it is trusted on cured grout.

Scale: organism 100 to 300 mm; proposed brick 15 to 60 mm.

References:
- Sewer Cleaning Robot: A Visually Assisted Cleaning Robot for Sewers (2025), doi:10.3390/app15073426

Notes. Same source as the pressing-brace card but a different mechanism, tool geometry and tool change rather than bracing. No FDM or any printing evidence exists anywhere in this seed, so the class criterion FDM evidence decides is unmet. Reported numbers reused here: 1400 W continuous and 3000 rpm maximum at the end-effector, +/-180 deg roll, arm working range covering any position within a 780 mm sewer, a detection-localization-cleaning mode with six defect classes and monocular localisation from two images across a 70 deg field of view, and robot mass 42-43 kg over a 1210 mm frame. bio_scale_mm is an estimate of the tool-plus-arm envelope; the paper reports no tip dimensions. print_scale_mm chosen as a fingertip-mounted wedge. Overlap: restates tip_nail_scoop (its wedge_deg and protrusion ranges and its replaceable-nail-lip entry) and adds the industrial precedent that single-purpose scraper tips are a recognised operational bottleneck; the push-fit shank touches pad_tread only through its knurl. It is not a snap-through mechanism, so it does not duplicate the four snap bricks in the library.
