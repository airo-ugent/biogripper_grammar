---
id: blk_chiton_scale_hook_and_cup_shingle
name: Chiton scale hook-and-cup shingle
organism: Rhyssoplax canariensis (chiton; Chitonidae, subfamily Chitoninae)
structure: 'An individual girdle scale is a two-part element: a diamond-shaped prismatic
  base bonded in soft tissue up to the height where the hook begins, and a curving
  cup-like hook that projects over the next scale in the array. The 3D reconstructions
  also show a dimple in the base, depressions on the dorsal surface reaching ca. 100
  um deep, and a roughened posterior margin.'
function: The hook lets a rigid tile cover its neighbour's attachment gap without
  taking away the array's ability to bend, so the girdle stays sealed against grit,
  predators and water loss while the animal crawls over uneven rock.
mechanism: Loading one way makes the hooks ride up and over each other, so the sheet
  opens and flexes; loading the other way seats each hook into the cup of its neighbour
  and the tile array behaves as a continuous stiff shell. Shear between neighbours
  is carried by the organic inter-scale matrix, which stops at the height where the
  hook starts and leaves the overlapping tips free to slide. The result is a one-way
  mechanical interlock with no hinge, catch or muscle in it.
bio_scale_mm:
- 0.1
- 2.0
print_scale_mm:
- 3.0
- 15.0
fdm_evidence: []
other_print_evidence:
- Parametric scale-geometry analogue tiles printed in the chiton-inspired flexible
  armour (multi-material 3D printing, process and materials not stated as filament
  in the extracted text), Connors et al. 2019
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: imbrication angle alpha
  min: null
  max: null
  unit: deg
  note: source defines alpha as the medial lean of the hook; numeric values sit in
    figures outside the extracted text
- name: inclination angle beta
  min: null
  max: null
  unit: deg
  note: defined in the same morphometric set as alpha; no value in the extracted text
- name: base-height fraction h1/H
  min: null
  max: null
  unit: ratio
  note: height from base to inflection point over total height, one of the measured
    ratios; value not readable
- name: printed tile element length
  min: 3
  max: 8
  unit: mm
  note: one hook-cup element, upscaled from 0.1-0.5 mm biological
- name: printed hook overlap
  min: 1
  max: 3
  unit: mm
  note: proposed; must exceed a printable wall so the hook does not tear out
- name: matrix fill height fraction
  min: 0.4
  max: 0.7
  unit: ratio
  note: proposed from the report that inter-scale tissue rises only to where the hook
    starts, so the tips stay free
- name: dorsal depression depth
  min: 0.1
  max: 0.1
  unit: mm
  note: ca. 100 um deep pits on the biological scale face; texture, printable only
    as a roughened top
references:
- doi: 10.1038/s41467-019-13215-0
  arxiv: null
  title: Bioinspired design of flexible armor based on chiton scales
  year: 2019
  resolved: true
tags:
- lock
- stiffen
- conform
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_snake_overlapping_flake_low_friction and pad_scales (directional
  overlapping flakes), blk_ratchet and blk_brittle_star_lock (positive one-way catch
  - the chiton hook is a frictional shingle shoulder, not a ratchet tooth), blk_tile_boundary_crack_arrest.
  New element-level content: the base-plus-hook geometry, the fact that the inter-scale
  matrix only fills the lower part of the scale, and the roughened posterior margin.
  The tendon entry in actuation is my extension (cinching a shingle sheet taut to
  suppress overlap); the source reports only passive bending. Key print risk: the
  hook is an undercut - in single-material TPU it prints with the hook de-moulded
  by flexing, but a hard PETG/PLA hook in a soft cup needs an insert or a two-nozzle
  print, which caps confidence at 0.5.'
provenance:
  query: chiton girdle scales
  seed: b036
  source: openalex
  worker: b036
  batch: 3
---

# Chiton scale hook-and-cup shingle

Organism: Rhyssoplax canariensis (chiton; Chitonidae, subfamily Chitoninae).

Structure. An individual girdle scale is a two-part element: a diamond-shaped prismatic base bonded in soft tissue up to the height where the hook begins, and a curving cup-like hook that projects over the next scale in the array. The 3D reconstructions also show a dimple in the base, depressions on the dorsal surface reaching ca. 100 um deep, and a roughened posterior margin.

Function. The hook lets a rigid tile cover its neighbour's attachment gap without taking away the array's ability to bend, so the girdle stays sealed against grit, predators and water loss while the animal crawls over uneven rock.

Mechanism. Loading one way makes the hooks ride up and over each other, so the sheet opens and flexes; loading the other way seats each hook into the cup of its neighbour and the tile array behaves as a continuous stiff shell. Shear between neighbours is carried by the organic inter-scale matrix, which stops at the height where the hook starts and leaves the overlapping tips free to slide. The result is a one-way mechanical interlock with no hinge, catch or muscle in it.

Scale: organism 0.1 to 2 mm; proposed brick 3 to 15 mm.

Other print evidence (not FDM):
- Parametric scale-geometry analogue tiles printed in the chiton-inspired flexible armour (multi-material 3D printing, process and materials not stated as filament in the extracted text), Connors et al. 2019

References:
- Bioinspired design of flexible armor based on chiton scales (2019), doi:10.1038/s41467-019-13215-0

Notes. Overlap: blk_snake_overlapping_flake_low_friction and pad_scales (directional overlapping flakes), blk_ratchet and blk_brittle_star_lock (positive one-way catch - the chiton hook is a frictional shingle shoulder, not a ratchet tooth), blk_tile_boundary_crack_arrest. New element-level content: the base-plus-hook geometry, the fact that the inter-scale matrix only fills the lower part of the scale, and the roughened posterior margin. The tendon entry in actuation is my extension (cinching a shingle sheet taut to suppress overlap); the source reports only passive bending. Key print risk: the hook is an undercut - in single-material TPU it prints with the hook de-moulded by flexing, but a hard PETG/PLA hook in a soft cup needs an insert or a two-nozzle print, which caps confidence at 0.5.
