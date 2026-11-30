---
id: blk_ostrich_toe_pad_trilayer_stack
name: Ostrich toe pad trilayer stack
organism: Struthio camelus (African ostrich)
structure: 'The plantar pad under the weight-bearing third toe is a tube-in-tube stack:
  a tough outer skin, a fascial sleeve beneath it, and three yellow tubular cushion
  bodies filling the interior. The same three-layer order, stratified epithelium over
  dermis over subcutaneous tissue, is reported for the cat paw pad.'
function: It carries the whole body weight on a small contact patch, with transient
  ground reaction forces reported as high as six times body weight, while keeping
  internal stress low enough to avoid soft-tissue damage and phalangeal dislocation.
  It also damps foot-strike vibration so the pad does not chatter and rebound on the
  ground.
mechanism: 'Each layer is softer than the one outside it, so under a 400 N static
  load the peak equivalent stress falls from 0.28 MPa in the skin to 0.12 MPa in the
  fascia to 0.07 MPa in the cushion, with strain decaying in the same outside-to-inside
  order. The stack also has a floor on its vibration spectrum: the computed minimum
  response frequency of the pad is 164.22 Hz, which keeps impact excitation away from
  resonance. Replacing the soft inner cushion with stiffer fascia, or removing the
  cushion entirely, gave worse reduction of the impact-force and negative-acceleration
  peaks at 0.669 and 1.339 m/s, so the ordering of the layers and not just their presence
  carries the cushioning.'
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: layer count
  min: 2
  max: 3
  unit: layers
  note: skin / fascia / cushion in the biological stack; the source's Model 4 (skin
    + fascia only) is the two-layer control
- name: outer-to-inner peak stress ratio
  min: 3
  max: 4
  unit: ratio
  note: 0.28 MPa skin vs 0.07 MPa cushion at 400 N static load
- name: first natural frequency
  min: 164.22
  max: null
  unit: Hz
  note: computed minimum for the biological pad; a printed pad should sit above its
    contact-event rate so it does not amplify vibration
- name: stack height (printed)
  min: 6
  max: 16
  unit: mm
  note: printed brick; per-layer thicknesses were in Table 2, which is past the end
    of the retrieved excerpt
- name: outer skin thickness (printed)
  min: 1.2
  max: 3
  unit: mm
  note: at least two extrusion widths so the stiff outer shell prints reliably; PETG
    shell over TPU core is the obvious realisation
- name: inner core infill fraction
  min: 10
  max: 40
  unit: '%'
  note: printed way to make the soft cushion layer; no biological value reported
- name: impact speed covered
  min: 0.669
  max: 1.339
  unit: m/s
  note: the two dynamic-analysis velocities of the source
- name: surface displacement at design load
  min: 0.28
  max: 0.53
  unit: mm
  note: lateral and longitudinal skin deformation of the biological pad at 400 N
references:
- doi: 10.1371/journal.pone.0216141
  arxiv: null
  title: FEM analysis in excellent cushion characteristic of ostrich (Struthio camelus)
    toe pads
  year: 2019
  resolved: true
- doi: 10.14943/jjvr.69.1.19
  arxiv: null
  title: 'Investigation on the cushioning characteristic of cat paw pad in motion:
    A synergy of its histological structure and kinematic mechanical characteristics'
  year: 2021
  resolved: true
tags:
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: this is a graded-stiffness variant of pad_plain (grammar/bricks/pad_plain.yaml:
  tip length 8-30 mm, tpu95a/petg/pla, min wall 0.8 mm, print pad-down), so a template
  can add a shell-plus-core stack without touching ports. Not duplicated by pad_scales
  (directional friction) or pad_pocket (sensing). Scale honesty: bio_scale_mm is my
  estimate, back-computed from the 400 N static load and the 0.28 MPa peak skin stress
  (order 1.4e3 mm2 of contact, i.e. tens of mm across the third toe); Table 1 specimen
  sizes were cut off, and the ostrich sampled was an 8-month, 83.5 kg sub-adult, not
  an adult. print_scale_mm was chosen to sit inside the existing 8-30 mm tip family
  with a 6-16 mm stack that a 0.8 mm minimum wall can actually build. Caveat: everything
  quantitative here is finite-element output (Abaqus), not a measured pad, and no
  specimen was printed; the 164.22 Hz figure is an undamped free-vibration eigenvalue.
  The cat paper is cited only for the matching three-layer histology and for the finding
  that the fore-pads do most of the cushioning; its retrieved text was a repository
  landing page with no body, so I used the abstract. Seeds s054 (cat paw pad mechanics)
  and s049 (human fingertip pulp) are adjacent and may return overlapping pad cards.'
provenance:
  query: mammal foot pad structure cushioning
  seed: s053
  source: openalex
  worker: s053
  batch: 1
---

# Ostrich toe pad trilayer stack

Organism: Struthio camelus (African ostrich).

Structure. The plantar pad under the weight-bearing third toe is a tube-in-tube stack: a tough outer skin, a fascial sleeve beneath it, and three yellow tubular cushion bodies filling the interior. The same three-layer order, stratified epithelium over dermis over subcutaneous tissue, is reported for the cat paw pad.

Function. It carries the whole body weight on a small contact patch, with transient ground reaction forces reported as high as six times body weight, while keeping internal stress low enough to avoid soft-tissue damage and phalangeal dislocation. It also damps foot-strike vibration so the pad does not chatter and rebound on the ground.

Mechanism. Each layer is softer than the one outside it, so under a 400 N static load the peak equivalent stress falls from 0.28 MPa in the skin to 0.12 MPa in the fascia to 0.07 MPa in the cushion, with strain decaying in the same outside-to-inside order. The stack also has a floor on its vibration spectrum: the computed minimum response frequency of the pad is 164.22 Hz, which keeps impact excitation away from resonance. Replacing the soft inner cushion with stiffer fascia, or removing the cushion entirely, gave worse reduction of the impact-force and negative-acceleration peaks at 0.669 and 1.339 m/s, so the ordering of the layers and not just their presence carries the cushioning.

Scale: organism 30 to 80 mm; proposed brick 12 to 35 mm.

References:
- FEM analysis in excellent cushion characteristic of ostrich (Struthio camelus) toe pads (2019), doi:10.1371/journal.pone.0216141
- Investigation on the cushioning characteristic of cat paw pad in motion: A synergy of its histological structure and kinematic mechanical characteristics (2021), doi:10.14943/jjvr.69.1.19

Notes. Overlap: this is a graded-stiffness variant of pad_plain (grammar/bricks/pad_plain.yaml: tip length 8-30 mm, tpu95a/petg/pla, min wall 0.8 mm, print pad-down), so a template can add a shell-plus-core stack without touching ports. Not duplicated by pad_scales (directional friction) or pad_pocket (sensing). Scale honesty: bio_scale_mm is my estimate, back-computed from the 400 N static load and the 0.28 MPa peak skin stress (order 1.4e3 mm2 of contact, i.e. tens of mm across the third toe); Table 1 specimen sizes were cut off, and the ostrich sampled was an 8-month, 83.5 kg sub-adult, not an adult. print_scale_mm was chosen to sit inside the existing 8-30 mm tip family with a 6-16 mm stack that a 0.8 mm minimum wall can actually build. Caveat: everything quantitative here is finite-element output (Abaqus), not a measured pad, and no specimen was printed; the 164.22 Hz figure is an undamped free-vibration eigenvalue. The cat paper is cited only for the matching three-layer histology and for the finding that the fore-pads do most of the cushioning; its retrieved text was a repository landing page with no body, so I used the abstract. Seeds s054 (cat paw pad mechanics) and s049 (human fingertip pulp) are adjacent and may return overlapping pad cards.
