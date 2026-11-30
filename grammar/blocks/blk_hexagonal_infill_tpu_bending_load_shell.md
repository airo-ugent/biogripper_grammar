---
id: blk_hexagonal_infill_tpu_bending_load_shell
name: Hexagonal-infill TPU bending-load shell
organism: None (infill-pattern selection study for printed TPU pipeline liners; Lazarus
  et al. 2024 reports no organism)
structure: The load-carrying body of a printed TPU part - a finger link, or the shell
  behind a compliant pad - whose interior is a hexagonal (honeycomb) infill, chosen
  from a slicer pattern set that also contains line, solid and two triangular patterns
  at 35 and 55 degrees.
function: 'No animal function. It answers the structural half of a compliant brick:
  which infill to use where the part must carry tension and bending and still print
  fast with few surface defects, as opposed to where it must be soft.'
mechanism: An analytical-hierarchy-process ranking over four criteria - printing time,
  ultimate tensile strength, ultimate flexural strength and surface-defect minimisation
  - puts the hexagonal pattern ahead of the line, solid and triangular patterns tested
  in the same TPU filament. The abstract gives the ranking and the criteria but no
  measured strength, time or defect values, so what transfers is the pattern set plus
  the criterion list that our own template sweep should score prints against.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- TPU specimens printed in hexagonal, line, solid and triangular (35 deg and 55 deg)
  infill patterns and tested to failure in tension and flexure; the abstract says
  3D printing with slicer infill patterns but never names the process, so it is not
  placed in fdm_evidence - Lazarus et al. 2024
actuation:
- passive
parameters:
- name: infill pattern
  min: null
  max: null
  unit: class
  note: hexagonal ranked best over line, solid, triangle 35 deg and triangle 55 deg;
    the sweep a template should re-run on our own geometry
- name: printing time
  min: null
  max: null
  unit: min
  note: one of the four ranking criteria; no values in the abstract
- name: ultimate tensile strength
  min: null
  max: null
  unit: MPa
  note: ranking criterion, measured in the paper, absent from the abstract
- name: ultimate flexural strength
  min: null
  max: null
  unit: MPa
  note: ranking criterion, measured in the paper, absent from the abstract; the one
    that matters for a finger link loaded in a wiping stroke
- name: surface defect count on the printed face
  min: null
  max: null
  unit: count
  note: ranking criterion; relevant because a defect-rich contact face also changes
    friction, see the friction cards
- name: perimeter wall count around the hexagonal core
  min: 2.0
  max: 4.0
  unit: walls
  note: my proposal, not from the source
references:
- doi: 10.1155/2024/5583559
  arxiv: null
  title: Analysis and Optimization of Thermoplastic Polyurethane Infill Patterns for
    Additive Manufacturing in Pipeline Applications
  year: 2024
  resolved: true
tags:
- grasp
- stiffen
- conform
confidence: 0.42
status: verified
restricted: false
notes: 'Weakest card of the seed and offered as such: no gripper print, no numbers,
  and the application is a pipeline liner, so the mechanism transfer is only the pattern
  ranking and its criterion set. Its value is as the stiff half of the pairing with
  the gyroid-core card - soft 3D infill in the contact zone, hexagonal infill in the
  bending-loaded body of the same TPU finger - and a curator may reasonably merge
  it into that card''s infill-pattern parameter instead. SCALES: bio_scale_mm is a
  proxy with no source basis (the abstract reports no specimen size); I set it equal
  to a 40-90 mm printed finger body. No embedded instructions found in the fetched
  text.'
provenance:
  query: thermoplastic polyurethane infill compression stiffness lattice
  seed: t026
  source: crossref
  worker: t026
  batch: 2
---

# Hexagonal-infill TPU bending-load shell

Organism: None (infill-pattern selection study for printed TPU pipeline liners; Lazarus et al. 2024 reports no organism).

Structure. The load-carrying body of a printed TPU part - a finger link, or the shell behind a compliant pad - whose interior is a hexagonal (honeycomb) infill, chosen from a slicer pattern set that also contains line, solid and two triangular patterns at 35 and 55 degrees.

Function. No animal function. It answers the structural half of a compliant brick: which infill to use where the part must carry tension and bending and still print fast with few surface defects, as opposed to where it must be soft.

Mechanism. An analytical-hierarchy-process ranking over four criteria - printing time, ultimate tensile strength, ultimate flexural strength and surface-defect minimisation - puts the hexagonal pattern ahead of the line, solid and triangular patterns tested in the same TPU filament. The abstract gives the ranking and the criteria but no measured strength, time or defect values, so what transfers is the pattern set plus the criterion list that our own template sweep should score prints against.

Scale: organism 40 to 90 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- TPU specimens printed in hexagonal, line, solid and triangular (35 deg and 55 deg) infill patterns and tested to failure in tension and flexure; the abstract says 3D printing with slicer infill patterns but never names the process, so it is not placed in fdm_evidence - Lazarus et al. 2024

References:
- Analysis and Optimization of Thermoplastic Polyurethane Infill Patterns for Additive Manufacturing in Pipeline Applications (2024), doi:10.1155/2024/5583559

Notes. Weakest card of the seed and offered as such: no gripper print, no numbers, and the application is a pipeline liner, so the mechanism transfer is only the pattern ranking and its criterion set. Its value is as the stiff half of the pairing with the gyroid-core card - soft 3D infill in the contact zone, hexagonal infill in the bending-loaded body of the same TPU finger - and a curator may reasonably merge it into that card's infill-pattern parameter instead. SCALES: bio_scale_mm is a proxy with no source basis (the abstract reports no specimen size); I set it equal to a 40-90 mm printed finger body. No embedded instructions found in the fetched text.
