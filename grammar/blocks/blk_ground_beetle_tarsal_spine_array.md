---
id: blk_ground_beetle_tarsal_spine_array
name: Ground-beetle tarsal spine array
organism: Carabidae (ground beetles), hind-leg tarsi
structure: Linear rows of short, rigid, sharply pointed spines carried along the whole
  length of the hind tarsus, each set at a fixed incidence to the cuticle; spine angle
  and aspect ratio differ between species.
function: Sustains shear against coarse and inclined ground so the beetle can accelerate
  without its foot sliding off, easing the transition between walking and climbing.
mechanism: A spine tilted into the surface jams against asperity edges when loaded
  in shear, whereas one normal to the surface tends to be lifted out; physical models
  tilted at 50 deg held markedly higher shear-to-failure than 90 deg models, so anisotropic
  (one-way tilted) arrays give direction-dependent grip. Mounted on the legs of an
  insect-scale robot, the 50 deg design matched or beat the 90 deg design on surfaces
  at 0, 10 and 20 deg incline.
bio_scale_mm:
- 0.05
- 1.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: spine incidence angle
  min: 50
  max: 90
  unit: deg
  note: 50 deg was the best and 90 deg the worst performer in the shear tests
- name: substrate incline
  min: 0
  max: 20
  unit: deg
  note: robot trials at 0, 10 and 20 deg on surfaces of various roughness
- name: spine aspect ratio
  min: null
  max: null
  unit: null
  note: a morphometric parameter the study singled out for testing; no values in the
    abstract
- name: spine rows along the tarsus
  min: 1
  max: 4
  unit: '-'
  note: hind tarsi carry linear rows along the entire tarsus; per-row counts are not
    in the abstract
- name: printed spine length
  min: 1.5
  max: 6.0
  unit: mm
  note: proposed FDM range for rigid PETG/PA spikes that survive 50 deg shear loading
- name: terrain asperity amplitude
  min: null
  max: null
  unit: null
  note: terrain was modelled as fractal Brownian motion; amplitude band not given
    in the abstract
references:
- doi: 10.1093/icb/icae145
  arxiv: null
  title: 'Spines and Inclines: Bioinspired Spines on an Insect-Scale Robot Facilitate
    Locomotion on Rough and Inclined Terrain'
  year: 2024
  resolved: true
tags:
- adhere
- lock
- brush
confidence: 0.68
status: verified
restricted: false
notes: 'NEW mechanism for the library, and the cheapest brick of this seed to print:
  an angled spike/spine patch on a pad face or on the back of a fingertip, where the
  50 deg incidence gives a direction-dependent grip that the existing pad_scales (snake
  scale anisotropy) achieves only through overlapping flaps. Difference from the hook
  card: these are short dense spikes loaded in shear along a row, not deep hooks wrapping
  a single protrusion. Evidence limits: this is a comparative-biology plus physical-model
  study; spines were cut from stainless-steel shim on an acrylic sled, so it is NOT
  a print of the mechanism and both evidence lists are empty. The abstract states
  that rough terrain models were 3D printed (process unstated, fractal Brownian motion
  generated), which I deliberately do not list as print evidence because the printed
  object is the substrate, not the brick. Only the abstract was available for this
  hit, hence the nulls. bio_scale_mm is my estimate for carabid tarsal spines. Doubt
  worth recording for the curator: FDM cannot make a sharp wear-resistant spine tip
  in TPU; the printable version is a blunt cone in PETG/PA at 1-3 mm, which is what
  the 0.68 confidence reflects.'
provenance:
  query: insect claw interlocking rough surface attachment
  seed: s114
  source: s2
  worker: s114
  batch: 1
---

# Ground-beetle tarsal spine array

Organism: Carabidae (ground beetles), hind-leg tarsi.

Structure. Linear rows of short, rigid, sharply pointed spines carried along the whole length of the hind tarsus, each set at a fixed incidence to the cuticle; spine angle and aspect ratio differ between species.

Function. Sustains shear against coarse and inclined ground so the beetle can accelerate without its foot sliding off, easing the transition between walking and climbing.

Mechanism. A spine tilted into the surface jams against asperity edges when loaded in shear, whereas one normal to the surface tends to be lifted out; physical models tilted at 50 deg held markedly higher shear-to-failure than 90 deg models, so anisotropic (one-way tilted) arrays give direction-dependent grip. Mounted on the legs of an insect-scale robot, the 50 deg design matched or beat the 90 deg design on surfaces at 0, 10 and 20 deg incline.

Scale: organism 0.05 to 1 mm; proposed brick 10 to 60 mm.

References:
- Spines and Inclines: Bioinspired Spines on an Insect-Scale Robot Facilitate Locomotion on Rough and Inclined Terrain (2024), doi:10.1093/icb/icae145

Notes. NEW mechanism for the library, and the cheapest brick of this seed to print: an angled spike/spine patch on a pad face or on the back of a fingertip, where the 50 deg incidence gives a direction-dependent grip that the existing pad_scales (snake scale anisotropy) achieves only through overlapping flaps. Difference from the hook card: these are short dense spikes loaded in shear along a row, not deep hooks wrapping a single protrusion. Evidence limits: this is a comparative-biology plus physical-model study; spines were cut from stainless-steel shim on an acrylic sled, so it is NOT a print of the mechanism and both evidence lists are empty. The abstract states that rough terrain models were 3D printed (process unstated, fractal Brownian motion generated), which I deliberately do not list as print evidence because the printed object is the substrate, not the brick. Only the abstract was available for this hit, hence the nulls. bio_scale_mm is my estimate for carabid tarsal spines. Doubt worth recording for the curator: FDM cannot make a sharp wear-resistant spine tip in TPU; the printable version is a blunt cone in PETG/PA at 1-3 mm, which is what the 0.68 confidence reflects.
