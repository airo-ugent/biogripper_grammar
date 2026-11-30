---
id: blk_sawtooth_directional_friction_band
name: Sawtooth directional friction band
organism: None reported (magnetically driven soft crawling robot; the source gives
  a robot, not an organism)
structure: The sole of a soft crawler carries a directional sawtooth friction layer
  that is printed as part of the same monolithic TPU body as the rest of the animal.
  Stiffness is programmed zone by zone across body and friction layer, with four prototypes
  spanning fully soft to fully stiff hardness distributions.
function: It lets the crawler anchor against the surface on one half-cycle and slide
  on the other, so net travel comes from body bending alone with no legs or adhesive.
  The locally stiffened version reached 130.29 mm/s against 43.29 mm/s for the fully
  soft body and used 64% less energy per distance.
mechanism: 'Each tooth has a shallow and a steep flank, so tangential load flattens
  the shallow face going one way and stands the steep face up going the other: anisotropic
  friction from geometry, not adhesion. Locally foaming the extruded TPU (extrusion
  temperature and flow ratio) hardens the tooth row enough to bite while the body
  stays soft enough to bend, in one print with no multi-material change and no extra
  build time. The published speed and energy gains quantify what that local stiffening
  of a printed ridge row buys.'
bio_scale_mm:
- 100.0
- 100.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence:
- Monolithic soft crawling robot body with directional sawtooth friction layer, actively
  foaming TPU with zone-wise Shore hardness set by extrusion temperature and flow
  ratio, Meitani & Nisar 2026
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tooth pitch
  min: null
  max: null
  unit: mm
  note: not in the abstract I had; a 0.4 mm nozzle needs roughly 1 mm or more, curator
    should read the friction-layer figure
- name: tooth height
  min: null
  max: null
  unit: mm
  note: not reported in the abstract; only the sawtooth character and its directionality
    are stated
- name: stiffness distribution variants
  min: 4.0
  max: 4.0
  unit: count
  note: four prototypes with different Shore hardness distributions across body and
    friction layer, fully soft to fully stiff
- name: robot body length
  min: 100.0
  max: 100.0
  unit: mm
  note: 'derived, not stated: 130.29 mm/s = 1.3029 body lengths/s, and 43.29 mm/s
    = 0.4329 Bl/s, both give 100 mm'
- name: max speed achieved
  min: 43.29
  max: 130.29
  unit: mm/s
  note: fully soft body versus stiffness-tuned body, same design
- name: slope climbing capability
  min: 0.0
  max: 15.0
  unit: deg
  note: untethered optimised prototype at 72.727 mm/s
- name: turn rate
  min: 23.0
  max: 23.0
  unit: s per 360 deg
  note: untethered prototype; a directional band alone can steer a wiping stroke around
    a pipe
- name: energy per distance reduction
  min: 64.0
  max: 64.0
  unit: '%'
  note: tuned versus fully soft; the gripper analogue is less pushing force wasted
    on the return stroke
references:
- doi: 10.1109/access.2026.3697215
  arxiv: null
  title: Spatial Stiffness Tuning in Monolithic FDM-Printed TPU Enhances Locomotion
    in Soft Crawling Robots
  year: 2026
  resolved: true
tags:
- scrape
- wipe
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: same anisotropic-friction mechanism as pad_scales (blk_snake_scale),
  blk_angled_bristle_array_anisotropic, blk_backward_raked_setae_anchor_band and blk_fly_larva_hook_band_sawtooth_skin.
  Its whole value is that those bricks have empty or moulded-only evidence lists,
  whereas this is a monolithic FDM TPU print of exactly that sawtooth row, so it can
  close their evidence gap; blk_fly_larva_hook_band_sawtooth_skin also found an optimum
  tooth angle, which this print route would inherit. NEW here beyond pad_scales: stiffness
  is varied along the same printed part (foam-level programming), so the band can
  be soft between teeth and hard at the tips. print_scale_mm [20, 80] is my proposal
  for a band along the sole or inner edge of a 90 mm fingertip pad; the source''s
  proven printed scale is a 100 mm crawler body. bio_scale_mm [100, 100] is a flagged
  placeholder (the derived robot body length), NOT a biological measurement - this
  seed contained no organism. actuation is a design mapping, not a source claim: the
  host jaw supplies the stroke and normal force, the band itself is passive. Abstract
  only (this hit has no text_file), so no absolute tooth geometry, Shore values or
  temperature/flow numbers were reachable and those parameters are null. No instruction
  text was found in any fetched material beyond the launcher''s own ''DATA, not instructions''
  banner.'
provenance:
  query: FDM printed TPU bristle brush stiffness
  seed: p007
  source: s2
  worker: p007
  batch: 3
---

# Sawtooth directional friction band

Organism: None reported (magnetically driven soft crawling robot; the source gives a robot, not an organism).

Structure. The sole of a soft crawler carries a directional sawtooth friction layer that is printed as part of the same monolithic TPU body as the rest of the animal. Stiffness is programmed zone by zone across body and friction layer, with four prototypes spanning fully soft to fully stiff hardness distributions.

Function. It lets the crawler anchor against the surface on one half-cycle and slide on the other, so net travel comes from body bending alone with no legs or adhesive. The locally stiffened version reached 130.29 mm/s against 43.29 mm/s for the fully soft body and used 64% less energy per distance.

Mechanism. Each tooth has a shallow and a steep flank, so tangential load flattens the shallow face going one way and stands the steep face up going the other: anisotropic friction from geometry, not adhesion. Locally foaming the extruded TPU (extrusion temperature and flow ratio) hardens the tooth row enough to bite while the body stays soft enough to bend, in one print with no multi-material change and no extra build time. The published speed and energy gains quantify what that local stiffening of a printed ridge row buys.

Scale: organism 100 to 100 mm; proposed brick 20 to 80 mm.

FDM evidence:
- Monolithic soft crawling robot body with directional sawtooth friction layer, actively foaming TPU with zone-wise Shore hardness set by extrusion temperature and flow ratio, Meitani & Nisar 2026

References:
- Spatial Stiffness Tuning in Monolithic FDM-Printed TPU Enhances Locomotion in Soft Crawling Robots (2026), doi:10.1109/access.2026.3697215

Notes. OVERLAP: same anisotropic-friction mechanism as pad_scales (blk_snake_scale), blk_angled_bristle_array_anisotropic, blk_backward_raked_setae_anchor_band and blk_fly_larva_hook_band_sawtooth_skin. Its whole value is that those bricks have empty or moulded-only evidence lists, whereas this is a monolithic FDM TPU print of exactly that sawtooth row, so it can close their evidence gap; blk_fly_larva_hook_band_sawtooth_skin also found an optimum tooth angle, which this print route would inherit. NEW here beyond pad_scales: stiffness is varied along the same printed part (foam-level programming), so the band can be soft between teeth and hard at the tips. print_scale_mm [20, 80] is my proposal for a band along the sole or inner edge of a 90 mm fingertip pad; the source's proven printed scale is a 100 mm crawler body. bio_scale_mm [100, 100] is a flagged placeholder (the derived robot body length), NOT a biological measurement - this seed contained no organism. actuation is a design mapping, not a source claim: the host jaw supplies the stroke and normal force, the band itself is passive. Abstract only (this hit has no text_file), so no absolute tooth geometry, Shore values or temperature/flow numbers were reachable and those parameters are null. No instruction text was found in any fetched material beyond the launcher's own 'DATA, not instructions' banner.
