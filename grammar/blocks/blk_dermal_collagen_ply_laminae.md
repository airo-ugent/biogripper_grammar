---
id: blk_dermal_collagen_ply_laminae
name: Dermal collagen ply laminae
organism: Mammalia dermis (glabrous skin of hands and feet)
structure: 'A soft multilayer membrane: a tough thin outer layer, an inner network
  of collagen bundles laid in alternating orientations like plywood, and a more compliant
  deep layer, all in one continuous material.'
function: It gives the skin high stretch in every direction while resisting tearing
  and split-propagation, keeps water and debris out, and returns energy after each
  deformation instead of staying creased.
mechanism: Load is shared by plies whose fibre directions differ, so no single ply
  takes the full strain and a crack must cross plies of another orientation to propagate.
  Putting a stiffer or functional ply on the outside and a compliant one inside trades
  flexibility against durability and conductivity in a stack that stays monolithic.
  Printed as alternating soft TPU and conductive TPU plies the same lamination tunes
  the sheet's tensile behaviour and gives it strain sensitivity.
bio_scale_mm:
- 0.5
- 50.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Multilayer TPU/E-TPU laminates printed by FDM from five filaments in TPU/E-TPU stacks
  (TET, ETE, TETE/ETET plus pure-TPU and pure-E-TPU references), with layer thickness,
  print speed and extruder temperature varied and tensile strength and strain-at-yield
  modelled, Farid 2024
- Multi-material FDM printing of conductive-TPU strain-gauge plies laminated inside
  a non-conductive TPU strap (one continuous printed skin with functional plies),
  Wolterink 2021
other_print_evidence:
- Lattice-metamaterial and wavy-interconnect layers embedded in soft bodies by DLP
  plus direct ink writing for stretchable conformal electronics, Zhu 2025 (non-filament
  laminate route)
actuation:
- passive
- host_jaw
- pneumatic
parameters:
- name: ply count
  min: 1
  max: 4
  unit: layers
  note: pure single-material references up to 4-ply TETE/ETET stacks
- name: conductive ply fraction
  min: 0.33
  max: 0.67
  unit: fraction
  note: flex-first stack (one E-TPU ply of three) versus conductivity-first stack
    (two of three)
- name: layer thickness
  min: null
  max: null
  unit: mm
  note: varied at three levels in Farid 2024; the level values are not in the abstract
    I saw
- name: print speed
  min: null
  max: null
  unit: mm/s
  note: varied at three levels in Farid 2024; values not stated in the abstract
- name: extruder temperature
  min: 210
  max: 230
  unit: C
  note: range taken from the TPU extrusion sweeps of Ameen 2024 and Wu 2026, not from
    Farid 2024
- name: ply gauge factor
  min: -15
  max: -15
  unit: dimensionless
  note: 'conductive TPU ply: resistance falls with strain, so a laminate can be both
    skin and sensor'
- name: usable ply strain
  min: 0
  max: 0.2
  unit: strain
  note: beyond about 0.2 strain the resistance trend reverses and the signal becomes
    non-monotonic (Wolterink 2021)
- name: post-print anneal
  min: 80
  max: 80
  unit: C
  note: 15 h anneal used on printed multi-material TPU skins to stabilise them
references:
- doi: 10.1557/s43578-024-01365-x
  arxiv: null
  title: Superior tensile properties of FDM 3D-printed TPU/E-TPU layered structure
  year: 2024
  resolved: true
- doi: 10.3390/s21134271
  arxiv: null
  title: A 3D-Printed Soft Fingertip Sensor for Providing Information about Normal
    and Shear Components of Interaction Forces
  year: 2021
  resolved: true
- doi: 10.1126/sciadv.adz2928
  arxiv: null
  title: Multimaterial 3D printed soft robots with embedded actuation and sensing
  year: 2025
  resolved: true
tags:
- conform
- wipe
- scrape
confidence: 0.65
status: rejected
restricted: false
notes: 'Overlap: shares the printed-conductive-TPU-skin idea with the fingertip-pulp
  card from this same seed (that card is the whole tip, this one is only the laminated
  shell, which could also cap a pad_plain or pad_bristle face). Grounding is the weakest
  of the four: Farid 2024 is a tensile-characterisation study of TPU/E-TPU stacks
  with no biological claim, and the dermal-plywood framing plus the 0.5-50 mm bio
  scale are my own (real dermis is far thinner; I widened the range to describe a
  skin patch, and a promotion pass should tighten it or reframe the card as a plain
  laminate material rule). The three-level settings that Farid 2024 actually varied
  are not in the abstract, so those parameter rows are null and only a direction for
  the template; reported model quality was R2 75.7% tensile strength and 71.4% strain
  at yield, i.e. the print settings matter but the trend is weakly explained. No embedded
  instructions found in any fetched text; the texts carry only the pipeline''s DATA
  header.'
provenance:
  query: soft fingertip lattice 3D printed TPU
  seed: s051
  source: s2
  worker: s051
  batch: 1
---

# Dermal collagen ply laminae

Organism: Mammalia dermis (glabrous skin of hands and feet).

Structure. A soft multilayer membrane: a tough thin outer layer, an inner network of collagen bundles laid in alternating orientations like plywood, and a more compliant deep layer, all in one continuous material.

Function. It gives the skin high stretch in every direction while resisting tearing and split-propagation, keeps water and debris out, and returns energy after each deformation instead of staying creased.

Mechanism. Load is shared by plies whose fibre directions differ, so no single ply takes the full strain and a crack must cross plies of another orientation to propagate. Putting a stiffer or functional ply on the outside and a compliant one inside trades flexibility against durability and conductivity in a stack that stays monolithic. Printed as alternating soft TPU and conductive TPU plies the same lamination tunes the sheet's tensile behaviour and gives it strain sensitivity.

Scale: organism 0.5 to 50 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Multilayer TPU/E-TPU laminates printed by FDM from five filaments in TPU/E-TPU stacks (TET, ETE, TETE/ETET plus pure-TPU and pure-E-TPU references), with layer thickness, print speed and extruder temperature varied and tensile strength and strain-at-yield modelled, Farid 2024
- Multi-material FDM printing of conductive-TPU strain-gauge plies laminated inside a non-conductive TPU strap (one continuous printed skin with functional plies), Wolterink 2021

Other print evidence (not FDM):
- Lattice-metamaterial and wavy-interconnect layers embedded in soft bodies by DLP plus direct ink writing for stretchable conformal electronics, Zhu 2025 (non-filament laminate route)

References:
- Superior tensile properties of FDM 3D-printed TPU/E-TPU layered structure (2024), doi:10.1557/s43578-024-01365-x
- A 3D-Printed Soft Fingertip Sensor for Providing Information about Normal and Shear Components of Interaction Forces (2021), doi:10.3390/s21134271
- Multimaterial 3D printed soft robots with embedded actuation and sensing (2025), doi:10.1126/sciadv.adz2928

Notes. Overlap: shares the printed-conductive-TPU-skin idea with the fingertip-pulp card from this same seed (that card is the whole tip, this one is only the laminated shell, which could also cap a pad_plain or pad_bristle face). Grounding is the weakest of the four: Farid 2024 is a tensile-characterisation study of TPU/E-TPU stacks with no biological claim, and the dermal-plywood framing plus the 0.5-50 mm bio scale are my own (real dermis is far thinner; I widened the range to describe a skin patch, and a promotion pass should tighten it or reframe the card as a plain laminate material rule). The three-level settings that Farid 2024 actually varied are not in the abstract, so those parameter rows are null and only a direction for the template; reported model quality was R2 75.7% tensile strength and 71.4% strain at yield, i.e. the print settings matter but the trend is weakly explained. No embedded instructions found in any fetched text; the texts carry only the pipeline's DATA header.
