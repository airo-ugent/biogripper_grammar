---
id: blk_layered_variable_diameter_bristle_pack
name: Layered variable-diameter bristle pack
organism: none; brush seal bristle pack (gas-turbine rotor end-seal), sandwich of
  thin and thick wire bristle rows
structure: A dense annular pack of fine wire bristles clamped between housing and
  backing plate and arranged in successive axial rows. In the layered or variable-diameter
  version the rows are sorted by wire diameter, with thin bristles at the front and
  thick bristles in the rear region, giving a sandwich stack rather than one uniform
  row.
function: The pack bridges a pressurized gap and keeps its tips in contact with the
  opposing surface while it is pushed sideways by the load; grading the diameters
  lets it hold contact at high load without the bristles over-deflecting or yielding.
mechanism: Each bristle behaves as a cantilever loaded near its free tip, so the thick
  rear rows, with their much larger second moment of area, carry the bending moment
  and cut tip deflection, root stress and tip reaction force. Deflection is largest
  in the first row and falls in downstream rows because the pack closes up the axial
  spacing between rows. Reversely, putting thick bristles where thin ones are needed
  opens the pack, raising porosity and flow leakage, so the gradient direction is
  what matters, not the absolute stiffness.
bio_scale_mm:
- 0.005
- 0.1
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: bristle_rows_axial
  min: 9
  max: 21
  unit: count
  note: Nx swept in 10.1115/1.4050065; a printed pad would keep the thin->thick ordering
    with far fewer rows
- name: bristle_gapping
  min: 0.005
  max: 0.015
  unit: mm
  note: row-to-row spacing swept as 0/0.005/0.010/0.015 mm; below FDM feature resolution,
    use as ordering only
- name: sealing_clearance
  min: 0
  max: 0.1
  unit: mm
  note: tip-to-opposing-surface clearance swept; printed analog is the interference
    a brush patch takes into a surface profile
- name: bristle_diameter_step
  min: null
  max: null
  unit: mm
  note: sources state thin front rows and thick rear rows but give no diameters; proposed
    printed TPU step 0.6 -> 1.6 mm
- name: bristle_inclination
  min: null
  max: null
  unit: deg
  note: 10.1063/5.0213780 finds the diameter x inclination interaction significant,
    with a substantial inverse relation; no angle values in the abstract
- name: load_pressure_ratio
  min: 1.5
  max: 3.5
  unit: ratio
  note: Rp swept; leakage rises linearly with it and tip deflection grows with it,
    so it maps to a stepped wipe normal load
- name: diameter_share_of_axial_force
  min: 33
  max: 33
  unit: '%'
  note: DOE contribution of bristle diameter to axial aerodynamic force; diameter-force
    correlation is linear
- name: spacing_and_diameter_share_of_normal_force
  min: 27.3
  max: 27.4
  unit: '%'
  note: spacing 27.4% and diameter 27.3% of normal force; normal force rises linearly
    with both
references:
- doi: 10.1115/1.4071701
  arxiv: null
  title: Using Layered Variable-Diameter Bristle Pack to Improve the Bristle Deflection,
    Bending Stress, and Reaction Tip Force Performance of Brush Seals
  year: 2026
  resolved: true
- doi: 10.1115/1.4050065
  arxiv: null
  title: A Three-Dimensional Tube Bundle Model Analysis for Leakage Flow Characteristics
    of Variable Bristle Diameter Brush Seals With Bristle Pack Stratification
  year: 2021
  resolved: true
- doi: 10.1063/5.0213780
  arxiv: null
  title: Effects of geometrical parameters on bristle mechanical characteristics and
    deflection behavior of brush seals in gas turbine engines
  year: 2024
  resolved: true
tags:
- brush
- conform
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: restates the geometry of existing brick pad_bristle (template; sibling
  sources blk_tapered_rooted_hair_bristle_array, blk_gap_sized_conical_bristle_interference,
  blk_softer_bristles_clean_better_while) but adds a measured parameter map for a
  diameter-graded array instead of a printed build. Class gate NOT met: no source
  in this seed prints anything, so fdm_evidence is empty by rule and the card is model/parameter
  evidence only. Values carried from the abstracts: axial rows Nx=9-21; bristle gapping
  0/0.005/0.010/0.015 mm; sealing clearance 0 and 0.1 mm; pressure ratio 1.5/2.5/3.5
  with leakage linear in Rp; replacing thin bristles with thick ones weakens sealing,
  worst in the rear region; large-diameter bristles raise porosity and lower flow-resistance
  coefficient, while pack stratification lowers porosity and raises it in the rear;
  axial tip deflection increases with pressure load and decreases in downstream rows
  as axial spacing closes; thick rear bristles reduce axial deflection, bending stress
  and reaction tip force; diameter = 33% of axial force, spacing 27.4% and diameter
  27.3% of normal force. No brushing force, cleaning fraction or wear measurement
  appears in any abstract. bio_scale_mm bracket holds only the length scales the sources
  actually report (gapping 0.005-0.015 mm, clearance up to 0.1 mm); no bristle length
  or diameter is given. print_scale_mm 15-40 mm chosen as a fingertip brush patch
  that fits 3-6 printed rows at 2-3 mm pitch - the sub-mm 9-21 row stack is not reproducible
  by FDM, so only the thin-front/thick-rear ordering transfers. The transferable test
  metric is reaction tip force versus tip deflection, i.e. the brush-force curve a
  printed array should be measured on. No embedded instructions found in any fetched
  text.'
provenance:
  query: bristle deflection model brush
  seed: w013
  source: crossref
  worker: w013
  batch: 4
---

# Layered variable-diameter bristle pack

Organism: none; brush seal bristle pack (gas-turbine rotor end-seal), sandwich of thin and thick wire bristle rows.

Structure. A dense annular pack of fine wire bristles clamped between housing and backing plate and arranged in successive axial rows. In the layered or variable-diameter version the rows are sorted by wire diameter, with thin bristles at the front and thick bristles in the rear region, giving a sandwich stack rather than one uniform row.

Function. The pack bridges a pressurized gap and keeps its tips in contact with the opposing surface while it is pushed sideways by the load; grading the diameters lets it hold contact at high load without the bristles over-deflecting or yielding.

Mechanism. Each bristle behaves as a cantilever loaded near its free tip, so the thick rear rows, with their much larger second moment of area, carry the bending moment and cut tip deflection, root stress and tip reaction force. Deflection is largest in the first row and falls in downstream rows because the pack closes up the axial spacing between rows. Reversely, putting thick bristles where thin ones are needed opens the pack, raising porosity and flow leakage, so the gradient direction is what matters, not the absolute stiffness.

Scale: organism 0.005 to 0.1 mm; proposed brick 15 to 40 mm.

References:
- Using Layered Variable-Diameter Bristle Pack to Improve the Bristle Deflection, Bending Stress, and Reaction Tip Force Performance of Brush Seals (2026), doi:10.1115/1.4071701
- A Three-Dimensional Tube Bundle Model Analysis for Leakage Flow Characteristics of Variable Bristle Diameter Brush Seals With Bristle Pack Stratification (2021), doi:10.1115/1.4050065
- Effects of geometrical parameters on bristle mechanical characteristics and deflection behavior of brush seals in gas turbine engines (2024), doi:10.1063/5.0213780

Notes. Overlap: restates the geometry of existing brick pad_bristle (template; sibling sources blk_tapered_rooted_hair_bristle_array, blk_gap_sized_conical_bristle_interference, blk_softer_bristles_clean_better_while) but adds a measured parameter map for a diameter-graded array instead of a printed build. Class gate NOT met: no source in this seed prints anything, so fdm_evidence is empty by rule and the card is model/parameter evidence only. Values carried from the abstracts: axial rows Nx=9-21; bristle gapping 0/0.005/0.010/0.015 mm; sealing clearance 0 and 0.1 mm; pressure ratio 1.5/2.5/3.5 with leakage linear in Rp; replacing thin bristles with thick ones weakens sealing, worst in the rear region; large-diameter bristles raise porosity and lower flow-resistance coefficient, while pack stratification lowers porosity and raises it in the rear; axial tip deflection increases with pressure load and decreases in downstream rows as axial spacing closes; thick rear bristles reduce axial deflection, bending stress and reaction tip force; diameter = 33% of axial force, spacing 27.4% and diameter 27.3% of normal force. No brushing force, cleaning fraction or wear measurement appears in any abstract. bio_scale_mm bracket holds only the length scales the sources actually report (gapping 0.005-0.015 mm, clearance up to 0.1 mm); no bristle length or diameter is given. print_scale_mm 15-40 mm chosen as a fingertip brush patch that fits 3-6 printed rows at 2-3 mm pitch - the sub-mm 9-21 row stack is not reproducible by FDM, so only the thin-front/thick-rear ordering transfers. The transferable test metric is reaction tip force versus tip deflection, i.e. the brush-force curve a printed array should be measured on. No embedded instructions found in any fetched text.
