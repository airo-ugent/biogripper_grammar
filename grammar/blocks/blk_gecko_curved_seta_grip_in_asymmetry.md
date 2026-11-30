---
id: blk_gecko_curved_seta_grip_in_asymmetry
name: Gecko curved seta grip-in asymmetry
organism: Gekkonidae (wall geckos), seta arrays of the toe-pad lamellae
structure: Crowded arrays of slightly curved keratin setae, each carrying nanoscale
  spatulae at its tip, isolated from a toe pad so the whole array can be dragged under
  a controlled normal load.
function: Lets the gecko attach by dragging one way and detach by dragging back, giving
  reversible grip on vertical and inverted surfaces during climbing.
mechanism: 'Sliding against the direction of curvature (grip-out) behaves like ordinary
  dry friction: force is proportional to normal load, with a coefficient of about
  0.6. Sliding along the curvature (grip-in) turns part of the normal preload into
  adhesion and repulsion, and the lateral force measured in grip-in is more than twice
  the grip-out force at the same preload. The asymmetry lives in the curved-cantilever
  shape plus the tip structure, and it is load-dependent, so it only appears once
  the array is preloaded.'
bio_scale_mm:
- 2.0
- 10.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Gecko-seta-inspired hierarchical directional interfaces printed by micro-stereolithography,
  direct ink writing and two-photon polymerization (review-level claim, no single
  specimen named), Hossain 2026
actuation:
- passive
- host_jaw
parameters:
- name: grip-out friction coefficient
  min: 0.6
  max: 0.6
  unit: '-'
  note: sliding against the seta curvature; force proportional to normal load
- name: grip-in to grip-out lateral force ratio
  min: 2
  max: null
  unit: x
  note: at equal normal preload the lateral force along the curvature is more than
    double that against it
- name: normal preload
  min: null
  max: null
  unit: N
  note: asymmetry is load-dependent and needs preload to show; source gives no usable
    absolute range in the abstract
- name: rake / curvature direction
  min: null
  max: null
  unit: null
  note: reversing the curve flips which sliding direction bites, so the template needs
    a single signed rake axis
- name: printed tread feature size
  min: 0.5
  max: 3
  unit: mm
  note: not from the source; the coarsest analogue of a seta array that a 0.4 mm FDM
    nozzle can hold a rake angle on
references:
- doi: 10.7498/aps.61.016202
  arxiv: null
  title: Experimental research of load effect on the anisotropic friction behaviors
    of gecko seta array
  year: 2012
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
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps blk_gecko_setal_fibrillar_array, blk_gecko_directional_micro_wedge_traction_tread
  and blk_gecko_setal_dry_adhesion_cast_skin; it adds the two measured numbers (mu
  about 0.6 in grip-out; grip-in lateral force more than double at equal preload)
  and, more importantly, that the asymmetry is a function of preload. For a wiping
  brick that means an angled tread only becomes directional once the jaw loads it,
  so preload should be a template axis alongside rake. Confidence is deliberately
  low: an FDM print can reproduce the curved-cantilever rake and its load-switched
  directionality, but nothing at 5-150 mm reproduces the spatulae contact splitting,
  so this is a directional-friction brick wearing an adhesion label, not a dry-adhesive.
  bio_scale_mm [2, 10] is a lamella/patch estimate; the source reports array behaviour
  without giving array size. The Hossain 2026 review is cited only for the printing-route
  attribution, which is micro-SLA/DIW/two-photon, never filament, hence no fdm_evidence.'
provenance:
  query: earthworm setae anisotropic friction
  seed: b039
  source: s2
  worker: b039
  batch: 3
---

# Gecko curved seta grip-in asymmetry

Organism: Gekkonidae (wall geckos), seta arrays of the toe-pad lamellae.

Structure. Crowded arrays of slightly curved keratin setae, each carrying nanoscale spatulae at its tip, isolated from a toe pad so the whole array can be dragged under a controlled normal load.

Function. Lets the gecko attach by dragging one way and detach by dragging back, giving reversible grip on vertical and inverted surfaces during climbing.

Mechanism. Sliding against the direction of curvature (grip-out) behaves like ordinary dry friction: force is proportional to normal load, with a coefficient of about 0.6. Sliding along the curvature (grip-in) turns part of the normal preload into adhesion and repulsion, and the lateral force measured in grip-in is more than twice the grip-out force at the same preload. The asymmetry lives in the curved-cantilever shape plus the tip structure, and it is load-dependent, so it only appears once the array is preloaded.

Scale: organism 2 to 10 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- Gecko-seta-inspired hierarchical directional interfaces printed by micro-stereolithography, direct ink writing and two-photon polymerization (review-level claim, no single specimen named), Hossain 2026

References:
- Experimental research of load effect on the anisotropic friction behaviors of gecko seta array (2012), doi:10.7498/aps.61.016202
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Overlaps blk_gecko_setal_fibrillar_array, blk_gecko_directional_micro_wedge_traction_tread and blk_gecko_setal_dry_adhesion_cast_skin; it adds the two measured numbers (mu about 0.6 in grip-out; grip-in lateral force more than double at equal preload) and, more importantly, that the asymmetry is a function of preload. For a wiping brick that means an angled tread only becomes directional once the jaw loads it, so preload should be a template axis alongside rake. Confidence is deliberately low: an FDM print can reproduce the curved-cantilever rake and its load-switched directionality, but nothing at 5-150 mm reproduces the spatulae contact splitting, so this is a directional-friction brick wearing an adhesion label, not a dry-adhesive. bio_scale_mm [2, 10] is a lamella/patch estimate; the source reports array behaviour without giving array size. The Hossain 2026 review is cited only for the printing-route attribution, which is micro-SLA/DIW/two-photon, never filament, hence no fdm_evidence.
