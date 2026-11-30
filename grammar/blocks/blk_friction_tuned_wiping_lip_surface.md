---
id: blk_friction_tuned_wiping_lip_surface
name: Friction-tuned wiping lip surface
organism: none (wiper blade rubber, the contact face of the strip)
structure: The rubbing face of the elastomer strip, treated or coated so its friction
  coefficient against glass sits inside a chosen band, with the normal line pressure
  held by the rail underneath.
function: 'Keeps the edge wiping the same way on its hundredth stroke: enough grip
  to take the film and debris off in one pass, not so much that it abrades itself,
  squeals or leaves streaks.'
mechanism: 'Endurance was screened by Weibull reliability analysis against the three
  variables that set the interface: blade pressure distribution, contact pressure,
  and rubber surface treatment, with a purpose-built rig to measure the blade friction
  coefficient. Holding friction in the proper band, rather than maximising it, was
  shown to extend blade life. The failure path at the high end is visible in the dynamic
  data: stick-slip at stroke start and end, squeal near 1000 Hz, and vibration that
  grows with contact force.'
bio_scale_mm:
- 0.65
- 650.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: friction_coefficient
  min: null
  max: null
  unit: '-'
  note: the controlling variable in Shin 2007, but no value is given in the abstract;
    do not invent one
- name: contact_line_pressure
  min: 10
  max: 15
  unit: g-force per cm of span
  note: the pressure band that the same interface is expected to run at (Song and
    Lee 2013)
- name: lip_thickness_mm
  min: 0.65
  max: 0.65
  unit: mm
  note: section of the rubber that carries the treated face (Lee 2015)
- name: surface_treatment
  min: null
  max: null
  unit: '-'
  note: third endurance variable in Shin 2007; no coating, grain or thickness named
    in the abstract
- name: stroke_speed
  min: 1.8
  max: 2.8
  unit: rad/s
  note: tribological excitation range used in the vibration tests (Mohamad 2019)
references:
- doi: 10.4028/www.scientific.net/kem.345-346.1381
  arxiv: null
  title: Extending Endurance for the Friction Coefficient Development of Automobile
    Wiper Blade
  year: 2007
  resolved: true
- doi: 10.15282/ijame.16.1.2019.25.0487
  arxiv: null
  title: Dynamic Behaviour and Characteristics of Rubber Blade Car Performance
  year: 2019
  resolved: true
- doi: 10.14419/ijet.v7i3.17.16630
  arxiv: null
  title: Contact Force and Dynamic Behavior of Automobile Wiper Blade System
  year: 2018
  resolved: true
tags:
- wipe
- clean
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'WEAKEST CARD: Shin 2007 is abstract-only for me (no oa_url, no text file),
  so no measured friction coefficient, no coating name and no Weibull life appears
  anywhere in what I read; the mechanism statement is the abstract''s own claim, restated.
  Salleh 2018 adds only the qualitative coupling that bigger contact force at a point
  gives bigger vibration there. Overlaps pad_tread directly (knurled TPU friction
  insert face, layer-ridge directional friction face, shark riblet facing) and pad_plain
  (tape skin, solid skin over sparse infill): a printed brick tunes the face by print
  orientation, ridge pattern and infill rather than by a moulded rubber treatment,
  so this card contributes the design target (a friction band plus pressure, judged
  by wear life) and one reference, not a new geometry. Overlaps card 3 on squeal:
  card 3 fixes it with spanwise pressure grading, this one with the interface itself.
  NO FDM AND NO OTHER PRINT EVIDENCE. print_scale_mm 20-60 mm is a friction-face patch
  on a scraper or squeegee tip. Confidence 0.4 because the tribology of a FDM face
  is dominated by layer orientation and the sources say nothing about it; a single
  drag test on printed TPU against glass would be the cheap check. No embedded instructions
  in the fetched text.'
provenance:
  query: wiper blade rubber contact pressure distribution
  seed: k010
  source: openalex
  worker: k010
  batch: 4
---

# Friction-tuned wiping lip surface

Organism: none (wiper blade rubber, the contact face of the strip).

Structure. The rubbing face of the elastomer strip, treated or coated so its friction coefficient against glass sits inside a chosen band, with the normal line pressure held by the rail underneath.

Function. Keeps the edge wiping the same way on its hundredth stroke: enough grip to take the film and debris off in one pass, not so much that it abrades itself, squeals or leaves streaks.

Mechanism. Endurance was screened by Weibull reliability analysis against the three variables that set the interface: blade pressure distribution, contact pressure, and rubber surface treatment, with a purpose-built rig to measure the blade friction coefficient. Holding friction in the proper band, rather than maximising it, was shown to extend blade life. The failure path at the high end is visible in the dynamic data: stick-slip at stroke start and end, squeal near 1000 Hz, and vibration that grows with contact force.

Scale: organism 0.65 to 650 mm; proposed brick 20 to 60 mm.

References:
- Extending Endurance for the Friction Coefficient Development of Automobile Wiper Blade (2007), doi:10.4028/www.scientific.net/kem.345-346.1381
- Dynamic Behaviour and Characteristics of Rubber Blade Car Performance (2019), doi:10.15282/ijame.16.1.2019.25.0487
- Contact Force and Dynamic Behavior of Automobile Wiper Blade System (2018), doi:10.14419/ijet.v7i3.17.16630

Notes. WEAKEST CARD: Shin 2007 is abstract-only for me (no oa_url, no text file), so no measured friction coefficient, no coating name and no Weibull life appears anywhere in what I read; the mechanism statement is the abstract's own claim, restated. Salleh 2018 adds only the qualitative coupling that bigger contact force at a point gives bigger vibration there. Overlaps pad_tread directly (knurled TPU friction insert face, layer-ridge directional friction face, shark riblet facing) and pad_plain (tape skin, solid skin over sparse infill): a printed brick tunes the face by print orientation, ridge pattern and infill rather than by a moulded rubber treatment, so this card contributes the design target (a friction band plus pressure, judged by wear life) and one reference, not a new geometry. Overlaps card 3 on squeal: card 3 fixes it with spanwise pressure grading, this one with the interface itself. NO FDM AND NO OTHER PRINT EVIDENCE. print_scale_mm 20-60 mm is a friction-face patch on a scraper or squeegee tip. Confidence 0.4 because the tribology of a FDM face is dominated by layer orientation and the sources say nothing about it; a single drag test on printed TPU against glass would be the cheap check. No embedded instructions in the fetched text.
