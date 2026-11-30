---
id: blk_filefish_reversed_hook_spine_skin
name: Filefish reversed-hook spine skin
organism: Monacanthidae (filefish), with plant burs (Xanthium, Galium) as the parallel
  case
structure: Filefish skin carries backward-facing hooked spines set into a softer dermal
  background, the same geometry as the hooked fruits of bur plants; the review pictures
  3D-printed hook emulations and electrospun PLA nanofibre sheets covered with hooked
  spines. The synthetic version embeds hook-shaped spines in a polymer matrix loaded
  with Fe3O4 nanoparticles over a compliant support layer.
function: The hooks glide flat over a surface in one direction and catch in the other,
  giving direction-dependent grip that helps the animal hold position and resist abrasion,
  and seeds to attach to fur. In devices it supplies actuation directionality and
  a Velcro-like fasten/unfasten action.
mechanism: 'Whether the hooks engage depends on how stiff the supporting substrate
  is: a soft support lets them fold and the surface slides, a stiff support lets them
  stand and dig in. Ji et al. drive that stiffness with near-infrared light on the
  nanoparticle matrix, so friction is switched continuously with light on/off and
  no moving parts.'
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Hook-shaped spine microstructures in a polymer background made by 3D printing plus
  transfer replication (both processes unstated), and electrospun PLA nanofibre sheets
  carrying hooked spines, Ji et al. as reviewed in Hossain 2026
- Micro-stereolithography, direct-ink writing and two-photon polymerisation named
  in the review as the routes by which gecko setae, snake scales, lotus leaves and
  cat paw pads are printed
actuation:
- passive
- other
parameters:
- name: hook spine height
  min: null
  max: null
  unit: mm
  note: microscale in the sources; propose 1.0-2.5 mm for FDM, below which hooks smear
    rather than stand
- name: hook pitch
  min: null
  max: null
  unit: mm
  note: not reported; propose 2.5-5 mm so several hooks engage a wipe pass
- name: hook rake/back angle
  min: null
  max: null
  unit: deg
  note: not reported; the catching face should be near-normal and the glide face shallow
- name: support-layer stiffness
  min: null
  max: null
  unit: qualitative
  note: 'the paper''s control variable: varying substrate stiffness changes anisotropic
    friction dynamically'
- name: stimulus on/off
  min: null
  max: null
  unit: NIR/IR light
  note: photothermal stiffening of the Fe3O4 matrix; not reproducible on a plain filament
    printer
- name: spine alignment direction
  min: null
  max: null
  unit: deg
  note: structures aligned with respect to the supporting substrate; one direction
    per printed patch
- name: patch area
  min: 6.25
  max: 36
  unit: cm2
  note: our proposal for a fingertip skin patch (25x25 to 60x60 mm)
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- conform
- grasp
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'Single reference: a review, so every print claim is second-hand and the review''s
  cited papers (Ji et al.) were not read directly. Overlaps pad_scales / blk_snake_scale
  on directional friction, but its real value for the library is grip that switches
  on and off with substrate stiffness, which no existing brick has. The anisotropy
  itself should print as reversed-hook teeth in TPU; the light-switchable stiffness
  needs a filled responsive matrix, so the printed brick would be the passive hook
  skin only. bio_scale_mm [5,40] is our estimate of a spine-field patch on a fish
  flank; no dimensions in the text.'
provenance:
  query: printed soft skin anisotropic friction gripper
  seed: s064
  source: s2
  worker: s064
  batch: 1
---

# Filefish reversed-hook spine skin

Organism: Monacanthidae (filefish), with plant burs (Xanthium, Galium) as the parallel case.

Structure. Filefish skin carries backward-facing hooked spines set into a softer dermal background, the same geometry as the hooked fruits of bur plants; the review pictures 3D-printed hook emulations and electrospun PLA nanofibre sheets covered with hooked spines. The synthetic version embeds hook-shaped spines in a polymer matrix loaded with Fe3O4 nanoparticles over a compliant support layer.

Function. The hooks glide flat over a surface in one direction and catch in the other, giving direction-dependent grip that helps the animal hold position and resist abrasion, and seeds to attach to fur. In devices it supplies actuation directionality and a Velcro-like fasten/unfasten action.

Mechanism. Whether the hooks engage depends on how stiff the supporting substrate is: a soft support lets them fold and the surface slides, a stiff support lets them stand and dig in. Ji et al. drive that stiffness with near-infrared light on the nanoparticle matrix, so friction is switched continuously with light on/off and no moving parts.

Scale: organism 5 to 40 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Hook-shaped spine microstructures in a polymer background made by 3D printing plus transfer replication (both processes unstated), and electrospun PLA nanofibre sheets carrying hooked spines, Ji et al. as reviewed in Hossain 2026
- Micro-stereolithography, direct-ink writing and two-photon polymerisation named in the review as the routes by which gecko setae, snake scales, lotus leaves and cat paw pads are printed

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Single reference: a review, so every print claim is second-hand and the review's cited papers (Ji et al.) were not read directly. Overlaps pad_scales / blk_snake_scale on directional friction, but its real value for the library is grip that switches on and off with substrate stiffness, which no existing brick has. The anisotropy itself should print as reversed-hook teeth in TPU; the light-switchable stiffness needs a filled responsive matrix, so the printed brick would be the passive hook skin only. bio_scale_mm [5,40] is our estimate of a spine-field patch on a fish flank; no dimensions in the text.
