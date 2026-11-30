---
id: blk_pseudo_mechanism_quad_multistable_cell
name: Pseudo-mechanism quad multistable cell
organism: none (engineered multistable unit cell of elastically coupled quadrilaterals)
structure: Eight or nine rigid quadrilateral panels joined by thin flexible hinges,
  designed by particle-swarm search so the cell moves along a near-zero-energy path;
  adding a ninth quad turns the path into a bistable or tristable energy landscape.
function: 'Engineered: a monolithic cell that sits in two or three stable shapes and
  can be tiled into multistable sheets.'
mechanism: The hinges are not ideal pivots, so the cell is a pseudo-mechanism whose
  low-energy motion is set by the quad geometry. Shaping the target energy curve to
  be non-monotonic gives two or three minima, so the printed cell snaps between them
  and stays without load.
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence:
- Bistable and tristable quad units printed in a flexible filament (filaflex), 10
  mm out-of-plane thickness, hinges at least 0.5 mm, Singh and van Hecke 2020 (arXiv
  2003.11239)
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: quad_count
  min: 8
  max: 9
  unit: count
  note: eight for the pseudo-mechanism, a ninth quad adds bi- or tristability
- name: hinge_thickness_mm
  min: 0.5
  max: 1.5
  unit: mm
  note: source minimum 0.5 mm; upper value my proposal for TPU 95A
- name: out_of_plane_thickness_mm
  min: 5
  max: 10
  unit: mm
  note: source 10 mm
- name: stable_states
  min: 2
  max: 3
  unit: count
  note: bistable and tristable units built
- name: cell_size_mm
  min: 30
  max: 80
  unit: mm
  note: my proposal; the cached text gives no overall size
references:
- doi: 10.1103/physrevlett.126.248002
  arxiv: '2003.11239'
  title: Design of pseudo-mechanisms and multistable units for mechanical metamaterials
  year: 2020
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.6
status: parked
restricted: false
notes: 'Opus escalation card for seed s003 (worker output failed the schema twice:
  cards without other_print_evidence), from hits/s003.json and full text 02. Filaflex
  is a TPU filament sold for FDM printers, which is why the build sits in fdm_evidence;
  the paper says 3D printing with flexible material (filaflex) and names no printer.
  No snap force in the cached text. Overlaps tip_bistable only in being bistable;
  the quad geometry is new. No embedded instructions found.'
provenance:
  query: multistable metamaterial printed
  seed: s003
  source: arxiv
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Pseudo-mechanism quad multistable cell

Organism: none (engineered multistable unit cell of elastically coupled quadrilaterals).

Structure. Eight or nine rigid quadrilateral panels joined by thin flexible hinges, designed by particle-swarm search so the cell moves along a near-zero-energy path; adding a ninth quad turns the path into a bistable or tristable energy landscape.

Function. Engineered: a monolithic cell that sits in two or three stable shapes and can be tiled into multistable sheets.

Mechanism. The hinges are not ideal pivots, so the cell is a pseudo-mechanism whose low-energy motion is set by the quad geometry. Shaping the target energy curve to be non-monotonic gives two or three minima, so the printed cell snaps between them and stays without load.

Scale: organism 30 to 80 mm; proposed brick 30 to 80 mm.

FDM evidence:
- Bistable and tristable quad units printed in a flexible filament (filaflex), 10 mm out-of-plane thickness, hinges at least 0.5 mm, Singh and van Hecke 2020 (arXiv 2003.11239)

References:
- Design of pseudo-mechanisms and multistable units for mechanical metamaterials (2020), doi:10.1103/physrevlett.126.248002

Notes. Opus escalation card for seed s003 (worker output failed the schema twice: cards without other_print_evidence), from hits/s003.json and full text 02. Filaflex is a TPU filament sold for FDM printers, which is why the build sits in fdm_evidence; the paper says 3D printing with flexible material (filaflex) and names no printer. No snap force in the cached text. Overlaps tip_bistable only in being bistable; the quad geometry is new. No embedded instructions found.
