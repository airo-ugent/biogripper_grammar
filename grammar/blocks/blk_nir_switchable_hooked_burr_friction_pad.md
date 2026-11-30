---
id: blk_nir_switchable_hooked_burr_friction_pad
name: NIR-switchable hooked burr friction pad
organism: Galium aparine (cleavers) leaf hooks and Xanthium L. fruit burrs, hooked
  surface
structure: Hook-shaped spines standing out of a polymer matrix loaded with Fe3O4 nanoparticles
  (a PLA@Fe3O4 substrate in the figure), combined with an epoxy resin-hydrogel soft-hard
  layer and a stiffness-variable backing.
function: 'Provides a Velcro-like joint that fastens and unfastens on demand: the
  burr hooks grip when the backing is stiff and release when near-infrared light softens
  it, with no motor or cable at the joint.'
mechanism: Directional friction of a hook field is set by how much the support resists
  the spine bending over, so raising the matrix stiffness raises the locking force
  and lowering it lets the hooks be dragged free. The Fe3O4 particles convert NIR/IR
  light into heat, so an on/off light beam continuously tunes that stiffness through
  the glass-softening range of the polymer, giving switchable anisotropic friction.
bio_scale_mm:
- 1.0
- 15.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Bio-inspired hook-shaped spine microstructures embedded in a polymer background
  fabricated through 3D printing (process not identified) and transfer replication,
  with Fe3O4-loaded matrix and PLA@Fe3O4 substrate, Ji et al. as cited in Hossain
  2026
- Epoxy resin-hydrogel soft-hard composite interface prepared as the counter-layer
  in the same study (cast/layered, not a filament print), as cited in Hossain 2026
actuation:
- passive
- other
parameters:
- name: hook_height
  min: 1.0
  max: 5.0
  unit: mm
  note: proposed from the printed hook field; source gives no size
- name: hook_pitch
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed
- name: magnetic_fill_fraction
  min: 5
  max: 40
  unit: vol% Fe3O4
  note: proposed; drives photothermal stiffness change, source names no loading
- name: matrix_glass_transition_margin
  min: null
  max: null
  unit: deg C
  note: must be reachable from NIR heating alone; source gives no temperature or power
- name: soft_layer_thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed support layer whose stiffness is the switching variable
- name: anisotropy_ratio_target
  min: 2
  max: 10
  unit: F_backward / F_forward
  note: proposed acceptance target; the review states tunability but no measured ratio
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- lock
- adhere
- grasp
confidence: 0.3
status: verified
restricted: false
notes: 'Overlap: shares its hook field with pad_microspine and its switchable-friction
  idea with tip_bistable only loosely (this one has no snap-through). Kept as a separate
  card because the mechanism - friction controlled by backing stiffness rather than
  by geometry change - is a genuinely different brick function (a release path for
  a hooked pad, useful for dropping cleaning media). Confidence low: reproduction
  needs a magnetically loaded composite filament, which is outside plain TPU 95A /
  PETG / PLA, and no printed FDM build, light power, temperature, force or friction
  ratio appears in this source. Plant burr size [1, 15] mm is assumed from the fruit/leaf
  photographs; the review reports no dimensions.'
provenance:
  query: 3D printed angled pillars friction anisotropy
  seed: g013
  source: openalex
  worker: g013
  batch: 4
---

# NIR-switchable hooked burr friction pad

Organism: Galium aparine (cleavers) leaf hooks and Xanthium L. fruit burrs, hooked surface.

Structure. Hook-shaped spines standing out of a polymer matrix loaded with Fe3O4 nanoparticles (a PLA@Fe3O4 substrate in the figure), combined with an epoxy resin-hydrogel soft-hard layer and a stiffness-variable backing.

Function. Provides a Velcro-like joint that fastens and unfastens on demand: the burr hooks grip when the backing is stiff and release when near-infrared light softens it, with no motor or cable at the joint.

Mechanism. Directional friction of a hook field is set by how much the support resists the spine bending over, so raising the matrix stiffness raises the locking force and lowering it lets the hooks be dragged free. The Fe3O4 particles convert NIR/IR light into heat, so an on/off light beam continuously tunes that stiffness through the glass-softening range of the polymer, giving switchable anisotropic friction.

Scale: organism 1 to 15 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Bio-inspired hook-shaped spine microstructures embedded in a polymer background fabricated through 3D printing (process not identified) and transfer replication, with Fe3O4-loaded matrix and PLA@Fe3O4 substrate, Ji et al. as cited in Hossain 2026
- Epoxy resin-hydrogel soft-hard composite interface prepared as the counter-layer in the same study (cast/layered, not a filament print), as cited in Hossain 2026

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Overlap: shares its hook field with pad_microspine and its switchable-friction idea with tip_bistable only loosely (this one has no snap-through). Kept as a separate card because the mechanism - friction controlled by backing stiffness rather than by geometry change - is a genuinely different brick function (a release path for a hooked pad, useful for dropping cleaning media). Confidence low: reproduction needs a magnetically loaded composite filament, which is outside plain TPU 95A / PETG / PLA, and no printed FDM build, light power, temperature, force or friction ratio appears in this source. Plant burr size [1, 15] mm is assumed from the fruit/leaf photographs; the review reports no dimensions.
