---
id: blk_needle_punched_auxetic_nonwoven_felt
name: Needle-punched auxetic nonwoven felt
organism: none (needle-punched stiff nonwoven felt, technical textile web)
structure: A stiff random fibre web whose through-thickness fibre columns were driven
  through it by barbed punching needles, with in-plane constrained fibres tying those
  columns together. A heated compression treatment changes the as-received web into
  a stronger auxetic one.
function: Gives a non-woven sheet a negative Poisson's ratio, so it spreads into a
  concavity and keeps area contact instead of bridging it, while still being a cheap
  industrial textile rather than a moulded elastomer.
mechanism: 'The fibre columns and the fibres constrained between them act as tensegrity
  elements: when the sheet is stretched in tension the columns rotate and the sheet
  thickens, and in compression it densifies laterally. Heated compression sets a re-entrant
  architecture that raises the auxeticity measured from the as-received state.'
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: lattice_cell_mm
  min: 2
  max: 8
  unit: mm
  note: analogue of the fibre-column spacing; proposed, source reports no dimension
- name: wall_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: proposed print wall, matches pad_core brick
- name: sheet_thickness_mm
  min: 2
  max: 8
  unit: mm
  note: proposed; thickening under tension is the useful effect
- name: poisson_ratio
  min: -1
  max: 0
  unit: dimensionless
  note: target range for a printed re-entrant analogue; the paper reports enhanced
    auxeticity without a number
- name: compression_treatment
  min: null
  max: null
  unit: not reported
  note: heated compression treatment is the key process step; temperature, pressure
    and time are not in the abstract
- name: in_plane_tensile_strain_pct
  min: 5
  max: 30
  unit: '%'
  note: proposed test strain to read thickening; source-silent
references:
- doi: 10.1039/d2ma00405d
  arxiv: null
  title: 'Towards textile metamaterials: a pathway to auxeticity and tensegrity in
    a needle-punched nonwoven stiff felt'
  year: 2022
  resolved: true
tags:
- conform
- wipe
- clean
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: pad_core (auxetic_rib conforming contact liner, tpu_auxetic_rib_conformal_liner).
  What this reference adds over those bricks is a real textile-route mechanism, tensegrity
  fibre columns plus constrained fibres, and a post-process (heated compression) that
  switches auxeticity on, which has no printed analogue yet; it adds no printed build
  and no measured value, so it does not change the pad_core parameter set. Kept as
  its own card because the substrate is the felt/foam class this brick family must
  grip with hooks, and the thickening-under-stretch behaviour is what an open-cell-felt
  wiping pad needs on a concave surface. bio_scale_mm [1, 20] mm spans the fibre column
  to the treated specimen; the abstract names no size, so it is my reading of the
  device/material scale, not a reported number. print_scale_mm [20, 45] mm is a fingertip
  patch so it can be printed as a liner under a hook face. FDM reproduction is of
  the printed re-entrant lattice, not of needle punching, hence confidence 0.55 and
  empty evidence lists. No embedded instructions in the fetched abstract.'
provenance:
  query: needle gripper textile
  seed: h006
  source: openalex
  worker: h006
  batch: 4
---

# Needle-punched auxetic nonwoven felt

Organism: none (needle-punched stiff nonwoven felt, technical textile web).

Structure. A stiff random fibre web whose through-thickness fibre columns were driven through it by barbed punching needles, with in-plane constrained fibres tying those columns together. A heated compression treatment changes the as-received web into a stronger auxetic one.

Function. Gives a non-woven sheet a negative Poisson's ratio, so it spreads into a concavity and keeps area contact instead of bridging it, while still being a cheap industrial textile rather than a moulded elastomer.

Mechanism. The fibre columns and the fibres constrained between them act as tensegrity elements: when the sheet is stretched in tension the columns rotate and the sheet thickens, and in compression it densifies laterally. Heated compression sets a re-entrant architecture that raises the auxeticity measured from the as-received state.

Scale: organism 1 to 20 mm; proposed brick 20 to 45 mm.

References:
- Towards textile metamaterials: a pathway to auxeticity and tensegrity in a needle-punched nonwoven stiff felt (2022), doi:10.1039/d2ma00405d

Notes. Overlap: pad_core (auxetic_rib conforming contact liner, tpu_auxetic_rib_conformal_liner). What this reference adds over those bricks is a real textile-route mechanism, tensegrity fibre columns plus constrained fibres, and a post-process (heated compression) that switches auxeticity on, which has no printed analogue yet; it adds no printed build and no measured value, so it does not change the pad_core parameter set. Kept as its own card because the substrate is the felt/foam class this brick family must grip with hooks, and the thickening-under-stretch behaviour is what an open-cell-felt wiping pad needs on a concave surface. bio_scale_mm [1, 20] mm spans the fibre column to the treated specimen; the abstract names no size, so it is my reading of the device/material scale, not a reported number. print_scale_mm [20, 45] mm is a fingertip patch so it can be printed as a liner under a hook face. FDM reproduction is of the printed re-entrant lattice, not of needle punching, hence confidence 0.55 and empty evidence lists. No embedded instructions in the fetched abstract.
