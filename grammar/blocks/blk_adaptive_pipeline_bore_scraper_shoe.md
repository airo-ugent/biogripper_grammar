---
id: blk_adaptive_pipeline_bore_scraper_shoe
name: Adaptive pipeline bore scraper shoe
organism: none - front and rear scraper units of a robotic centre that cleans trunk
  oil pipelines
structure: Scraper blades carried on movable mechanisms around a through-flow body,
  each pressed radially outward against the curved pipe wall by its own electric motor,
  with a separate clamping drive that anchors the body in the bore and a drive module
  that advances it - four drive channels in all.
function: Strips resin, paraffin and asphalt deposit off the inside of a pipeline
  in a single pass, restoring throughput and slowing the equipment wear the deposits
  cause, without the multi-pass cleaning and stuck-tool risk of uncontrolled mechanical
  pigs.
mechanism: Active radial loading rather than flow pressure sets the normal force on
  each blade, so cutting force stays above the deposit's adhesion and below the level
  that jams the tool in the bore; the clamping drive holds the body while the blades
  shear the layer off the concave wall. The front scraper drive is synthesised by
  the frequency method with parallel and series correcting devices (tachometer, potentiometer,
  current sensor, PI and PID controllers) to hold that load against random wall resistance.
bio_scale_mm:
- 60.0
- 600.0
print_scale_mm:
- 50.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- host_jaw
parameters:
- name: drive_channels
  min: 4
  max: 4
  unit: count
  note: front scraper drive, back scraper drive, drive module, clamping drive
- name: scraper_units_per_body
  min: 2
  max: 2
  unit: count
  note: front and back scraper, both driven
- name: blade_segment_arc_mm
  min: 50
  max: 140
  unit: mm
  note: PROPOSAL, not from source - the abstract gives no dimension
- name: radial_blade_travel_mm
  min: 3
  max: 15
  unit: mm
  note: 'PROPOSAL, not from source: stroke a printed compliant segment needs to follow
    wall out-of-roundness'
- name: passes_per_cleaning
  min: 1
  max: 1
  unit: passes
  note: the robotic centre is meant to clean the pipeline in one pass, versus several
    uncontrolled pigs
- name: load_control
  min: null
  max: null
  unit: null
  note: 'closed loop: tachometer + potentiometer + current sensor with PI/PD correctors,
    so a printed version needs force or current sensing to reproduce the duty'
references:
- doi: 10.1063/1.5140128
  arxiv: null
  title: Synthesizing the control system of the robotic center scraper for cleaning
    trunk pipelines
  year: 2019
  resolved: true
tags:
- scrape
- clean
- conform
- reach
confidence: 0.3
status: verified
restricted: false
notes: Abstract-only source (no oa_url and no text file), so it reports no measured
  force, no dimension and no removal fraction - every number except the drive counts
  is flagged PROPOSAL. Carded because it is the only hit that scrapes a CONCAVE inner
  surface with actively loaded, radially adjustable blades, which is exactly the gripper's
  problem on curved and concave spots; the clamping drive is a host-jaw function and
  the blade band could be a printed TPU wedge on a PETG shoe. Overlaps tip_nail_scoop
  (wedge edge doing the cutting) and, for the independently loaded element array,
  pad_microspine (its blk_independently_sprung_hook_cassette / sprung hook array);
  no overlap with the four libraged snap mechanisms. NO FDM EVIDENCE and no print
  of any kind, so both evidence lists are empty and the class gate is unmet. bio_scale_mm
  [60,600] is NOT a reported size - it is my proposed arc band for bores a gripper
  could reach - and print_scale_mm [50,140] the same brick; stated here so the curator
  does not read them as source data.
provenance:
  query: cleaning robot scraper
  seed: rp026a
  source: openalex
  worker: rp026a
  batch: 4
---

# Adaptive pipeline bore scraper shoe

Organism: none - front and rear scraper units of a robotic centre that cleans trunk oil pipelines.

Structure. Scraper blades carried on movable mechanisms around a through-flow body, each pressed radially outward against the curved pipe wall by its own electric motor, with a separate clamping drive that anchors the body in the bore and a drive module that advances it - four drive channels in all.

Function. Strips resin, paraffin and asphalt deposit off the inside of a pipeline in a single pass, restoring throughput and slowing the equipment wear the deposits cause, without the multi-pass cleaning and stuck-tool risk of uncontrolled mechanical pigs.

Mechanism. Active radial loading rather than flow pressure sets the normal force on each blade, so cutting force stays above the deposit's adhesion and below the level that jams the tool in the bore; the clamping drive holds the body while the blades shear the layer off the concave wall. The front scraper drive is synthesised by the frequency method with parallel and series correcting devices (tachometer, potentiometer, current sensor, PI and PID controllers) to hold that load against random wall resistance.

Scale: organism 60 to 600 mm; proposed brick 50 to 140 mm.

References:
- Synthesizing the control system of the robotic center scraper for cleaning trunk pipelines (2019), doi:10.1063/1.5140128

Notes. Abstract-only source (no oa_url and no text file), so it reports no measured force, no dimension and no removal fraction - every number except the drive counts is flagged PROPOSAL. Carded because it is the only hit that scrapes a CONCAVE inner surface with actively loaded, radially adjustable blades, which is exactly the gripper's problem on curved and concave spots; the clamping drive is a host-jaw function and the blade band could be a printed TPU wedge on a PETG shoe. Overlaps tip_nail_scoop (wedge edge doing the cutting) and, for the independently loaded element array, pad_microspine (its blk_independently_sprung_hook_cassette / sprung hook array); no overlap with the four libraged snap mechanisms. NO FDM EVIDENCE and no print of any kind, so both evidence lists are empty and the class gate is unmet. bio_scale_mm [60,600] is NOT a reported size - it is my proposed arc band for bores a gripper could reach - and print_scale_mm [50,140] the same brick; stated here so the curator does not read them as source data.
