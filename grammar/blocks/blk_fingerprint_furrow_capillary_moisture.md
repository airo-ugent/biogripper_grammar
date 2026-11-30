---
id: blk_fingerprint_furrow_capillary_moisture
name: Fingerprint furrow capillary moisture channel
organism: Homo sapiens and other Primates (finger-pad friction-ridge skin; same ridge
  skin in koalas)
structure: The finger pad carries parallel epidermal ridges separated by furrows that
  hold the sweat pores, so the face that presses a smooth object is a lattice of open
  micro-channels rather than flat skin, with a water meniscus sitting in each furrow
  under occlusion.
function: It holds the keratin layer of the pad at a constant hydration whether the
  finger starts wet or dry, which maximises friction against impermeable surfaces
  and prevents the hydrodynamic water film that causes catastrophic slip.
mechanism: 'Two coupled actions: capillary evaporation at the meniscus drains excess
  water along the furrows, with the furrows near the sides of the pad giving a low-resistance
  path to the channel entrance where water escapes, and as the ridges plasticise and
  conform they block the sweat pores and cut off further secretion. Hydration then
  reaches a steady state at roughly 180 s of occlusion from either a wet or a dry
  start. Only ridged skin does this: flat chest, forearm and thigh skin never equalises
  its moisture, partly because it secretes more.'
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: groove (furrow) width
  min: 0.4
  max: 1.5
  unit: mm
  note: 'proposed, not in sources: floor is the extrusion width at a 0.4 mm nozzle'
- name: groove depth
  min: 0.3
  max: 1.0
  unit: mm
  note: 'the tuning knob: the source reports evaporation rate varying with furrow
    depth and position across the pad'
- name: groove pitch
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed; must leave a continuous contact land between grooves (see the contact-area
    card)
- name: time to steady-state hydration
  min: 60
  max: 180
  unit: s
  note: 'source: ~180 s of occlusion from either wet or dry start'
- name: time to real-contact saturation
  min: 20
  max: 20
  unit: s
  note: 'source: contact junctions saturate within 20 s of loading regardless of initial
    moisture or normal force'
- name: normal force per pad
  min: 1
  max: 20
  unit: N
  note: 1-2 N is the in-vivo finger test range; upper value proposed for a cobot jaw
- name: interfacial water volume to drain
  min: 0.0
  max: 0.05
  unit: mL
  note: source used 'a small droplet' introduced between pad and glass
- name: skin hardness over backing
  min: 60
  max: 95
  unit: Shore A
  note: proposed; the ridges must soften and conform to close off the pores, so a
    soft face over a stiffer link
references:
- doi: 10.1073/pnas.2001055117
  arxiv: null
  title: Fingerprint ridges allow primates to regulate grip
  year: 2020
  resolved: true
- doi: 10.56367/oag-038-10634
  arxiv: null
  title: 'The function of fingerprints: How can we grip?'
  year: 2023
  resolved: true
- doi: 10.32907/ro-125-1698837191
  arxiv: null
  title: Moisture regulation in finger pad ridges can ensure optimal grip
  year: 2021
  resolved: true
- doi: 10.1109/irmmw-thz.2019.8873980
  arxiv: null
  title: Controlled Hydration in Epidermal Ridges Probed by THz Time-Domain Spectroscopy
  year: 2019
  resolved: true
tags:
- adhere
- grasp
- conform
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: same mechanism as existing blk_fingerprint_ridge_moisture_softened_skin
  and blk_primate_friction_ridge_moisture_pad (Homo sapiens / Primates finger pads).
  What this seed adds is numerical: ~180 s to steady-state hydration, ~20 s to real-contact
  saturation, and the diagnostic claim that ONLY ridged skin reaches a steady hydration
  under occlusion, which is the argument for a printed groove lattice rather than
  a flat face. Also adds that friction ranked thumb > little finger with contact area.
  Geometry overlap with the amphibian solution to the same problem (blk_torrent_frog_toe_pad_drainage_channels,
  blk_tree_frog_hexagonal_drainage_pad, blk_elongated_hexagonal_wet_drainage_pockets)
  and with blk_bee_galeal_capillary_channel; blk_print_layer_ridge_friction_and_sealing
  is the FDM-native way to get the ridges (layer lines as furrows). EVIDENCE GAP:
  none of the four sources printed or fabricated anything, so fdm_evidence is empty
  and this card does not meet the class requirement ''FDM evidence required'' - it
  is a reference-and-parameter card only. CONFIDENCE LIMIT: the printed brick reproduces
  only the drainage/evaporation half; the sweat-pore-blocking half has no moisture
  supply, so a printed pad would need a wicking or porous face to hold a thin film
  if the plasticisation effect is wanted. Design hint from the sources worth keeping:
  the siphoning is done by furrows near the SIDES of the pad while the central ridges
  stay plasticised, so edge-vented channels plus a solid central land is the first
  template.'
provenance:
  query: fingerprint ridges friction wet grip
  seed: g023
  source: openalex
  worker: g023
  batch: 3
---

# Fingerprint furrow capillary moisture channel

Organism: Homo sapiens and other Primates (finger-pad friction-ridge skin; same ridge skin in koalas).

Structure. The finger pad carries parallel epidermal ridges separated by furrows that hold the sweat pores, so the face that presses a smooth object is a lattice of open micro-channels rather than flat skin, with a water meniscus sitting in each furrow under occlusion.

Function. It holds the keratin layer of the pad at a constant hydration whether the finger starts wet or dry, which maximises friction against impermeable surfaces and prevents the hydrodynamic water film that causes catastrophic slip.

Mechanism. Two coupled actions: capillary evaporation at the meniscus drains excess water along the furrows, with the furrows near the sides of the pad giving a low-resistance path to the channel entrance where water escapes, and as the ridges plasticise and conform they block the sweat pores and cut off further secretion. Hydration then reaches a steady state at roughly 180 s of occlusion from either a wet or a dry start. Only ridged skin does this: flat chest, forearm and thigh skin never equalises its moisture, partly because it secretes more.

Scale: organism 10 to 25 mm; proposed brick 20 to 45 mm.

References:
- Fingerprint ridges allow primates to regulate grip (2020), doi:10.1073/pnas.2001055117
- The function of fingerprints: How can we grip? (2023), doi:10.56367/oag-038-10634
- Moisture regulation in finger pad ridges can ensure optimal grip (2021), doi:10.32907/ro-125-1698837191
- Controlled Hydration in Epidermal Ridges Probed by THz Time-Domain Spectroscopy (2019), doi:10.1109/irmmw-thz.2019.8873980

Notes. OVERLAP: same mechanism as existing blk_fingerprint_ridge_moisture_softened_skin and blk_primate_friction_ridge_moisture_pad (Homo sapiens / Primates finger pads). What this seed adds is numerical: ~180 s to steady-state hydration, ~20 s to real-contact saturation, and the diagnostic claim that ONLY ridged skin reaches a steady hydration under occlusion, which is the argument for a printed groove lattice rather than a flat face. Also adds that friction ranked thumb > little finger with contact area. Geometry overlap with the amphibian solution to the same problem (blk_torrent_frog_toe_pad_drainage_channels, blk_tree_frog_hexagonal_drainage_pad, blk_elongated_hexagonal_wet_drainage_pockets) and with blk_bee_galeal_capillary_channel; blk_print_layer_ridge_friction_and_sealing is the FDM-native way to get the ridges (layer lines as furrows). EVIDENCE GAP: none of the four sources printed or fabricated anything, so fdm_evidence is empty and this card does not meet the class requirement 'FDM evidence required' - it is a reference-and-parameter card only. CONFIDENCE LIMIT: the printed brick reproduces only the drainage/evaporation half; the sweat-pore-blocking half has no moisture supply, so a printed pad would need a wicking or porous face to hold a thin film if the plasticisation effect is wanted. Design hint from the sources worth keeping: the siphoning is done by furrows near the SIDES of the pad while the central ridges stay plasticised, so edge-vented channels plus a solid central land is the first template.
