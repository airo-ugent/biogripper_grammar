---
id: blk_cyclic_abrasion_fibre_entanglement_pill
name: Cyclic-abrasion fibre entanglement pill growth
organism: None (staple-fibre textile; cotton and synthetic knits in a pilling test)
structure: A yarn surface whose staple fibre ends work out of the twist under rubbing
  and loop into the loops of neighbouring yarns; the loose mass knots into a pill
  still anchored by the fibres buried in the yarn. The source's own contribution is
  a cylindrical lighting system that illuminates only the pills, so pill size and
  count can be measured objectively against fibre type and abrasion cycle count.
function: 'For a cloth-holding fingertip this mechanism cuts both ways: the same entanglement
  is what lets a brushed face pick up and keep lint, hair and debris during a wipe
  stroke, and it is also how a hooked or bristled tool ruins the cloth it was meant
  to carry.'
mechanism: 'Tangential cyclic loading ratchets fibre ends outward; once a fibre protrudes
  it catches on the mating surface and is drawn further out, and the protruding fibres
  wrap around each other instead of slipping free, so the retained fibre mass grows
  with cycle count. Whether a fibre breaks off and sheds (low pill mass) or stays
  and feeds the ball depends first on fibre type and then on cycles, which is why
  one contact face cleans a cloth while another pills it in the same number of strokes.
  The design consequence for a brick is that asperity depth and sharpness choose which
  side of that line it falls on: a rounded compliant lamella that spans several whole
  yarns drags the cloth without migrating fibres, while a stiff fine element that
  enters a single loop pills it.'
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: asperity tip radius
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed; blunt enough to drag whole yarns rather than open them, sharp enough
    to hold a nap load. The abstract gives no geometry
- name: asperity height
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; must exceed the nap height to reach loose fibres without reaching
    warp and weft
- name: asperity pitch
  min: 2.0
  max: 8.0
  unit: mm
  note: proposed; coarser than a burdock field, since each element should bridge several
    yarns rather than hook one
- name: abrasion cycles
  min: null
  max: null
  unit: cycles
  note: the independent variable in the source (pilling explored as a function of
    cycle count); values not in the abstract. This is the durability sweep a printed
    wiping face should be run against
- name: fibre type of the medium
  min: null
  max: null
  unit: null
  note: the dominant variable in the source for whether pills shed or grow; a cleaning-media
    selection knob, not a print parameter
- name: normal load per asperity
  min: null
  max: null
  unit: N
  note: not reported; the quantity to sweep to find the pill-growth threshold of a
    printed face
references:
- doi: 10.1177/004051750107100713
  arxiv: null
  title: Characterizing Fabric Pilling Due to Fabric-to-Fabric Abrasion
  year: 2001
  resolved: true
tags:
- wipe
- brush
- clean
- capture
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: entanglement retention is already held by blk_cilia_tuft_active_entanglement,
  blk_spiked_u_shaped_grain_entanglement_lock and the hook family (blk_burdock_burr_hook_on_a_fibre_loop,
  blk_knit_loop_pitched_compliant_hook_array), and abrasion of a printed face against
  a skin is carded as blk_bristle_tuft_abrasion_of_a_petg_skin. This card''s contribution
  is a FAILURE MODE plus a METROLOGY rather than a new geometry: cyclic fabric-to-fabric
  abrasion grows or sheds a fibre load depending on fibre type, and pills can be isolated
  and counted optically, which is a test protocol for every pad_bristle and pad_microspine
  brick that has to wipe cloth instead of cut it, and it doubles as the mechanism
  by which a nap face keeps the lint it collects. ABSTRACT ONLY: a 2001 measurement
  paper with no dimensions and no fibre types named in the abstract, so bio_scale_mm
  is my proposed pill size and every geometric parameter is marked proposed. confidence
  0.55 reflects that a rounded-lamella nap face is trivially printable in TPU while
  the pill-growth threshold itself is unverified here.'
provenance:
  query: fabric gripper industrial textile
  seed: m020
  source: crossref
  worker: m020
  batch: 3
---

# Cyclic-abrasion fibre entanglement pill growth

Organism: None (staple-fibre textile; cotton and synthetic knits in a pilling test).

Structure. A yarn surface whose staple fibre ends work out of the twist under rubbing and loop into the loops of neighbouring yarns; the loose mass knots into a pill still anchored by the fibres buried in the yarn. The source's own contribution is a cylindrical lighting system that illuminates only the pills, so pill size and count can be measured objectively against fibre type and abrasion cycle count.

Function. For a cloth-holding fingertip this mechanism cuts both ways: the same entanglement is what lets a brushed face pick up and keep lint, hair and debris during a wipe stroke, and it is also how a hooked or bristled tool ruins the cloth it was meant to carry.

Mechanism. Tangential cyclic loading ratchets fibre ends outward; once a fibre protrudes it catches on the mating surface and is drawn further out, and the protruding fibres wrap around each other instead of slipping free, so the retained fibre mass grows with cycle count. Whether a fibre breaks off and sheds (low pill mass) or stays and feeds the ball depends first on fibre type and then on cycles, which is why one contact face cleans a cloth while another pills it in the same number of strokes. The design consequence for a brick is that asperity depth and sharpness choose which side of that line it falls on: a rounded compliant lamella that spans several whole yarns drags the cloth without migrating fibres, while a stiff fine element that enters a single loop pills it.

Scale: organism 0.5 to 3 mm; proposed brick 25 to 70 mm.

References:
- Characterizing Fabric Pilling Due to Fabric-to-Fabric Abrasion (2001), doi:10.1177/004051750107100713

Notes. OVERLAP: entanglement retention is already held by blk_cilia_tuft_active_entanglement, blk_spiked_u_shaped_grain_entanglement_lock and the hook family (blk_burdock_burr_hook_on_a_fibre_loop, blk_knit_loop_pitched_compliant_hook_array), and abrasion of a printed face against a skin is carded as blk_bristle_tuft_abrasion_of_a_petg_skin. This card's contribution is a FAILURE MODE plus a METROLOGY rather than a new geometry: cyclic fabric-to-fabric abrasion grows or sheds a fibre load depending on fibre type, and pills can be isolated and counted optically, which is a test protocol for every pad_bristle and pad_microspine brick that has to wipe cloth instead of cut it, and it doubles as the mechanism by which a nap face keeps the lint it collects. ABSTRACT ONLY: a 2001 measurement paper with no dimensions and no fibre types named in the abstract, so bio_scale_mm is my proposed pill size and every geometric parameter is marked proposed. confidence 0.55 reflects that a rounded-lamella nap face is trivially printable in TPU while the pill-growth threshold itself is unverified here.
