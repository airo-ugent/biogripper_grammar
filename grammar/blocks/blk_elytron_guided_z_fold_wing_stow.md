---
id: blk_elytron_guided_z_fold_wing_stow
name: Elytron-guided Z-fold wing stow
organism: Coccinella septempunctata (seven-spot ladybird); Coccinellidae, and rove
  beetles (Staphylinidae) with complex foldable hindwings
structure: 'A fixed crease ground plan on the wing: a principal transverse fold and
  an apical transverse fold across the span, a set of transverse creases between the
  mediocubital and radiomedial loops, and a diamond-shaped pattern of short creases
  mid-wing that links the two families. Facing it is the elytron, whose ventral curve
  and apical edge are rigid, unchanging geometry.'
function: It packs a wing larger than the body into a Z-shaped stow beneath shut elytra
  in about 2 s, blind, with nothing to steer the membrane by, and the same shape reverses
  in 0.1 s at take-off.
mechanism: The cover programs the folds. The elytron's inner curve introduces the
  principal transverse fold at nearly the same station every time and its edge introduces
  the apical fold, which then walks distally as repeated abdominal lifts press the
  wing against the elytral underside and drag it into the dorsal space. The arc of
  the mediocubital loop rides that same ventral curve, so each stroke spawns ark-like
  mountain creases beneath it, and the diamond pattern couples the longitudinal and
  transverse folds so the two transverse lines stay interlocked instead of escaping.
  One reciprocating degree of freedom plus a fixed guide curve produces a multi-crease
  compact pack.
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: number of transverse fold lines
  min: 2
  max: 2
  unit: count
  note: 'Saito 2017: principal transverse fold and apical transverse fold'
- name: reciprocating strokes per stow
  min: 2
  max: 6
  unit: count
  note: Saito reports the abdominal lifting movement 'observed multiple times'; the
    upper bound is my proposal for a template sweep, not a counted figure
- name: stow time
  min: 2.0
  max: 2.0
  unit: s
  note: Saito 2017, complete folding under a transparent transplanted elytron
- name: deploy time
  min: 0.1
  max: 0.1
  unit: s
  note: Saito 2017; deployment is driven by vein elasticity and the metathoracic skeletal-muscular
    apparatus
- name: stow ratio (stowed / deployed length)
  min: 0.29
  max: 0.5
  unit: '-'
  note: inverse of the 2 to 3.44 folding ratios reported by Wang 2026; a two-line
    Z-pack takes roughly half the span per stroke
- name: guide-rail radius (the printed 'elytron')
  min: 20
  max: 80
  unit: mm
  note: not reported; set in the beetle by the elytral ventral curve. Proposed for
    a 100-150 mm sheet
- name: crease softening width
  min: null
  max: null
  unit: mm
  note: Saito found no thinner part at vein/crease crossings, so a printed version
    may need no hinge at all beyond a scored or TPU-inlay line; no source dimension
- name: sheet thickness
  min: 0.4
  max: 3
  unit: mm
  note: from a single FDM wall up to a thickness that still Z-folds against a rail;
    my proposal, no source value
references:
- doi: 10.1073/pnas.1620612114
  arxiv: null
  title: Investigation of hindwing folding in ladybird beetles by artificial elytron
    transplantation and microcomputed tomography
  year: 2017
  resolved: true
- doi: 10.1109/3m-nano49087.2021.9599793
  arxiv: null
  title: Bionic deployable wing design based on Asian ladybird beetle
  year: 2021
  resolved: true
- doi: 10.1109/3m-nano61605.2024.10769743
  arxiv: null
  title: Design of Bionic Deployable Wing Based on the Hindwing of Asian Ladybird
  year: 2024
  resolved: true
tags:
- reach
- conform
- lock
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: ''Beetle hind-wing radial fan pleats'' is the same Coccinellidae
  crease ground plan read as a pleat array; ''Knitted origami stiff-panel soft-crease
  programming'', ''Monolithic thickness-tiered origami fold'', ''Constant-force tapered
  waterbomb panel'', ''Hyper-Yoshimura self-packed deployable segment'', ''Foldable
  CORE joint for compact stowage'' and ''Bistable high-ratio jaw deployment'' all
  cover stowage by programmed creases. What this card adds is that the crease geometry
  is imposed by the COVER rather than built into the sheet: the gripper analogue is
  a wipe sheet or expandable blade drawn past a fixed curved rail on the palm or jaw,
  needing only a reciprocating stroke and no hinges, scoring or per-crease actuators.
  Shi 2024 contributes the observed folding/unfolding mode from high-speed take-off
  and landing footage (Harmonia axyridis) and a deployable configuration by simulation;
  Song 2021 the slicing/fluorescence observation and a 3-D wing-frame model with static
  analysis. Neither abstract states a fabrication route, so both evidence lists are
  empty. bio_scale_mm inferred; the sources read give no wing size.'
provenance:
  query: ladybird beetle hindwing folding
  seed: b009
  source: s2
  worker: b009
  batch: 3
---

# Elytron-guided Z-fold wing stow

Organism: Coccinella septempunctata (seven-spot ladybird); Coccinellidae, and rove beetles (Staphylinidae) with complex foldable hindwings.

Structure. A fixed crease ground plan on the wing: a principal transverse fold and an apical transverse fold across the span, a set of transverse creases between the mediocubital and radiomedial loops, and a diamond-shaped pattern of short creases mid-wing that links the two families. Facing it is the elytron, whose ventral curve and apical edge are rigid, unchanging geometry.

Function. It packs a wing larger than the body into a Z-shaped stow beneath shut elytra in about 2 s, blind, with nothing to steer the membrane by, and the same shape reverses in 0.1 s at take-off.

Mechanism. The cover programs the folds. The elytron's inner curve introduces the principal transverse fold at nearly the same station every time and its edge introduces the apical fold, which then walks distally as repeated abdominal lifts press the wing against the elytral underside and drag it into the dorsal space. The arc of the mediocubital loop rides that same ventral curve, so each stroke spawns ark-like mountain creases beneath it, and the diamond pattern couples the longitudinal and transverse folds so the two transverse lines stay interlocked instead of escaping. One reciprocating degree of freedom plus a fixed guide curve produces a multi-crease compact pack.

Scale: organism 8 to 15 mm; proposed brick 60 to 150 mm.

References:
- Investigation of hindwing folding in ladybird beetles by artificial elytron transplantation and microcomputed tomography (2017), doi:10.1073/pnas.1620612114
- Bionic deployable wing design based on Asian ladybird beetle (2021), doi:10.1109/3m-nano49087.2021.9599793
- Design of Bionic Deployable Wing Based on the Hindwing of Asian Ladybird (2024), doi:10.1109/3m-nano61605.2024.10769743

Notes. Overlap: 'Beetle hind-wing radial fan pleats' is the same Coccinellidae crease ground plan read as a pleat array; 'Knitted origami stiff-panel soft-crease programming', 'Monolithic thickness-tiered origami fold', 'Constant-force tapered waterbomb panel', 'Hyper-Yoshimura self-packed deployable segment', 'Foldable CORE joint for compact stowage' and 'Bistable high-ratio jaw deployment' all cover stowage by programmed creases. What this card adds is that the crease geometry is imposed by the COVER rather than built into the sheet: the gripper analogue is a wipe sheet or expandable blade drawn past a fixed curved rail on the palm or jaw, needing only a reciprocating stroke and no hinges, scoring or per-crease actuators. Shi 2024 contributes the observed folding/unfolding mode from high-speed take-off and landing footage (Harmonia axyridis) and a deployable configuration by simulation; Song 2021 the slicing/fluorescence observation and a 3-D wing-frame model with static analysis. Neither abstract states a fabrication route, so both evidence lists are empty. bio_scale_mm inferred; the sources read give no wing size.
