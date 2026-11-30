---
id: blk_lumen_tuned_hollow_bristle_stiffness
name: Lumen-tuned hollow bristle stiffness
organism: None in sources (printed tubular scaffolds tested in a rat femur-defect
  model; the intended biological analogue - a hollow arthropod cuticular seta - is
  not evidenced by any hit)
structure: 'A short tubular wall: 5 mm outside diameter, 6 mm long, bored either 4
  mm or 2 mm, i.e. a 0.5 mm or a 1.5 mm wall, printed with a porous internal lattice.
  Read as a brush element it is one hollow bristle rooted in a pad, its outside diameter
  and tip shape fixed and its interior hollowed to a chosen degree.'
function: In the source the tube must bridge a 6 mm bone defect with as much open
  interior as possible for tissue while still carrying bending load, and the bore
  is what sets that trade-off. For a gripper it says a bristle can keep its contact
  diameter, abrasion face and tip geometry while its softness is tuned after the fact
  by drilling a lumen through it, instead of changing its thickness and losing the
  contact footprint.
mechanism: Bending stiffness of a tube goes as E*(D^4-d^4)/64 and its mass as (D^2-d^2)/4,
  so at a fixed outer diameter the bore moves stiffness far more than it removes material,
  and length dominates everything (end deflection under its own distributed load is
  qL^4/8EI). The two printed tubes measured 45 N/mm (4 mm bore) and 142 N/mm (2 mm
  bore) in three-point bending, a 3.2x spread from the bore alone, whereas (D^4-d^4)
  alone predicts only 1.65x - the thin-walled design also carried more porosity, so
  the measured spread is the combined wall-and-infill effect. Porosity on its own
  is cheap in a rigid resin (porous micropillars kept 80-85% of solid stiffness) but
  expensive in an elastomer (50%), which is why a hollow TPU bristle gains less from
  a bore than a hollow PETG or PLA one.
bio_scale_mm:
- 5.0
- 6.0
print_scale_mm:
- 10.0
- 45.0
fdm_evidence: []
other_print_evidence:
- porous PLA tubular scaffolds, 6 mm long x 5 mm diameter with 4 mm or 2 mm lumen,
  three-point bending tested; authors state only '3D printing', not the process (Neijhoft
  2025)
- two-photon-polymerised solid vs porous micropillars in IP-Q, IP-S and IP-PDMS resins
  (Isaakidou 2025)
actuation:
- passive
parameters:
- name: bristle outer diameter
  min: 1.5
  max: 5.0
  unit: mm
  note: 5 mm is the source scaffold OD; 1.5 mm is my lower bound, below which a bore
    is unprintable on a 0.4 mm nozzle
- name: lumen diameter
  min: 0.75
  max: 4.0
  unit: mm
  note: source bores 2 mm and 4 mm; keep bore <= 0.8 x OD
- name: wall thickness
  min: 0.5
  max: 1.5
  unit: mm
  note: source walls, = (OD - bore)/2
- name: bore fraction of outer diameter
  min: 0.4
  max: 0.8
  unit: dimensionless
  note: my proposal; the source pair is 0.4 and 0.8
- name: bristle length
  min: 6
  max: 20
  unit: mm
  note: 6 mm is the source element length; deflection scales L^4 (eq. 1 of Li 2026)
    so length is the coarsest handle
- name: bending stiffness
  min: 45
  max: 142
  unit: N/mm
  note: native printed tubes, three-point bending (Neijhoft 2025)
- name: section-inertia retention when bored to 0.8 OD
  min: 0.61
  max: 0.61
  unit: dimensionless
  note: computed from (D^4-d^4)/(D^4) at D=5, d=4; measured tube stiffness fell further
    (to 0.32 of the 2 mm-bore case) because wall porosity differed between the two
    designs
- name: stiffness retained by a porous pillar
  min: 50
  max: 85
  unit: '%'
  note: 80-85% for rigid IP-Q/IP-S resins, 50% for the soft IP-PDMS elastomer (Isaakidou
    2025)
references:
- doi: 10.1016/j.bioadv.2025.214400
  arxiv: null
  title: '3D-printed porous tubular scaffolds enhance bone healing in rat femur defects:
    Effects of lumen diameter over time.'
  year: 2025
  resolved: true
- doi: 10.3390/met16030251
  arxiv: null
  title: Design and Dynamic Characteristics Analysis of Carbon Fiber-Reinforced Metal
    Composite Spindles with High Length-to-Diameter Ratio
  year: 2026
  resolved: true
- doi: 10.1002/adem.202500977
  arxiv: null
  title: 'Microscale 3D Printed Pillars and Porous Polymeric Structures: Manufacturability
    and Micromechanics'
  year: 2025
  resolved: true
tags:
- brush
- scrape
- wipe
- clean
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: same physical element as blk_thin_wall_pla_bristle_beats_soft_resin
  (which already claims thin-wall PLA beats soft resin for a bristle) and a stiffness-handle
  addition to blk_tapered_rooted_hair_bristle_array and blk_long_span_bridged_brush_tuft
  in the pad_bristle template; structurally the bristle-scale cousin of blk_elytra_hollow_column_sandwich_core.
  What it adds over those is numbers: a measured 3.2x stiffness range from bore diameter
  alone at fixed outer diameter, plus the caution that porosity costs an elastomer
  twice what it costs a rigid resin. FAILS THE CLASS RULE: no source states fused
  filament/filament printer, so fdm_evidence is empty by the no-inference rule - recommend
  the orchestrator keep it as a parameter card, not as a promoted FDM brick. print_scale_mm
  10-45 mm is my proposal (6-20 mm hollow bristles at 1.5-4 mm OD on a ~45 mm fingertip
  pad), not a printed robotic version from a source; bio_scale_mm is the source tube
  (5 mm OD x 6 mm), which is not an organism measurement because there is none. The
  (D^4-d^4) arithmetic in the parameters is mine, and it does not fully explain the
  measured spread - treat the pair of stiffness values as an existence proof for lumen
  tuning, not a calibration curve.'
provenance:
  query: printed cantilever bristle stiffness length diameter
  seed: p029
  source: s2
  worker: p029
  batch: 3
---

# Lumen-tuned hollow bristle stiffness

Organism: None in sources (printed tubular scaffolds tested in a rat femur-defect model; the intended biological analogue - a hollow arthropod cuticular seta - is not evidenced by any hit).

Structure. A short tubular wall: 5 mm outside diameter, 6 mm long, bored either 4 mm or 2 mm, i.e. a 0.5 mm or a 1.5 mm wall, printed with a porous internal lattice. Read as a brush element it is one hollow bristle rooted in a pad, its outside diameter and tip shape fixed and its interior hollowed to a chosen degree.

Function. In the source the tube must bridge a 6 mm bone defect with as much open interior as possible for tissue while still carrying bending load, and the bore is what sets that trade-off. For a gripper it says a bristle can keep its contact diameter, abrasion face and tip geometry while its softness is tuned after the fact by drilling a lumen through it, instead of changing its thickness and losing the contact footprint.

Mechanism. Bending stiffness of a tube goes as E*(D^4-d^4)/64 and its mass as (D^2-d^2)/4, so at a fixed outer diameter the bore moves stiffness far more than it removes material, and length dominates everything (end deflection under its own distributed load is qL^4/8EI). The two printed tubes measured 45 N/mm (4 mm bore) and 142 N/mm (2 mm bore) in three-point bending, a 3.2x spread from the bore alone, whereas (D^4-d^4) alone predicts only 1.65x - the thin-walled design also carried more porosity, so the measured spread is the combined wall-and-infill effect. Porosity on its own is cheap in a rigid resin (porous micropillars kept 80-85% of solid stiffness) but expensive in an elastomer (50%), which is why a hollow TPU bristle gains less from a bore than a hollow PETG or PLA one.

Scale: organism 5 to 6 mm; proposed brick 10 to 45 mm.

Other print evidence (not FDM):
- porous PLA tubular scaffolds, 6 mm long x 5 mm diameter with 4 mm or 2 mm lumen, three-point bending tested; authors state only '3D printing', not the process (Neijhoft 2025)
- two-photon-polymerised solid vs porous micropillars in IP-Q, IP-S and IP-PDMS resins (Isaakidou 2025)

References:
- 3D-printed porous tubular scaffolds enhance bone healing in rat femur defects: Effects of lumen diameter over time. (2025), doi:10.1016/j.bioadv.2025.214400
- Design and Dynamic Characteristics Analysis of Carbon Fiber-Reinforced Metal Composite Spindles with High Length-to-Diameter Ratio (2026), doi:10.3390/met16030251
- Microscale 3D Printed Pillars and Porous Polymeric Structures: Manufacturability and Micromechanics (2025), doi:10.1002/adem.202500977

Notes. OVERLAP: same physical element as blk_thin_wall_pla_bristle_beats_soft_resin (which already claims thin-wall PLA beats soft resin for a bristle) and a stiffness-handle addition to blk_tapered_rooted_hair_bristle_array and blk_long_span_bridged_brush_tuft in the pad_bristle template; structurally the bristle-scale cousin of blk_elytra_hollow_column_sandwich_core. What it adds over those is numbers: a measured 3.2x stiffness range from bore diameter alone at fixed outer diameter, plus the caution that porosity costs an elastomer twice what it costs a rigid resin. FAILS THE CLASS RULE: no source states fused filament/filament printer, so fdm_evidence is empty by the no-inference rule - recommend the orchestrator keep it as a parameter card, not as a promoted FDM brick. print_scale_mm 10-45 mm is my proposal (6-20 mm hollow bristles at 1.5-4 mm OD on a ~45 mm fingertip pad), not a printed robotic version from a source; bio_scale_mm is the source tube (5 mm OD x 6 mm), which is not an organism measurement because there is none. The (D^4-d^4) arithmetic in the parameters is mine, and it does not fully explain the measured spread - treat the pair of stiffness values as an existence proof for lumen tuning, not a calibration curve.
