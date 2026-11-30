---
id: blk_buckling_written_ridge_skin_on_printed
name: Buckling-written ridge skin on printed TPU
organism: None reported (bilayer ABS and TPU FDM specimen under confined compression)
structure: Two polymer layers printed by fused filament deposition, a stiffer ABS
  film on a more compliant TPU substrate, with infill density, the number of film
  layers and print orientation varied as the manufacturing parameters. Loaded in plane
  while confined against out-of-plane motion, the surface film goes wrinkled and then
  folds.
function: 'It produces a surface texture that is not drawn but emerges after printing:
  wrinkle amplitude and wavelength set by the stiffness mismatch between film and
  substrate and by how far the pad is compressed. For a wiping tip it is a cheap route
  to a fine ridge field without needing the printer to place ridges at that pitch.'
mechanism: The stiff film is forced to shorten against a softer substrate; past a
  critical compression it buckles into periodic wrinkles, and further compression
  turns those wrinkles into folds or creases, which the study observed as a transition.
  Film thickness (number of printed layers), infill and the ABS/TPU modulus ratio
  therefore act as texture parameters rather than the part geometry. Directly printed
  ridges below about a bead width are impossible, so a post-print instability is the
  only way to get a finer field on the same machine.
bio_scale_mm:
- 15.0
- 50.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence:
- Bilayer compression specimens, ABS film over TPU substrate, FDM printed with infill
  density, film layer count and print orientation varied, wrinkle and crease patterns
  measured under confined compression, Hamaied 2024
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: printed film layer count
  min: null
  max: null
  unit: layers
  note: a varied parameter in the source; the abstract gives no values and film thickness
    is the main wavelength control
- name: infill density
  min: null
  max: null
  unit: '%'
  note: varied in the source, no values in the abstract; elsewhere in this seed 20-100%
    is the practical span
- name: print orientation
  min: null
  max: null
  unit: deg
  note: varied in the source; sets which direction the rasters and the wrinkles align
    with
- name: film to substrate stiffness mismatch
  min: null
  max: null
  unit: ratio
  note: named as the controlling factor (ABS versus TPU) but not quantified in the
    abstract
- name: applied compressive strain
  min: null
  max: null
  unit: '%'
  note: drives the wrinkle-to-crease transition; value not in the abstract
- name: wrinkle wavelength
  min: null
  max: null
  unit: mm
  note: the parameter that matters for a ridge pitch; not in the abstract, must be
    read from the figures
- name: wrinkle amplitude
  min: null
  max: null
  unit: mm
  note: same caveat; magnitude and wavelength are reported to vary but the numbers
    were not reachable
references:
- doi: 10.1002/masy.202300197
  arxiv: null
  title: Experimental Study on Surface Instabilities in FDM Printed Specimens under
    Compression
  year: 2024
  resolved: true
tags:
- wipe
- clean
- conform
- brush
confidence: 0.35
status: verified
restricted: false
notes: 'OVERLAP: batch-01''s directly printed ridge cards (blk_ateline_tail_tip_dermatoglyphic_friction,
  blk_fingerprint_ridge_moisture_softened_skin) and pad_scales; the difference is
  the fabrication route - those propose printing 0.6-3 mm ridges, this gets a sub-pitch
  texture from a post-print instability. Those two batch-01 cards are named from the
  library index only, so they are not listed as references here. WEAKNESSES, deliberately
  left visible: it is abstract-only (no text_file), so every parameter is null and
  there is not one number to build a template from - do not promote without reading
  the full text (a Wiley pdfdirect link is in the hit list). The ridges cannot be
  positioned, only tuned, which fights a grout-gap or corner task that needs ridges
  where the debris is. ABS is outside the TPU, PETG, PLA material set the library
  targets, so a PETG-film-on-TPU variant would have to be proven, and the pattern
  only exists while the pad is held compressed, which means the brick needs a tensile
  or wrap pre-load to keep the texture open. No organism in the source, so bio_scale_mm
  equals print_scale_mm as a flagged placeholder and is not a biological measurement.
  My reading is that this is a texture-fabrication note worth keeping on file rather
  than a brick candidate, hence the low confidence.'
provenance:
  query: FDM printed TPU bristle brush stiffness
  seed: p007
  source: s2
  worker: p007
  batch: 3
---

# Buckling-written ridge skin on printed TPU

Organism: None reported (bilayer ABS and TPU FDM specimen under confined compression).

Structure. Two polymer layers printed by fused filament deposition, a stiffer ABS film on a more compliant TPU substrate, with infill density, the number of film layers and print orientation varied as the manufacturing parameters. Loaded in plane while confined against out-of-plane motion, the surface film goes wrinkled and then folds.

Function. It produces a surface texture that is not drawn but emerges after printing: wrinkle amplitude and wavelength set by the stiffness mismatch between film and substrate and by how far the pad is compressed. For a wiping tip it is a cheap route to a fine ridge field without needing the printer to place ridges at that pitch.

Mechanism. The stiff film is forced to shorten against a softer substrate; past a critical compression it buckles into periodic wrinkles, and further compression turns those wrinkles into folds or creases, which the study observed as a transition. Film thickness (number of printed layers), infill and the ABS/TPU modulus ratio therefore act as texture parameters rather than the part geometry. Directly printed ridges below about a bead width are impossible, so a post-print instability is the only way to get a finer field on the same machine.

Scale: organism 15 to 50 mm; proposed brick 15 to 50 mm.

FDM evidence:
- Bilayer compression specimens, ABS film over TPU substrate, FDM printed with infill density, film layer count and print orientation varied, wrinkle and crease patterns measured under confined compression, Hamaied 2024

References:
- Experimental Study on Surface Instabilities in FDM Printed Specimens under Compression (2024), doi:10.1002/masy.202300197

Notes. OVERLAP: batch-01's directly printed ridge cards (blk_ateline_tail_tip_dermatoglyphic_friction, blk_fingerprint_ridge_moisture_softened_skin) and pad_scales; the difference is the fabrication route - those propose printing 0.6-3 mm ridges, this gets a sub-pitch texture from a post-print instability. Those two batch-01 cards are named from the library index only, so they are not listed as references here. WEAKNESSES, deliberately left visible: it is abstract-only (no text_file), so every parameter is null and there is not one number to build a template from - do not promote without reading the full text (a Wiley pdfdirect link is in the hit list). The ridges cannot be positioned, only tuned, which fights a grout-gap or corner task that needs ridges where the debris is. ABS is outside the TPU, PETG, PLA material set the library targets, so a PETG-film-on-TPU variant would have to be proven, and the pattern only exists while the pad is held compressed, which means the brick needs a tensile or wrap pre-load to keep the texture open. No organism in the source, so bio_scale_mm equals print_scale_mm as a flagged placeholder and is not a biological measurement. My reading is that this is a texture-fabrication note worth keeping on file rather than a brick candidate, hence the low confidence.
