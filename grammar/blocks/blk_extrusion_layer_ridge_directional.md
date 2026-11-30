---
id: blk_extrusion_layer_ridge_directional
name: Extrusion layer-ridge directional friction face
organism: none (extrusion-printed polymer jaw-face, deposited bead/layer ridges)
structure: The bead and layer stack of the print itself, forming a periodic ridge-valley
  texture whose direction is fixed by the toolpath, with a layer-by-layer microstructure
  inside each bead.
function: Gives a contact face whose friction and wear depend on whether sliding runs
  across the deposited ridges or along them, so grip direction is chosen at slicing
  time rather than by adding a texture.
mechanism: Across the ridges the asperities plough and interlock with the counter-surface,
  raising both friction and material removal; along the ridges the contact rolls and
  lifts, lowering them. The same layered build makes the near-surface microstructure
  direction-dependent, so wear resistance and stiffness are also anisotropic and follow
  print orientation.
bio_scale_mm:
- 0.4
- 3.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- PEEK printed through the material extrusion (ME) process, analysed for how its layer-by-layer
  microstructure affects friction and wear and for directional mechanical properties,
  Maydanshahi et al. as cited in Hossain 2026 (review uses the term material extrusion
  and does not say FDM, FFF or filament, so this is filed here rather than as FDM
  evidence)
actuation:
- passive
- host_jaw
parameters:
- name: ridge_pitch
  min: 0.4
  max: 3.0
  unit: mm
  note: set by nozzle diameter and line spacing, not by a model
- name: ridge_height
  min: 0.2
  max: 1.2
  unit: mm
  note: layer height plus bead crown
- name: toolpath_direction
  min: 0
  max: 90
  unit: deg to sliding direction
  note: the design variable; 90 deg maximises ploughing grip
- name: contact_fraction
  min: 0.3
  max: 0.9
  unit: fraction of nominal area
  note: sparse ridges raise true-contact pressure on curved surfaces
- name: layer_height
  min: 0.1
  max: 0.4
  unit: mm
  note: proposed; finer layers reduce the ridge anisotropy
- name: face_length
  min: 20
  max: 45
  unit: mm
  note: print_scale_mm chosen as a jaw insert spanning a fingertip
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- lock
- wipe
- scrape
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: restates pad_tread, specifically blk_layer_ridge_directional_friction_face
  and blk_print_ridge_directional_friction_tread; it adds a material-extrusion polymer
  reference for direction-dependent friction AND wear, and the parameter that orientation
  also sets stiffness. Deliberately filed as other_print_evidence under the batch
  rule that a print enters fdm_evidence only if the source says FDM, FFF, fused filament
  or filament printer - ''material extrusion (ME)'' of PEEK is almost certainly that
  family, but I did not infer it. Measured value reported by the review for a printed-polymer
  interface: a biomimetic layered hydrogel coating on a rigid PEEK substrate reaches
  an ultra-low coefficient of friction of about 0.01 under a 5 N load with good wear
  resistance in prolonged reciprocating sliding (soft porous water-retaining layer
  over a dense load-bearing layer) - the only friction number in the fetched text,
  and it is friction reduction rather than grip. No organism, so bio_scale_mm is the
  device''s own ridge feature size (bead width/layer pitch order), not an anatomical
  unit.'
provenance:
  query: 3D printed angled pillars friction anisotropy
  seed: g013
  source: openalex
  worker: g013
  batch: 4
---

# Extrusion layer-ridge directional friction face

Organism: none (extrusion-printed polymer jaw-face, deposited bead/layer ridges).

Structure. The bead and layer stack of the print itself, forming a periodic ridge-valley texture whose direction is fixed by the toolpath, with a layer-by-layer microstructure inside each bead.

Function. Gives a contact face whose friction and wear depend on whether sliding runs across the deposited ridges or along them, so grip direction is chosen at slicing time rather than by adding a texture.

Mechanism. Across the ridges the asperities plough and interlock with the counter-surface, raising both friction and material removal; along the ridges the contact rolls and lifts, lowering them. The same layered build makes the near-surface microstructure direction-dependent, so wear resistance and stiffness are also anisotropic and follow print orientation.

Scale: organism 0.4 to 3 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- PEEK printed through the material extrusion (ME) process, analysed for how its layer-by-layer microstructure affects friction and wear and for directional mechanical properties, Maydanshahi et al. as cited in Hossain 2026 (review uses the term material extrusion and does not say FDM, FFF or filament, so this is filed here rather than as FDM evidence)

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Overlap: restates pad_tread, specifically blk_layer_ridge_directional_friction_face and blk_print_ridge_directional_friction_tread; it adds a material-extrusion polymer reference for direction-dependent friction AND wear, and the parameter that orientation also sets stiffness. Deliberately filed as other_print_evidence under the batch rule that a print enters fdm_evidence only if the source says FDM, FFF, fused filament or filament printer - 'material extrusion (ME)' of PEEK is almost certainly that family, but I did not infer it. Measured value reported by the review for a printed-polymer interface: a biomimetic layered hydrogel coating on a rigid PEEK substrate reaches an ultra-low coefficient of friction of about 0.01 under a 5 N load with good wear resistance in prolonged reciprocating sliding (soft porous water-retaining layer over a dense load-bearing layer) - the only friction number in the fetched text, and it is friction reduction rather than grip. No organism, so bio_scale_mm is the device's own ridge feature size (bead width/layer pitch order), not an anatomical unit.
