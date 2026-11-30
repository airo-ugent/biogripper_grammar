---
id: blk_tough_pla_lattice_core_beam_bending
name: Tough-PLA lattice-core beam bending
organism: none (engineered FFF Tough-PLA beam with cubic, octet or BCC lattice core)
structure: Single- and double-row beams of 10 mm lattice cells (cubic, octet, body-centred
  cubic) at equal relative density, printed from Tough-PLA filament.
function: 'Engineered: a light printed beam whose bending peak load and post-peak
  behaviour are chosen by lattice topology.'
mechanism: In three-point bending the struts carry load until they buckle; angled
  struts (octet, BCC) give higher peaks and a gradual decline, vertical-only struts
  (cubic) the lowest peak. Octet is best as the beam widens, BCC for narrow single-row
  beams.
bio_scale_mm:
- 20.0
- 160.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence:
- Cubic, octet and BCC lattice beams and ISO 527 tensile coupons printed from Tough-PLA
  filament, Kutucu and Yalcin 2025
other_print_evidence: []
actuation:
- passive
parameters:
- name: unit_cell_mm
  min: 10
  max: 10
  unit: mm
  note: source cell size
- name: lattice_rows
  min: 1
  max: 2
  unit: count
  note: single and double row tested
- name: topology
  min: null
  max: null
  unit: null
  note: cubic, octet or BCC
- name: test_speed_mm_min
  min: 2
  max: 2
  unit: mm/min
  note: three-point bending, MTS 100 kN frame
references:
- doi: 10.16984/saufenbilder.1625576
  arxiv: null
  title: 'Three-Point Bending Behavior of 3D-Printed Tough-PLA Lattice Beams: Effects
    of Lattice Topology and Beam Width'
  year: 2025
  resolved: true
tags:
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: Opus escalation card for seed s005, from the abstract and full text 00. Not
  a snap mechanism; carded as printed stiffness data for a PLA backbone or a frame
  behind a snap strip, and as a source for the lattice options of pad_core and fin_ray.
  The paper names Tough-PLA filament and describes FFF as the route; the specimen
  length (16 cells) exceeds 150 mm, so a brick would use one or two cells. Hits 2,
  4, 5 and 6 of this seed are carded elsewhere (batch-04 seeds s006, s010, s015; batch
  2 t018; batch 3 j014) and were not carded again; hits 7 (pneumatic origami) and
  8 (simulation of deployable frames) were not carded. No embedded instructions found.
provenance:
  query: 3D printed bistable beam snap-through force PLA
  seed: s005
  source: s2
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Tough-PLA lattice-core beam bending

Organism: none (engineered FFF Tough-PLA beam with cubic, octet or BCC lattice core).

Structure. Single- and double-row beams of 10 mm lattice cells (cubic, octet, body-centred cubic) at equal relative density, printed from Tough-PLA filament.

Function. Engineered: a light printed beam whose bending peak load and post-peak behaviour are chosen by lattice topology.

Mechanism. In three-point bending the struts carry load until they buckle; angled struts (octet, BCC) give higher peaks and a gradual decline, vertical-only struts (cubic) the lowest peak. Octet is best as the beam widens, BCC for narrow single-row beams.

Scale: organism 20 to 160 mm; proposed brick 20 to 80 mm.

FDM evidence:
- Cubic, octet and BCC lattice beams and ISO 527 tensile coupons printed from Tough-PLA filament, Kutucu and Yalcin 2025

References:
- Three-Point Bending Behavior of 3D-Printed Tough-PLA Lattice Beams: Effects of Lattice Topology and Beam Width (2025), doi:10.16984/saufenbilder.1625576

Notes. Opus escalation card for seed s005, from the abstract and full text 00. Not a snap mechanism; carded as printed stiffness data for a PLA backbone or a frame behind a snap strip, and as a source for the lattice options of pad_core and fin_ray. The paper names Tough-PLA filament and describes FFF as the route; the specimen length (16 cells) exceeds 150 mm, so a brick would use one or two cells. Hits 2, 4, 5 and 6 of this seed are carded elsewhere (batch-04 seeds s006, s010, s015; batch 2 t018; batch 3 j014) and were not carded again; hits 7 (pneumatic origami) and 8 (simulation of deployable frames) were not carded. No embedded instructions found.
