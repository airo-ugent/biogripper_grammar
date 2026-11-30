---
id: blk_bristle_root_pillar_force_sensor
name: Bristle-root pillar force sensor
organism: 'none (device part: instrumented bristle and pillar-array force sensor at
  the bristle root)'
structure: Compliant pillar-like transducers mounted under or inside the bristle field
  so that the bristle and the sensor deform together, read out with an inertial unit
  on the head and interpreted by a dual-stream neural classifier.
function: 'Turns a brushing pad into a coverage and contact-quality map: which subregion
  is being touched, what motion pattern it is in, and with how much force, in real
  time, so the operator or controller can close missed areas.'
mechanism: Co-deformation sensing puts the strain element inside the same compliant
  volume as the load path, so bending of one bristle is measured where it happens
  instead of being filtered through the stiff head. Fusing that bristle-level signal
  with head inertia separates motions that produce the same wrench at the base but
  different contact at the tips, and temporal averaging over the inherently repetitive
  stroke raises out-of-distribution detection without new hardware.
bio_scale_mm:
- 9.0
- 30.5
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: classified_sites
  min: 10
  max: 21
  unit: count
  note: 10 brushing motion patterns (thesis) to 21 brushing subregions (DigiDent)
- name: classification_accuracy_pct
  min: 98.58
  max: 99.84
  unit: '%'
  note: 98.58 % over 10 motion patterns; 99.84 % over 21 subregions; >99 % motion-contact
    recognition
- name: ood_detection_auroc
  min: 0.81
  max: 0.87
  unit: ratio
  note: temporal averaging of the repetitive stroke raises AUROC from 0.81 to 0.87
- name: sensed_bristle_length_mm
  min: 9.0
  max: 11.5
  unit: mm
  note: the compliant element whose deflection is read
- name: sensed_force_band_n
  min: 1.0
  max: 2.5
  unit: N
  note: brushing contact loads to be sensed, from Goldschmidtboeing 2020
references:
- doi: 10.1038/s41467-026-78284-4
  arxiv: null
  title: 'DigiDent: integrated bristle-level sensing and AI for contact-aware toothbrushing
    assessment'
  year: 2026
  resolved: true
- doi: 10.14711/thesis-hdl152572
  arxiv: null
  title: AI-Assisted Intelligent Toothbrush for Toothbrushing Habit Formation
  year: 2025
  resolved: true
tags:
- brush
- clean
- reach
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: pairs with pad_pocket (a printed TPU pocket that already houses a
  Hall taxel at 15-30 mm tip scale) and with pad_core spring-array pillars; the new
  content is that the sensor sits in the bristle load path, so the same brick reports
  per-tuft contact instead of net wrench. Useful for a cleaning gripper: coverage
  feedback on concave surfaces is what decides whether a wipe pass is finished. Measurements
  are classifier metrics only - 98.58 % over 10 patterns, >99 % motion-contact recognition,
  99.84 % over 21 subregions, AUROC 0.81 to 0.87, coverage at two-teeth resolution,
  and the thesis device was mounted on a robotic arm to close the loop; neither source
  gives force ranges or sensor geometry I could read, so I borrowed the 1-2.5 N band
  from the mechanical paper and flagged it. The Chang record is a thesis abstract,
  and DigiDent I saw only as the supplied abstract, so fabrication detail of the E-Bristle
  is unverified. Confidence 0.5: the compliant pillar array prints in TPU but the
  transduction (embedded sensing element) is not filament-printable from these sources.
  No print evidence.'
provenance:
  query: 3D printed toothbrush bristles
  seed: w004
  source: openalex
  worker: w004
  batch: 4
---

# Bristle-root pillar force sensor

Organism: none (device part: instrumented bristle and pillar-array force sensor at the bristle root).

Structure. Compliant pillar-like transducers mounted under or inside the bristle field so that the bristle and the sensor deform together, read out with an inertial unit on the head and interpreted by a dual-stream neural classifier.

Function. Turns a brushing pad into a coverage and contact-quality map: which subregion is being touched, what motion pattern it is in, and with how much force, in real time, so the operator or controller can close missed areas.

Mechanism. Co-deformation sensing puts the strain element inside the same compliant volume as the load path, so bending of one bristle is measured where it happens instead of being filtered through the stiff head. Fusing that bristle-level signal with head inertia separates motions that produce the same wrench at the base but different contact at the tips, and temporal averaging over the inherently repetitive stroke raises out-of-distribution detection without new hardware.

Scale: organism 9 to 30.5 mm; proposed brick 15 to 30 mm.

References:
- DigiDent: integrated bristle-level sensing and AI for contact-aware toothbrushing assessment (2026), doi:10.1038/s41467-026-78284-4
- AI-Assisted Intelligent Toothbrush for Toothbrushing Habit Formation (2025), doi:10.14711/thesis-hdl152572

Notes. OVERLAP: pairs with pad_pocket (a printed TPU pocket that already houses a Hall taxel at 15-30 mm tip scale) and with pad_core spring-array pillars; the new content is that the sensor sits in the bristle load path, so the same brick reports per-tuft contact instead of net wrench. Useful for a cleaning gripper: coverage feedback on concave surfaces is what decides whether a wipe pass is finished. Measurements are classifier metrics only - 98.58 % over 10 patterns, >99 % motion-contact recognition, 99.84 % over 21 subregions, AUROC 0.81 to 0.87, coverage at two-teeth resolution, and the thesis device was mounted on a robotic arm to close the loop; neither source gives force ranges or sensor geometry I could read, so I borrowed the 1-2.5 N band from the mechanical paper and flagged it. The Chang record is a thesis abstract, and DigiDent I saw only as the supplied abstract, so fabrication detail of the E-Bristle is unverified. Confidence 0.5: the compliant pillar array prints in TPU but the transduction (embedded sensing element) is not filament-printable from these sources. No print evidence.
