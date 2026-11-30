---
id: blk_bristle_sweep_feeding_a_suction_inlet
name: Bristle sweep feeding a suction inlet
organism: none, front rotating bristle brush plus centrifugal-fan dust collector of
  a residue cleaning robot
structure: A rotating bristle brush mounted ahead of a suction mouth on the robot
  base, with a centrifugal fan (88 mm turbine), a widened collection box and a filter
  element behind that mouth, all on a Mecanum-wheel platform.
function: Takes the pile left by the gathering scraper off the tray before it re-disperses,
  and separates the load so coarse oily dregs are kept out of the fan while fines
  are caught on the filter.
mechanism: The brush turns translation into a converging lateral sweep that walks
  material into the inlet, so sweeping and vacuuming act as one stage rather than
  two. Increasing the duct cross-section downstream slows the airflow and converts
  dynamic pressure into static pressure, which drops the horizontal force on particles
  so the heavier ones settle under gravity; particles too small to settle ride on
  to the filter element. The authors size the whole stage from a CFD static-pressure
  field around the fan rather than from a brush force measurement.
bio_scale_mm:
- 88.0
- 150.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- vacuum
parameters:
- name: turbine_diameter
  min: 88
  max: 88
  unit: mm
  note: Table 1 of the source; the adjacent angular-velocity and static-pressure columns
    are cut off in the fetched text
- name: bristle_length
  min: 8
  max: 30
  unit: mm
  note: proposed, matching the pad_bristle brick range
- name: bristle_pitch
  min: 1
  max: 3
  unit: mm
  note: proposed; the source gives no brush geometry
- name: brush_to_inlet_gap
  min: 5
  max: 25
  unit: mm
  note: proposed standoff for a fingertip-scale version
- name: duct_area_increase
  min: null
  max: null
  unit: ratio
  note: the source describes the mechanism qualitatively and reports no duct areas,
    velocities or static pressures in the fetched portion
- name: brush_rotation_speed
  min: null
  max: null
  unit: rpm
  note: not reported in the fetched portion
references:
- doi: 10.54097/79hex888
  arxiv: null
  title: Optimal Design of Cleaning Performance for Tobacco Residues Self-Cleaning
    Robots
  year: 2024
  resolved: true
tags:
- brush
- clean
- capture
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Also fails the class FDM requirement: the PLA/TPU print in this paper belongs
  to the scraper device (section 3.3), not to the brush, so fdm_evidence is empty
  here. Value is the sequence scrape-then-sweep-then-vacuum and the pressure-recovery
  separation idea, which a gripper brick could copy as a brush face in front of a
  suction channel through the finger. Measured values carried across from the same
  paper for the record: ~0.01 m^2 swept area, 1.18 m/s peak tip speed, 0.7 s ramp,
  >20% and up to >30% aggregated area, 88 mm turbine, ~4 m working height, theoretical-vs-simulated
  errors and force figures are not given for this stage. Overlap: pad_bristle (bristles)
  is the direct overlap; this card adds the combined sweep-plus-vacuum function rather
  than a printed bristle build, so treat it as a weak partner card to the tip_bistable-free
  ''wipe'' family and not a replacement for pad_bristle. bio_scale_mm upper bound
  150 mm is an assumption from the platform footprint, since only the 88 mm turbine
  is reported.'
provenance:
  query: scraping robot residue
  seed: rp026b
  source: s2
  worker: rp026b
  batch: 4
---

# Bristle sweep feeding a suction inlet

Organism: none, front rotating bristle brush plus centrifugal-fan dust collector of a residue cleaning robot.

Structure. A rotating bristle brush mounted ahead of a suction mouth on the robot base, with a centrifugal fan (88 mm turbine), a widened collection box and a filter element behind that mouth, all on a Mecanum-wheel platform.

Function. Takes the pile left by the gathering scraper off the tray before it re-disperses, and separates the load so coarse oily dregs are kept out of the fan while fines are caught on the filter.

Mechanism. The brush turns translation into a converging lateral sweep that walks material into the inlet, so sweeping and vacuuming act as one stage rather than two. Increasing the duct cross-section downstream slows the airflow and converts dynamic pressure into static pressure, which drops the horizontal force on particles so the heavier ones settle under gravity; particles too small to settle ride on to the filter element. The authors size the whole stage from a CFD static-pressure field around the fan rather than from a brush force measurement.

Scale: organism 88 to 150 mm; proposed brick 25 to 60 mm.

References:
- Optimal Design of Cleaning Performance for Tobacco Residues Self-Cleaning Robots (2024), doi:10.54097/79hex888

Notes. Also fails the class FDM requirement: the PLA/TPU print in this paper belongs to the scraper device (section 3.3), not to the brush, so fdm_evidence is empty here. Value is the sequence scrape-then-sweep-then-vacuum and the pressure-recovery separation idea, which a gripper brick could copy as a brush face in front of a suction channel through the finger. Measured values carried across from the same paper for the record: ~0.01 m^2 swept area, 1.18 m/s peak tip speed, 0.7 s ramp, >20% and up to >30% aggregated area, 88 mm turbine, ~4 m working height, theoretical-vs-simulated errors and force figures are not given for this stage. Overlap: pad_bristle (bristles) is the direct overlap; this card adds the combined sweep-plus-vacuum function rather than a printed bristle build, so treat it as a weak partner card to the tip_bistable-free 'wipe' family and not a replacement for pad_bristle. bio_scale_mm upper bound 150 mm is an assumption from the platform footprint, since only the 88 mm turbine is reported.
