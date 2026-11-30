---
id: blk_cleavers_recurved_microhook_shear_anchor
name: Cleavers recurved microhook shear anchor
organism: Galium aparine (cleavers, goosegrass; Rubiaceae), recurved epidermal hooks
  on stem and leaves
structure: The hook climber's stems and leaves carry sparse, strongly recurved rod-like
  hooks pointing backwards out of the surface; the artificial copies were sized from
  a morphometric analysis of these natural hooks and made as directional hook arrays,
  in one case as a directional-microhook tape on a flexible backing.
function: 'Anchoring and climbing: the plant ratchets itself over neighbours and rough
  surfaces and holds under its own weight while still advancing. The robotic copies
  anchor to leaf tissue for sensing and delivery and drive ratchet-like motion on
  a leaf.'
mechanism: 'Every hook catches an asperity or fibre and then carries load in shear,
  so the array resists pull-out along the surface far more strongly than separation
  normal to it - measured shear is about 34 times the measured pull-off. Load orientation
  decides capture or release, which is what let a hook-tape platform climb inclined
  surfaces: translation loads the hooks, lift-off peels them clear. Attachment was
  demonstrated on abrasive materials, fabrics and artificial skin tissue, i.e. on
  rough and on looped countersurfaces.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Directional microhook array tested on abrasive materials, fabrics and artificial
  skin tissue, 3D direct laser lithography (polymer not named in the abstract), Fiorello
  / Mondini 2020
actuation:
- passive
- host_jaw
- other
parameters:
- name: hook_height_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: proposed scale-up; the printed originals are microhook arrays and the abstract
    gives no hook size
- name: hook_rake_deg
  min: 30
  max: 80
  unit: deg
  note: proposed backward rake; the natural hooks are recurved backwards and the design
    came from a morphometric survey
- name: hook_pitch_mm
  min: 1.0
  max: 6.0
  unit: mm
  note: proposed sparse field; cleavers hooks are widely spaced, not a dense Velcro
    pile
- name: array_area_cm2
  min: 1
  max: 10
  unit: cm^2
  note: forces are reported per unit area, so patch area is the primary design knob
- name: load_orientation_deg
  min: 0
  max: 90
  unit: deg
  note: source measured individual-hook contact-separation forces at different load
    orientations, up to 0.26 N per hook
- name: climb_incline_deg
  min: 0
  max: 45
  unit: deg
  note: 'demonstrated: directional-microhook tape on a mobile platform climbed surfaces
    up to 45 degrees'
- name: backing_shore_a
  min: 60
  max: 95
  unit: Shore A
  note: 'proposed: a compliant backing lets hooks find loops; the printed tape was
    flexible'
references:
- doi: 10.1002/adfm.202003380
  arxiv: null
  title: Climbing Plant‐Inspired Micropatterned Devices for Reversible Attachment
  year: 2020
  resolved: true
- doi: 10.1038/s43246-021-00208-0
  arxiv: null
  title: Plant-like hooked miniature machines for on-leaf sensing and delivery
  year: 2021
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- adhere
- lock
- grasp
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'MEASURED VALUES (2020 abstract): array pull-off up to F-perp about 0.4 N/cm^2;
  shear up to F-par about 13.8 N/cm^2 on abrasive materials, fabrics and artificial
  skin tissue; individual artificial hook contact-separation force up to 0.26 N depending
  on load orientation; directional-microhook tape on a mobile platform climbed inclines
  up to 45 degrees. Shear-to-pull-off ratio 34 (13.8/0.4) is the number a printed
  template should be tuned to reproduce. The 2021 companion paper measured shear-dependent
  leaf attachment, built a soft wireless multiparameter leaf-proximity sensor and
  degradable hooks for in-plant molecular delivery, and showed ratchet-like hook motion
  on leaves with a soft robotic demonstrator; its abstract does not say the hooks
  were printed, so it is not listed as print evidence. OVERLAP: pad_microspine for
  the hinged hook lock and pad_scales for anisotropic friction; the new content is
  measured force per area on fabrics plus load-orientation switching. FDM VERDICT:
  the only print process named is 3D direct laser lithography, so no FDM evidence.
  Scales: bio unit taken as a hooked stem internode or leaf patch because the sources
  report forces, not hook morphometrics; printed brick is a 20-50 mm hook patch on
  a fingertip.'
provenance:
  query: bioinspired microhook 3D printing
  seed: h015
  source: openalex
  worker: h015
  batch: 4
---

# Cleavers recurved microhook shear anchor

Organism: Galium aparine (cleavers, goosegrass; Rubiaceae), recurved epidermal hooks on stem and leaves.

Structure. The hook climber's stems and leaves carry sparse, strongly recurved rod-like hooks pointing backwards out of the surface; the artificial copies were sized from a morphometric analysis of these natural hooks and made as directional hook arrays, in one case as a directional-microhook tape on a flexible backing.

Function. Anchoring and climbing: the plant ratchets itself over neighbours and rough surfaces and holds under its own weight while still advancing. The robotic copies anchor to leaf tissue for sensing and delivery and drive ratchet-like motion on a leaf.

Mechanism. Every hook catches an asperity or fibre and then carries load in shear, so the array resists pull-out along the surface far more strongly than separation normal to it - measured shear is about 34 times the measured pull-off. Load orientation decides capture or release, which is what let a hook-tape platform climb inclined surfaces: translation loads the hooks, lift-off peels them clear. Attachment was demonstrated on abrasive materials, fabrics and artificial skin tissue, i.e. on rough and on looped countersurfaces.

Scale: organism 10 to 40 mm; proposed brick 20 to 50 mm.

Other print evidence (not FDM):
- Directional microhook array tested on abrasive materials, fabrics and artificial skin tissue, 3D direct laser lithography (polymer not named in the abstract), Fiorello / Mondini 2020

References:
- Climbing Plant‐Inspired Micropatterned Devices for Reversible Attachment (2020), doi:10.1002/adfm.202003380
- Plant-like hooked miniature machines for on-leaf sensing and delivery (2021), doi:10.1038/s43246-021-00208-0
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. MEASURED VALUES (2020 abstract): array pull-off up to F-perp about 0.4 N/cm^2; shear up to F-par about 13.8 N/cm^2 on abrasive materials, fabrics and artificial skin tissue; individual artificial hook contact-separation force up to 0.26 N depending on load orientation; directional-microhook tape on a mobile platform climbed inclines up to 45 degrees. Shear-to-pull-off ratio 34 (13.8/0.4) is the number a printed template should be tuned to reproduce. The 2021 companion paper measured shear-dependent leaf attachment, built a soft wireless multiparameter leaf-proximity sensor and degradable hooks for in-plant molecular delivery, and showed ratchet-like hook motion on leaves with a soft robotic demonstrator; its abstract does not say the hooks were printed, so it is not listed as print evidence. OVERLAP: pad_microspine for the hinged hook lock and pad_scales for anisotropic friction; the new content is measured force per area on fabrics plus load-orientation switching. FDM VERDICT: the only print process named is 3D direct laser lithography, so no FDM evidence. Scales: bio unit taken as a hooked stem internode or leaf patch because the sources report forces, not hook morphometrics; printed brick is a 20-50 mm hook patch on a fingertip.
