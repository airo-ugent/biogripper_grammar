---
id: blk_bonded_stiff_nanorod_carpet_adds
name: Bonded stiff nanorod carpet adds friction
organism: Tree frogs (Hylidae/Rhacophoridae); keratin nanopillars of the toe-pad epithelium
structure: The tops of the pad's epithelial cells are carpeted with closely packed
  keratin nanopillars, and neighbouring pillars are bonded to one another along part
  of their length rather than standing free like gecko setae. The result is a thin,
  comparatively stiff felt riding on the soft cell beneath it.
function: It resists shear. The bonded carpet stiffens the contacting surface, so
  the animal can carry tangential load on smooth and on rough wet surfaces without
  the pad peeling away, which is what a climbing frog needs on a leaf that it must
  push against.
mechanism: 'Replicas of the closely packed keratin nanopillars as tightly arranged
  polycaprolactone nanorod arrays gave both higher adhesion and higher friction than
  arrays of hexagonal micropillars, on smooth and rough surfaces alike, and the authors
  attribute the gain to the increased stiffness of the bonded nanorod surface, contributing
  mainly to friction rather than adhesion. The transferable rule for a printed brick
  is a hard thin skin on a soft body: a dense or high-modulus face layer that cannot
  bend away locally raises the shear a wiping or scraping stroke can carry, while
  the compliant core still does the conforming. Note the split - the carpet buys shear,
  not pull-off, which is exactly the bias wanted for a wiping pad that must not stick
  to the surface it is cleaning.'
bio_scale_mm:
- 2.0
- 8.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Closely packed polycaprolactone nanorod arrays prepared by a mould process and chemical
  modification, with bonded nanorod walls - Zhekun Shi et al., 2021 (mould replication,
  not a print)
actuation:
- passive
- host_jaw
parameters:
- name: pad_diameter
  min: 20
  max: 45
  unit: mm
  note: fingertip pad carrying the skin/core stack; our choice
- name: skin_thickness
  min: 0.4
  max: 1.6
  unit: mm
  note: 'proposed: 1-4 FDM top layers or one extra perimeter shell over a soft core'
- name: skin_infill_density
  min: 70
  max: 100
  unit: '%'
  note: 'proposed: the dense face that stands in for the bonded carpet'
- name: core_infill_density
  min: 15
  max: 50
  unit: '%'
  note: 'proposed: keeps the pad conformable under the stiff face'
- name: skin_to_core_modulus_ratio
  min: 2
  max: 20
  unit: '-'
  note: the source gives the direction of the effect only (bonding raises surface
    stiffness); no ratio reported
- name: surface_relief_pitch
  min: 0.8
  max: 3
  unit: mm
  note: coarsest relief a nozzle can lay down; the true sub-micron carpet is outside
    FDM range
- name: interfacial_liquid_dose
  min: 10
  max: null
  unit: mg/cm^2
  note: wet-condition threshold from the companion 2026 drainage-pad source, used
    here as the operating envelope
references:
- doi: 10.1116/6.0000747
  arxiv: null
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction
  year: 2021
  resolved: true
- doi: 10.1049/bsb2.12049
  arxiv: null
  title: Recent progress of tree frog toe pads inspired wet adhesive materials
  year: 2022
  resolved: true
tags:
- adhere
- wipe
- scrape
confidence: 0.45
status: verified
restricted: false
notes: Overlaps blk_dense_nanopillar_carpet_on_frog_pad (identical biology) and blk_keratin_fibril_reinforced_pad_skin;
  the printed half is already in the library as blk_infill_graded_tpu_friction_face
  and blk_printed_foam_tpu_pad_with_taped_friction under pad_plain. What this card
  adds is the friction/adhesion split as a stated result (bonding raises surface stiffness
  and pays off in friction, not adhesion), which is a useful licence for a wipe face
  that should shear rather than stick, plus the moulded-PCL nanorod evidence. The
  sub-micron carpet itself cannot be FDM-printed at any resolution, so the brick is
  a skin/core proxy only, and confidence is capped at 0.45 for that reason. bio_scale_mm
  is my size-class estimate; the abstract reports only 'nanopillars' and 'nanorods'
  with no pad dimension.
provenance:
  query: tree frog inspired wet friction
  seed: g029
  source: crossref
  worker: g029
  batch: 3
---

# Bonded stiff nanorod carpet adds friction

Organism: Tree frogs (Hylidae/Rhacophoridae); keratin nanopillars of the toe-pad epithelium.

Structure. The tops of the pad's epithelial cells are carpeted with closely packed keratin nanopillars, and neighbouring pillars are bonded to one another along part of their length rather than standing free like gecko setae. The result is a thin, comparatively stiff felt riding on the soft cell beneath it.

Function. It resists shear. The bonded carpet stiffens the contacting surface, so the animal can carry tangential load on smooth and on rough wet surfaces without the pad peeling away, which is what a climbing frog needs on a leaf that it must push against.

Mechanism. Replicas of the closely packed keratin nanopillars as tightly arranged polycaprolactone nanorod arrays gave both higher adhesion and higher friction than arrays of hexagonal micropillars, on smooth and rough surfaces alike, and the authors attribute the gain to the increased stiffness of the bonded nanorod surface, contributing mainly to friction rather than adhesion. The transferable rule for a printed brick is a hard thin skin on a soft body: a dense or high-modulus face layer that cannot bend away locally raises the shear a wiping or scraping stroke can carry, while the compliant core still does the conforming. Note the split - the carpet buys shear, not pull-off, which is exactly the bias wanted for a wiping pad that must not stick to the surface it is cleaning.

Scale: organism 2 to 8 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Closely packed polycaprolactone nanorod arrays prepared by a mould process and chemical modification, with bonded nanorod walls - Zhekun Shi et al., 2021 (mould replication, not a print)

References:
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction (2021), doi:10.1116/6.0000747
- Recent progress of tree frog toe pads inspired wet adhesive materials (2022), doi:10.1049/bsb2.12049

Notes. Overlaps blk_dense_nanopillar_carpet_on_frog_pad (identical biology) and blk_keratin_fibril_reinforced_pad_skin; the printed half is already in the library as blk_infill_graded_tpu_friction_face and blk_printed_foam_tpu_pad_with_taped_friction under pad_plain. What this card adds is the friction/adhesion split as a stated result (bonding raises surface stiffness and pays off in friction, not adhesion), which is a useful licence for a wipe face that should shear rather than stick, plus the moulded-PCL nanorod evidence. The sub-micron carpet itself cannot be FDM-printed at any resolution, so the brick is a skin/core proxy only, and confidence is capped at 0.45 for that reason. bio_scale_mm is my size-class estimate; the abstract reports only 'nanopillars' and 'nanorods' with no pad dimension.
