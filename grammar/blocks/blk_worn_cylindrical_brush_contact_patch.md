---
id: blk_worn_cylindrical_brush_contact_patch
name: Worn cylindrical brush contact-patch force
organism: none - road-sweeper cylindrical brush working body (radial pile bristles)
  pressed into the surface by a hydraulic-pneumatic accumulator
structure: A rotating drum carrying rows of elastic pile whose tips shorten as they
  wear, so the brush's actual radius shrinks and its bristles get shorter and stiffer
  with service time. Pressed radially into the surface, the outer bristles deflect
  into a rectangular contact spot whose width is set by the pressing force.
function: Sweeps grit and dust off a road surface into the machine's inlet; the cleaning
  quality and the pile's wear rate are both best at one particular contact-spot width,
  which is why the press-down force is a controlled setting rather than a fixed build
  dimension.
mechanism: The bristle array acts as a parallel set of cantilevers, giving the brush
  a mean stiffness coefficient that rises as the pile wears, so the force needed to
  reach a target contact width changes with wear state. The machine holds that width
  by setting the pressing force through the accumulator outlet pressure at the brush
  arm. Too little force on a worn brush narrows the swept stripe and cleans worse;
  too much raises the wear intensity of the pile.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- pneumatic
parameters:
- name: contact_spot_width_mm
  min: null
  max: null
  unit: mm
  note: 'the controlled variable: one most-favourable width balances cleaning quality
    against pile wear intensity; no numeric value in the abstract'
- name: pressing_force_N
  min: null
  max: null
  unit: N
  note: required force re-tuned for each wear degree to hold the contact-spot width,
    set via accumulator outlet pressure; no numeric value in the abstract
- name: brush_mean_stiffness_N_per_mm
  min: null
  max: null
  unit: N/mm
  note: average stiffness coefficient of the brush working body, reported to rise
    with pile wear degree
- name: pile_wear_degree_pct
  min: null
  max: null
  unit: '%'
  note: independent variable behind every curve in the paper; drives actual radius,
    stiffness and required pressing force
- name: brush_actual_radius_mm
  min: null
  max: null
  unit: mm
  note: actual (worn) radius of the cylindrical brush, reported as a function of wear
    degree
- name: target_interface_shear_MPa
  min: null
  max: 0.11
  unit: MPa
  note: 'comparator from 10.3390/act13020049: about 0.11 MPa peak shear on the target
    surface dislodged pipe scale at 15 deg incidence and 12-13x nozzle-outlet-diameter
    standoff (about 25 mm); a brick-sized brush should reach at least this per-bristle
    contact pressure'
references:
- doi: 10.26518/2071-7296-2021-18-1-106-119
  arxiv: null
  title: Study of cylindrical brush wear effect on its elastic characteristics, on
    required pressing force and on pressure at the outlet of hydraulic pneumatic accumulator
    for controlling position of chipping working body
  year: 2021
  resolved: true
- doi: 10.3390/act13020049
  arxiv: null
  title: Study on Dynamic Characteristics of Pipeline Jet Cleaning Robot
  year: 2024
  resolved: true
- doi: 10.1109/access.2021.3103757
  arxiv: null
  title: A Survey on Techniques and Applications of Window-Cleaning Robots
  year: 2021
  resolved: true
- doi: 10.1002/rob.22515
  arxiv: null
  title: 'Cleaning Robots: A Review of Sensor Technologies and Intelligent Control
    Strategies for Cleaning'
  year: 2025
  resolved: true
tags:
- brush
- clean
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Design law for the class rather than a new geometry: press a bristle array
  for a constant swept stripe, and re-set the force as the bristles wear, because
  wear shortens the pile and raises the mean stiffness. Tsekhosh 2021 gives relationships,
  not numbers - no numeric pressing force (N), contact-spot width (mm), stiffness
  coefficient or brush radius appears in the abstract we hold, so those parameters
  are null by disclosure rather than omission; the qualitative chain reported is pile
  wear changes the elastic characteristics, wear degree vs actual radius, contact-spot
  width vs brush deformation at different wear, average stiffness coefficient vs wear,
  and required pressing force vs wear at several contact-patch widths. Yan 2024 (abstract
  only) is used purely as an adhesion-strength comparator; the window-cleaning survey
  and the cleaning-robot review are abstract-only context (facade robots reviewed
  for locomotion, adhesion and cleaning mechanisms; the review covers walls, staircases,
  pools, tanks, ducts and windows, the reach targets for our gripper). Overlaps pad_bristle
  (bristles), whose existing ''softer bristles clean better while wearing'' source
  hints at the same wear trade-off; this card adds the force/wear relation and the
  accumulator-based force control, which a printed version could replace with a spring-loaded
  compliant mount. Also feeds pad_core''s lamella arrays, which need the same press-for-a-set-deflection
  rule. bio_scale_mm [0,0] means no reference on this card reports a functional-unit
  dimension. print_scale_mm 40-90 mm is my proposal: a fingertip-length brush band
  over a 20-30 mm core, keeping the library''s 1-3 mm bristle pitch and 2-8 mm bristle
  height printable in TPU 95A. No FDM print evidence anywhere in this seed. No embedded
  instructions found.'
provenance:
  query: cylindrical brush cleaning robot contact force
  seed: w011
  source: openalex
  worker: w011
  batch: 4
---

# Worn cylindrical brush contact-patch force

Organism: none - road-sweeper cylindrical brush working body (radial pile bristles) pressed into the surface by a hydraulic-pneumatic accumulator.

Structure. A rotating drum carrying rows of elastic pile whose tips shorten as they wear, so the brush's actual radius shrinks and its bristles get shorter and stiffer with service time. Pressed radially into the surface, the outer bristles deflect into a rectangular contact spot whose width is set by the pressing force.

Function. Sweeps grit and dust off a road surface into the machine's inlet; the cleaning quality and the pile's wear rate are both best at one particular contact-spot width, which is why the press-down force is a controlled setting rather than a fixed build dimension.

Mechanism. The bristle array acts as a parallel set of cantilevers, giving the brush a mean stiffness coefficient that rises as the pile wears, so the force needed to reach a target contact width changes with wear state. The machine holds that width by setting the pressing force through the accumulator outlet pressure at the brush arm. Too little force on a worn brush narrows the swept stripe and cleans worse; too much raises the wear intensity of the pile.

Scale: organism 0 to 0 mm; proposed brick 40 to 90 mm.

References:
- Study of cylindrical brush wear effect on its elastic characteristics, on required pressing force and on pressure at the outlet of hydraulic pneumatic accumulator for controlling position of chipping working body (2021), doi:10.26518/2071-7296-2021-18-1-106-119
- Study on Dynamic Characteristics of Pipeline Jet Cleaning Robot (2024), doi:10.3390/act13020049
- A Survey on Techniques and Applications of Window-Cleaning Robots (2021), doi:10.1109/access.2021.3103757
- Cleaning Robots: A Review of Sensor Technologies and Intelligent Control Strategies for Cleaning (2025), doi:10.1002/rob.22515

Notes. Design law for the class rather than a new geometry: press a bristle array for a constant swept stripe, and re-set the force as the bristles wear, because wear shortens the pile and raises the mean stiffness. Tsekhosh 2021 gives relationships, not numbers - no numeric pressing force (N), contact-spot width (mm), stiffness coefficient or brush radius appears in the abstract we hold, so those parameters are null by disclosure rather than omission; the qualitative chain reported is pile wear changes the elastic characteristics, wear degree vs actual radius, contact-spot width vs brush deformation at different wear, average stiffness coefficient vs wear, and required pressing force vs wear at several contact-patch widths. Yan 2024 (abstract only) is used purely as an adhesion-strength comparator; the window-cleaning survey and the cleaning-robot review are abstract-only context (facade robots reviewed for locomotion, adhesion and cleaning mechanisms; the review covers walls, staircases, pools, tanks, ducts and windows, the reach targets for our gripper). Overlaps pad_bristle (bristles), whose existing 'softer bristles clean better while wearing' source hints at the same wear trade-off; this card adds the force/wear relation and the accumulator-based force control, which a printed version could replace with a spring-loaded compliant mount. Also feeds pad_core's lamella arrays, which need the same press-for-a-set-deflection rule. bio_scale_mm [0,0] means no reference on this card reports a functional-unit dimension. print_scale_mm 40-90 mm is my proposal: a fingertip-length brush band over a 20-30 mm core, keeping the library's 1-3 mm bristle pitch and 2-8 mm bristle height printable in TPU 95A. No FDM print evidence anywhere in this seed. No embedded instructions found.
