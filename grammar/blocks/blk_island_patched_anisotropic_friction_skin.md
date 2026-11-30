---
id: blk_island_patched_anisotropic_friction_skin
name: Island-patched anisotropic friction skin
organism: None in source (elastic slider on a rigid patterned substrate); biological
  and bio-inspired structured surfaces are the paper's stated motivation
structure: A continuous soft pad whose mating face is broken up by an engineered pattern
  of cavities, pillars or elongated islands, so only part of the face actually bears
  on the countersurface while the rest floats clear of it.
function: It sets how much grip the fingertip pad offers and makes that grip depend
  on the direction the pad is dragged, without changing material or normal load.
mechanism: 'In the 2-D spring-block model every block standing over a detached zone
  is given zero friction, so the pattern carves the contact into islands and the elastic
  mesh of the pad redistributes load between them as the slider advances. Because
  that load transfer is directional, the macroscopic static and dynamic coefficients
  depend non-trivially on the angle between the sliding direction and the pattern,
  which is how friction is ''effectively tuned by appropriate design of such surface
  features''. Damping form matters too: viscous damping on each block''s velocity
  suppresses stick-slip, while damping on relative block motion (viscoelastic) makes
  slips coherent across the whole face.'
bio_scale_mm:
- 0.1
- 10.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pattern pitch
  min: 0.5
  max: 5
  unit: mm
  note: FDM-resolvable stand-in for the model's mesh spacing, which the paper picks
    to match the feature size of benchmark structured-surface experiments (numeric
    value lost in the text extract)
- name: island area fraction
  min: 0.2
  max: 0.8
  unit: '-'
  note: share of the face still bearing; the model zeroes friction over detached zones
- name: island elongation
  min: 1
  max: 8
  unit: '-'
  note: the paper's 'complex anisotropic structures'; elongated islands are what make
    friction direction-dependent
- name: pattern orientation to stroke
  min: 0
  max: 90
  unit: deg
  note: 'the central result: friction varies non-trivially with this angle alone'
- name: pad elastic modulus
  min: null
  max: null
  unit: MPa
  note: source states a rubber-like modulus in MPa (number rendered as an equation
    and missing from the extract); filament prints are stiffer, so the pattern has
    to carry more of the anisotropy
- name: normal pressure
  min: null
  max: null
  unit: kPa
  note: source uses a kPa-order default and reports only a few-percent sensitivity
    to pressure and to slider velocity
- name: damping character
  min: null
  max: null
  unit: '-'
  note: per-block viscous vs internal viscoelastic damping changes stick-slip from
    scattered to whole-face coherent slips - directly the 'judder' a wipe stroke would
    feel
references:
- doi: 10.1016/j.jmps.2017.11.015
  arxiv: '1706.08055'
  title: A 2-D Model for friction of complex anisotropic surfaces
  year: 2017
  resolved: true
- doi: 10.1038/ncomms10745
  arxiv: '1504.05253'
  title: Switchable friction enabled by nanoscale self-assembly on graphene
  year: 2015
  resolved: true
tags:
- adhere
- wipe
- conform
- grasp
confidence: 0.65
status: verified
restricted: false
notes: 'Only the abstract and the first ~20k characters of the full text were available;
  the extract cuts off in section 3.1.1, so the groove, cavity and anisotropic-patterning
  results in sections 3.2-3.4 were NOT read and no quantitative friction-vs-angle
  values can be claimed from this paper. bio_scale_mm is the model''s surface-feature
  scale, not an organism. Overlap: pad_plain (blk_infill_graded_tpu_friction_face,
  blk_printed_foam_tpu_pad_with_taped_friction), pad_scales, and the directional-friction
  bristles listed on the previous card. New content for the library: (a) anisotropy
  is a property of the whole compliant skin, not of the local pattern, because load
  redistributes between islands - so a patchwork or taped-on friction sheet will not
  behave like a monolithically printed pad; (b) the stick-slip/damping warning; (c)
  an anisotropy target of the order of 200 percent is physically attainable in a patterned
  friction field (the graphene reference - its friction domains are written with a
  scanning probe at 4-6 nm period, far from FDM, so it is cited as a magnitude target
  only, not as print evidence). No printing by any process appears in either source.'
provenance:
  query: anisotropic friction
  seed: g005
  source: arxiv
  worker: g005
  batch: 3
---

# Island-patched anisotropic friction skin

Organism: None in source (elastic slider on a rigid patterned substrate); biological and bio-inspired structured surfaces are the paper's stated motivation.

Structure. A continuous soft pad whose mating face is broken up by an engineered pattern of cavities, pillars or elongated islands, so only part of the face actually bears on the countersurface while the rest floats clear of it.

Function. It sets how much grip the fingertip pad offers and makes that grip depend on the direction the pad is dragged, without changing material or normal load.

Mechanism. In the 2-D spring-block model every block standing over a detached zone is given zero friction, so the pattern carves the contact into islands and the elastic mesh of the pad redistributes load between them as the slider advances. Because that load transfer is directional, the macroscopic static and dynamic coefficients depend non-trivially on the angle between the sliding direction and the pattern, which is how friction is 'effectively tuned by appropriate design of such surface features'. Damping form matters too: viscous damping on each block's velocity suppresses stick-slip, while damping on relative block motion (viscoelastic) makes slips coherent across the whole face.

Scale: organism 0.1 to 10 mm; proposed brick 30 to 80 mm.

References:
- A 2-D Model for friction of complex anisotropic surfaces (2017), doi:10.1016/j.jmps.2017.11.015
- Switchable friction enabled by nanoscale self-assembly on graphene (2015), doi:10.1038/ncomms10745

Notes. Only the abstract and the first ~20k characters of the full text were available; the extract cuts off in section 3.1.1, so the groove, cavity and anisotropic-patterning results in sections 3.2-3.4 were NOT read and no quantitative friction-vs-angle values can be claimed from this paper. bio_scale_mm is the model's surface-feature scale, not an organism. Overlap: pad_plain (blk_infill_graded_tpu_friction_face, blk_printed_foam_tpu_pad_with_taped_friction), pad_scales, and the directional-friction bristles listed on the previous card. New content for the library: (a) anisotropy is a property of the whole compliant skin, not of the local pattern, because load redistributes between islands - so a patchwork or taped-on friction sheet will not behave like a monolithically printed pad; (b) the stick-slip/damping warning; (c) an anisotropy target of the order of 200 percent is physically attainable in a patterned friction field (the graphene reference - its friction domains are written with a scanning probe at 4-6 nm period, far from FDM, so it is cited as a magnitude target only, not as print evidence). No printing by any process appears in either source.
