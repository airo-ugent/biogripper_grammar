---
id: blk_hollow_ladybird_hindwing_vein_frame
name: Hollow ladybird hindwing vein frame
organism: Harmonia axyridis (Asian ladybird, harlequin ladybug)
structure: The main hindwing veins are hollow tubes rather than solid rods, seen by
  Song's team through a slicing test and inverted fluorescence microscopy, and their
  loop geometry (an arc-shaped mediocubital loop and the radiomedial loop) was used
  to build a 3-D wing-frame model with a deliberately hollow main frame.
function: It keeps the load-bearing frame light while still stiff enough for flight,
  and the hollow section tolerates the repeated deformation of folding and unfolding
  at the same sites.
mechanism: A closed tube puts its material far from the neutral axis, so bending stiffness
  per unit mass is high for a given wall. Closing that tube into a loop makes an arch
  that carries span loads, and - matching Saito's micro-CT on C. septempunctata -
  it can accommodate folding by rolling rather than kinking. Low mass also means the
  elastic return is fast enough to open the wing within about 0.1 s.
bio_scale_mm:
- 8.0
- 14.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: hollow fraction of the rib section
  min: null
  max: null
  unit: '-'
  note: Song 2021 states the main veins are hollow and that the wing frame was modelled
    hollow to cut mass and help folding, but the abstract gives no dimensions
- name: printed rib infill
  min: 0
  max: 25
  unit: '%'
  note: my proposed sweep for an equivalent hollow section; the source names no value
- name: wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: set by FDM wall count (2-6 perimeters at a 0.4 mm nozzle), not by a source
    measurement
- name: loop arch depth to span ratio
  min: 0.05
  max: 0.25
  unit: '-'
  note: follows the arc shape of the MCL/RML loops drawn by Saito 2017 and Song 2021;
    neither gives a ratio
references:
- doi: 10.1109/3m-nano49087.2021.9599793
  arxiv: null
  title: Bionic deployable wing design based on Asian ladybird beetle
  year: 2021
  resolved: true
- doi: 10.1073/pnas.1620612114
  arxiv: null
  title: Investigation of hindwing folding in ladybird beetles by artificial elytron
    transplantation and microcomputed tomography
  year: 2017
  resolved: true
tags:
- stiffen
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: ''Elytra hollow-column sandwich core'' (hollow columns under a stiff
  skin), ''Fish fin ray (lepidotrichia)'' (tubular load-bearing ribs), ''Noded hollow
  stem spring joint'', ''Constant-lumen instrument bore through...'' and the retractable-sheath
  bricks. IMPORTANT CONTRADICTION between sources: Saito 2017 micro-CT on C. septempunctata
  found NO inner cavity in the anterior-margin supporting veins at crease/vein crossings,
  while Song 2021 reports the main veins of H. axyridis as hollow. Different species
  and different vein sets may reconcile it, but a printed template should not assume
  either. Confidence is low for that reason, and because this card rests on one conference
  abstract plus a passing sentence in Saito: static analysis ''showed the significant
  factors'' but the abstract names none, so every parameter above is my proposal.
  Song 2021 and Shi 2024 both stop at a designed/simulated frame and name no fabrication
  process, so both evidence lists are empty. bio_scale_mm inferred from body size;
  no dimension is reported.'
provenance:
  query: ladybird beetle hindwing folding
  seed: b009
  source: s2
  worker: b009
  batch: 3
---

# Hollow ladybird hindwing vein frame

Organism: Harmonia axyridis (Asian ladybird, harlequin ladybug).

Structure. The main hindwing veins are hollow tubes rather than solid rods, seen by Song's team through a slicing test and inverted fluorescence microscopy, and their loop geometry (an arc-shaped mediocubital loop and the radiomedial loop) was used to build a 3-D wing-frame model with a deliberately hollow main frame.

Function. It keeps the load-bearing frame light while still stiff enough for flight, and the hollow section tolerates the repeated deformation of folding and unfolding at the same sites.

Mechanism. A closed tube puts its material far from the neutral axis, so bending stiffness per unit mass is high for a given wall. Closing that tube into a loop makes an arch that carries span loads, and - matching Saito's micro-CT on C. septempunctata - it can accommodate folding by rolling rather than kinking. Low mass also means the elastic return is fast enough to open the wing within about 0.1 s.

Scale: organism 8 to 14 mm; proposed brick 50 to 120 mm.

References:
- Bionic deployable wing design based on Asian ladybird beetle (2021), doi:10.1109/3m-nano49087.2021.9599793
- Investigation of hindwing folding in ladybird beetles by artificial elytron transplantation and microcomputed tomography (2017), doi:10.1073/pnas.1620612114

Notes. Overlap: 'Elytra hollow-column sandwich core' (hollow columns under a stiff skin), 'Fish fin ray (lepidotrichia)' (tubular load-bearing ribs), 'Noded hollow stem spring joint', 'Constant-lumen instrument bore through...' and the retractable-sheath bricks. IMPORTANT CONTRADICTION between sources: Saito 2017 micro-CT on C. septempunctata found NO inner cavity in the anterior-margin supporting veins at crease/vein crossings, while Song 2021 reports the main veins of H. axyridis as hollow. Different species and different vein sets may reconcile it, but a printed template should not assume either. Confidence is low for that reason, and because this card rests on one conference abstract plus a passing sentence in Saito: static analysis 'showed the significant factors' but the abstract names none, so every parameter above is my proposal. Song 2021 and Shi 2024 both stop at a designed/simulated frame and name no fabrication process, so both evidence lists are empty. bio_scale_mm inferred from body size; no dimension is reported.
