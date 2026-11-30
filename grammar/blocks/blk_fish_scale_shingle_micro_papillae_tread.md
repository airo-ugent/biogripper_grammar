---
id: blk_fish_scale_shingle_micro_papillae_tread
name: Fish scale shingle micro-papillae tread
organism: Actinopterygii (teleost fish skin scales); Naat's biological comparator,
  no species named
structure: Fish skin is an oriented field of overlapping scales, and each scale carries
  radially aligned micro-papillae on its surface. Naat reproduced the imbricated scale
  array as a regular relief texture on FDM polycarbonate coupons (FS texture), printed
  edgewise so the layer stripes run across the pattern.
function: The scale field protects the animal while still allowing body flexion, and
  the trailing overhangs of each scale shed drag and give the flank a direction-dependent
  surface. The printed version drained water instantly after activation (0-degree
  contact angle) and lifted bonded-joint shear strength by 242% over polished surfaces.
mechanism: 'Each overhanging scale edge behaves as a fixed-cantilever flap: loaded
  against the rake it catches and transmits shear into the substrate, loaded along
  the rake it presses flat and slides, so pull-out resistance is anisotropic; the
  papillae add a second, finer asperity field that increases real contact and snagging
  on soft or fibrous counterfaces. Naat attributes the strength to mechanical interlock
  - plasma added nothing further on this texture.'
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Fish-scale (FS) relief texture with radial micro-papillae simplified into the model,
  polycarbonate, FDM (Raise3D Pro2, 0.2 mm nozzle, 0.1 mm layer height, 100% infill),
  Naat 2025
- FS-textured polycarbonate adherends in bonded lap joints, fused deposition modelling,
  Naat 2022
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: scale_pitch
  min: null
  max: null
  unit: mm
  note: Not reported; the FDM model is a scaled simplification. Propose 1-4 mm so
    an overhang can be printed without supports in PETG or TPU
- name: overhang_rake_angle
  min: null
  max: null
  unit: deg
  note: Not quantified in either source; this is the parameter that sets the anisotropy
    ratio and needs a sweep, 20-70 deg
- name: papillae_height
  min: null
  max: null
  unit: mm
  note: Present on the biological scale per Naat's description but far below the 0.2
    mm nozzle floor - a print can carry a stubble of ridges, not papillae
- name: layer_height
  min: 0.1
  max: 0.1
  unit: mm
  note: Naat 2025; the stripe periodicity of the as-printed surface, which itself
    adds directional roughness
- name: nozzle_diameter
  min: 0.2
  max: 0.4
  unit: mm
  note: Sets the minimum scale-edge thickness; a flap thinner than this tears in TPU
- name: shear_gain_vs_polished
  min: 242
  max: 242
  unit: '%'
  note: FS texture, Naat 2022 (TF was 283%); failure changed from purely adhesive
    on polished surfaces to mixed adhesive/cohesive on FS and TF
- name: water_contact_angle
  min: 0
  max: 0
  unit: deg
  note: 'Super-hydrophilic after plasma treatment: the droplet spread almost instantly
    on the FS relief'
- name: print_orientation
  min: null
  max: null
  unit: null
  note: Substrates were printed edgewise, so the 0.1 mm layer stripes cross the texture;
    for a shingle tread the rake direction can be set by choosing this orientation
references:
- doi: 10.1007/s00170-025-15969-y
  arxiv: null
  title: Combined effect of bio-inspired surface patterning and plasma treatment on
    the bonding performance of 3D-printed polycarbonate
  year: 2025
  resolved: true
- doi: 10.1177/14644207221136239
  arxiv: null
  title: Effect of bio-inspired surface texture on the resistance of 3D-printed polycarbonate
    bonded joints
  year: 2022
  resolved: true
tags:
- adhere
- lock
- conform
- wipe
confidence: 0.5
status: merged
restricted: false
notes: 'OVERLAP: nearest existing bricks are blk_pangolin_imbricated_scale_shingle_skin,
  blk_snake_scale / the pad_scales brick and blk_elytral_microtrichia_directional_friction_interlock;
  this one differs in that the secondary asperities sit on each overlapping element
  (scale-borne papillae, not a body-long row) and it is the only fish-scale mechanism
  in the batch with a filament print behind it. DOUBT: Naat''s FS relief is printed
  monolithically in PC, so the ''flaps'' cannot deflect as real scales do - the anisotropy
  in a print has to come from elastic bending of a thin overhang (TPU) rather than
  from loose imbrication, and neither source measured directional friction at all.
  Same caveat as the tree-frog card: the 242% figure is bonded-joint shear with epoxy,
  not dry grip. print_scale_mm 20-60 mm is my fingertip-face choice (no printed robotic
  or gripper version exists in the seed); bio_scale_mm 1-20 mm is my inference for
  scale length to scale-field patch - the sources give a morphology description only.
  FDM feature floor means papillae are dropped and scale pitch stays at or above ~1
  mm.'
provenance:
  query: 3D printed gecko-inspired wedge adhesive fused deposition
  seed: g008
  source: s2
  worker: g008
  batch: 3
---

# Fish scale shingle micro-papillae tread

Organism: Actinopterygii (teleost fish skin scales); Naat's biological comparator, no species named.

Structure. Fish skin is an oriented field of overlapping scales, and each scale carries radially aligned micro-papillae on its surface. Naat reproduced the imbricated scale array as a regular relief texture on FDM polycarbonate coupons (FS texture), printed edgewise so the layer stripes run across the pattern.

Function. The scale field protects the animal while still allowing body flexion, and the trailing overhangs of each scale shed drag and give the flank a direction-dependent surface. The printed version drained water instantly after activation (0-degree contact angle) and lifted bonded-joint shear strength by 242% over polished surfaces.

Mechanism. Each overhanging scale edge behaves as a fixed-cantilever flap: loaded against the rake it catches and transmits shear into the substrate, loaded along the rake it presses flat and slides, so pull-out resistance is anisotropic; the papillae add a second, finer asperity field that increases real contact and snagging on soft or fibrous counterfaces. Naat attributes the strength to mechanical interlock - plasma added nothing further on this texture.

Scale: organism 1 to 20 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Fish-scale (FS) relief texture with radial micro-papillae simplified into the model, polycarbonate, FDM (Raise3D Pro2, 0.2 mm nozzle, 0.1 mm layer height, 100% infill), Naat 2025
- FS-textured polycarbonate adherends in bonded lap joints, fused deposition modelling, Naat 2022

References:
- Combined effect of bio-inspired surface patterning and plasma treatment on the bonding performance of 3D-printed polycarbonate (2025), doi:10.1007/s00170-025-15969-y
- Effect of bio-inspired surface texture on the resistance of 3D-printed polycarbonate bonded joints (2022), doi:10.1177/14644207221136239

Notes. OVERLAP: nearest existing bricks are blk_pangolin_imbricated_scale_shingle_skin, blk_snake_scale / the pad_scales brick and blk_elytral_microtrichia_directional_friction_interlock; this one differs in that the secondary asperities sit on each overlapping element (scale-borne papillae, not a body-long row) and it is the only fish-scale mechanism in the batch with a filament print behind it. DOUBT: Naat's FS relief is printed monolithically in PC, so the 'flaps' cannot deflect as real scales do - the anisotropy in a print has to come from elastic bending of a thin overhang (TPU) rather than from loose imbrication, and neither source measured directional friction at all. Same caveat as the tree-frog card: the 242% figure is bonded-joint shear with epoxy, not dry grip. print_scale_mm 20-60 mm is my fingertip-face choice (no printed robotic or gripper version exists in the seed); bio_scale_mm 1-20 mm is my inference for scale length to scale-field patch - the sources give a morphology description only. FDM feature floor means papillae are dropped and scale pitch stays at or above ~1 mm.
