---
id: blk_fingertip_texture_scale_above_one
name: Fingertip texture scale above one millimetre
organism: Homo sapiens (human fingertip pad sliding over a textured counterface)
structure: A soft, layered fingerpad, ridged skin over heterogeneous hyperelastic
  tissue, meeting a counterface with its own groove field; the modelled replica keeps
  the same geometry, tissue heterogeneity, hyperelasticity and interfacial adhesion.
function: Sliding this pad generates the fluctuating tangential force that carries
  texture information to the nervous system; the same force structure decides whether
  a gripper pad holds or slips on a curved surface.
mechanism: Where the counterface texture is coarser than about a millimetre the whole
  pad deforms around the features, so interlock and hysteretic losses dominate and
  a continuum model reproduces the measured force pattern well. Finer texture is taken
  up by the skin's own microfingers and by surface asperities, and slower sliding
  does the same, so the force signal turns complex and unpredictable. For a printed
  pad the useful ratio is feature size against pad thickness and softness, not feature
  size alone.
bio_scale_mm:
- 8.0
- 18.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: grip texture length scale
  min: 1.0
  max: 10.0
  unit: mm
  note: the model matched measurement best above about 1 mm (Khojasteh 2018), so keep
    deliberate grip features at or above this
- name: sub-scale skin or raster texture
  min: 0.05
  max: 0.9
  unit: mm
  note: this band engages microfingers and asperities and is the least predictable
    regime
- name: pad thickness
  min: 2.0
  max: 8.0
  unit: mm
  note: inferred; sets how deep a feature the pad can wrap
- name: tissue modulus contrast
  min: null
  max: null
  unit: '-'
  note: the replica needs layer heterogeneity plus hyperelasticity to reproduce the
    force fluctuations; no number in the abstract
- name: sliding speed
  min: null
  max: null
  unit: mm/s
  note: faster sliding is better predicted; 10 mm/s is the comparable test speed in
    Kaleem 2024
- name: interfacial adhesion
  min: null
  max: null
  unit: Pa
  note: carried as a model ingredient; wet-friction tuning of soft elastomers by deformation
    is reviewed in Hossain 2026
references:
- doi: 10.1038/s41598-018-31818-3
  arxiv: null
  title: Complexity, rate, and scale in sliding friction dynamics between a finger
    and textured surface
  year: 2018
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- grasp
- wipe
- conform
- adhere
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps ''Fingertip friction-ridge grip skin'', ''Friction ridge tactile
  vibration skin'', ''Anisotropic fingertip shear strain field'' and the ateline/prehensile-tail
  friction-pad cards; the new content is a sizing rule for the template library, namely
  that printed grip features below ~1 mm stop being predictable from a soft-pad model,
  which argues for coarse ridges on wiping pads and for treating sub-mm print texture
  as a wetting/adhesion dial rather than a grip feature. No source in this seed printed
  this mechanism, so both evidence lists are empty and the class''s FDM evidence requirement
  is carried by the first three cards. Uncitable lead worth chasing: the same seed
  returned a TU Delft study (Martoredjo 2019, FDM TPU 95A pillars and lines printed
  on a rigid prosthetic fingertip) reporting static friction rising with pillar thickness
  and with wavelength up to an optimum, falling with normal load, and about 70% more
  blocks moved in a Box and Blocks test than the plain fingertip; the hit carries
  no DOI and no arXiv id, so it cannot go in any references list and its numbers are
  deliberately kept out of the fields above.'
provenance:
  query: 3D printed textured surface friction gripper
  seed: g025
  source: openalex
  worker: g025
  batch: 3
---

# Fingertip texture scale above one millimetre

Organism: Homo sapiens (human fingertip pad sliding over a textured counterface).

Structure. A soft, layered fingerpad, ridged skin over heterogeneous hyperelastic tissue, meeting a counterface with its own groove field; the modelled replica keeps the same geometry, tissue heterogeneity, hyperelasticity and interfacial adhesion.

Function. Sliding this pad generates the fluctuating tangential force that carries texture information to the nervous system; the same force structure decides whether a gripper pad holds or slips on a curved surface.

Mechanism. Where the counterface texture is coarser than about a millimetre the whole pad deforms around the features, so interlock and hysteretic losses dominate and a continuum model reproduces the measured force pattern well. Finer texture is taken up by the skin's own microfingers and by surface asperities, and slower sliding does the same, so the force signal turns complex and unpredictable. For a printed pad the useful ratio is feature size against pad thickness and softness, not feature size alone.

Scale: organism 8 to 18 mm; proposed brick 45 to 90 mm.

References:
- Complexity, rate, and scale in sliding friction dynamics between a finger and textured surface (2018), doi:10.1038/s41598-018-31818-3
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Overlaps 'Fingertip friction-ridge grip skin', 'Friction ridge tactile vibration skin', 'Anisotropic fingertip shear strain field' and the ateline/prehensile-tail friction-pad cards; the new content is a sizing rule for the template library, namely that printed grip features below ~1 mm stop being predictable from a soft-pad model, which argues for coarse ridges on wiping pads and for treating sub-mm print texture as a wetting/adhesion dial rather than a grip feature. No source in this seed printed this mechanism, so both evidence lists are empty and the class's FDM evidence requirement is carried by the first three cards. Uncitable lead worth chasing: the same seed returned a TU Delft study (Martoredjo 2019, FDM TPU 95A pillars and lines printed on a rigid prosthetic fingertip) reporting static friction rising with pillar thickness and with wavelength up to an optimum, falling with normal load, and about 70% more blocks moved in a Box and Blocks test than the plain fingertip; the hit carries no DOI and no arXiv id, so it cannot go in any references list and its numbers are deliberately kept out of the fields above.
