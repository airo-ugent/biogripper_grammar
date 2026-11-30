---
id: blk_plankton_net_size_selective_retention
name: Plankton net size-selective retention
organism: Engrauris japonicus (Japanese anchovy) larvae in bongo and ring plankton
  nets
structure: A conical-cylinder filter net of square or slightly rectangular mesh whose
  mouth area is 5 to 10 times the collecting section, towed obliquely from about 45
  m; mesh openings are 0.14x0.17 mm, 0.20x0.20 mm and 0.355 mm in the nets and flume
  test described, against animals 4 to 10 mm long.
function: 'Collects a size-selected sample: it holds anything whose largest cross-section
  exceeds the mesh diagonal and lets smaller organisms and water through, and the
  study measured what fraction of the population each net shape actually captured.'
mechanism: 'Two thresholds set capture. Geometrically, retention requires the body''s
  maximum cross-section to exceed the mesh diagonal (0.22 and 0.28 mm for the two
  meshes above; a 4.5 mm larva measured 0.28 mm across), so mesh selectivity is a
  pure size ratio. Behaviourally, a competent swimmer escapes a moving mouth: larvae
  over about 7 mm avoided the nets at night, and at 10 mm the day catch ratio fell
  to about 0.2 for the 23.4 cm net and about 0.05 for the 130 cm net, with daytime
  capture probability estimated below 0.2 and below 0.05. Flow uniformity across the
  mesh face also matters - at opening ratio 5 or more the velocity over the mouth
  cross-section was nearly uniform, so the whole filtering area was working.'
bio_scale_mm:
- 0.14
- 10.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: mesh_opening_mm
  min: 0.2
  max: 4.0
  unit: mm
  note: 0.14x0.17, 0.20x0.20 and 0.355 mm in the sources; printed 1-4 mm on a 0.4
    mm nozzle, same size-ratio law
- name: mesh_diagonal_mm
  min: 0.22
  max: 0.28
  unit: mm
  note: computed in the paper from the mesh widths, assuming no distortion; the actual
    retention threshold
- name: retention_ratio_cross_section_over_diagonal
  min: 1.0
  max: 1.6
  unit: '-'
  note: retained above 1; a 4.5 mm larva was 0.28 mm across, i.e. just over the finer
    diagonal
- name: mesh_aspect_ratio
  min: 1.0
  max: 1.2
  unit: '-'
  note: rectangular 0.14x0.17 versus square 0.20x0.20
- name: mouth_to_collector_area_ratio
  min: 5
  max: 10
  unit: '-'
  note: opening ratio of the two samplers; 5 and above gave near-uniform flow over
    the mesh
- name: engagement_speed_m_per_s
  min: 0.67
  max: 1.94
  unit: m/s
  note: 0.67-0.72 and 0.92-0.98 m/s in the two nets, 0.83-1.94 m/s in the earlier
    speed study; faster engagement captured more of the motile targets
references:
- doi: 10.2331/suisan.60.741
  arxiv: null
  title: Comparison of Capture Probability between Two Different Net Samplers for
    the Anchovy Larva Engrauris japonicus.
  year: 1994
  resolved: true
tags:
- capture
- clean
confidence: 0.75
status: verified
restricted: false
notes: 'This is an engineered sampler, not an organ - the biological content is the
  size-selectivity law (retain when cross-section exceeds mesh diagonal) and the escape
  threshold of motile targets, both of which transfer directly to a printed mesh scoop
  or dust-pan tip that must keep the debris it has swept up. Overlaps card 1 (caddisfly
  suspended capture net) which carries the same numbers as its sieve reference; the
  curator may merge them and keep only the parameter law. No FDM or any other printing
  evidence. Caution on the sourced numbers: the cached full text is Japanese with
  heavily scrambled OCR, so the mesh-to-sampler pairing is read back from the diagonal
  passage (0.22 mm goes with 0.14x0.17 mm, 0.28 mm with 0.20x0.20 mm) and the opening
  ratios 5 and 10 could not be assigned to a named net with confidence; the abstract
  figures (23.4 cm and 130 cm mouths, capture below 0.2 and below 0.05 at 10 mm) are
  reliable. bio_scale_mm spans two different things on purpose - 0.14 mm is the mesh
  opening, 10 mm the retained larva - because the functional unit is the mesh-to-particle
  pair.'
provenance:
  query: caddisfly larva net capture
  seed: s107
  source: s2
  worker: s107
  batch: 1
---

# Plankton net size-selective retention

Organism: Engrauris japonicus (Japanese anchovy) larvae in bongo and ring plankton nets.

Structure. A conical-cylinder filter net of square or slightly rectangular mesh whose mouth area is 5 to 10 times the collecting section, towed obliquely from about 45 m; mesh openings are 0.14x0.17 mm, 0.20x0.20 mm and 0.355 mm in the nets and flume test described, against animals 4 to 10 mm long.

Function. Collects a size-selected sample: it holds anything whose largest cross-section exceeds the mesh diagonal and lets smaller organisms and water through, and the study measured what fraction of the population each net shape actually captured.

Mechanism. Two thresholds set capture. Geometrically, retention requires the body's maximum cross-section to exceed the mesh diagonal (0.22 and 0.28 mm for the two meshes above; a 4.5 mm larva measured 0.28 mm across), so mesh selectivity is a pure size ratio. Behaviourally, a competent swimmer escapes a moving mouth: larvae over about 7 mm avoided the nets at night, and at 10 mm the day catch ratio fell to about 0.2 for the 23.4 cm net and about 0.05 for the 130 cm net, with daytime capture probability estimated below 0.2 and below 0.05. Flow uniformity across the mesh face also matters - at opening ratio 5 or more the velocity over the mouth cross-section was nearly uniform, so the whole filtering area was working.

Scale: organism 0.14 to 10 mm; proposed brick 40 to 90 mm.

References:
- Comparison of Capture Probability between Two Different Net Samplers for the Anchovy Larva Engrauris japonicus. (1994), doi:10.2331/suisan.60.741

Notes. This is an engineered sampler, not an organ - the biological content is the size-selectivity law (retain when cross-section exceeds mesh diagonal) and the escape threshold of motile targets, both of which transfer directly to a printed mesh scoop or dust-pan tip that must keep the debris it has swept up. Overlaps card 1 (caddisfly suspended capture net) which carries the same numbers as its sieve reference; the curator may merge them and keep only the parameter law. No FDM or any other printing evidence. Caution on the sourced numbers: the cached full text is Japanese with heavily scrambled OCR, so the mesh-to-sampler pairing is read back from the diagonal passage (0.22 mm goes with 0.14x0.17 mm, 0.28 mm with 0.20x0.20 mm) and the opening ratios 5 and 10 could not be assigned to a named net with confidence; the abstract figures (23.4 cm and 130 cm mouths, capture below 0.2 and below 0.05 at 10 mm) are reliable. bio_scale_mm spans two different things on purpose - 0.14 mm is the mesh opening, 10 mm the retained larva - because the functional unit is the mesh-to-particle pair.
