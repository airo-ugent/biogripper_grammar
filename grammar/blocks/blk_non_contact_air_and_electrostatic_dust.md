---
id: blk_non_contact_air_and_electrostatic_dust
name: Non-contact air and electrostatic dust lift
organism: none (air blower and electrostatic cleaning head ahead of the brush on a
  solar panel cleaning robot)
structure: An air path fed by a blower or a compressed-air line, optionally with an
  electrode stage, mounted on the same carriage ahead of the brush and any blade.
  In the source designs it is one selectable mode alongside a motorized brush and
  a water sprayer rather than a combined head.
function: It lifts loose dust off a dry surface with neither water nor abrasion, which
  is what a grout line, a corner or a media-carrying pad needs before a blade or bristle
  is drawn across it. In the arid-region design, compressed air replaces water entirely.
mechanism: A jet sheet removes a particle where its shear at the surface exceeds the
  particle's adhesion, so slot height, stand-off and angle set how deep into a groove
  the cleaning reaches. An electrostatic field pulls charged dust off without contact
  at all, so nothing bridges or scours the surface. Only the air manifold is a printable
  brick, a PETG slot bar holding a fixed gap, because no filament reproduces the electrode
  stage.
bio_scale_mm:
- 100.0
- 600.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- other
- servo
parameters:
- name: slot_height_mm
  min: 0.5
  max: 3
  unit: mm
  note: proposed printed air-knife slot; no source dimension
- name: stand_off_mm
  min: 1
  max: 10
  unit: mm
  note: proposed gap from slot lip to surface
- name: manifold_width_mm
  min: 25
  max: 80
  unit: mm
  note: proposed brick width across a grout line
- name: impingement_angle_deg
  min: 30
  max: 90
  unit: deg
  note: proposed; shallow angles drive debris along a groove rather than out of it
- name: groove_depth_reach_mm
  min: 2
  max: 20
  unit: mm
  note: proposed target for how deep into a corner the jet should clean
- name: supply_pressure_kpa
  min: null
  max: null
  unit: kPa
  note: NOT reported; neither source states flow rate or pressure
- name: travel_speed_m_per_min
  min: 10
  max: 10
  unit: m/min
  note: source kinematic design speed of the compressed-air robot
- name: water_use
  min: 0
  max: 0
  unit: L
  note: source cleaning is compressed-air only, no water
references:
- doi: 10.32628/ijsrset25122164
  arxiv: null
  title: Solar Panel Cleaning Robot
  year: 2025
  resolved: true
- doi: 10.1109/icmre64970.2025.10976316
  arxiv: null
  title: Design and Analysis of a Smart Solar Panel Cleaning Robot
  year: 2025
  resolved: true
tags:
- clean
- reach
confidence: 0.35
status: verified
restricted: false
notes: 'Off the named class, since it carries no scraper geometry, but it is the seed''s
  only non-contact removal evidence and is carded with that caveat. First reference
  read in full to the 20k-character cap: it lists a motorized brush, an air blower
  using compressed air, a solenoid-driven water sprinkler and an electrostatic contactless
  cleaning system as the interchangeable cleaning mechanisms, on an ESP32 controller
  with dust and light sensors, aluminium or plastic frame and rubber wheels or tracks,
  and reports soiling losses of up to 30-40% efficiency, roughly 30% recoverable output
  gain from automated cleaning, and an 18% peak-power decline from dust accumulation
  taken from a cited indoor study; it gives no nozzle dimension, pressure or removal
  fraction. Second reference is abstract only: compressed-air cleaning with no water,
  kinematic model fixing linear motion at 10 m/min, aluminium 1060 platform chosen
  by stress analysis, solar plus lithium-polymer powered, cleaning up to 100 m of
  panels in about 10 min. Neither reports any printing, so both evidence lists are
  empty; confidence is capped because the electrostatic half of the mechanism is not
  reproducible by FDM at all. bio_scale_mm 100-600 is an estimate of a field-scale
  blower bar, not a source value, and print_scale_mm is the gripper-scale slot bar
  I would actually print.'
provenance:
  query: grout cleaning robot
  seed: k007
  source: s2
  worker: k007
  batch: 4
---

# Non-contact air and electrostatic dust lift

Organism: none (air blower and electrostatic cleaning head ahead of the brush on a solar panel cleaning robot).

Structure. An air path fed by a blower or a compressed-air line, optionally with an electrode stage, mounted on the same carriage ahead of the brush and any blade. In the source designs it is one selectable mode alongside a motorized brush and a water sprayer rather than a combined head.

Function. It lifts loose dust off a dry surface with neither water nor abrasion, which is what a grout line, a corner or a media-carrying pad needs before a blade or bristle is drawn across it. In the arid-region design, compressed air replaces water entirely.

Mechanism. A jet sheet removes a particle where its shear at the surface exceeds the particle's adhesion, so slot height, stand-off and angle set how deep into a groove the cleaning reaches. An electrostatic field pulls charged dust off without contact at all, so nothing bridges or scours the surface. Only the air manifold is a printable brick, a PETG slot bar holding a fixed gap, because no filament reproduces the electrode stage.

Scale: organism 100 to 600 mm; proposed brick 25 to 80 mm.

References:
- Solar Panel Cleaning Robot (2025), doi:10.32628/ijsrset25122164
- Design and Analysis of a Smart Solar Panel Cleaning Robot (2025), doi:10.1109/icmre64970.2025.10976316

Notes. Off the named class, since it carries no scraper geometry, but it is the seed's only non-contact removal evidence and is carded with that caveat. First reference read in full to the 20k-character cap: it lists a motorized brush, an air blower using compressed air, a solenoid-driven water sprinkler and an electrostatic contactless cleaning system as the interchangeable cleaning mechanisms, on an ESP32 controller with dust and light sensors, aluminium or plastic frame and rubber wheels or tracks, and reports soiling losses of up to 30-40% efficiency, roughly 30% recoverable output gain from automated cleaning, and an 18% peak-power decline from dust accumulation taken from a cited indoor study; it gives no nozzle dimension, pressure or removal fraction. Second reference is abstract only: compressed-air cleaning with no water, kinematic model fixing linear motion at 10 m/min, aluminium 1060 platform chosen by stress analysis, solar plus lithium-polymer powered, cleaning up to 100 m of panels in about 10 min. Neither reports any printing, so both evidence lists are empty; confidence is capped because the electrostatic half of the mechanism is not reproducible by FDM at all. bio_scale_mm 100-600 is an estimate of a field-scale blower bar, not a source value, and print_scale_mm is the gripper-scale slot bar I would actually print.
