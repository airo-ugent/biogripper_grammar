---
id: blk_print_layer_ridge_friction_and_sealing
name: Print layer-ridge friction and sealing control
organism: None reported (surface finishing of FDM polymer parts; no organism in any
  source read)
structure: 'The working face of a printed compliant element: either left as deposited,
  a stack of bead lines carrying tens-of-micron ridges, or reworked by sanding, gap
  filling, coating, annealing or solvent/polymer smoothing into a near-flat skin.'
function: Decides whether a printed tip grips, abrades and sheds debris (rough ridged
  face) or slides, seals and carries cleaning fluid without leaking (smoothed or coated
  face); also sets wetting, gloss, scratch and chemical resistance of the brick itself.
mechanism: Bead deposition leaves directional micro-relief that raises friction anisotropy
  and inter-bead porosity. Abrasion truncates the ridges, polymer/solvent smoothing
  re-flows the surface (roughness dropped from tens of microns to a few nanometres
  while the part shape was maintained, proving relief and shape are independently
  tunable), and coatings or gap fillers close the pores that make FDM parts leaky
  for fluid microchannels.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence:
- FDM polymer parts post-processed by support removal, sanding and gap filling; property
  enhancement by annealing, UV curing and coating (review) — Dizon 2021
other_print_evidence:
- 3D-printed optics (aspherical mirrors, concentrator arrays, immersion lenses), printing
  process stated only as commercial technology, polymer-smoothed to a few nm roughness
  — Vaidya 2018
- Microfluidic devices printed by extrusion/FDM and by SLA among four processes reviewed
  with achievements and limitations — Waheed 2016
actuation:
- passive
parameters:
- name: as-printed surface roughness
  min: 10
  max: 100
  unit: µm
  note: Source wording is 'tens of microns'; order-of-magnitude for the as-deposited
    bead relief
- name: smoothed surface roughness
  min: 1
  max: 20
  unit: nm
  note: Polymer smoothing reached a few nm while overall shape was maintained (Vaidya
    2018)
- name: finish method
  min: null
  max: null
  unit: null
  note: Sanding, gap filling, vapor/solvent smoothing, coating, annealing, UV curing;
    choice depends on material and process (Dizon 2021)
- name: applied coating layer
  min: null
  max: null
  unit: null
  note: Ex-situ application of another material layer to set wetting, gloss, scratch
    and chemical resistance (Dizon 2021)
- name: fluid-channel sealing
  min: null
  max: null
  unit: null
  note: Extrusion printing is discussed among processes with leak-tightness limitations
    for microchannels (Waheed 2016); assume any built-in cleaning-fluid passage needs
    post-sealing
references:
- doi: 10.3390/technologies9030061
  arxiv: null
  title: Post-Processing of 3D-Printed Polymers
  year: 2021
  resolved: true
- doi: 10.1038/s41378-018-0015-4
  arxiv: null
  title: 3D printed optics with nanometer scale surface roughness
  year: 2018
  resolved: true
- doi: 10.1039/c6lc00284f
  arxiv: null
  title: '3D printed microfluidic devices: enablers and barriers'
  year: 2016
  resolved: true
tags:
- wipe
- scrape
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'Deliberately not a biological mechanism: a cross-cutting process knob, included
  because the batch class is ''TPU and PETG compliant elements'' and this seed returned
  process rather than biology. Overlap: governs the surface of existing tip bricks
  (pad_plain, pad_bristle, pad_scales) and parallels the wetting/ridge concepts in
  blk_fingerprint_ridge_moisture_softened_skin and blk_honeybee_switchable_wetting_hair_mat
  without duplicating their geometry. Doubt: the 20k-char extract of Dizon 2021 covers
  the taxonomy and process review, not material-specific TPU/PETG results, and no
  TPU sandability numbers were found; roughness magnitudes come from Vaidya 2018 whose
  print process (likely resin-based) is not FDM, so they are indicative only.'
provenance:
  query: 3D printed cleaning brush flexible filament
  seed: t012
  source: openalex
  worker: t012
  batch: 2
---

# Print layer-ridge friction and sealing control

Organism: None reported (surface finishing of FDM polymer parts; no organism in any source read).

Structure. The working face of a printed compliant element: either left as deposited, a stack of bead lines carrying tens-of-micron ridges, or reworked by sanding, gap filling, coating, annealing or solvent/polymer smoothing into a near-flat skin.

Function. Decides whether a printed tip grips, abrades and sheds debris (rough ridged face) or slides, seals and carries cleaning fluid without leaking (smoothed or coated face); also sets wetting, gloss, scratch and chemical resistance of the brick itself.

Mechanism. Bead deposition leaves directional micro-relief that raises friction anisotropy and inter-bead porosity. Abrasion truncates the ridges, polymer/solvent smoothing re-flows the surface (roughness dropped from tens of microns to a few nanometres while the part shape was maintained, proving relief and shape are independently tunable), and coatings or gap fillers close the pores that make FDM parts leaky for fluid microchannels.

Scale: organism 10 to 60 mm; proposed brick 10 to 60 mm.

FDM evidence:
- FDM polymer parts post-processed by support removal, sanding and gap filling; property enhancement by annealing, UV curing and coating (review) — Dizon 2021

Other print evidence (not FDM):
- 3D-printed optics (aspherical mirrors, concentrator arrays, immersion lenses), printing process stated only as commercial technology, polymer-smoothed to a few nm roughness — Vaidya 2018
- Microfluidic devices printed by extrusion/FDM and by SLA among four processes reviewed with achievements and limitations — Waheed 2016

References:
- Post-Processing of 3D-Printed Polymers (2021), doi:10.3390/technologies9030061
- 3D printed optics with nanometer scale surface roughness (2018), doi:10.1038/s41378-018-0015-4
- 3D printed microfluidic devices: enablers and barriers (2016), doi:10.1039/c6lc00284f

Notes. Deliberately not a biological mechanism: a cross-cutting process knob, included because the batch class is 'TPU and PETG compliant elements' and this seed returned process rather than biology. Overlap: governs the surface of existing tip bricks (pad_plain, pad_bristle, pad_scales) and parallels the wetting/ridge concepts in blk_fingerprint_ridge_moisture_softened_skin and blk_honeybee_switchable_wetting_hair_mat without duplicating their geometry. Doubt: the 20k-char extract of Dizon 2021 covers the taxonomy and process review, not material-specific TPU/PETG results, and no TPU sandability numbers were found; roughness magnitudes come from Vaidya 2018 whose print process (likely resin-based) is not FDM, so they are indicative only.
