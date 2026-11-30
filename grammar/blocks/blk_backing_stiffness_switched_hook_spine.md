---
id: blk_backing_stiffness_switched_hook_spine
name: Backing-stiffness-switched hook-spine gate
organism: Monacanthidae (filefish) dermal hook-spines; Galium aparine (cleavers) and
  Xanthium (cocklebur) as the plant parallels
structure: An array of reversed hook spines standing out of a polymer background,
  in the printed version summarised by Hossain 2026 carried on a PLA@Fe3O4 substrate
  over a softer support layer that can be rubber-like. The geometry copies the filefish's
  hooked dermal thorns and, in the same figure set, the microstructure of cleavers
  leaves and cocklebur fruit surfaces.
function: It grips cloth, fleece or a rough wall hard when pulled against the rake
  and releases cheaply along it, and the size of that asymmetry is turned up or down
  without moving the hooks - the reviewed device is demonstrated as a fasten-and-unfasten
  action driven by near-infrared light on and off, which the review likens to Velcro
  strips.
mechanism: 'Hook engagement only works if the base is held still while the counter-surface
  loads the hook: a stiff support layer gives large anisotropic friction, a compliant
  one lets the whole array lean over and ride across the asperities, and the friction
  difference collapses. In the version Hossain 2026 describes, Fe3O4 nanoparticles
  in the matrix generate heat under NIR/IR and change the support-layer stiffness,
  so friction anisotropy becomes continuously and reversibly tunable; the same knob
  can be driven mechanically by preload in a gripper.'
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Hook-shaped spine microstructures embedded in a polymer background made by 3D printing
  plus transfer replication on a PLA@Fe3O4 substrate with a soft backing layer (filament
  extrusion not named, and the spines are replicated rather than printed directly),
  Hossain 2026 review of Ji et al.
- Electrospun PLA nanofibre sheets carrying hooked spines as the filefish analogue,
  electrospinning, Hossain 2026 review
actuation:
- passive
- host_jaw
- other
parameters:
- name: hook height
  min: 0.8
  max: 4
  unit: mm
  note: no value in the review's account; real bur hooks are a fraction of a millimetre
    and must be scaled up for FDM
- name: hook tip radius
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed; sharp enough to enter a cloth loop, blunt enough not to cut the
    fibre during repeated wiping
- name: hook pitch
  min: 1.5
  max: 8
  unit: mm
  note: proposed; dense holds a wipe pad under shear, sparse releases cleanly
- name: support-layer thickness
  min: 1
  max: 10
  unit: mm
  note: the control variable in the reviewed work - anisotropic friction is set by
    varying the stiffness of the support layer
- name: support stiffness contrast soft:stiff
  min: 1
  max: 50
  unit: ratio
  note: proposed span that the switching must cover; in an FDM brick this is a tendon-pulled
    or jaw-preloaded sublayer rather than a heated one
- name: patch size
  min: 20
  max: 60
  unit: mm
  note: brick span, our choice
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
- doi: 10.3389/fmats.2020.00286
  arxiv: null
  title: Recent Progress in 3D Printing of Bioinspired Structures
  year: 2020
  resolved: true
tags:
- adhere
- lock
- wipe
- clean
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Heaviest overlap of the three: blk_stiffness_switchable_hooked_skin (verified,
  same organisms) and blk_filefish_reversed_hook_spine_skin already hold this mechanism,
  plus blk_burdock_burr_hook_array for the hook geometry. Filed anyway as a reference-with-printed-evidence
  card: Hossain 2026''s description of Ji et al. is an external implementation of
  hooks on a printed-plus-replicated polymer substrate and it contributes one new
  knob, that the anisotropy magnitude is set by the stiffness of the support layer
  rather than by the hooks, which suggests a release route for a cloth-holding pad
  (soften or unload the backing and the pad lets go). Two honesty flags: I did not
  read the primary Ji papers - their abstracts are empty in the hits file - so every
  specific claim here is second-hand from a review figure caption and body text; and
  the NIR/Fe3O4 actuation is not reproducible in plain TPU/PETG/PLA, so confidence
  is 0.5 and a mechanical stiffness switch would have to replace it. Wang 2020 is
  cited only for its abstract statement that filefish and wheat awn structures are
  among those reproduced by 3D printing; it gives no process or size detail for them.'
provenance:
  query: bioinspired anisotropic friction surface 3D printed
  seed: g021
  source: openalex
  worker: g021
  batch: 3
---

# Backing-stiffness-switched hook-spine gate

Organism: Monacanthidae (filefish) dermal hook-spines; Galium aparine (cleavers) and Xanthium (cocklebur) as the plant parallels.

Structure. An array of reversed hook spines standing out of a polymer background, in the printed version summarised by Hossain 2026 carried on a PLA@Fe3O4 substrate over a softer support layer that can be rubber-like. The geometry copies the filefish's hooked dermal thorns and, in the same figure set, the microstructure of cleavers leaves and cocklebur fruit surfaces.

Function. It grips cloth, fleece or a rough wall hard when pulled against the rake and releases cheaply along it, and the size of that asymmetry is turned up or down without moving the hooks - the reviewed device is demonstrated as a fasten-and-unfasten action driven by near-infrared light on and off, which the review likens to Velcro strips.

Mechanism. Hook engagement only works if the base is held still while the counter-surface loads the hook: a stiff support layer gives large anisotropic friction, a compliant one lets the whole array lean over and ride across the asperities, and the friction difference collapses. In the version Hossain 2026 describes, Fe3O4 nanoparticles in the matrix generate heat under NIR/IR and change the support-layer stiffness, so friction anisotropy becomes continuously and reversibly tunable; the same knob can be driven mechanically by preload in a gripper.

Scale: organism 5 to 40 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Hook-shaped spine microstructures embedded in a polymer background made by 3D printing plus transfer replication on a PLA@Fe3O4 substrate with a soft backing layer (filament extrusion not named, and the spines are replicated rather than printed directly), Hossain 2026 review of Ji et al.
- Electrospun PLA nanofibre sheets carrying hooked spines as the filefish analogue, electrospinning, Hossain 2026 review

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03
- Recent Progress in 3D Printing of Bioinspired Structures (2020), doi:10.3389/fmats.2020.00286

Notes. Heaviest overlap of the three: blk_stiffness_switchable_hooked_skin (verified, same organisms) and blk_filefish_reversed_hook_spine_skin already hold this mechanism, plus blk_burdock_burr_hook_array for the hook geometry. Filed anyway as a reference-with-printed-evidence card: Hossain 2026's description of Ji et al. is an external implementation of hooks on a printed-plus-replicated polymer substrate and it contributes one new knob, that the anisotropy magnitude is set by the stiffness of the support layer rather than by the hooks, which suggests a release route for a cloth-holding pad (soften or unload the backing and the pad lets go). Two honesty flags: I did not read the primary Ji papers - their abstracts are empty in the hits file - so every specific claim here is second-hand from a review figure caption and body text; and the NIR/Fe3O4 actuation is not reproducible in plain TPU/PETG/PLA, so confidence is 0.5 and a mechanical stiffness switch would have to replace it. Wang 2020 is cited only for its abstract statement that filefish and wheat awn structures are among those reproduced by 3D printing; it gives no process or size detail for them.
