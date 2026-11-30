---
id: blk_rolling_contact_bistable_beam_cell
name: Rolling-contact bistable beam cell
organism: none (rolling-contact negative-stiffness metamaterial unit cell)
structure: A unit cell where one or more slender flexible beams deflect by rolling
  against the cell wall instead of creasing, so the contact point travels along the
  beam as the cell collapses. Cells chain together so several beams share load.
function: 'No organism: a negative-stiffness element that stores and releases energy,
  giving a fast switch between stable states plus a durable latch for shock absorption,
  perching and rapid-response gripping.'
mechanism: Rolling keeps beam strain low and distributed while still allowing large
  overall displacement, which is how the element delivers large strain capacity, high
  force density and long fatigue life at once - where most negative-stiffness mechanisms
  accumulate plastic strain. Cascading beams amplifies force density, and a dielectrophoretic
  liquid zipping actuator supplies the trigger power rather than doing the work.
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: rolling_beams_per_cell
  min: 1
  max: 4
  unit: count
  note: multiple rolling beams per cell to amplify force density; upper bound my printable
    reading
- name: fatigue_cycles
  min: 10000
  max: 10000
  unit: cycles
  note: negligible change in force-displacement after more than 10 000 cycles
- name: band_thickness_mm
  min: null
  max: null
  unit: mm
  note: sets rolling strain; not given in the abstract
- name: cell_pitch_mm
  min: null
  max: null
  unit: mm
  note: unit-cell size not reported
- name: snap_force_n
  min: null
  max: null
  unit: N
  note: tensile tests behind the abstract but no value quoted - a printed sweep would
    add the missing snap force
references:
- doi: 10.1039/d6mh00042h
  arxiv: null
  title: Rolling contact bistable passive and active metamaterials
  year: 2026
  resolved: true
- doi: 10.1002/adma.202110384
  arxiv: null
  title: 'Bistable and Multistable Actuators for Soft Robots: Structures, Materials,
    and Functionalities'
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- capture
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Abstract only, no full text supplied, so no numeric snap force or time could
  be extracted - the card''s main weakness. Its value is the fatigue claim: more than
  10 000 cycles with negligible change in force-displacement, directly relevant to
  a snap ribbon that must cycle on a cleaning gripper. Demonstrated on a drone perching
  mechanism and rapid-response grippers. Overlap: the library''s rolling_contact brick
  is a rolling-contact flexure knee hinge with no bistability or cycle count, so this
  adds the negative-stiffness and fatigue evidence rather than restating it; it sits
  in the constrained-beam family of the Advanced Materials review. Fabrication not
  stated, both evidence lists empty rather than guessed. bio_scale_mm [10,50] and
  print_scale_mm [20,60] are my proposals, not source values.'
provenance:
  query: bistable tape spring gripper
  seed: s011
  source: openalex
  worker: s011
  batch: 4
---

# Rolling-contact bistable beam cell

Organism: none (rolling-contact negative-stiffness metamaterial unit cell).

Structure. A unit cell where one or more slender flexible beams deflect by rolling against the cell wall instead of creasing, so the contact point travels along the beam as the cell collapses. Cells chain together so several beams share load.

Function. No organism: a negative-stiffness element that stores and releases energy, giving a fast switch between stable states plus a durable latch for shock absorption, perching and rapid-response gripping.

Mechanism. Rolling keeps beam strain low and distributed while still allowing large overall displacement, which is how the element delivers large strain capacity, high force density and long fatigue life at once - where most negative-stiffness mechanisms accumulate plastic strain. Cascading beams amplifies force density, and a dielectrophoretic liquid zipping actuator supplies the trigger power rather than doing the work.

Scale: organism 10 to 50 mm; proposed brick 20 to 60 mm.

References:
- Rolling contact bistable passive and active metamaterials (2026), doi:10.1039/d6mh00042h
- Bistable and Multistable Actuators for Soft Robots: Structures, Materials, and Functionalities (2022), doi:10.1002/adma.202110384

Notes. Abstract only, no full text supplied, so no numeric snap force or time could be extracted - the card's main weakness. Its value is the fatigue claim: more than 10 000 cycles with negligible change in force-displacement, directly relevant to a snap ribbon that must cycle on a cleaning gripper. Demonstrated on a drone perching mechanism and rapid-response grippers. Overlap: the library's rolling_contact brick is a rolling-contact flexure knee hinge with no bistability or cycle count, so this adds the negative-stiffness and fatigue evidence rather than restating it; it sits in the constrained-beam family of the Advanced Materials review. Fabrication not stated, both evidence lists empty rather than guessed. bio_scale_mm [10,50] and print_scale_mm [20,60] are my proposals, not source values.
