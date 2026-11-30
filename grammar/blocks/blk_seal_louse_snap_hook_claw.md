---
id: blk_seal_louse_snap_hook_claw
name: Seal louse snap-hook claw
organism: Echinophthirius horridus (seal louse), compared with Pediculus humanus capitis
  (human head louse)
structure: Each leg is a short four-segment chain ending in a fused, heavily sclerotised
  tibiotarsus that carries a strongly curved claw and a stout thumb-like process opposite
  the claw tip. Two soft pads, a tibial pad and a euplantula, line the inner face
  of the gripping surface, and the thumb is armed with short stocky stopper setae
  where the head louse has long slender fragile ones.
function: 'It clamps one host hair at a time so the louse can walk and stay put on
  a diving seal, and still let go at will. The grip is entirely fibre-dependent: on
  flat polishing paper at 0.3, 1 and 12 um roughness the claws buy no hold at all
  and the abdomen drags, while on seal or human hair the animal runs in a normal tripod
  gait.'
mechanism: 'A stiff curved hook draws the fibre against a compliant opposing ridge,
  so the load is taken in hook bending and in pad friction at once, a form-closure-plus-friction
  pair rather than adhesion. Force reaches the hook through the fused tibiotarsus
  lever and an unusually short claw tendon, which trades travel for transmitted force
  and lowers the cost of sustained holding. My inference: release then needs the fibre
  to be worked back out over the hook tip against pad friction, so holding and letting
  go separate by load direction, not by glue.'
bio_scale_mm:
- 0.1
- 1.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: hook aperture (claw to thumb gap)
  min: 1.5
  max: 6.0
  unit: mm
  note: 'printed; sized to the fibre it must swallow: corduroy loop, brush bristle,
    foam strut. Biological slot takes one hair.'
- name: hook tip curvature radius
  min: 1.0
  max: 4.0
  unit: mm
  note: printed; the seal louse claw is more curved and robust than the head louse
    claw
- name: opposing thumb height
  min: 1.0
  max: 4.0
  unit: mm
  note: printed; much more developed in E. horridus than in P. humanus capitis
- name: stopper seta stockiness (dia/length)
  min: 0.2
  max: 0.6
  unit: '-'
  note: short stocky stopper setae in the seal louse vs elongated fragile ones in
    the head louse; stout = retention, fragile = easy release
- name: pad insert stiffness
  min: 60
  max: 95
  unit: Shore A
  note: tibial pad and euplantula are the only soft, resilin-suspect parts of an otherwise
    sclerotised tibiotarsus
- name: hook wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: printed; stiff PETG or PLA wall against a TPU pad insert
- name: claw tendon stroke
  min: 0.5
  max: 3.0
  unit: mm
  note: printed; the shortened seal louse claw tendon means small travel, high force
    at the tip
- name: entry lead-in angle
  min: 20
  max: 60
  unit: deg
  note: my proposal; governs whether a swept fibre drops into the slot or pushes the
    hook aside
references:
- doi: 10.1038/s41598-025-32804-2
  arxiv: null
  title: 'Functional morphology of the leg musculature in the marine seal louse: adaptations
    for high-performance attachment to diving hosts'
  year: 2025
  resolved: true
- doi: 10.1038/s42003-023-05722-0
  arxiv: null
  title: Attachment performance of the ectoparasitic seal louse Echinophthirius horridus
  year: 2024
  resolved: true
tags:
- grasp
- lock
- conform
- capture
confidence: 0.72
status: verified
restricted: false
notes: 'No existing brick covers an Anopluran snap hook: the closest are blk_claw_rim_with_soft_pad_synergy
  (claw plus arolium, generic Insecta) and blk_opposed_flexible_claw_spine_foot_element
  (Serica orientalis). This card adds the paired stiff-hook/soft-pad slot plus the
  stopper-seta stockiness knob and the negative result that roughness alone gives
  no grip, which is a design rule for hooks on fabric and foam. Preuss 2024 (Communications
  Biology) reports safety factors of 4500 average and 18000 peak for this system,
  the highest of the insect attachment systems in these hits. SCALES: neither source
  I read gives claw or body dimensions in mm, so bio_scale_mm [0.1, 1.0] is my estimate
  of the tibiotarsus-plus-claw unit (imaged at 1.22 um per voxel), not a reported
  figure. print_scale_mm 15-45 mm is a fingertip hook element on a printed finger;
  the aperture range is set by FDM feature size at a 0.4 mm nozzle against real cleaning-textile
  fibres, not by scaling the louse up. No source printed this mechanism, so both evidence
  lists are empty.'
provenance:
  query: ectoparasite claw attachment host hair
  seed: o016
  source: openalex
  worker: o016
  batch: 2
---

# Seal louse snap-hook claw

Organism: Echinophthirius horridus (seal louse), compared with Pediculus humanus capitis (human head louse).

Structure. Each leg is a short four-segment chain ending in a fused, heavily sclerotised tibiotarsus that carries a strongly curved claw and a stout thumb-like process opposite the claw tip. Two soft pads, a tibial pad and a euplantula, line the inner face of the gripping surface, and the thumb is armed with short stocky stopper setae where the head louse has long slender fragile ones.

Function. It clamps one host hair at a time so the louse can walk and stay put on a diving seal, and still let go at will. The grip is entirely fibre-dependent: on flat polishing paper at 0.3, 1 and 12 um roughness the claws buy no hold at all and the abdomen drags, while on seal or human hair the animal runs in a normal tripod gait.

Mechanism. A stiff curved hook draws the fibre against a compliant opposing ridge, so the load is taken in hook bending and in pad friction at once, a form-closure-plus-friction pair rather than adhesion. Force reaches the hook through the fused tibiotarsus lever and an unusually short claw tendon, which trades travel for transmitted force and lowers the cost of sustained holding. My inference: release then needs the fibre to be worked back out over the hook tip against pad friction, so holding and letting go separate by load direction, not by glue.

Scale: organism 0.1 to 1 mm; proposed brick 15 to 45 mm.

References:
- Functional morphology of the leg musculature in the marine seal louse: adaptations for high-performance attachment to diving hosts (2025), doi:10.1038/s41598-025-32804-2
- Attachment performance of the ectoparasitic seal louse Echinophthirius horridus (2024), doi:10.1038/s42003-023-05722-0

Notes. No existing brick covers an Anopluran snap hook: the closest are blk_claw_rim_with_soft_pad_synergy (claw plus arolium, generic Insecta) and blk_opposed_flexible_claw_spine_foot_element (Serica orientalis). This card adds the paired stiff-hook/soft-pad slot plus the stopper-seta stockiness knob and the negative result that roughness alone gives no grip, which is a design rule for hooks on fabric and foam. Preuss 2024 (Communications Biology) reports safety factors of 4500 average and 18000 peak for this system, the highest of the insect attachment systems in these hits. SCALES: neither source I read gives claw or body dimensions in mm, so bio_scale_mm [0.1, 1.0] is my estimate of the tibiotarsus-plus-claw unit (imaged at 1.22 um per voxel), not a reported figure. print_scale_mm 15-45 mm is a fingertip hook element on a printed finger; the aperture range is set by FDM feature size at a 0.4 mm nozzle against real cleaning-textile fibres, not by scaling the louse up. No source printed this mechanism, so both evidence lists are empty.
