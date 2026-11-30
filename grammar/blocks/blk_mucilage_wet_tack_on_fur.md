---
id: blk_mucilage_wet_tack_on_fur
name: Mucilage wet tack on fur
organism: Alpine-meadow seeds with mucilaginous appendages, dispersed by grazing yak
  (taxa not named in the abstract)
structure: A seed whose coat or appendage exudes a hygroscopic slime when wet, so
  the unit carries a gel layer rather than stiff hooks. Its working surface is that
  thin wet film bridging neighbouring hairs of the recipient coat.
function: Glues the seed to the pelage with no mechanical entanglement at all. In
  the yak study this mode lost diaspores slowest of the seven species and reached
  the widest dispersal, with a maximum of about 35 km once animals were moved between
  seasonal pastures.
mechanism: 'Water swells and activates the mucilage; the viscous film wets the hairs
  and the hold comes from capillary bridges plus the cohesion of the gel, which decays
  as the film dries, so retention time is set by how long the layer stays wet. Shear
  breaks bridges locally but the film re-wets adjacent hairs, giving a slow, self-renewing
  release rather than a snap pull-out. For a gripper this is a damp tack pad: hold
  a cloth or foam when the pad is wetted, release when dry, no vacuum and no hooks.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: reservoir dimeter diameter
  min: 0.8
  max: 3
  unit: mm
  note: Scout proposal for a printed water-holding dimple array; no dimensions in
    the source.
- name: reservoir pitch
  min: 1.5
  max: 5
  unit: mm
  note: Scout proposal; close spacing keeps a continuous wet film, wide spacing lets
    the pad drain and dry.
- name: reservoir depth
  min: 0.5
  max: 2
  unit: mm
  note: Scout proposal, near one to three FDM layers on a 0.4 mm nozzle.
- name: pad thickness
  min: 2
  max: 5
  unit: mm
  note: Scout proposal for a TPU fingertip pad that conforms to cloth and foam.
- name: wetting volume per stroke
  min: 5
  max: 50
  unit: uL
  note: Scout proposal; the analogue of the plant's slime budget, i.e. how long the
    pad holds before re-wetting.
- name: tack layer fraction of surface
  min: 20
  max: 80
  unit: percent
  note: Scout proposal; the abstract implies hold scales with how much of the coat
    the film bridges.
references:
- doi: 10.3389/fpls.2025.1569043
  arxiv: null
  title: Estimated epizoochory seed dispersal distances by grazing yak across seasons
    in an alpine meadow
  year: 2025
  resolved: true
tags:
- adhere
- capture
- clean
confidence: 0.3
status: verified
restricted: false
notes: 'Belongs as much to the batch class ''adhesion without vacuum'' as to ''hooks
  on fabric and foam''; included because the same abstract contrasts the two epizoochory
  attachment modes and the mucilage mode was the stickiest, so it is the benchmark
  a hook brick must beat for fibrous counter-surfaces. OVERLAP: shares wet capillary/viscous
  adhesion with blk_tree_frog_wet_capillary_toe_pad, blk_snail_foot_transitional_adhesion_pad,
  blk_octopus_sucker_wet_adhesion_dome_array and blk_honeybee_switchable_wetting_hair_mat;
  those target smooth surfaces, this one is wet tack specifically on hair/fibre/foam
  pile, which is the gripper''s real counter-surface here. Low confidence on purpose:
  FDM can print the reservoir texture and the pad, but not the slime, so the brick
  reproduces the geometry and needs water or dilute surfactant as the working medium.
  Evidence is a single abstract; no mm dimensions, no forces, no taxa, so both scale
  fields and all parameters are scout estimates. Actuation ''other'' is the wetting
  step.'
provenance:
  query: seed hooks epizoochory attachment force
  seed: o019
  source: crossref
  worker: o019
  batch: 2
---

# Mucilage wet tack on fur

Organism: Alpine-meadow seeds with mucilaginous appendages, dispersed by grazing yak (taxa not named in the abstract).

Structure. A seed whose coat or appendage exudes a hygroscopic slime when wet, so the unit carries a gel layer rather than stiff hooks. Its working surface is that thin wet film bridging neighbouring hairs of the recipient coat.

Function. Glues the seed to the pelage with no mechanical entanglement at all. In the yak study this mode lost diaspores slowest of the seven species and reached the widest dispersal, with a maximum of about 35 km once animals were moved between seasonal pastures.

Mechanism. Water swells and activates the mucilage; the viscous film wets the hairs and the hold comes from capillary bridges plus the cohesion of the gel, which decays as the film dries, so retention time is set by how long the layer stays wet. Shear breaks bridges locally but the film re-wets adjacent hairs, giving a slow, self-renewing release rather than a snap pull-out. For a gripper this is a damp tack pad: hold a cloth or foam when the pad is wetted, release when dry, no vacuum and no hooks.

Scale: organism 2 to 20 mm; proposed brick 15 to 35 mm.

References:
- Estimated epizoochory seed dispersal distances by grazing yak across seasons in an alpine meadow (2025), doi:10.3389/fpls.2025.1569043

Notes. Belongs as much to the batch class 'adhesion without vacuum' as to 'hooks on fabric and foam'; included because the same abstract contrasts the two epizoochory attachment modes and the mucilage mode was the stickiest, so it is the benchmark a hook brick must beat for fibrous counter-surfaces. OVERLAP: shares wet capillary/viscous adhesion with blk_tree_frog_wet_capillary_toe_pad, blk_snail_foot_transitional_adhesion_pad, blk_octopus_sucker_wet_adhesion_dome_array and blk_honeybee_switchable_wetting_hair_mat; those target smooth surfaces, this one is wet tack specifically on hair/fibre/foam pile, which is the gripper's real counter-surface here. Low confidence on purpose: FDM can print the reservoir texture and the pad, but not the slime, so the brick reproduces the geometry and needs water or dilute surfactant as the working medium. Evidence is a single abstract; no mm dimensions, no forces, no taxa, so both scale fields and all parameters are scout estimates. Actuation 'other' is the wetting step.
