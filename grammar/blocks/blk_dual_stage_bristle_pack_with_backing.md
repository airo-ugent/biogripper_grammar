---
id: blk_dual_stage_bristle_pack_with_backing
name: Dual-stage bristle pack with backing shelf
organism: none; dual-stage brush seal, two bristle packs in series with a backing
  plate under each
structure: Two bristle packs mounted in series along the shaft with an interstage
  cavity between them, each pack backed by a plate whose height can be set independently
  so the rear row is supported over part of its length.
function: It splits one large pressure drop across two contact rows so that neither
  pack has to take the full deflection, which is what protects seal life in a high-ratio
  stage.
mechanism: 'The pressure split between the stages sets which pack loads harder, and
  that split is not fixed: raising the inlet/outlet ratio moves share from the first
  pack to the second, and the second pack''s tips deflect more for the same reason.
  Raising the backing plate height pushes pressure-drop share back onto the first
  pack, increasing its maximum tip deflection while reducing the second''s, so a support
  shelf is a tuning knob for load distribution rather than a simple stiffener.'
bio_scale_mm:
- 0.005
- 0.1
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: bristle_stages
  min: 2
  max: 2
  unit: count
  note: two packs in series separated by an interstage cavity
- name: backing_plate_height
  min: null
  max: null
  unit: mm
  note: studied as a variable; taller plate shifts pressure-drop share onto the first
    pack; no value in the abstract (text truncated)
- name: first_stage_pressure_share
  min: 26.84
  max: 37.13
  unit: '%'
  note: share of total drop taken by stage 1, falling as inlet/outlet pressure ratio
    rises
- name: second_stage_pressure_share
  min: 62.87
  max: 73.16
  unit: '%'
  note: complementary share taken by stage 2 over the same sweep
- name: stage1_max_tip_deflection_gain
  min: 43.75
  max: 43.75
  unit: '%'
  note: increase in maximum bristle tip deflection of stage 1 across the pressure-ratio
    sweep
- name: stage2_max_tip_deflection_gain
  min: 58.92
  max: 58.92
  unit: '%'
  note: same for stage 2, i.e. the rear row is the more sensitive one
- name: bristle_diameter
  min: null
  max: null
  unit: mm
  note: listed as a studied variable in the abstract; direction and range are cut
    off, so nothing is quotable
references:
- doi: 10.2139/ssrn.6734299
  arxiv: null
  title: Experimental and numerical study on the influence of interstage pressure
    drops of a dual-stage brush seal on the deflection characteristics of bristle
  year: 2026
  resolved: true
tags:
- brush
- conform
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'Printed reading: a two-row TPU brush where the rear row carries an integral
  backing shelf of chosen height, so a wiping stroke is shared between rows and the
  front row can be made to take more or less of the load without changing filament.
  Overlap: extends pad_bristle (the library has single-row and interference fields,
  no staged row with a support shelf) and touches pad_core, whose spring-lamella TPU
  fingertip pad is the closest existing backing structure. Class gate NOT met: the
  source is an SSRN preprint of a flow/deflection rig with no printing of any kind,
  so fdm_evidence and other_print_evidence are empty; confidence is only about whether
  the geometry prints, not about a measured wipe. Measurements carried: stage-1 pressure
  share 37.13% -> 26.84% and stage-2 62.87% -> 73.16% as the inlet/outlet ratio rises;
  maximum tip deflection +43.75% (stage 1) and +58.92% (stage 2); stage 2 deflection
  is more sensitive to the ratio; taller backing plate raises stage-1 maximum deflection
  and lowers stage-2. No force, deflection in mm, or cleaning fraction is reported
  in the abstract, and the parameter list is truncated. bio_scale_mm repeats the only
  pack length scales in this hit set (0.005-0.015 mm gapping, 0.1 mm clearance from
  10.1115/1.4050065); this paper itself reports no mm dimensions. print_scale_mm 20-45
  mm is my proposal: two rows at 2-4 mm pitch over a fingertip patch plus a 3-6 mm
  shelf lands inside a printable brick. No embedded instructions found.'
provenance:
  query: bristle deflection model brush
  seed: w013
  source: crossref
  worker: w013
  batch: 4
---

# Dual-stage bristle pack with backing shelf

Organism: none; dual-stage brush seal, two bristle packs in series with a backing plate under each.

Structure. Two bristle packs mounted in series along the shaft with an interstage cavity between them, each pack backed by a plate whose height can be set independently so the rear row is supported over part of its length.

Function. It splits one large pressure drop across two contact rows so that neither pack has to take the full deflection, which is what protects seal life in a high-ratio stage.

Mechanism. The pressure split between the stages sets which pack loads harder, and that split is not fixed: raising the inlet/outlet ratio moves share from the first pack to the second, and the second pack's tips deflect more for the same reason. Raising the backing plate height pushes pressure-drop share back onto the first pack, increasing its maximum tip deflection while reducing the second's, so a support shelf is a tuning knob for load distribution rather than a simple stiffener.

Scale: organism 0.005 to 0.1 mm; proposed brick 20 to 45 mm.

References:
- Experimental and numerical study on the influence of interstage pressure drops of a dual-stage brush seal on the deflection characteristics of bristle (2026), doi:10.2139/ssrn.6734299

Notes. Printed reading: a two-row TPU brush where the rear row carries an integral backing shelf of chosen height, so a wiping stroke is shared between rows and the front row can be made to take more or less of the load without changing filament. Overlap: extends pad_bristle (the library has single-row and interference fields, no staged row with a support shelf) and touches pad_core, whose spring-lamella TPU fingertip pad is the closest existing backing structure. Class gate NOT met: the source is an SSRN preprint of a flow/deflection rig with no printing of any kind, so fdm_evidence and other_print_evidence are empty; confidence is only about whether the geometry prints, not about a measured wipe. Measurements carried: stage-1 pressure share 37.13% -> 26.84% and stage-2 62.87% -> 73.16% as the inlet/outlet ratio rises; maximum tip deflection +43.75% (stage 1) and +58.92% (stage 2); stage 2 deflection is more sensitive to the ratio; taller backing plate raises stage-1 maximum deflection and lowers stage-2. No force, deflection in mm, or cleaning fraction is reported in the abstract, and the parameter list is truncated. bio_scale_mm repeats the only pack length scales in this hit set (0.005-0.015 mm gapping, 0.1 mm clearance from 10.1115/1.4050065); this paper itself reports no mm dimensions. print_scale_mm 20-45 mm is my proposal: two rows at 2-4 mm pitch over a fingertip patch plus a 3-6 mm shelf lands inside a printable brick. No embedded instructions found.
