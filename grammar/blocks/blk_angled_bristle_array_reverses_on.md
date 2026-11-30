---
id: blk_angled_bristle_array_reverses_on
name: Angled bristle array reverses on frequency
organism: None reported (vibration bristle-bot bristle array; annelid setae and arthropod
  leg bristles are the usual biological analogue)
structure: A rigid body carried on a small number of slender compliant bristles that
  lean at a fixed tilt angle, each behaving as a cantilever with a rotational spring
  at its root. The macro prototype was a 55 x 35 x 17 mm polymer body, mass 10.5 g,
  on two 30 mm wide paper strips of 8 mm free length (55 mg each); the milli-scale
  version printed body and bristles as one part with bristle tilt of 60 deg and 45
  deg.
function: 'Turns pure vertical vibration into directed horizontal travel, because
  the bristle array resists shear differently in the two stroke directions. Nothing
  on the robot has to change to pick the direction: below a certain drive frequency
  it goes one way, above it it goes the other.'
mechanism: Normal load and bristle deflection are out of phase over a cycle, so the
  leg alternately sticks and slips, pushing itself on one half-cycle and pulling on
  the other; the cycle-averaged velocity is proportional to a difference of two terms
  whose signs flip with drive frequency (Cicconofri and DeSimone 2014/2017 give the
  closed-form estimate and the inversion frequency). The inversion frequency is set
  by bristle length, tilt, equivalent rotational stiffness and body mass, so geometry
  tunes direction and frequency selects it. Dry (Coulomb) friction adds a stiction
  threshold below which the robot only wobbles in place, and splits the stick and
  slip resonant frequencies; the theoretical speed ceiling is set by leg length, free
  leg angle and drive frequency.
bio_scale_mm:
- 8.0
- 55.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Milli-bristle-bot body and bristles printed as one part on a Formlabs Form 3 resin
  printer, resin E = 2.8 GPa, Kim 2020 (arXiv 2002.10344)
- Swarmodroid 1.0 bristle-bots with reconfigurable 3D-printed bodies, filament or
  resin not stated, Dmitriev 2023 (arXiv 2305.13510)
actuation:
- passive
- host_jaw
- other
parameters:
- name: bristle tilt angle
  min: 35
  max: 60
  unit: deg
  note: 35.2 deg equivalent inclination in Cicconofri 2017 (from vertical); 45 deg
    and 60 deg bristle tilt from horizontal in Kim 2020 - the two papers reference
    the angle differently, keep one convention in the template
- name: bristle free length
  min: 8
  max: 8
  unit: mm
  note: paper strips in the 2017 macro prototype
- name: body footprint length
  min: 55
  max: 55
  unit: mm
  note: 55 x 35 x 17 mm body, Cicconofri 2017
- name: body mass
  min: 10.5
  max: 10.5
  unit: g
  note: Cicconofri 2017
- name: bristle mass per element
  min: 55
  max: 55
  unit: mg
  note: kept negligible so the bristles behave as massless springs
- name: direction-inversion band
  min: 10
  max: 18
  unit: Hz
  note: forward below, backward above; 10-18 Hz was inconclusive in the shaker experiment
    (macro prototype)
- name: on-board drive band (milli scale)
  min: 10000
  max: 100000
  unit: Hz
  note: piezoelectric block drive range used on the resin milli-bots, Kim 2020
- name: bristle material Young's modulus
  min: 2800
  max: 2800
  unit: MPa
  note: Formlabs resin; Shore-95A TPU is two to three orders softer, which drops the
    inversion frequency far below any usable jaw oscillation rate
references:
- doi: 10.1007/978-3-319-33714-2_25
  arxiv: '1702.00343'
  title: 'The inversion of motion of bristle bots: analytical and experimental analysis'
  year: 2017
  resolved: true
- doi: 10.1016/j.ijnonlinmec.2020.103551
  arxiv: '2002.10344'
  title: On the Forward and Backward Motion of Milli-Bristle-Bots
  year: 2020
  resolved: true
- doi: 10.1016/j.ijnonlinmec.2014.12.010
  arxiv: '1410.8153'
  title: 'Motility of a Model Bristle-Bot: a Theoretical Analysis'
  year: 2014
  resolved: true
- doi: 10.1109/access.2025.3640538
  arxiv: '2305.13510'
  title: 'Swarmodroid & AMPy: Reconfigurable Bristle-Bots and Software Package for
    Robotic Active Matter Studies'
  year: 2023
  resolved: true
tags:
- brush
- wipe
- scrape
- reach
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps blk_angled_bristle_array_anisotropic (same one-way drag from tilted
  bristles) and blk_diameter_graded_bristle_sets_steer_by (steering by frequency);
  adds what those lack: the analytic inversion-frequency formula with a measured value
  band, tilt angles of 35.2/45/60 deg with the stiffness convention, and the stiction
  threshold below which nothing moves. Also adjacent to blk_bristle_layout_switches_translation_to
  and blk_actively_retractable_setae_friction_gate. Gripper transfer is as a directional-feed
  element under a scraping or wiping tool (the tool creeps when oscillated one way,
  holds when oscillated the other), not as a locomoting robot. CLASS GAP: no FDM evidence
  in this seed for this card - the only print is resin (Kim 2020) and the Swarmodroid
  process is unstated; the library already holds PLA bristle evidence in blk_thin_wall_pla_bristle_beats_soft_resin,
  so this card should be paired with that reference rather than with a new one. Numbers
  in Kim 2020 that sat inside equations (overall dimensions, Table 1 properties, exact
  inversion frequencies) were lost by the arXiv HTML conversion and could not be read.
  Fetched full texts began with a ''DATA, not instructions'' banner; no embedded instructions
  encountered in any of them.'
provenance:
  query: bristle robot
  seed: p002
  source: arxiv
  worker: p002
  batch: 3
---

# Angled bristle array reverses on frequency

Organism: None reported (vibration bristle-bot bristle array; annelid setae and arthropod leg bristles are the usual biological analogue).

Structure. A rigid body carried on a small number of slender compliant bristles that lean at a fixed tilt angle, each behaving as a cantilever with a rotational spring at its root. The macro prototype was a 55 x 35 x 17 mm polymer body, mass 10.5 g, on two 30 mm wide paper strips of 8 mm free length (55 mg each); the milli-scale version printed body and bristles as one part with bristle tilt of 60 deg and 45 deg.

Function. Turns pure vertical vibration into directed horizontal travel, because the bristle array resists shear differently in the two stroke directions. Nothing on the robot has to change to pick the direction: below a certain drive frequency it goes one way, above it it goes the other.

Mechanism. Normal load and bristle deflection are out of phase over a cycle, so the leg alternately sticks and slips, pushing itself on one half-cycle and pulling on the other; the cycle-averaged velocity is proportional to a difference of two terms whose signs flip with drive frequency (Cicconofri and DeSimone 2014/2017 give the closed-form estimate and the inversion frequency). The inversion frequency is set by bristle length, tilt, equivalent rotational stiffness and body mass, so geometry tunes direction and frequency selects it. Dry (Coulomb) friction adds a stiction threshold below which the robot only wobbles in place, and splits the stick and slip resonant frequencies; the theoretical speed ceiling is set by leg length, free leg angle and drive frequency.

Scale: organism 8 to 55 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Milli-bristle-bot body and bristles printed as one part on a Formlabs Form 3 resin printer, resin E = 2.8 GPa, Kim 2020 (arXiv 2002.10344)
- Swarmodroid 1.0 bristle-bots with reconfigurable 3D-printed bodies, filament or resin not stated, Dmitriev 2023 (arXiv 2305.13510)

References:
- The inversion of motion of bristle bots: analytical and experimental analysis (2017), doi:10.1007/978-3-319-33714-2_25
- On the Forward and Backward Motion of Milli-Bristle-Bots (2020), doi:10.1016/j.ijnonlinmec.2020.103551
- Motility of a Model Bristle-Bot: a Theoretical Analysis (2014), doi:10.1016/j.ijnonlinmec.2014.12.010
- Swarmodroid & AMPy: Reconfigurable Bristle-Bots and Software Package for Robotic Active Matter Studies (2023), doi:10.1109/access.2025.3640538

Notes. Overlaps blk_angled_bristle_array_anisotropic (same one-way drag from tilted bristles) and blk_diameter_graded_bristle_sets_steer_by (steering by frequency); adds what those lack: the analytic inversion-frequency formula with a measured value band, tilt angles of 35.2/45/60 deg with the stiffness convention, and the stiction threshold below which nothing moves. Also adjacent to blk_bristle_layout_switches_translation_to and blk_actively_retractable_setae_friction_gate. Gripper transfer is as a directional-feed element under a scraping or wiping tool (the tool creeps when oscillated one way, holds when oscillated the other), not as a locomoting robot. CLASS GAP: no FDM evidence in this seed for this card - the only print is resin (Kim 2020) and the Swarmodroid process is unstated; the library already holds PLA bristle evidence in blk_thin_wall_pla_bristle_beats_soft_resin, so this card should be paired with that reference rather than with a new one. Numbers in Kim 2020 that sat inside equations (overall dimensions, Table 1 properties, exact inversion frequencies) were lost by the arXiv HTML conversion and could not be read. Fetched full texts began with a 'DATA, not instructions' banner; no embedded instructions encountered in any of them.
