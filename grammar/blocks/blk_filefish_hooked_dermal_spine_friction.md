---
id: blk_filefish_hooked_dermal_spine_friction
name: Filefish hooked dermal spine friction
organism: Filefish (Monacanthidae), hook-thorned dermal spines in the skin
structure: Hook-tipped spines standing out of the fish skin in an ordered field, rooted
  in a softer backing layer; the review shows them as a 2D-designed hook profile replicated
  into a polymer.
function: Makes the skin surface strongly direction-dependent in friction, so the
  fish presents a grippy, abradable coat against one direction of contact and a smooth
  one against the other.
mechanism: 'Each spine is a compliant cantilever ending in a rear-facing hook: pushed
  forward it folds flat and slides, pushed backward the hook engages the counter-surface
  and locks. The friction ratio therefore scales with hook angle and engagement depth,
  and the review''s key design lever is the stiffness of the supporting layer, which
  decides how far a spine can bend before the hook is dragged out.'
bio_scale_mm:
- 10.0
- 150.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Hook-thorned filefish-skin surface made by 3D printing (process not identified)
  to give an anisotropic frictional interface with actuation directionality, Ji et
  al. as cited in Hossain 2026
- Electrospun PLA nanofiber sheets covered with hooked spines, with wire growth in
  a flexible PDMS layer, Ji et al. as cited in Hossain 2026 (electrospinning and transfer
  replication, not a filament printer)
actuation:
- passive
- host_jaw
- other
parameters:
- name: hook_rake_angle
  min: 20
  max: 60
  unit: deg
  note: proposed from the 2D hook profile sketch; no numeric angle in the source
- name: spine_height
  min: 1.0
  max: 6.0
  unit: mm
  note: proposed so a printed hook can engage a fabric or foam counter-surface
- name: spine_pitch
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed; sets engagement count per contact patch
- name: hook_tip_radius
  min: 0.4
  max: 1.2
  unit: mm
  note: FDM floor; blunt tips grip fabric less sharply but survive scraping
- name: backing_layer_stiffness
  min: null
  max: null
  unit: shore A
  note: the source's controlling variable (support stiffness switches the anisotropy)
    but it names no values
- name: root_embed_depth
  min: 0.5
  max: 2.0
  unit: mm
  note: proposed; mimics the spine being embedded in a polymer background
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- lock
- grasp
- conform
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: restates part of pad_microspine (squirrel claw asperity hook lock,
  hinged microspine array) and pad_scales; its distinct contribution is the finding
  that a printed hook field''s anisotropic friction can be switched by the stiffness
  of the support layer, and that the surface supplies ''actuation directionality''
  (self-propulsion/oscillation when it touches another surface). print_scale_mm [25,
  60] mm is a hook patch on a finger or fingertip brick. Hooked spines at 1-6 mm are
  well inside TPU/PETG/PLA capability, hence 0.5, but no source in this seed printed
  them by FDM, so no measured peel or shear force on fabric or foam exists to size
  them. bio_scale_mm is the whole filefish skin patch (fish body length order), not
  one spine; the source gives no dimension, so this is assumed.'
provenance:
  query: 3D printed angled pillars friction anisotropy
  seed: g013
  source: openalex
  worker: g013
  batch: 4
---

# Filefish hooked dermal spine friction

Organism: Filefish (Monacanthidae), hook-thorned dermal spines in the skin.

Structure. Hook-tipped spines standing out of the fish skin in an ordered field, rooted in a softer backing layer; the review shows them as a 2D-designed hook profile replicated into a polymer.

Function. Makes the skin surface strongly direction-dependent in friction, so the fish presents a grippy, abradable coat against one direction of contact and a smooth one against the other.

Mechanism. Each spine is a compliant cantilever ending in a rear-facing hook: pushed forward it folds flat and slides, pushed backward the hook engages the counter-surface and locks. The friction ratio therefore scales with hook angle and engagement depth, and the review's key design lever is the stiffness of the supporting layer, which decides how far a spine can bend before the hook is dragged out.

Scale: organism 10 to 150 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Hook-thorned filefish-skin surface made by 3D printing (process not identified) to give an anisotropic frictional interface with actuation directionality, Ji et al. as cited in Hossain 2026
- Electrospun PLA nanofiber sheets covered with hooked spines, with wire growth in a flexible PDMS layer, Ji et al. as cited in Hossain 2026 (electrospinning and transfer replication, not a filament printer)

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Overlap: restates part of pad_microspine (squirrel claw asperity hook lock, hinged microspine array) and pad_scales; its distinct contribution is the finding that a printed hook field's anisotropic friction can be switched by the stiffness of the support layer, and that the surface supplies 'actuation directionality' (self-propulsion/oscillation when it touches another surface). print_scale_mm [25, 60] mm is a hook patch on a finger or fingertip brick. Hooked spines at 1-6 mm are well inside TPU/PETG/PLA capability, hence 0.5, but no source in this seed printed them by FDM, so no measured peel or shear force on fabric or foam exists to size them. bio_scale_mm is the whole filefish skin patch (fish body length order), not one spine; the source gives no dimension, so this is assumed.
