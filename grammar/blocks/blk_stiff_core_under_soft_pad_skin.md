---
id: blk_stiff_core_under_soft_pad_skin
name: Stiff core under soft pad skin
organism: Tree frogs (Hylidae, Rhacophoridae); keratinized epithelium imaged on rock
  frog Sphaerodactylus parvus / Staurois parvus
structure: Each soft epithelial cell facet is crossed by densely packed, roughly vertical
  hard keratin nanofibrils 300-400 nm in diameter, standing inside a much softer cell
  matrix and tilted 60-90 degrees to the pad surface. The replica is a PDMS micropillar
  (E about 2 MPa) loaded with polystyrene nanopillars (E about 3 GPa) at a volume
  fraction of 0.39, left under about 100 nm of bare PDMS at the top.
function: It gives the pad a wear-resistant load-bearing skeleton so it survives jumping
  impacts, while the soft matrix keeps the surface compliant enough to conform and
  stick - the animal needs strong adhesion and strong friction at the same time, which
  a single homogeneous material struggles to give.
mechanism: 'When the matrix-to-fibre bond is strong, the embedded fibrils act as a
  stiff core and the peak normal stress at the contact shifts from the rim to the
  centre, so a detachment crack has to start in the middle of the contact and the
  pull-off force rises (finite-element normalized stress peak 1.39 at the nanopillar
  centre). With weak interfacial bonding the same reinforcement lowers adhesion below
  plain soft PDMS, so interface strength, not stiffness alone, is the design variable.
  The apparent composite modulus is irrelevant to the effect: the reinforced pillar
  is about 500 times stiffer than plain PDMS by the rule-of-mixtures estimate and
  still adheres better when bonded.'
bio_scale_mm:
- 0.01
- 0.02
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- PDMS micropillars embedding vertically aligned polystyrene nanopillars (500 nm period,
  330 nm diameter, 10 um rods trimmed to 5 um), made by AAO replication, vinyl silane
  surface treatment, nickel-mold embossing and PDMS casting; no filament process stated,
  Xue 2017
actuation:
- passive
- host_jaw
parameters:
- name: soft skin thickness over stiff core
  min: 0.0001
  max: 0.4
  unit: mm
  note: about 100 nm in the replica; 0.4 mm is roughly the thinnest reliable FDM skin.
    The effect is governed by skin thickness over post diameter, so keep that ratio
- name: stiff-phase volume fraction
  min: 0.39
  max: 0.39
  unit: '-'
  note: the printed analogue is the infill/post-area fraction of the pad face
- name: fibre angle to pad surface
  min: 60
  max: 90
  unit: deg
  note: bio range; 0-30 deg from vertical. Sheared replicas ended up slightly tilted
    and still worked
- name: matrix modulus
  min: 2
  max: 2
  unit: MPa
  note: PDMS in the replica; the thickest TPU family sits in this order
- name: stiff-phase modulus
  min: 3000
  max: 3000
  unit: MPa
  note: polystyrene in the replica; PETG or PLA posts are the same order, so the contrast
    is reproducible
- name: pillar diameter
  min: 0.02
  max: 2.0
  unit: mm
  note: 20 um moulded; 1-2 mm is what an FDM pad face can actually place
- name: matrix-fibre bond state
  min: null
  max: null
  unit: '-'
  note: 'categorical but decisive: bonded (vinyl-treated) improves adhesion, unbonded
    degrades it'
- name: loading force
  min: 1
  max: 10
  unit: mN
  note: test range on the 5 mm ruby probe; not geometric, included because adhesion
    is load-dependent
references:
- doi: 10.1021/acsnano.7b04994
  arxiv: '1711.09066'
  title: Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree
    Frog
  year: 2017
  resolved: true
- doi: 10.1116/6.0000747
  arxiv: '2103.03090'
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction
  year: 2021
  resolved: true
tags:
- adhere
- grasp
- wipe
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: nearest are blk_gradient_stiffness_frog_pad_micropillars, blk_pillar_foot_with_load_graded_tethers,
  blk_tpu_fingertip_cap_over_rigid_link (pad_plain) and blk_infill_graded_tpu_friction_face.
  This card is distinct because it is a stress-redistribution mechanism (move the
  peak normal stress to the contact centre to raise pull-off), not a graded-stiffness
  mechanism, and it names bond strength between the two phases as the controlling
  variable. Printed route I propose: rigid PETG or PLA posts printed into the pad
  body, or inserts glued in, capped by a thin TPU skin - single-material version is
  coarse infill posts under a few solid skin layers, which is why confidence is only
  moderate (the 100 nm skin of the real design is 3-4 orders below any FDM wall, so
  only the ratio, not the absolute, transfers). FDM EVIDENCE MISSING: the source is
  moulding and casting only. bio_scale_mm again reports the cell facet because the
  pad size is not given.'
provenance:
  query: tree frog adhesion
  seed: g004
  source: arxiv
  worker: g004
  batch: 3
---

# Stiff core under soft pad skin

Organism: Tree frogs (Hylidae, Rhacophoridae); keratinized epithelium imaged on rock frog Sphaerodactylus parvus / Staurois parvus.

Structure. Each soft epithelial cell facet is crossed by densely packed, roughly vertical hard keratin nanofibrils 300-400 nm in diameter, standing inside a much softer cell matrix and tilted 60-90 degrees to the pad surface. The replica is a PDMS micropillar (E about 2 MPa) loaded with polystyrene nanopillars (E about 3 GPa) at a volume fraction of 0.39, left under about 100 nm of bare PDMS at the top.

Function. It gives the pad a wear-resistant load-bearing skeleton so it survives jumping impacts, while the soft matrix keeps the surface compliant enough to conform and stick - the animal needs strong adhesion and strong friction at the same time, which a single homogeneous material struggles to give.

Mechanism. When the matrix-to-fibre bond is strong, the embedded fibrils act as a stiff core and the peak normal stress at the contact shifts from the rim to the centre, so a detachment crack has to start in the middle of the contact and the pull-off force rises (finite-element normalized stress peak 1.39 at the nanopillar centre). With weak interfacial bonding the same reinforcement lowers adhesion below plain soft PDMS, so interface strength, not stiffness alone, is the design variable. The apparent composite modulus is irrelevant to the effect: the reinforced pillar is about 500 times stiffer than plain PDMS by the rule-of-mixtures estimate and still adheres better when bonded.

Scale: organism 0.01 to 0.02 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- PDMS micropillars embedding vertically aligned polystyrene nanopillars (500 nm period, 330 nm diameter, 10 um rods trimmed to 5 um), made by AAO replication, vinyl silane surface treatment, nickel-mold embossing and PDMS casting; no filament process stated, Xue 2017

References:
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction (2021), doi:10.1116/6.0000747

Notes. OVERLAP: nearest are blk_gradient_stiffness_frog_pad_micropillars, blk_pillar_foot_with_load_graded_tethers, blk_tpu_fingertip_cap_over_rigid_link (pad_plain) and blk_infill_graded_tpu_friction_face. This card is distinct because it is a stress-redistribution mechanism (move the peak normal stress to the contact centre to raise pull-off), not a graded-stiffness mechanism, and it names bond strength between the two phases as the controlling variable. Printed route I propose: rigid PETG or PLA posts printed into the pad body, or inserts glued in, capped by a thin TPU skin - single-material version is coarse infill posts under a few solid skin layers, which is why confidence is only moderate (the 100 nm skin of the real design is 3-4 orders below any FDM wall, so only the ratio, not the absolute, transfers). FDM EVIDENCE MISSING: the source is moulding and casting only. bio_scale_mm again reports the cell facet because the pad size is not given.
