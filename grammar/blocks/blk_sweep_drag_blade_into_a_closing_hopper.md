---
id: blk_sweep_drag_blade_into_a_closing_hopper
name: Sweep-drag blade into a closing hopper
organism: none (front cleaning module of a redundant dual-arm public-restroom robot)
structure: A module at the front of a dual-arm robot that sweeps and drags, clamps
  a spray gun for the stained areas, switches between clean water and cleaning solution,
  and hands the loosened dirt to a collection device with a closing structure.
function: Deep-cleans stubborn stains in washbasins and urinals, the areas a fixed
  brush cannot reach, and retains what it gathers instead of redistributing it.
mechanism: A leading blade converts arm translation into drag that gathers material
  into a receptacle whose inlet closes to hold it. Spraying ahead of the blade softens
  and lifts the stain so the blade works on a wetted film. Redundant arms give the
  front module postures a single arm cannot, which is what the kinematic and workspace
  analysis is for.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: blade_lead_angle_deg
  min: 25
  max: 55
  unit: deg
  note: proposed; drag angle of the gathering edge
- name: sump_channel_mm
  min: 4
  max: 15
  unit: mm
  note: proposed channel height between blade and hopper mouth
- name: hopper_flap_lip_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed sealing lip for the closing structure
- name: module_width_mm
  min: 60
  max: 140
  unit: mm
  note: proposed; the module is robot-front-mounted and the source gives no size
- name: spray_pressure_kPa
  min: null
  max: null
  unit: kPa
  note: not reported; the source only alternates clean water and cleaning solution
references:
- doi: 10.1117/12.3010841
  arxiv: null
  title: A public restroom cleaning robot based on a redundant dual-arm robot
  year: 2023
  resolved: true
tags:
- scrape
- clean
- capture
- reach
confidence: 0.35
status: verified
restricted: false
notes: Abstract-only, no full text on disk, and the paper's own results are simulation
  (URDF rigid-body model, kinematics and workspace analysis, weighted path planning,
  stability with no motion jumps) — no bench cleaning measurement at all, so confidence
  is low and no number here is measured. The gather-into-a-closed-sump action is the
  scraper half of the seed class that no other hit covers. Overlaps tip_nail_scoop
  for the wedge lip; the hopper's closing structure is a flap latch, not one of the
  four excluded snap mechanisms. No FDM evidence.
provenance:
  query: toilet cleaning robot
  seed: k014
  source: openalex
  worker: k014
  batch: 4
---

# Sweep-drag blade into a closing hopper

Organism: none (front cleaning module of a redundant dual-arm public-restroom robot).

Structure. A module at the front of a dual-arm robot that sweeps and drags, clamps a spray gun for the stained areas, switches between clean water and cleaning solution, and hands the loosened dirt to a collection device with a closing structure.

Function. Deep-cleans stubborn stains in washbasins and urinals, the areas a fixed brush cannot reach, and retains what it gathers instead of redistributing it.

Mechanism. A leading blade converts arm translation into drag that gathers material into a receptacle whose inlet closes to hold it. Spraying ahead of the blade softens and lifts the stain so the blade works on a wetted film. Redundant arms give the front module postures a single arm cannot, which is what the kinematic and workspace analysis is for.

Scale: organism 0 to 0 mm; proposed brick 60 to 140 mm.

References:
- A public restroom cleaning robot based on a redundant dual-arm robot (2023), doi:10.1117/12.3010841

Notes. Abstract-only, no full text on disk, and the paper's own results are simulation (URDF rigid-body model, kinematics and workspace analysis, weighted path planning, stability with no motion jumps) — no bench cleaning measurement at all, so confidence is low and no number here is measured. The gather-into-a-closed-sump action is the scraper half of the seed class that no other hit covers. Overlaps tip_nail_scoop for the wedge lip; the hopper's closing structure is a flap latch, not one of the four excluded snap mechanisms. No FDM evidence.
