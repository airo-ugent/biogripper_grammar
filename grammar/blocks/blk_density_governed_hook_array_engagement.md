---
id: blk_density_governed_hook_array_engagement
name: Density-governed hook-array engagement
organism: Arctium lappa (greater burdock) burr hook array, replicated as a superelastic
  NiTi micro-wire fastener
structure: Two facing arrays of identical hooks, each a 0.1 mm drawn wire bent to
  shape and rooted upright at equal height in a rigid substrate over a 20 mm x 20
  mm square, with random head yaw. In the burr the same geometry appears as recurved
  bract tips on the fruit head.
function: Holds two fibrous faces together in tension until a deliberate peel is applied,
  then releases; in the burdock archetype the hooks catch coat fibres and carry the
  seed away.
mechanism: 'Engagement is stochastic: only a fraction of hooks interlock, with the
  count given by the reported law N = round(0.21m + 0.0035m^2 - 6.6) for density m,
  so 3 of 121 engage at 30 hooks/cm2 but 245 of 961 at 240 hooks/cm2. Peak tensile
  strength then tracks that engaged count roughly linearly, 10.5 N/cm2 against 4 N/cm2
  for commercial polyester hook-and-loop, and the pull-stroke curve is many single-hook
  detachments spread as a Gaussian along the stroke, so hooks shed load one by one
  instead of at once. Strength saturates while partnerless hooks still add mass and
  contact resistance, which is why the arrays must stay sparse enough to close with
  no force and open silently; superelastic recovery of each wire is what lets the
  array re-engage after release.'
bio_scale_mm:
- 0.1
- 20.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook density
  min: 30
  max: 240
  unit: hooks/cm2
  note: the three tested array densities (samples A, B, C)
- name: engaged-hook fraction
  min: 2.5
  max: 25
  unit: '% of hooks'
  note: derived by evaluating the reported law at the reported densities against the
    reported counts (3/121 at 30, 245/961 at 240 hooks/cm2); not printed as a percentage
    in the paper
- name: tensile detachment strength
  min: 4
  max: 10.5
  unit: N/cm2
  note: 4 N/cm2 commercial polyester hook-and-loop, 10.5 N/cm2 for the superelastic
    array at 240 hooks/cm2 at room temperature
- name: array footprint side
  min: 20
  max: 60
  unit: mm
  note: 20 mm x 20 mm in the source; 60 mm is a proposal for a full fingertip or finger-belly
    patch
- name: hook shaft diameter
  min: 0.1
  max: 0.8
  unit: mm
  note: 100 um NiTi wire in the source; 0.8 mm is a proposal, the practical floor
    for a 0.4 mm FDM nozzle in TPU
- name: hook height above substrate
  min: 2
  max: 6
  unit: mm
  note: 'proposal: the source states all hooks stand at the same height but gives
    no number'
- name: approach kinematics
  min: null
  max: null
  unit: null
  note: 'fixed by the engagement model: substrates stay parallel, array edges unrotated,
    no lateral movement while closing'
- name: thermal tuning range
  min: 20
  max: 43
  unit: degC
  note: room-temperature superelastic plateau to the wire's R-to-austenite finish;
    detachment force rises with temperature until permanent set near Md, and the authors
    suggest resistive heating traces embedded in the backing
references:
- doi: 10.3390/met11060909
  arxiv: null
  title: Strength of Superelastic NiTi Velcro-Like Fasteners
  year: 2021
  resolved: true
tags:
- adhere
- lock
- capture
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: this is the engagement-mechanics reference the library lacks. blk_burdock_burr_hook_on_a_fibre_loop
  (bio 8-18 mm, print 25-60 mm) and blk_burdock_burr_hook_array give the hook geometry
  but no density law; the saturating-count knob is already argued in blk_mushroom_cap_soft_probabilistic_snag,
  and print_scale_mm keeps that family''s 25-60 mm patch so the three stack. Disclosure:
  Vokoun 2021 measures an engineered fastener, not a burr, so bio_scale_mm is the
  reported functional unit of the replica (100 um hook wire up to the 20 mm array
  side) and is NOT a burdock dimension. Both print-evidence lists are empty: the device
  is shape-set wire rooted in a cast liquid resin, which is not a print. Leads that
  appear only as citations inside the paper I read, so not listed as references (no
  abstracts seen): Pugno, Velcro nonlinear mechanics, doi:10.1063/1.2715478; Perez,
  multiscale hook-loop detachment-zone model, Purdue 2016; Mariani et al., stick-slip
  in Velcro, Tribology Letters 2014.'
provenance:
  query: hook and loop fastener engagement mechanics
  seed: o004
  source: openalex
  worker: o004
  batch: 2
---

# Density-governed hook-array engagement

Organism: Arctium lappa (greater burdock) burr hook array, replicated as a superelastic NiTi micro-wire fastener.

Structure. Two facing arrays of identical hooks, each a 0.1 mm drawn wire bent to shape and rooted upright at equal height in a rigid substrate over a 20 mm x 20 mm square, with random head yaw. In the burr the same geometry appears as recurved bract tips on the fruit head.

Function. Holds two fibrous faces together in tension until a deliberate peel is applied, then releases; in the burdock archetype the hooks catch coat fibres and carry the seed away.

Mechanism. Engagement is stochastic: only a fraction of hooks interlock, with the count given by the reported law N = round(0.21m + 0.0035m^2 - 6.6) for density m, so 3 of 121 engage at 30 hooks/cm2 but 245 of 961 at 240 hooks/cm2. Peak tensile strength then tracks that engaged count roughly linearly, 10.5 N/cm2 against 4 N/cm2 for commercial polyester hook-and-loop, and the pull-stroke curve is many single-hook detachments spread as a Gaussian along the stroke, so hooks shed load one by one instead of at once. Strength saturates while partnerless hooks still add mass and contact resistance, which is why the arrays must stay sparse enough to close with no force and open silently; superelastic recovery of each wire is what lets the array re-engage after release.

Scale: organism 0.1 to 20 mm; proposed brick 25 to 60 mm.

References:
- Strength of Superelastic NiTi Velcro-Like Fasteners (2021), doi:10.3390/met11060909

Notes. Overlap: this is the engagement-mechanics reference the library lacks. blk_burdock_burr_hook_on_a_fibre_loop (bio 8-18 mm, print 25-60 mm) and blk_burdock_burr_hook_array give the hook geometry but no density law; the saturating-count knob is already argued in blk_mushroom_cap_soft_probabilistic_snag, and print_scale_mm keeps that family's 25-60 mm patch so the three stack. Disclosure: Vokoun 2021 measures an engineered fastener, not a burr, so bio_scale_mm is the reported functional unit of the replica (100 um hook wire up to the 20 mm array side) and is NOT a burdock dimension. Both print-evidence lists are empty: the device is shape-set wire rooted in a cast liquid resin, which is not a print. Leads that appear only as citations inside the paper I read, so not listed as references (no abstracts seen): Pugno, Velcro nonlinear mechanics, doi:10.1063/1.2715478; Perez, multiscale hook-loop detachment-zone model, Purdue 2016; Mariani et al., stick-slip in Velcro, Tribology Letters 2014.
