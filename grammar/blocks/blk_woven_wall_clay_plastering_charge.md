---
id: blk_woven_wall_clay_plastering_charge
name: Woven-wall clay plastering charge
organism: Ploceus philippinus (Baya Weaver)
structure: Males take damp clay in the bill and press it into the walls of the helmet-stage
  nest, plastering the woven fibre shell; 95% of helmet-stage nests carry clay, with
  a deposit of 5.1 to 5.8 g dry weight per nest.
function: The plaster seals and stiffens the woven shell and closes its gaps, and
  the bird re-plasters damaged walls across a build that runs 6 to 48 days.
mechanism: 'A pinch of paste is held between the mandibles and squeezed off as the
  bill is drawn across the fibres: the fibre array scrapes the charge off and wicks
  it into the interstices, so one pass both meters the medium and spreads it over
  a curved surface. The wetted layer then dries to a skin that raises the wall''s
  bending stiffness. Read as a brick, it is a soft pad backed by a paste reservoir
  whose face holes are metered by the wiping contact, charging a concave or textured
  target with an abrasive or cleaning paste as the gripper strokes it.'
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: paste charge per nest
  min: 5.1
  max: 5.8
  unit: g
  note: dry clay mass reported by Pandian 2023; use it to size a printed reservoir
- name: reservoir thickness
  min: 1
  max: 4
  unit: mm
  note: estimate behind a metering face
- name: metering hole diameter
  min: 1
  max: 3
  unit: mm
  note: estimate; must bridge the woven gap it feeds
- name: hole area fraction of face
  min: 10
  max: 35
  unit: '%'
  note: estimate; sets the delivered areal dose
- name: pad face curvature radius
  min: 20
  max: 80
  unit: mm
  note: matches nest-wall and bowl curvature, task S2
- name: gap the paste must bridge
  min: 2
  max: 8
  unit: mm
  note: inter-fibre spacing of the wall being plastered; estimate
- name: areal dose
  min: 0.05
  max: 0.15
  unit: g/cm2
  note: derived from the reported mass over a plausible helmet wall area, not a source
    value
- name: recharge cycles per build
  min: 2
  max: null
  unit: count
  note: the bird re-plasters repeatedly over 6-48 days; the source gives no cycle
    count
references:
- doi: 10.11609/jott.8149.15.9.23843-23856
  arxiv: null
  title: 'Nest construction and repairing habits of Baya Weaver Ploceus philippinus
    (Aves: Passeriformes: Ploceidae) in the agricultural landscape of Villupuram District,
    Tamil Nadu, India'
  year: 2023
  resolved: true
tags:
- wipe
- clean
- conform
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'The source is a field natural-history survey: it reports clay presence, dry
  mass, pH 9 and repair behaviour, and says nothing about contact mechanics, so the
  paste-metering model and the pad geometry are my inference and unverified - read
  the low confidence as about the mechanism, not the printability. Nothing in the
  library carries a bulk medium: pad_pocket is a Hall taxel pocket, pad_plain is bare,
  so the natural home is a media-charged pad variant of the pad family for tasks S2
  (concave bowl) and S4 (inside corner). Worth noting for material choice: the bird''s
  clay is alkaline at pH 9, and an alkaline cleaning paste is exactly what a printed
  reservoir would have to tolerate, so check filament and adhesive resistance to alkaline
  slurry. No print evidence in any process; print_scale_mm chosen as a fingertip pad
  that still reads as one charge of paste.'
provenance:
  query: weaver bird knot nest building
  seed: s190
  source: openalex
  worker: s190
  batch: 1
---

# Woven-wall clay plastering charge

Organism: Ploceus philippinus (Baya Weaver).

Structure. Males take damp clay in the bill and press it into the walls of the helmet-stage nest, plastering the woven fibre shell; 95% of helmet-stage nests carry clay, with a deposit of 5.1 to 5.8 g dry weight per nest.

Function. The plaster seals and stiffens the woven shell and closes its gaps, and the bird re-plasters damaged walls across a build that runs 6 to 48 days.

Mechanism. A pinch of paste is held between the mandibles and squeezed off as the bill is drawn across the fibres: the fibre array scrapes the charge off and wicks it into the interstices, so one pass both meters the medium and spreads it over a curved surface. The wetted layer then dries to a skin that raises the wall's bending stiffness. Read as a brick, it is a soft pad backed by a paste reservoir whose face holes are metered by the wiping contact, charging a concave or textured target with an abrasive or cleaning paste as the gripper strokes it.

Scale: organism 8 to 25 mm; proposed brick 25 to 60 mm.

References:
- Nest construction and repairing habits of Baya Weaver Ploceus philippinus (Aves: Passeriformes: Ploceidae) in the agricultural landscape of Villupuram District, Tamil Nadu, India (2023), doi:10.11609/jott.8149.15.9.23843-23856

Notes. The source is a field natural-history survey: it reports clay presence, dry mass, pH 9 and repair behaviour, and says nothing about contact mechanics, so the paste-metering model and the pad geometry are my inference and unverified - read the low confidence as about the mechanism, not the printability. Nothing in the library carries a bulk medium: pad_pocket is a Hall taxel pocket, pad_plain is bare, so the natural home is a media-charged pad variant of the pad family for tasks S2 (concave bowl) and S4 (inside corner). Worth noting for material choice: the bird's clay is alkaline at pH 9, and an alkaline cleaning paste is exactly what a printed reservoir would have to tolerate, so check filament and adhesive resistance to alkaline slurry. No print evidence in any process; print_scale_mm chosen as a fingertip pad that still reads as one charge of paste.
