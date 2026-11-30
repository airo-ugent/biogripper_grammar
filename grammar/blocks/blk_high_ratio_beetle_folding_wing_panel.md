---
id: blk_high_ratio_beetle_folding_wing_panel
name: High-ratio beetle folding wing panel
organism: Xylotrupes dichotomus (forked rhinoceros beetle), hindwing
structure: A multi-stage fold plan read off the hindwing venation and rebuilt as a
  frame of rigid links hinged to a membrane, so crease lines fall where the veins
  do and the folding leaves a corrugated surface behind.
function: In the insect it stows a wing spanning several times the body while still
  carrying aerodynamic load. In Wang's design it reaches a folding ratio of 3.44 while
  keeping the folding operation reliable.
mechanism: 'Kinematics, not elasticity, does the folding: a linkage chain drives the
  crease stages in a fixed order, which frees the panel to be built stiff (the paper''s
  high-stiffness strategy) and still close. A two-way fluid-structure interaction
  analysis gave a maximum elastic deformation of about 5.7% of wingspan, validating
  a quasi-rigid treatment, and the corrugation left by folding changed aerodynamic
  performance negligibly against a flat plate. Pack ratio, load-bearing stiffness
  and surface form therefore decouple instead of trading off.'
bio_scale_mm:
- 15.0
- 40.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: folding ratio (deployed / stowed length)
  min: 2
  max: 3.44
  unit: '-'
  note: 'Wang 2026: up to 3.44 while ensuring reliable folding operation'
- name: maximum elastic deformation under load
  min: null
  max: 5.7
  unit: '% of span'
  note: 'Wang 2026: the measured ceiling that justified treating the panel as quasi-rigid'
- name: number of folding stages
  min: 2
  max: null
  unit: count
  note: the abstract says 'multi-stage' without a count; 2 is a floor, upper bound
    to be set by the linkage geometry
- name: crease line offset from vein analogue
  min: null
  max: null
  unit: mm
  note: folds follow the venation pattern; the abstract gives no spacing, so template
    values must come from the paper's figures
- name: corrugation amplitude left by folding
  min: null
  max: null
  unit: mm
  note: Wang 2026 found the induced corrugation aerodynamically negligible; Liu 2024
    found first-groove position does change performance - for a gripper the ridges
    would instead supply grip and scraping, so treat this as an open parameter
references:
- doi: 10.1088/1748-3190/ae8593
  arxiv: null
  title: Design, kinematic modeling and aerodynamic performance evaluation of a beetle-inspired
    folding wing with high folding ratio
  year: 2026
  resolved: true
- doi: 10.1002/jemt.24562
  arxiv: null
  title: A study on the aerodynamic behaviors learned from microscopy imaging of beetle
    corrugated hindwing
  year: 2024
  resolved: true
tags:
- reach
- stiffen
- wipe
- scrape
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: ''Foldable CORE joint for compact stowage'', ''Hyper-Yoshimura self-packed
  deployable segment'', ''Lace zig-zag printed deployable hinges'', ''Bistable high-ratio
  jaw deployment'', ''Fold-out claws from slim insertion blade'' and card 2 of this
  batch (the ladybird crease stow). The difference worth keeping is that this one
  is linkage-programmed rather than crease-elastic, so a printed version can be rigid
  PETG/PLA plates on TPU membrane hinges and still carry a scraping load at a stow
  ratio above 3; it is the route to a deployable blade or oversized wipe face that
  enters a gap folded and locks open. Caveat: only the abstract was available for
  this hit, so all quantitative claims here (3.44, 5.7%) are abstract-level and the
  mechanism description is a paraphrase of it; no fabrication route is named, hence
  empty evidence lists. Tension to resolve: Liu 2024 says corrugation geometry (first-groove
  position) changes aerodynamic behaviour, Wang 2026 says corrugation is negligible
  for their pattern. bio_scale_mm is inferred from typical Xylotrupes body size; the
  abstract reports no dimensions. print_scale_mm 80-150 mm is a deployable blade sized
  for a cobot fingertip reaching into a gap.'
provenance:
  query: ladybird beetle hindwing folding
  seed: b009
  source: s2
  worker: b009
  batch: 3
---

# High-ratio beetle folding wing panel

Organism: Xylotrupes dichotomus (forked rhinoceros beetle), hindwing.

Structure. A multi-stage fold plan read off the hindwing venation and rebuilt as a frame of rigid links hinged to a membrane, so crease lines fall where the veins do and the folding leaves a corrugated surface behind.

Function. In the insect it stows a wing spanning several times the body while still carrying aerodynamic load. In Wang's design it reaches a folding ratio of 3.44 while keeping the folding operation reliable.

Mechanism. Kinematics, not elasticity, does the folding: a linkage chain drives the crease stages in a fixed order, which frees the panel to be built stiff (the paper's high-stiffness strategy) and still close. A two-way fluid-structure interaction analysis gave a maximum elastic deformation of about 5.7% of wingspan, validating a quasi-rigid treatment, and the corrugation left by folding changed aerodynamic performance negligibly against a flat plate. Pack ratio, load-bearing stiffness and surface form therefore decouple instead of trading off.

Scale: organism 15 to 40 mm; proposed brick 80 to 150 mm.

References:
- Design, kinematic modeling and aerodynamic performance evaluation of a beetle-inspired folding wing with high folding ratio (2026), doi:10.1088/1748-3190/ae8593
- A study on the aerodynamic behaviors learned from microscopy imaging of beetle corrugated hindwing (2024), doi:10.1002/jemt.24562

Notes. Overlap: 'Foldable CORE joint for compact stowage', 'Hyper-Yoshimura self-packed deployable segment', 'Lace zig-zag printed deployable hinges', 'Bistable high-ratio jaw deployment', 'Fold-out claws from slim insertion blade' and card 2 of this batch (the ladybird crease stow). The difference worth keeping is that this one is linkage-programmed rather than crease-elastic, so a printed version can be rigid PETG/PLA plates on TPU membrane hinges and still carry a scraping load at a stow ratio above 3; it is the route to a deployable blade or oversized wipe face that enters a gap folded and locks open. Caveat: only the abstract was available for this hit, so all quantitative claims here (3.44, 5.7%) are abstract-level and the mechanism description is a paraphrase of it; no fabrication route is named, hence empty evidence lists. Tension to resolve: Liu 2024 says corrugation geometry (first-groove position) changes aerodynamic behaviour, Wang 2026 says corrugation is negligible for their pattern. bio_scale_mm is inferred from typical Xylotrupes body size; the abstract reports no dimensions. print_scale_mm 80-150 mm is a deployable blade sized for a cobot fingertip reaching into a gap.
