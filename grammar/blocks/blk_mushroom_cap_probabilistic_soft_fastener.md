---
id: blk_mushroom_cap_probabilistic_soft_fastener
name: Mushroom-cap probabilistic soft fastener
organism: Mushroom (agaric) cap silhouette, copied as the T-shaped head of each soft
  microfeature; the fastener surface itself is engineered
structure: A field of soft micrometric features with wide mushroom-cap heads on narrow
  stalks, patterned on a flexible backing and prepared at two feature densities (high
  and low) to compare attachment.
function: Nondestructive mechanical attachment of a soft part to a fabric, including
  fabrics that conventional hook-and-loop damages, with strong attachment that still
  releases by peeling.
mechanism: 'Interlocking is probabilistic: whether any one cap catches a fibre is
  a matter of chance, so total attachment force rises with feature density, while
  each individual feature carries more load on a sparse surface because neighbours
  share less - a load-sharing effect the authors read through fibre-bundle models.
  The compliant stalk lets a cap deflect and spring back instead of shearing off,
  and the wide head is what hooks a fibre without piercing it, which is why the surface
  is nondestructive. Quantification was rheometric and video-based on fabric countersurfaces.'
bio_scale_mm:
- 10.0
- 80.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: feature_height_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed FDM scale-up of micrometric features; the abstract gives no size
- name: cap_to_stalk_diameter_ratio
  min: 1.5
  max: 3.5
  unit: ratio
  note: proposed; the mushroom overhang is what catches a fibre without cutting it
- name: feature_density_per_cm2
  min: 50
  max: 2000
  unit: features/cm^2
  note: proposed sweep across the two densities the study compares; total force rises
    and single-feature force falls with density
- name: feature_modulus_shore_a
  min: 40
  max: 95
  unit: Shore A
  note: features must be soft enough to deflect and recover; TPU is the FDM route
    to that
- name: backing_thickness_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; the compliant backing governs how many features engage a looped
    surface
- name: patch_area_cm2
  min: 2
  max: 12
  unit: cm^2
  note: attachment is statistical, so area and density trade off directly
references:
- doi: 10.1116/6.0000634
  arxiv: null
  title: 'Hooked on mushrooms: Preparation and mechanics of a bioinspired soft probabilistic
    fastener'
  year: 2021
  resolved: true
- doi: 10.3389/fnano.2021.667287
  arxiv: null
  title: Bioinspired Smart Materials With Externally-Stimulated Switchable Adhesion
  year: 2021
  resolved: true
tags:
- adhere
- lock
- grasp
- capture
confidence: 0.4
status: verified
restricted: false
notes: 'MEASURED VALUES: the abstract reports the trend, not numerals - higher feature
  density gives higher attachment force while individual feature strength is higher
  on the low-density surface, interpreted with a fibre-bundle load-sharing model;
  no peel or shear force in newtons appears in what I could read (abstract only; this
  hit has no text_file). The switchable-adhesion review contributes the counter-claim
  that decides brick choice: in a shape comparison over 13 attachment-detachment cycles
  a pestle head outlasted both a sharp hook and a mushroom tip, so the mushroom feature
  is the gentler but more wear-prone option. FDM VERDICT: the paper''s scalable preparation
  route names no printer and no filament, so both evidence lists are empty and I did
  not infer a process; printing mushroom-headed TPU posts at 0.4-2 mm is the untested
  FDM claim this card puts on the bench. OVERLAP: pad_microspine (hook lock) and pad_bristle
  (printed bristle fields including the raster-steered TPU bristle); the new content
  is the probabilistic density-versus-single-feature-strength trade and nondestructive
  grip on fabrics. Scales: bio unit is the mushroom cap that supplies the geometry;
  printed brick is a fingertip pad.'
provenance:
  query: bioinspired microhook 3D printing
  seed: h015
  source: openalex
  worker: h015
  batch: 4
---

# Mushroom-cap probabilistic soft fastener

Organism: Mushroom (agaric) cap silhouette, copied as the T-shaped head of each soft microfeature; the fastener surface itself is engineered.

Structure. A field of soft micrometric features with wide mushroom-cap heads on narrow stalks, patterned on a flexible backing and prepared at two feature densities (high and low) to compare attachment.

Function. Nondestructive mechanical attachment of a soft part to a fabric, including fabrics that conventional hook-and-loop damages, with strong attachment that still releases by peeling.

Mechanism. Interlocking is probabilistic: whether any one cap catches a fibre is a matter of chance, so total attachment force rises with feature density, while each individual feature carries more load on a sparse surface because neighbours share less - a load-sharing effect the authors read through fibre-bundle models. The compliant stalk lets a cap deflect and spring back instead of shearing off, and the wide head is what hooks a fibre without piercing it, which is why the surface is nondestructive. Quantification was rheometric and video-based on fabric countersurfaces.

Scale: organism 10 to 80 mm; proposed brick 20 to 45 mm.

References:
- Hooked on mushrooms: Preparation and mechanics of a bioinspired soft probabilistic fastener (2021), doi:10.1116/6.0000634
- Bioinspired Smart Materials With Externally-Stimulated Switchable Adhesion (2021), doi:10.3389/fnano.2021.667287

Notes. MEASURED VALUES: the abstract reports the trend, not numerals - higher feature density gives higher attachment force while individual feature strength is higher on the low-density surface, interpreted with a fibre-bundle load-sharing model; no peel or shear force in newtons appears in what I could read (abstract only; this hit has no text_file). The switchable-adhesion review contributes the counter-claim that decides brick choice: in a shape comparison over 13 attachment-detachment cycles a pestle head outlasted both a sharp hook and a mushroom tip, so the mushroom feature is the gentler but more wear-prone option. FDM VERDICT: the paper's scalable preparation route names no printer and no filament, so both evidence lists are empty and I did not infer a process; printing mushroom-headed TPU posts at 0.4-2 mm is the untested FDM claim this card puts on the bench. OVERLAP: pad_microspine (hook lock) and pad_bristle (printed bristle fields including the raster-steered TPU bristle); the new content is the probabilistic density-versus-single-feature-strength trade and nondestructive grip on fabrics. Scales: bio unit is the mushroom cap that supplies the geometry; printed brick is a fingertip pad.
