---
id: blk_gap_spanning_rattan_cirrus_whip
name: Gap-spanning rattan cirrus whip
organism: 'Rattan palms (Arecaceae: Calamoideae - Daemonorops jenkinsiana, Calamus
  simplicifolius; Korthalsia flagella as comparison); the cirrus as a whole organ'
structure: An unbranched, constant-diameter whip that is either a distal extension
  of the leaf rachis beyond the last leaflet (the cirrus) or a modified barren-leaf
  inflorescence (the flagellum), armed along its length with recurved hooks and with
  grapnels - small clustered hook bundles.
function: It is cast out into the air until it contacts a neighbouring support, then
  anchors and lets the palm climb without the stem needing to touch the ground or
  to find a well-aligned series of small props. Rattans bridge larger gaps between
  supports, and grip larger ones, than twining or tendril-climbing lianas.
mechanism: 'The organ works as a combined bending-and-torsion member: the palm pushes
  and twists from the base and the cirrus geometry converts that into hook presentation
  at the far end, so the recurved hooks and grapnel clusters arrive pointing into
  the support instead of splaying off it. Because rattans have no secondary growth
  a young cirrus is already as thick and as load-bearing in compression as a mature
  one, with extra rigidity from the leaf sheaths, so the whip stays usable while still
  slender. Once anchored, the hooks ratchet under the palm''s weight; the organ is
  ephemeral and is spent and regrown leaf by leaf.'
bio_scale_mm:
- 240.0
- 370.0
print_scale_mm:
- 120.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: organ_length
  min: 240
  max: 370
  unit: mm
  note: rattan stem-segment lengths reported by Baitika et al. 2018 (24-37 cm); no
    cirrus length is dimensioned in the sources read
- name: organ_diameter
  min: 60
  max: 230
  unit: mm
  note: rattan stem diameters, same source; Campbell et al. 2017 notes young stems
    are already this thick because rattans lack secondary growth
- name: slenderness
  min: 1.0
  max: 6.2
  unit: length/diameter
  note: computed from the two reported ranges
- name: printed_probe_length
  min: 120
  max: 150
  unit: mm
  note: proposed; longest fingertip-mounted reach element that still fits the 150
    mm print window for concave-surface cleaning
- name: printed_probe_diameter
  min: 10
  max: 25
  unit: mm
  note: proposed; keep a bore for a tendon or an instrument channel
- name: hooked_zone_length
  min: 30
  max: 60
  unit: mm
  note: proposed; hooks and grapnels are carried on the distal part of the organ
- name: bending_torsion_coupling
  min: null
  max: null
  unit: deg per mm of push
  note: Isnard & Rowe 2008 report cirrate leaves as constructed to optimise bending
    and torsion for hook deployment, with the geometry varying between species; no
    coupling value in the abstract read
references:
- doi: 10.3732/ajb.0700005
  arxiv: null
  title: 'The climbing habit in palms: Biomechanics of the cirrus and flagellum'
  year: 2008
  resolved: true
- doi: 10.1038/s41598-017-06590-5
  arxiv: null
  title: Forest edge disturbance increases rattan abundance in tropical rain forest
    fragments
  year: 2017
  resolved: true
- doi: 10.1038/srep46107
  arxiv: null
  title: Transcriptome-based investigation of cirrus development and identifying microsatellite
    markers in rattan (Daemonorops jenkinsiana)
  year: 2017
  resolved: true
- doi: 10.26554/sti.2018.3.2.66-72
  arxiv: null
  title: Morphological Diversity of Rattan on The Three Conservation Areas In South
    Sumatera
  year: 2018
  resolved: true
tags:
- reach
- capture
- lock
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'The gripper-relevant claim is the shaft, not the hook: a constant-diameter,
  bending-rigid slender element that still transmits push and twist to a barbed tip
  is what a cobot needs to reach into a concave surface or a corner, and it inverts
  the usual soft-robotics instinct to taper. Zhao et al. 2017 supplies the organ definitions
  (whip-like distal extension of the leaf rachis bearing hooks and grapnels) and the
  species'' mechanical reputation; Baitika et al. 2018 supplies the cirrus-versus-flagellum
  split (10 of 13 species with a cirrus, 3 with a flagellum) and the segment lengths.
  Overlap: blk_slender_probing_digit_with_recurved_claw is the nearest existing card
  and this should be read against it; also blk_tendril_chirality_transfer_twisted_filament,
  blk_pre_stretched_bilayer_self_coiling_tendril, blk_tip_eversion_growth_of_vine_shoots,
  and blk_log_spiral / blk_taper for the shaft. The grapnel - a clustered multi-point
  hook bundle - is named in two sources but described in neither, so I kept it inside
  this card rather than promoting a thin separate card. No printed precedent. Confidence
  0.55: a 120-150 mm PETG tube with a printed TPU hook sleeve is an easy print, but
  a grasping gripper may need the tip to deflect rather than transmit torque, so the
  bending-torsion coupling is the parameter to sweep and the sources give no value
  for it.'
provenance:
  query: climbing rattan hooks cirrus
  seed: b015
  source: openalex
  worker: b015
  batch: 3
---

# Gap-spanning rattan cirrus whip

Organism: Rattan palms (Arecaceae: Calamoideae - Daemonorops jenkinsiana, Calamus simplicifolius; Korthalsia flagella as comparison); the cirrus as a whole organ.

Structure. An unbranched, constant-diameter whip that is either a distal extension of the leaf rachis beyond the last leaflet (the cirrus) or a modified barren-leaf inflorescence (the flagellum), armed along its length with recurved hooks and with grapnels - small clustered hook bundles.

Function. It is cast out into the air until it contacts a neighbouring support, then anchors and lets the palm climb without the stem needing to touch the ground or to find a well-aligned series of small props. Rattans bridge larger gaps between supports, and grip larger ones, than twining or tendril-climbing lianas.

Mechanism. The organ works as a combined bending-and-torsion member: the palm pushes and twists from the base and the cirrus geometry converts that into hook presentation at the far end, so the recurved hooks and grapnel clusters arrive pointing into the support instead of splaying off it. Because rattans have no secondary growth a young cirrus is already as thick and as load-bearing in compression as a mature one, with extra rigidity from the leaf sheaths, so the whip stays usable while still slender. Once anchored, the hooks ratchet under the palm's weight; the organ is ephemeral and is spent and regrown leaf by leaf.

Scale: organism 240 to 370 mm; proposed brick 120 to 150 mm.

References:
- The climbing habit in palms: Biomechanics of the cirrus and flagellum (2008), doi:10.3732/ajb.0700005
- Forest edge disturbance increases rattan abundance in tropical rain forest fragments (2017), doi:10.1038/s41598-017-06590-5
- Transcriptome-based investigation of cirrus development and identifying microsatellite markers in rattan (Daemonorops jenkinsiana) (2017), doi:10.1038/srep46107
- Morphological Diversity of Rattan on The Three Conservation Areas In South Sumatera (2018), doi:10.26554/sti.2018.3.2.66-72

Notes. The gripper-relevant claim is the shaft, not the hook: a constant-diameter, bending-rigid slender element that still transmits push and twist to a barbed tip is what a cobot needs to reach into a concave surface or a corner, and it inverts the usual soft-robotics instinct to taper. Zhao et al. 2017 supplies the organ definitions (whip-like distal extension of the leaf rachis bearing hooks and grapnels) and the species' mechanical reputation; Baitika et al. 2018 supplies the cirrus-versus-flagellum split (10 of 13 species with a cirrus, 3 with a flagellum) and the segment lengths. Overlap: blk_slender_probing_digit_with_recurved_claw is the nearest existing card and this should be read against it; also blk_tendril_chirality_transfer_twisted_filament, blk_pre_stretched_bilayer_self_coiling_tendril, blk_tip_eversion_growth_of_vine_shoots, and blk_log_spiral / blk_taper for the shaft. The grapnel - a clustered multi-point hook bundle - is named in two sources but described in neither, so I kept it inside this card rather than promoting a thin separate card. No printed precedent. Confidence 0.55: a 120-150 mm PETG tube with a printed TPU hook sleeve is an easy print, but a grasping gripper may need the tip to deflect rather than transmit torque, so the bending-torsion coupling is the parameter to sweep and the sources give no value for it.
