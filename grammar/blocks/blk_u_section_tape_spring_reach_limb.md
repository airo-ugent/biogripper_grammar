---
id: blk_u_section_tape_spring_reach_limb
name: U-section tape-spring reach limb
organism: none (U-shaped tape-spring limb, EEMMMa-1 prototype)
structure: A long limb whose wall is an open U-shaped channel section rather than
  a closed tube, so the same strip carries tension and compression. Bending comes
  from mechanical multiplexing of the section, not from a discrete joint.
function: 'No organism: a multimodal limb that extends prismatically to throw a grappling
  anchor and tow the body, works as a leg, and morphs to bend around or over obstacles
  to retrieve distant objects or place a sensor round a corner.'
mechanism: The open section resists axial load both ways while staying light, removing
  the compressive failure mode of most tape-spring booms. The same bending compliance
  is switched between extending and curving by mechanical multiplexing, which keeps
  the actuator count low.
bio_scale_mm:
- 200.0
- 1000.0
print_scale_mm:
- 120.0
- 300.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- other
parameters:
- name: bend_range_deg
  min: 0
  max: 100
  unit: deg
  note: measured on the EEMMMa-1 prototype
- name: climb_speed
  min: 1.5
  max: 1.5
  unit: body lengths/s
  note: measured climbing ladders and shelves
- name: wall_thickness_mm
  min: null
  max: null
  unit: mm
  note: not reported; first parameter a printed PETG/PLA sweep must set
- name: section_open_or_closed
  min: null
  max: null
  unit: null
  note: open U section is what allows tension and compression loading
- name: extension_stroke_mm
  min: null
  max: null
  unit: mm
  note: prismatic extension demonstrated, stroke not given
references:
- doi: 10.1115/1.4062150
  arxiv: null
  title: Flexible Long-Reach Robotic Limbs Using Tape Springs for Mobility and Manipulation
  year: 2023
  resolved: true
- doi: 10.17863/cam.36403
  arxiv: null
  title: Folding of bistable composite tape-springs
  year: 2019
  resolved: true
tags:
- reach
- grasp
- stiffen
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'The seed''s reach card: a printed open-section tape strip that both pushes
  and bends suits a gripper that must get into a corner and still carry a scraping
  load. Not a snap, so it does not duplicate the four already-carded snap mechanisms.
  Abstract only, no full text supplied, so the only measured values are bend up to
  100 deg and 1.5 body lengths per second; print process unstated, both evidence lists
  empty. Overlap: no library brick is a long-reach tape limb; nearest are dxl_joint
  and log_spiral for bending chains, return_strip for a printed antagonist strip.
  bio_scale_mm [200,1000] is my bracket for the limb class, not a source figure; print_scale_mm
  means printing one 120-150 mm U-strip and telescoping them, since 300 mm is outside
  the 5-150 mm FDM window this class is scored on.'
provenance:
  query: bistable tape spring gripper
  seed: s011
  source: openalex
  worker: s011
  batch: 4
---

# U-section tape-spring reach limb

Organism: none (U-shaped tape-spring limb, EEMMMa-1 prototype).

Structure. A long limb whose wall is an open U-shaped channel section rather than a closed tube, so the same strip carries tension and compression. Bending comes from mechanical multiplexing of the section, not from a discrete joint.

Function. No organism: a multimodal limb that extends prismatically to throw a grappling anchor and tow the body, works as a leg, and morphs to bend around or over obstacles to retrieve distant objects or place a sensor round a corner.

Mechanism. The open section resists axial load both ways while staying light, removing the compressive failure mode of most tape-spring booms. The same bending compliance is switched between extending and curving by mechanical multiplexing, which keeps the actuator count low.

Scale: organism 200 to 1000 mm; proposed brick 120 to 300 mm.

References:
- Flexible Long-Reach Robotic Limbs Using Tape Springs for Mobility and Manipulation (2023), doi:10.1115/1.4062150
- Folding of bistable composite tape-springs (2019), doi:10.17863/cam.36403

Notes. The seed's reach card: a printed open-section tape strip that both pushes and bends suits a gripper that must get into a corner and still carry a scraping load. Not a snap, so it does not duplicate the four already-carded snap mechanisms. Abstract only, no full text supplied, so the only measured values are bend up to 100 deg and 1.5 body lengths per second; print process unstated, both evidence lists empty. Overlap: no library brick is a long-reach tape limb; nearest are dxl_joint and log_spiral for bending chains, return_strip for a printed antagonist strip. bio_scale_mm [200,1000] is my bracket for the limb class, not a source figure; print_scale_mm means printing one 120-150 mm U-strip and telescoping them, since 300 mm is outside the 5-150 mm FDM window this class is scored on.
