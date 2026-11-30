---
id: blk_floating_spine_carrier_on_printed_spring
name: Floating spine carrier on printed spring
organism: 'Insecta: tarsal spine fields of climbing insects (the source''s model;
  no taxon named)'
structure: A continuous belt of printed links, each carrying a hook on a lateral slide
  keyed to a printed PLA leaf spring, so the hooks project from the belt side and
  shift sideways. A surgical needle (about 10 um tip radius) is the hook.
function: Wraps a branch or trunk and grips irregular bark while the belt keeps running,
  so one element both anchors and locomotes. The sideways compliance also provides
  yaw steering.
mechanism: Cam surfaces at the ends of the track translate each carrier outward to
  open, and the printed springs pull the carriers back in to grip, so three to five
  carriers are loaded at once and share the load. Each hook floats laterally but is
  prevented from rotating, keeping its tip aimed at the surface. Because compliance
  lives in the spring rather than the actuator, one spine missing an asperity does
  not unload its neighbours.
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence:
- Spine carrier with its 0.7 mm thick, 25 mm long leaf spring, PLA, Wigner 2025
- Crawler body, chain links and track body, PLA with mild-steel pins, Wigner 2025
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: spring thickness
  min: 0.7
  max: 0.7
  unit: mm
  note: simulation optimum; no plastic deformation at full travel
- name: spring length
  min: 25
  max: 25
  unit: mm
  note: sized with the thickness for 5 mm travel at 1 N
- name: carrier lateral travel
  min: 5
  max: 5
  unit: mm
  note: stroke available to each floating hook
- name: carrier restoring force
  min: 1
  max: 1
  unit: N
  note: force at maximum spring extension
- name: spine length
  min: 5
  max: 10
  unit: mm
  note: 10 mm hooks bent and misaligned, so a stiffer shorter carrier-and-spine was
    kept; lower bound is my reading of the surviving design
- name: spine angle
  min: 45
  max: 60
  unit: deg
  note: 45 held slightly better on some diameters, 60 was more consistent and was
    selected
- name: carriers engaged per grip
  min: 3
  max: 5
  unit: count
  note: springs engage three to five carriers at any time
- name: target curvature
  min: 40
  max: 150
  unit: mm
  note: test branch diameters; retention rose as diameter fell
references:
- doi: null
  arxiv: '2512.07680'
  title: 'AMBER: A tether-deployable gripping crawler with compliant microspines for
    canopy manipulation'
  year: 2025
  resolved: true
tags:
- adhere
- lock
- conform
- reach
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: the element behind blk_sliding_spine_carrier_on_printed_spring (verified)
  and the belt version of blk_dual_track_rotary_microspine_grasper (verified). Adds
  for this class: printed PLA spring sizing (0.7 x 25 mm giving 5 mm at 1 N) and the
  45 vs 60 degree comparison. The source states PLA, not FDM explicitly; PLA is a
  filament so it is recorded as FDM. The hook itself is a metal surgical needle, so
  only carrier and spring print - a fully printed hook needs the Ervin 2025 insert
  route. Body 54 x 37 mm, track 41 mm thick x 57.2 mm wide, gripper internal diameter
  28 mm reaching 12.5 N through a geared Dynamixel XL-330 limited to 0.25 Nm; 25-60
  mm is my choice for a belt segment with a replaceable hook on a cobot finger. The
  700 g crawler does not transfer - only the carrier element does. No embedded instructions;
  only arXiv page boilerplate.'
provenance:
  query: microspine gripper
  seed: p003
  source: arxiv
  worker: p003
  batch: 3
---

# Floating spine carrier on printed spring

Organism: Insecta: tarsal spine fields of climbing insects (the source's model; no taxon named).

Structure. A continuous belt of printed links, each carrying a hook on a lateral slide keyed to a printed PLA leaf spring, so the hooks project from the belt side and shift sideways. A surgical needle (about 10 um tip radius) is the hook.

Function. Wraps a branch or trunk and grips irregular bark while the belt keeps running, so one element both anchors and locomotes. The sideways compliance also provides yaw steering.

Mechanism. Cam surfaces at the ends of the track translate each carrier outward to open, and the printed springs pull the carriers back in to grip, so three to five carriers are loaded at once and share the load. Each hook floats laterally but is prevented from rotating, keeping its tip aimed at the surface. Because compliance lives in the spring rather than the actuator, one spine missing an asperity does not unload its neighbours.

Scale: organism 2 to 20 mm; proposed brick 25 to 60 mm.

FDM evidence:
- Spine carrier with its 0.7 mm thick, 25 mm long leaf spring, PLA, Wigner 2025
- Crawler body, chain links and track body, PLA with mild-steel pins, Wigner 2025

References:
- AMBER: A tether-deployable gripping crawler with compliant microspines for canopy manipulation (2025), arXiv:2512.07680

Notes. Overlap: the element behind blk_sliding_spine_carrier_on_printed_spring (verified) and the belt version of blk_dual_track_rotary_microspine_grasper (verified). Adds for this class: printed PLA spring sizing (0.7 x 25 mm giving 5 mm at 1 N) and the 45 vs 60 degree comparison. The source states PLA, not FDM explicitly; PLA is a filament so it is recorded as FDM. The hook itself is a metal surgical needle, so only carrier and spring print - a fully printed hook needs the Ervin 2025 insert route. Body 54 x 37 mm, track 41 mm thick x 57.2 mm wide, gripper internal diameter 28 mm reaching 12.5 N through a geared Dynamixel XL-330 limited to 0.25 Nm; 25-60 mm is my choice for a belt segment with a replaceable hook on a cobot finger. The 700 g crawler does not transfer - only the carrier element does. No embedded instructions; only arXiv page boilerplate.
