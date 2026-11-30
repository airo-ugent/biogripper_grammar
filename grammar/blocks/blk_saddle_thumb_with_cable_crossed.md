---
id: blk_saddle_thumb_with_cable_crossed
name: Saddle thumb with cable-crossed abduction
organism: Homo sapiens / Primates (thumb carpometacarpal saddle joint)
structure: The thumb's carpometacarpal joint is a saddle whose abduction axis swings
  as the thumb rotates, so the flexor tendons crossing it change their distance from
  the other joint axes. Aero Hand Open reproduces it with two cables that cross the
  abduction axis over a pulley cluster on the carpometacarpal base link, the abduction
  itself driven by a short linkage.
function: 'Opposition: one or two muscles swing the thumb pad in front of the fingers
  so the hand can pinch and balance torque about an object, and the reachable workspace
  grows enough for in-hand rotation. For a cleaning head it means a rotating digit
  root that presents the pad from the other side without moving the arm.'
mechanism: Because the routing crosses a moving axis, abducting the thumb pays out
  cable on both flexion channels while carpometacarpal flexion couples into them with
  opposite signs, so three flexion joints share two lines and their postures are mutually
  dependent. The same goal appears through a different route in Rotograb, where a
  rotating thumb is combined with a joint that carries a cutout for the tendon so
  the two motions do not interfere.
bio_scale_mm:
- 50.0
- 75.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence:
- Aero Hand Open thumb links, palm and pulley cluster printed in PLA on a Bambu Lab
  X1C (FDM), with two crossing cables and a short linkage for carpometacarpal abduction,
  Wang 2026
other_print_evidence:
- 17-DoF anthropomorphic hand, human-scale 200 mm and 220 g, described as 3D printed
  with the process and material unstated in the abstract, Lee 2026
actuation:
- tendon
- servo
- other
parameters:
- name: abduction range of the rotating root
  min: null
  max: null
  unit: rad
  note: Aero states the abduction range and CMC flexion arc in radians but the numerics
    render blank in our scrape; Kapandji 8 (Lee 2026) is the functional stand-in for
    full opposition
- name: Kapandji opposition score
  min: 8
  max: 8
  unit: score
  note: maximum opposition reached by the Lee 2026 tendon hand, usable as an acceptance
    test for a printed thumb root
- name: flexion channels sharing one routing
  min: 3
  max: 3
  unit: count
  note: 'Aero''s thumb: carpometacarpal flexion, MCP and IP from two cables, all three
    mutually coupled'
- name: transmission error
  min: 3.0
  max: 3.0
  unit: percent
  note: average motor-to-joint error of the Lee 2026 antagonistic routing
- name: joint transmission bandwidth
  min: 13.2
  max: 13.2
  unit: Hz
  note: Lee 2026 average across joints
- name: fingertip force
  min: 25
  max: 29
  unit: N
  note: Lee 2026 maximum 29 N; MM-Hand 25 N through a 1 m remote sheath
- name: positioning repeatability
  min: 0.15
  max: 0.15
  unit: mm
  note: Lee 2026, the tolerance a reprinted thumb root has to hold for the crossed
    routing to stay calibrated
- name: grasp types covered
  min: 33
  max: 33
  unit: count
  note: all GRASP Taxonomy types on the Lee 2026 hand; Aero also reports full taxonomy
    coverage from one hardware configuration
references:
- doi: null
  arxiv: '2608.28578'
  title: 'Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation
    Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2412.03279'
  title: 'Rotograb: Combining Biomimetic Hands with Industrial Grippers using a Rotating
    Thumb'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2609.36241'
  title: Design and Validation of an Antagonistic Tendon-Driven Dexterous Robotic
    Hand with Bidirectional Operation
  year: 2026
  resolved: true
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2604.17245'
  title: 'MM-Hand: A 21-DOF Multi-modal Modular Dexterous Robotic Hand with Remote
    Actuation'
  year: 2026
  resolved: true
tags:
- grasp
- reach
- wrap
confidence: 0.7
status: parked
restricted: false
notes: 'Overlaps ''finger_root'' (root family, no biology) and ''route'', and is the
  closest thing in this seed to a rotating-thumb brick: a root segment that swings
  a digit across the pad while its own rotation pays out the flexion lines. Rotograb
  is cited for the rotating-thumb idea and the tendon cutout in its joint, but its
  abstract says nothing about printing, so no print evidence is listed for it. H-PAC
  is the counter-example, hard-coupling its thumb''s proximal phalanx to the servo
  axis so the abduction path is short and needs no elasticity compensation; either
  the crossing-cable coupling or the direct drive is printable, and the choice decides
  whether the thumb needs calibration. Confidence 0.7 because the reference keeps
  its pulleys on steel bearings and pins, and an all-printed version of the crossing
  cluster is untested here.'
provenance:
  query: tendon routing hand
  seed: s200
  source: arxiv
  worker: s200
  batch: 1
---

# Saddle thumb with cable-crossed abduction

Organism: Homo sapiens / Primates (thumb carpometacarpal saddle joint).

Structure. The thumb's carpometacarpal joint is a saddle whose abduction axis swings as the thumb rotates, so the flexor tendons crossing it change their distance from the other joint axes. Aero Hand Open reproduces it with two cables that cross the abduction axis over a pulley cluster on the carpometacarpal base link, the abduction itself driven by a short linkage.

Function. Opposition: one or two muscles swing the thumb pad in front of the fingers so the hand can pinch and balance torque about an object, and the reachable workspace grows enough for in-hand rotation. For a cleaning head it means a rotating digit root that presents the pad from the other side without moving the arm.

Mechanism. Because the routing crosses a moving axis, abducting the thumb pays out cable on both flexion channels while carpometacarpal flexion couples into them with opposite signs, so three flexion joints share two lines and their postures are mutually dependent. The same goal appears through a different route in Rotograb, where a rotating thumb is combined with a joint that carries a cutout for the tendon so the two motions do not interfere.

Scale: organism 50 to 75 mm; proposed brick 50 to 90 mm.

FDM evidence:
- Aero Hand Open thumb links, palm and pulley cluster printed in PLA on a Bambu Lab X1C (FDM), with two crossing cables and a short linkage for carpometacarpal abduction, Wang 2026

Other print evidence (not FDM):
- 17-DoF anthropomorphic hand, human-scale 200 mm and 220 g, described as 3D printed with the process and material unstated in the abstract, Lee 2026

References:
- Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning (2026), arXiv:2608.28578
- Rotograb: Combining Biomimetic Hands with Industrial Grippers using a Rotating Thumb (2024), arXiv:2412.03279
- Design and Validation of an Antagonistic Tendon-Driven Dexterous Robotic Hand with Bidirectional Operation (2026), arXiv:2609.36241
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712
- MM-Hand: A 21-DOF Multi-modal Modular Dexterous Robotic Hand with Remote Actuation (2026), arXiv:2604.17245

Notes. Overlaps 'finger_root' (root family, no biology) and 'route', and is the closest thing in this seed to a rotating-thumb brick: a root segment that swings a digit across the pad while its own rotation pays out the flexion lines. Rotograb is cited for the rotating-thumb idea and the tendon cutout in its joint, but its abstract says nothing about printing, so no print evidence is listed for it. H-PAC is the counter-example, hard-coupling its thumb's proximal phalanx to the servo axis so the abduction path is short and needs no elasticity compensation; either the crossing-cable coupling or the direct drive is printable, and the choice decides whether the thumb needs calibration. Confidence 0.7 because the reference keeps its pulleys on steel bearings and pins, and an all-printed version of the crossing cluster is untested here.
