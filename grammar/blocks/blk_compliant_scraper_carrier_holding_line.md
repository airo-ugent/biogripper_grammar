---
id: blk_compliant_scraper_carrier_holding_line
name: Compliant scraper carrier holding line contact
organism: None reported (window-cleaning robot end-effectors; the sources give a machine,
  not an organism)
structure: 'A short compliant link between the finger and a rigid or semi-rigid scraper
  blade: the blade is hung off the mount so it can tilt about an axis along its own
  edge and move along the surface normal. In the machines the same function is a linear
  stage in the normal direction, with the scrubber and the blade each carried so both
  can stay pressed separately.'
function: Keeps a scraping or wiping edge in contact with a panel that is curved,
  concave, or interrupted by frame beads, without needing force control on every stroke.
  It also lets the head ride over a protruding frame instead of jamming or gouging
  the surface.
mechanism: 'The mount is much softer along the surface normal than along the stroke,
  so the press force comes from the carrier''s own deflection rather than from the
  arm''s position accuracy. The sources decouple the same two degrees: a normal-direction
  actuator lifts the head over frame obstacles while the cleaning unit stays on the
  glass, and a force-compliant head both locates the pane and cleans it. Printed as
  one monolithic TPU part, the carrier is a flexure whose blade angle changes with
  load.'
bio_scale_mm:
- 40.0
- 200.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
- pneumatic
parameters:
- name: normal_compliance_travel_mm
  min: 2
  max: 10
  unit: mm
  note: Proposed normal travel; sized to the frame beads and panel steps the sources
    require the head to ride over.
- name: stepover_height_mm
  min: 1
  max: 8
  unit: mm
  note: Proposed obstacle height the carrier clears without losing the next stroke;
    sources name window-frame protrusions but give no number.
- name: flexure_wall_thickness_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: Proposed TPU wall for a monolithic flexure; below about 0.8 mm the edge deflects
    uncontrollably at a 0.4 mm nozzle.
- name: normal_direction_stiffness_N_per_mm
  min: 0.5
  max: 5
  unit: N/mm
  note: Proposed soft axis; must be low enough that a 2-20 N press deflects it visibly.
- name: stroke_direction_stiffness_ratio
  min: 5
  max: 30
  unit: ratio
  note: Proposed ratio of in-stroke to normal stiffness, so the blade does not skip
    sideways during a wipe.
- name: blade_tilt_range_deg
  min: 0
  max: 30
  unit: deg
  note: Proposed free tilt of the blade about its own edge under load, which is what
    keeps the line contact on a curved panel.
- name: carrier_to_blade_length_mm
  min: 15
  max: 45
  unit: mm
  note: Proposed stand-off; longer gives more tilt compliance at the same wall thickness.
references:
- doi: 10.1109/acc.1994.751894
  arxiv: null
  title: Robot control system for window cleaning
  year: 2005
  resolved: true
- doi: 10.3390/inventions2030018
  arxiv: null
  title: A Novel Nested Reconfigurable Approach for a Glass Façade Cleaning Robot
  year: 2017
  resolved: true
- doi: 10.1109/iros.2010.5649537
  arxiv: null
  title: 'SkyScraper-I: Tethered whole windows cleaning robot'
  year: 2010
  resolved: true
- doi: 10.1109/access.2021.3103757
  arxiv: null
  title: A Survey on Techniques and Applications of Window-Cleaning Robots
  year: 2021
  resolved: true
tags:
- scrape
- wipe
- conform
- clean
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Second card from the same seed and the same caveat: no FDM or any other print
  evidence, so it does not meet the class requirement; it also leans on the batch''s
  ''TPU and PETG compliant elements'' class more than on bristles. It is worth keeping
  if the curator wants a printed interface brick between a jaw and a swap-in scraper,
  which the library does not have: nearest overlaps are blk_compliant_cleaning_head_for_confined
  (a compliant cleaning head, but for bowls rather than for holding line contact on
  a vertical panel), blk_one_way_compliant_fingertip_edge and the flexure family (hinge
  compliance, not a loaded contact keeper), and blk_tip_nail_scoop''s nail-backed
  lip bricks (edge geometry, not compliance). Evidence per source: the 1994 abstract
  describes a compliant combined datuming and cleaning head with force and compliance
  control, which is exactly a passively compliant tool mount; the 2017 text describes
  a normal-direction linear actuator to avoid protruding window frames while the cleaning
  unit stays touching the glass, with scrubber and squeegee individually controlled;
  the 2010 abstract describes a squeegee sliding mechanism carried on a rod clamped
  between the upper and lower window frames, i.e. a frame-referenced carriage; the
  2021 survey abstract only lists cleaning and locomotion mechanisms as review categories,
  cited here for context, and I read its abstract and nothing else. bio_scale_mm is
  not source-reported - the schema needs two numbers, so it carries an order-of-magnitude
  estimate of the machine''s tool head; print_scale_mm is my proposal for a fingertip
  carrier (20-60 mm) and is justified in that field''s note. pneumatic is listed among
  actuation options only because the sources'' normal-direction press is realised
  with pressure or linear stages on those machines; a printed TPU version needs no
  actuator and could be ''passive'' alone. The 10.1109/acc.1994.751894 year is copied
  as the hit reports it (2005) although the DOI is a 1994 ACC paper.'
provenance:
  query: robotic window cleaning squeegee
  seed: p020
  source: openalex
  worker: p020
  batch: 3
---

# Compliant scraper carrier holding line contact

Organism: None reported (window-cleaning robot end-effectors; the sources give a machine, not an organism).

Structure. A short compliant link between the finger and a rigid or semi-rigid scraper blade: the blade is hung off the mount so it can tilt about an axis along its own edge and move along the surface normal. In the machines the same function is a linear stage in the normal direction, with the scrubber and the blade each carried so both can stay pressed separately.

Function. Keeps a scraping or wiping edge in contact with a panel that is curved, concave, or interrupted by frame beads, without needing force control on every stroke. It also lets the head ride over a protruding frame instead of jamming or gouging the surface.

Mechanism. The mount is much softer along the surface normal than along the stroke, so the press force comes from the carrier's own deflection rather than from the arm's position accuracy. The sources decouple the same two degrees: a normal-direction actuator lifts the head over frame obstacles while the cleaning unit stays on the glass, and a force-compliant head both locates the pane and cleans it. Printed as one monolithic TPU part, the carrier is a flexure whose blade angle changes with load.

Scale: organism 40 to 200 mm; proposed brick 20 to 60 mm.

References:
- Robot control system for window cleaning (2005), doi:10.1109/acc.1994.751894
- A Novel Nested Reconfigurable Approach for a Glass Façade Cleaning Robot (2017), doi:10.3390/inventions2030018
- SkyScraper-I: Tethered whole windows cleaning robot (2010), doi:10.1109/iros.2010.5649537
- A Survey on Techniques and Applications of Window-Cleaning Robots (2021), doi:10.1109/access.2021.3103757

Notes. Second card from the same seed and the same caveat: no FDM or any other print evidence, so it does not meet the class requirement; it also leans on the batch's 'TPU and PETG compliant elements' class more than on bristles. It is worth keeping if the curator wants a printed interface brick between a jaw and a swap-in scraper, which the library does not have: nearest overlaps are blk_compliant_cleaning_head_for_confined (a compliant cleaning head, but for bowls rather than for holding line contact on a vertical panel), blk_one_way_compliant_fingertip_edge and the flexure family (hinge compliance, not a loaded contact keeper), and blk_tip_nail_scoop's nail-backed lip bricks (edge geometry, not compliance). Evidence per source: the 1994 abstract describes a compliant combined datuming and cleaning head with force and compliance control, which is exactly a passively compliant tool mount; the 2017 text describes a normal-direction linear actuator to avoid protruding window frames while the cleaning unit stays touching the glass, with scrubber and squeegee individually controlled; the 2010 abstract describes a squeegee sliding mechanism carried on a rod clamped between the upper and lower window frames, i.e. a frame-referenced carriage; the 2021 survey abstract only lists cleaning and locomotion mechanisms as review categories, cited here for context, and I read its abstract and nothing else. bio_scale_mm is not source-reported - the schema needs two numbers, so it carries an order-of-magnitude estimate of the machine's tool head; print_scale_mm is my proposal for a fingertip carrier (20-60 mm) and is justified in that field's note. pneumatic is listed among actuation options only because the sources' normal-direction press is realised with pressure or linear stages on those machines; a printed TPU version needs no actuator and could be 'passive' alone. The 10.1109/acc.1994.751894 year is copied as the hit reports it (2005) although the DOI is a 1994 ACC paper.
