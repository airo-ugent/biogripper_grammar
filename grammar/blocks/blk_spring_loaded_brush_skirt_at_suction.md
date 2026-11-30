---
id: blk_spring_loaded_brush_skirt_at_suction
name: Spring-loaded brush skirt at suction
organism: none (vacuum nozzle ringed with individually spring-loaded brushes on a
  dust-collection robot)
structure: A nozzle mouth surrounded by brush columns mounted on springs so each column
  can be pushed back on its own; upstream of it the concept adds a powder hopper with
  a conveyor and a spinning brush attachment for even powder distribution, and behind
  it a removable dust reservoir with a ramp, all stoppable by pressure plates.
function: Lifts settled radioactive dust off the floor of an accelerator hall at the
  moment suction passes over it, so operators are not the ones sweeping a contaminated
  room.
mechanism: Spring loading makes brush contact force a property of preload rather than
  of the arm's path accuracy, so the bristle tips stay on an uneven surface while
  the rigid nozzle shell stays clear of it. Agitation and suction are coupled in time
  - loose dust is captured immediately instead of being re-suspended. Distributed
  powder ahead of the nozzle is the trapping aid the concept relies on, and it is
  chemistry, not geometry, so only the sprung brush ring is carded here.
bio_scale_mm:
- 50.0
- 300.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- vacuum
parameters:
- name: skirt_diam_mm
  min: null
  max: null
  unit: mm
  note: poster concept modelled in NX; no dimensions given
- name: spring_column_count
  min: null
  max: null
  unit: count
  note: independent columns around the nozzle mouth - the count sets how well it follows
    profile
- name: column_preload_N
  min: null
  max: null
  unit: N
  note: spring rate x preload sets contact force; the concept reports no force
- name: column_travel_mm
  min: 2
  max: 12
  unit: mm
  note: proposed by me as the collapse stroke that absorbs floor profile
- name: bristle_length_mm
  min: 8
  max: 30
  unit: mm
  note: proposed; chosen to match the existing pad_bristle template so a sprung cassette
    can swap onto it
- name: nozzle_standoff_mm
  min: 2
  max: 10
  unit: mm
  note: proposed air gap so the skirt, not the shell, carries contact and the suction
    keeps breathing
references:
- doi: 10.2172/1656636
  arxiv: null
  title: Radioactive Cleaning Robot
  year: 2020
  resolved: true
tags:
- brush
- conform
- clean
- capture
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Weakest source in the seed: an OSTI/DOE-recorded poster-scale concept study
  (brainstorm, sketches, NX models, pressure plates) with no measurement and no printing,
  so treat every number as qualitative and confidence as evidence-limited rather as
  build-limited. No organism, so bio_scale_mm [50, 300] mm is the nozzle-and-skirt
  assembly scale (unstated in the source); print_scale_mm [30, 80] mm keeps it inside
  the 5-150 mm brick window as a tip-mounted annular brush cassette. Library overlap:
  pad_bristle (all bristle-array sources) and pad_microspine''s blk_independently_sprung_hook_cassette
  / blk_independently_sprung_hook_array_foot - the genuinely new bit for those bricks
  is a spring-preloaded bristle cassette around a suction mouth, which the library
  does not have. Vacuum appears in actuation only because the source''s capture step
  is a vacuum; the adhesion-without-vacuum class is deliberately not claimed.'
provenance:
  query: laboratory glassware cleaning robot
  seed: k009
  source: s2
  worker: k009
  batch: 4
---

# Spring-loaded brush skirt at suction

Organism: none (vacuum nozzle ringed with individually spring-loaded brushes on a dust-collection robot).

Structure. A nozzle mouth surrounded by brush columns mounted on springs so each column can be pushed back on its own; upstream of it the concept adds a powder hopper with a conveyor and a spinning brush attachment for even powder distribution, and behind it a removable dust reservoir with a ramp, all stoppable by pressure plates.

Function. Lifts settled radioactive dust off the floor of an accelerator hall at the moment suction passes over it, so operators are not the ones sweeping a contaminated room.

Mechanism. Spring loading makes brush contact force a property of preload rather than of the arm's path accuracy, so the bristle tips stay on an uneven surface while the rigid nozzle shell stays clear of it. Agitation and suction are coupled in time - loose dust is captured immediately instead of being re-suspended. Distributed powder ahead of the nozzle is the trapping aid the concept relies on, and it is chemistry, not geometry, so only the sprung brush ring is carded here.

Scale: organism 50 to 300 mm; proposed brick 30 to 80 mm.

References:
- Radioactive Cleaning Robot (2020), doi:10.2172/1656636

Notes. Weakest source in the seed: an OSTI/DOE-recorded poster-scale concept study (brainstorm, sketches, NX models, pressure plates) with no measurement and no printing, so treat every number as qualitative and confidence as evidence-limited rather as build-limited. No organism, so bio_scale_mm [50, 300] mm is the nozzle-and-skirt assembly scale (unstated in the source); print_scale_mm [30, 80] mm keeps it inside the 5-150 mm brick window as a tip-mounted annular brush cassette. Library overlap: pad_bristle (all bristle-array sources) and pad_microspine's blk_independently_sprung_hook_cassette / blk_independently_sprung_hook_array_foot - the genuinely new bit for those bricks is a spring-preloaded bristle cassette around a suction mouth, which the library does not have. Vacuum appears in actuation only because the source's capture step is a vacuum; the adhesion-without-vacuum class is deliberately not claimed.
