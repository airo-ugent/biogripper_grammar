---
id: blk_stiffness_switchable_hooked_skin
name: Stiffness-switchable hooked skin friction pad
organism: Monacanthidae (filefish) skin hook-spines; burr analogues Galium aparine
  and Xanthium sp.
structure: An array of backward-curving hook-shaped spines rooted in a polymer support
  layer; the synthetic versions embed Fe3O4 nanoparticles in that layer so its stiffness
  can be changed with near-infrared light, and one variant carries the hooks on electrospun
  PLA nanofibre sheets.
function: 'Provides direction-dependent grip that can be turned on and off: the surface
  actuates or holds in one direction, and the reviewed proof of concept fastens and
  unfastens like a reusable Velcro strip instead of peeling permanently.'
mechanism: 'Each hook is a cantilever whose rake resists reverse sliding by catching
  on counterpart asperities and releases easily in the forward direction, so anisotropy
  comes from the hook curvature. The decisive control variable is the backing: with
  a stiff support layer the hooks stay upright and engaged, with a soft layer they
  bend flat and friction collapses, and Ji et al. exploit that by heating the Fe3O4-loaded
  substrate with NIR/IR to switch stiffness on the fly. A printed brick can reuse
  the geometry and get the same gating from a compliant TPU skin over a stiffer PETG
  insert, without the photothermal chemistry.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Hook-shaped spine microstructures embedded in a polymer (PLA@Fe3O4) background,
  made by 3D printing plus transfer replication with an unstated printer process,
  Ji et al. as cited in Hossain 2026
- Electrospun PLA nanofibre sheets covered with hooked spines (electrospinning, not
  a print of the hooks themselves), Ji et al. as cited in Hossain 2026
- Epoxy resin-hydrogel soft-hard composite interface carrying the printed bionic hook-spine
  topography, Ji et al. as cited in Hossain 2026
actuation:
- passive
- host_jaw
- other
parameters:
- name: hook_height
  min: 0.5
  max: 3.0
  unit: mm
  note: proposed macro hooks; the sources print hooks at micro scale by micro-stereolithography,
    direct ink writing or two-photon polymerisation, which is below FDM resolution
- name: hook_pitch
  min: 1.0
  max: 5.0
  unit: mm
  note: proposed; no spacing reported
- name: hook_rake_or_curvature
  min: null
  max: null
  unit: deg
  note: not reported numerically; the biological spines curve backwards, so keep the
    tip pointing away from the grip direction
- name: support_layer_stiffness_switch
  min: null
  max: null
  unit: MPa
  note: Ji et al. (in Hossain 2026) demonstrate that anisotropic friction is tuned
    by varying support-layer stiffness; magnitude of the switch not given in the text
    I read
- name: soft_hard_modulus_contrast
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed TPU skin over a stiffer insert, floor set by FDM feature size
- name: patch_size
  min: 25
  max: 60
  unit: mm
  note: proposed fingertip patch
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- adhere
- lock
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Single reference, and it is a review: I read the review''s full text (first
  20k characters) but the primary Ji et al. papers are only described there without
  DOIs, so I cannot cite them and the numerical backing is thin. Nothing in the reviewed
  text states an FDM build, which is why fdm_evidence is empty. The transferable idea
  for the brick library is not the hooks themselves but the gating: friction anisotropy
  is controlled by backing stiffness, so one pad can be soft-and-slippery or stiff-and-gripping.
  That is the mechanism to template, and it links to the stiffness-switching class.
  OVERLAP: hook arrays partly overlap pad_bristle (setae/comb arrays) but differ because
  these are backward-raked anchors for adhesion rather than grooming or debris brushes;
  the capture tag is there because hooked burrs (Galium, Xanthium, both named in the
  review) are the same geometry used for debris and fibre pickup. bio_scale_mm is
  my estimate for a hooked skin patch - the review gives no organism dimensions. Confidence
  is moderate: macro FDM hooks will grip rough or fibrous surfaces and will not grip
  smooth ones, and the NIR/Fe3O4 switching is not transferable to TPU/PETG/PLA.'
provenance:
  query: anisotropic friction pad printed scales
  seed: s126
  source: s2
  worker: s126
  batch: 1
---

# Stiffness-switchable hooked skin friction pad

Organism: Monacanthidae (filefish) skin hook-spines; burr analogues Galium aparine and Xanthium sp..

Structure. An array of backward-curving hook-shaped spines rooted in a polymer support layer; the synthetic versions embed Fe3O4 nanoparticles in that layer so its stiffness can be changed with near-infrared light, and one variant carries the hooks on electrospun PLA nanofibre sheets.

Function. Provides direction-dependent grip that can be turned on and off: the surface actuates or holds in one direction, and the reviewed proof of concept fastens and unfastens like a reusable Velcro strip instead of peeling permanently.

Mechanism. Each hook is a cantilever whose rake resists reverse sliding by catching on counterpart asperities and releases easily in the forward direction, so anisotropy comes from the hook curvature. The decisive control variable is the backing: with a stiff support layer the hooks stay upright and engaged, with a soft layer they bend flat and friction collapses, and Ji et al. exploit that by heating the Fe3O4-loaded substrate with NIR/IR to switch stiffness on the fly. A printed brick can reuse the geometry and get the same gating from a compliant TPU skin over a stiffer PETG insert, without the photothermal chemistry.

Scale: organism 20 to 80 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Hook-shaped spine microstructures embedded in a polymer (PLA@Fe3O4) background, made by 3D printing plus transfer replication with an unstated printer process, Ji et al. as cited in Hossain 2026
- Electrospun PLA nanofibre sheets covered with hooked spines (electrospinning, not a print of the hooks themselves), Ji et al. as cited in Hossain 2026
- Epoxy resin-hydrogel soft-hard composite interface carrying the printed bionic hook-spine topography, Ji et al. as cited in Hossain 2026

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Single reference, and it is a review: I read the review's full text (first 20k characters) but the primary Ji et al. papers are only described there without DOIs, so I cannot cite them and the numerical backing is thin. Nothing in the reviewed text states an FDM build, which is why fdm_evidence is empty. The transferable idea for the brick library is not the hooks themselves but the gating: friction anisotropy is controlled by backing stiffness, so one pad can be soft-and-slippery or stiff-and-gripping. That is the mechanism to template, and it links to the stiffness-switching class. OVERLAP: hook arrays partly overlap pad_bristle (setae/comb arrays) but differ because these are backward-raked anchors for adhesion rather than grooming or debris brushes; the capture tag is there because hooked burrs (Galium, Xanthium, both named in the review) are the same geometry used for debris and fibre pickup. bio_scale_mm is my estimate for a hooked skin patch - the review gives no organism dimensions. Confidence is moderate: macro FDM hooks will grip rough or fibrous surfaces and will not grip smooth ones, and the NIR/Fe3O4 switching is not transferable to TPU/PETG/PLA.
