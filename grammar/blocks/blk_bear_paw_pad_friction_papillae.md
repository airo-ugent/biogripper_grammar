---
id: blk_bear_paw_pad_friction_papillae
name: Bear paw pad friction papillae
organism: Ursus maritimus (polar bear), compared with American black bear and brown
  bear
structure: Microscopic conical papillae covering the weight-bearing surface of the
  paw pad, quantified as surface roughness power spectral density over five orders
  of magnitude across four bear species; polar bear papillae are 1.5 times taller
  and give 1.3 times more true surface area than black or brown bear pads, and interspecific
  variation in papillae base diameter is explained by paw pad width.
function: Increases friction on snow and ice so the animal can push off; taller papillae
  are estimated to compensate for the friction lost because polar bears have relatively
  small paw pads for their body size.
mechanism: Cones concentrate the same normal load into fewer, sharper contacts that
  penetrate the compliant snow layer, raising ploughing and interlocking shear, so
  frictional shear stress rises by a factor of 1.3-1.5 on snow. Absolute frictional
  force stays similar among species once pad area is accounted for, so the gain is
  per unit area, not total.
bio_scale_mm:
- 40.0
- 140.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Model papillae surfaces used in the snow friction experiments, three-dimensional
  printed (process and material not stated in the abstract), Orndorf 2022
actuation:
- passive
parameters:
- name: papillae height multiplier vs comparator pads
  min: 1.5
  max: 1.5
  unit: x
  note: polar bear vs black and brown bear
- name: true surface area multiplier
  min: 1.3
  max: 1.3
  unit: x
  note: source-reported for polar bear pads
- name: frictional shear stress gain
  min: 1.3
  max: 1.5
  unit: x
  note: measured on the printed model surfaces with snow
- name: papillae base diameter
  min: null
  max: null
  unit: mm
  note: abstract reports that base diameter scales with pad width but no absolute
    value; printable floor is about 0.8 mm on a 0.4 mm nozzle
- name: protrusion pitch
  min: 1.0
  max: 3.0
  unit: mm
  note: design range, my proposal, scaled up from biology so FDM can resolve it
- name: pad width across species
  min: 40
  max: 140
  unit: mm
  note: estimate; used only as the scaling variable
references:
- doi: 10.1098/rsif.2022.0466
  arxiv: null
  title: Polar bear paw pad surface roughness and its relevance to contact mechanics
    on snow
  year: 2022
  resolved: true
tags:
- conform
- adhere
- grasp
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: sits between pad_plain and blk_snake_scale and could also be read
  as a coarse sibling of pad_bristle; differs because the papillae are near-isotropic
  load-bearing cones on a cushioned pad, so they raise normal-direction shear without
  directional bias, which is what a wiping pad needs when the cloth must not slide
  out from under it. The real papillae are microscopic and a 0.4 mm-nozzle FDM print
  can only reproduce them as an array of about 1-3 mm bumps, so this is a scaled analogue,
  not a copy: confidence 0.55. Absolute sizes are not in the abstract (only ratios
  and the scaling with pad width), so every mm figure is my design proposal and is
  labelled as such; bio_scale_mm is an estimate for a bear paw pad. Best used as a
  texture layer on the pad bricks above rather than as its own brick.'
provenance:
  query: cat paw pad mechanics
  seed: s054
  source: crossref
  worker: s054
  batch: 1
---

# Bear paw pad friction papillae

Organism: Ursus maritimus (polar bear), compared with American black bear and brown bear.

Structure. Microscopic conical papillae covering the weight-bearing surface of the paw pad, quantified as surface roughness power spectral density over five orders of magnitude across four bear species; polar bear papillae are 1.5 times taller and give 1.3 times more true surface area than black or brown bear pads, and interspecific variation in papillae base diameter is explained by paw pad width.

Function. Increases friction on snow and ice so the animal can push off; taller papillae are estimated to compensate for the friction lost because polar bears have relatively small paw pads for their body size.

Mechanism. Cones concentrate the same normal load into fewer, sharper contacts that penetrate the compliant snow layer, raising ploughing and interlocking shear, so frictional shear stress rises by a factor of 1.3-1.5 on snow. Absolute frictional force stays similar among species once pad area is accounted for, so the gain is per unit area, not total.

Scale: organism 40 to 140 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Model papillae surfaces used in the snow friction experiments, three-dimensional printed (process and material not stated in the abstract), Orndorf 2022

References:
- Polar bear paw pad surface roughness and its relevance to contact mechanics on snow (2022), doi:10.1098/rsif.2022.0466

Notes. Overlap: sits between pad_plain and blk_snake_scale and could also be read as a coarse sibling of pad_bristle; differs because the papillae are near-isotropic load-bearing cones on a cushioned pad, so they raise normal-direction shear without directional bias, which is what a wiping pad needs when the cloth must not slide out from under it. The real papillae are microscopic and a 0.4 mm-nozzle FDM print can only reproduce them as an array of about 1-3 mm bumps, so this is a scaled analogue, not a copy: confidence 0.55. Absolute sizes are not in the abstract (only ratios and the scaling with pad width), so every mm figure is my design proposal and is labelled as such; bio_scale_mm is an estimate for a bear paw pad. Best used as a texture layer on the pad bricks above rather than as its own brick.
