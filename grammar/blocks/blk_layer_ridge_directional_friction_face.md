---
id: blk_layer_ridge_directional_friction_face
name: Layer-ridge directional friction face
organism: 'No organism in either source (both characterise FDM/FFF surfaces). Nearest
  biological model: the backward-angled free edge of snake ventral scales (Serpentes),
  already held as blk_snake_scale.'
structure: 'The as-built contact face of an FDM part is a regular micro-groove field:
  valleys between successive deposited roads, with a one-layer step repeated along
  the build direction. Its geometry is set only by how the part stood on the bed,
  by layer thickness and by nozzle diameter.'
function: Ventral scale edges give a snake more resistance to rearward slip than to
  forward glide, so it can push its body along a branch. The printed equivalent gives
  a wiping face that bites on the working stroke and eases on the return, with no
  separate texture to design or print.
mechanism: Sliding across the roads forces the counterface to plough the ridges (mean
  Ra 11.93 um, Rz 39.0-43.7 um), while sliding along them lets it run in the valleys
  (mean Ra 0.79 um) - a roughly fifteen-fold topographic contrast on one un-post-processed
  face. Ficzere 2024 measured roughness, not coefficient of friction, so the directional
  grip is inferred from the mapped anisotropy plus the tribology literature it cites.
  Frunzaverde et al. 2022 show the same PLA face also changes friction with extrusion
  temperature (200-240 C) and filament colour, so the process recipe belongs to the
  mechanism.
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence:
- multi-surface test specimen printed by FDM, filament not named in the paper, one
  face mapped at Ra 11.93 um across the layer grooves vs 0.79 um along them, Ficzere
  2024
- 30/30/10 mm prismatic friction and wear specimens, PLA natural and PLA black, 0.2
  mm layers, 0.4 mm brass nozzle, 45/-45 deg raster, FFF/FDM, Frunzaverde et al. 2022
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: Ra_across_layer_grooves
  min: 11.49
  max: 12.56
  unit: um
  note: Ficzere 2024 Table 1, vertical profiles perpendicular to the roads, un-post-processed
    FDM face
- name: Ra_along_layer_grooves
  min: 0.7
  max: 0.9
  unit: um
  note: Ficzere 2024 mean of the horizontal profiles parallel to the roads
- name: Rz_across_layer_grooves
  min: 39.0
  max: 43.7
  unit: um
  note: peak-to-valley that the counterface must ride over on the grip stroke
- name: groove_direction_to_stroke
  min: 0
  max: 90
  unit: deg
  note: 'the design dial: 0 deg slides along the roads (slippery), 90 deg across them
    (grippy); orientation chosen at slicing time'
- name: layer_thickness
  min: 0.1
  max: 0.3
  unit: mm
  note: Frunzaverde 2022 fixed 0.2 mm; sets groove pitch and so ploughing resistance
- name: nozzle_diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: Frunzaverde 2022; road width, hence valley spacing
- name: extrusion_temperature
  min: 200
  max: 240
  unit: degC
  note: Frunzaverde 2022 swept PLA 200-240 C and reported different friction performance,
    plus a natural-vs-black filament effect
- name: wall_lines_under_the_face
  min: 2
  max: 6
  unit: '-'
  note: Frunzaverde 2022 used 2 wall lines at 100 % infill to keep the face homogeneous;
    more lines flatten the ridge field
references:
- doi: 10.3311/ppme.37770
  arxiv: null
  title: Surface Anisotropy on 3D Printed Parts
  year: 2024
  resolved: true
- doi: 10.3390/polym14101978
  arxiv: null
  title: The Influence of the Printing Temperature and the Filament Color on the Dimensional
    Accuracy, Tensile Strength, and Friction Performance of FFF-Printed PLA Specimens
  year: 2022
  resolved: true
tags:
- wipe
- scrape
- grasp
- adhere
confidence: 0.8
status: merged
restricted: false
notes: 'Overlaps blk_print_layer_ridge_friction_and_sealing (same physical effect,
  already held with organism ''None reported''); this card adds the measured 15-fold
  Ra anisotropy, the 0.2 mm layer / 0.4 mm nozzle / 200-240 C / 45 deg raster parameter
  band and the build-orientation dial, which the existing card does not quantify.
  Also adjacent to blk_snake_scale and pad_scales (biological directional friction)
  and blk_angled_bristle_array_anisotropic. Doubt: neither source reports a coefficient
  of friction for the groove direction - Ficzere maps topography only, and Frunzaverde''s
  friction numbers fall after the 20k-character cut of the fetched text, so the directional-friction
  claim is inference from roughness and needs a bench check on a printed pad. bio_scale_mm
  is the width of the analogue''s ridged scale row/pad, not a source measurement;
  print_scale_mm is my proposal, with 10 mm taken from the thickness of Frunzaverde''s
  printed friction prisms and 60 mm as the widest wiping face that suits a cobot fingertip.'
provenance:
  query: variable friction fingertip 3D printed
  seed: g015
  source: s2
  worker: g015
  batch: 3
---

# Layer-ridge directional friction face

Organism: No organism in either source (both characterise FDM/FFF surfaces). Nearest biological model: the backward-angled free edge of snake ventral scales (Serpentes), already held as blk_snake_scale..

Structure. The as-built contact face of an FDM part is a regular micro-groove field: valleys between successive deposited roads, with a one-layer step repeated along the build direction. Its geometry is set only by how the part stood on the bed, by layer thickness and by nozzle diameter.

Function. Ventral scale edges give a snake more resistance to rearward slip than to forward glide, so it can push its body along a branch. The printed equivalent gives a wiping face that bites on the working stroke and eases on the return, with no separate texture to design or print.

Mechanism. Sliding across the roads forces the counterface to plough the ridges (mean Ra 11.93 um, Rz 39.0-43.7 um), while sliding along them lets it run in the valleys (mean Ra 0.79 um) - a roughly fifteen-fold topographic contrast on one un-post-processed face. Ficzere 2024 measured roughness, not coefficient of friction, so the directional grip is inferred from the mapped anisotropy plus the tribology literature it cites. Frunzaverde et al. 2022 show the same PLA face also changes friction with extrusion temperature (200-240 C) and filament colour, so the process recipe belongs to the mechanism.

Scale: organism 8 to 30 mm; proposed brick 10 to 60 mm.

FDM evidence:
- multi-surface test specimen printed by FDM, filament not named in the paper, one face mapped at Ra 11.93 um across the layer grooves vs 0.79 um along them, Ficzere 2024
- 30/30/10 mm prismatic friction and wear specimens, PLA natural and PLA black, 0.2 mm layers, 0.4 mm brass nozzle, 45/-45 deg raster, FFF/FDM, Frunzaverde et al. 2022

References:
- Surface Anisotropy on 3D Printed Parts (2024), doi:10.3311/ppme.37770
- The Influence of the Printing Temperature and the Filament Color on the Dimensional Accuracy, Tensile Strength, and Friction Performance of FFF-Printed PLA Specimens (2022), doi:10.3390/polym14101978

Notes. Overlaps blk_print_layer_ridge_friction_and_sealing (same physical effect, already held with organism 'None reported'); this card adds the measured 15-fold Ra anisotropy, the 0.2 mm layer / 0.4 mm nozzle / 200-240 C / 45 deg raster parameter band and the build-orientation dial, which the existing card does not quantify. Also adjacent to blk_snake_scale and pad_scales (biological directional friction) and blk_angled_bristle_array_anisotropic. Doubt: neither source reports a coefficient of friction for the groove direction - Ficzere maps topography only, and Frunzaverde's friction numbers fall after the 20k-character cut of the fetched text, so the directional-friction claim is inference from roughness and needs a bench check on a printed pad. bio_scale_mm is the width of the analogue's ridged scale row/pad, not a source measurement; print_scale_mm is my proposal, with 10 mm taken from the thickness of Frunzaverde's printed friction prisms and 60 mm as the widest wiping face that suits a cobot fingertip.
