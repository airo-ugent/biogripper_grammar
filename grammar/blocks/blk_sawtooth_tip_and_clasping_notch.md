---
id: blk_sawtooth_tip_and_clasping_notch
name: Sawtooth tip and clasping notch
organism: 'Venturia canescens and Diachasmimorpha longicaudata (Hymenoptera: Ichneumonidae,
  Braconidae)'
structure: The apex of each lateroventral valve ends in five apically directed sawteeth
  that shrink toward the tip, while the dorsal valve ends blunt with a pre-apical
  notch and, in the braconid, a pair of smaller harpoon-like serrations; campaniform
  sensilla cluster just distal to the notch and behind the teeth. All of this sits
  in the last 900 µm or so of the shaft, the only region whose cross-section changes
  rapidly.
function: The teeth cut the substrate and the host cuticle on the forward stroke,
  and the notch is read either as a moderator of penetration or as a claw that grips
  the inner surface of the host skin so the organ keeps engagement through oviposition.
  In hard substrate the whole shaft is anchored at the puncture site while drilling
  continues.
mechanism: Apically directed teeth concentrate load on tiny areas when driven forward
  and lie flat when drawn back, so cutting is one-way and the tool withdraws clean.
  Once a tooth or the notch catches the far wall, the reaction force is taken at the
  tip rather than by pushing on a slender column, which is the local, point version
  of what the sheath does along the shaft. Harpoon serrations on the valve tips add
  a further one-way grip against pull-out, and the enlarged dorsal tip carries the
  puncture while the serrated ventral tips do the anchoring.
bio_scale_mm:
- 0.01
- 0.9
print_scale_mm:
- 6.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: toothed apex length
  min: 0.01
  max: 0.9
  unit: mm
  note: the distal 900 µm of the V. canescens terebra is where morphology changes
    fast and the teeth and notch sit; 10 µm is the SEM scale bar on the apical images
- name: sawteeth per valve
  min: 3
  max: 7
  unit: count
  note: five apically directed teeth of decreasing size in V. canescens; the wider
    band is what a print can hold
- name: tooth size trend
  min: null
  max: null
  unit: null
  note: teeth decrease in size toward the apex; no absolute values reported
- name: printed tooth pitch
  min: 0.8
  max: 3
  unit: mm
  note: 'proposal: one to two extrusion widths, the finest reliable tooth in TPU or
    PETG'
- name: printed tooth depth
  min: 0.4
  max: 1.2
  unit: mm
  note: 'proposal: deeper than a single perimeter so the tooth is a cut, not a scratch'
- name: printed tip width
  min: 6
  max: 20
  unit: mm
  note: 'proposal: the whole anchoring tip as a fingertip brick that screws onto a
    probe'
- name: tip hardness versus substrate
  min: 0.036
  max: 75
  unit: GPa
  note: substrate example is the 36 kPa gel the wasps probe; cuticle reaches about
    75 GPa, so the tip must be the harder of the pair, which in print means a PETG
    or PA tooth on a TPU body
- name: bio penetration time
  min: 30
  max: 90
  unit: s
  note: 30 s through a coccid dorsal shield and about 90 s for the whole oviposition
    act in M. flavus, a rate reference for a printed anchor and stroke
references:
- doi: 10.1186/s40850-018-0037-2
  arxiv: null
  title: Structure and function of the musculoskeletal ovipositor system of an ichneumonid
    wasp
  year: 2018
  resolved: true
- doi: 10.18174/462755
  arxiv: null
  title: 'Biomechanics of a parasitic wasp ovipositor : Probing for answers'
  year: 2019
  resolved: true
- doi: 10.1186/s12983-025-00575-1
  arxiv: null
  title: Structure and function of the ovipositor of the encyrtid wasp Microterys
    flavus
  year: 2025
  resolved: true
- doi: 10.1186/s12983-023-00503-1
  arxiv: null
  title: Terebra steering in chalcidoid wasps
  year: 2023
  resolved: true
tags:
- reach
- lock
- scrape
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: `pad_scales` already carries the anisotropic-friction principle from
  snake ventral scales onto a grip pad, so this card is only worth having because
  the asperities sit on a probe tip and act as an anchor and cutter rather than a
  friction surface; `intervertebral` and `ratchet` lock between links, this locks
  against the wall of the cavity being cleaned. The scrape tag is for the anchoring
  use: hold the tip against the inside of a tube or a concave shell and the reaction
  force becomes a scraping load instead of a buckling load. Scale choice: 6-30 mm,
  the smallest printed tip whose tooth can still be a real tooth, and it must mate
  to a probe of the same section. Doubt: growing a 0.9 mm apex to 15 mm changes the
  puncture mechanics completely, fine in a soft phantom or a fouled surface, useless
  against anything wood-hard unless the teeth are a harder material than the body.'
provenance:
  query: wood wasp ovipositor steering
  seed: s130
  source: openalex
  worker: s130
  batch: 1
---

# Sawtooth tip and clasping notch

Organism: Venturia canescens and Diachasmimorpha longicaudata (Hymenoptera: Ichneumonidae, Braconidae).

Structure. The apex of each lateroventral valve ends in five apically directed sawteeth that shrink toward the tip, while the dorsal valve ends blunt with a pre-apical notch and, in the braconid, a pair of smaller harpoon-like serrations; campaniform sensilla cluster just distal to the notch and behind the teeth. All of this sits in the last 900 µm or so of the shaft, the only region whose cross-section changes rapidly.

Function. The teeth cut the substrate and the host cuticle on the forward stroke, and the notch is read either as a moderator of penetration or as a claw that grips the inner surface of the host skin so the organ keeps engagement through oviposition. In hard substrate the whole shaft is anchored at the puncture site while drilling continues.

Mechanism. Apically directed teeth concentrate load on tiny areas when driven forward and lie flat when drawn back, so cutting is one-way and the tool withdraws clean. Once a tooth or the notch catches the far wall, the reaction force is taken at the tip rather than by pushing on a slender column, which is the local, point version of what the sheath does along the shaft. Harpoon serrations on the valve tips add a further one-way grip against pull-out, and the enlarged dorsal tip carries the puncture while the serrated ventral tips do the anchoring.

Scale: organism 0.01 to 0.9 mm; proposed brick 6 to 30 mm.

References:
- Structure and function of the musculoskeletal ovipositor system of an ichneumonid wasp (2018), doi:10.1186/s40850-018-0037-2
- Biomechanics of a parasitic wasp ovipositor : Probing for answers (2019), doi:10.18174/462755
- Structure and function of the ovipositor of the encyrtid wasp Microterys flavus (2025), doi:10.1186/s12983-025-00575-1
- Terebra steering in chalcidoid wasps (2023), doi:10.1186/s12983-023-00503-1

Notes. Overlap: `pad_scales` already carries the anisotropic-friction principle from snake ventral scales onto a grip pad, so this card is only worth having because the asperities sit on a probe tip and act as an anchor and cutter rather than a friction surface; `intervertebral` and `ratchet` lock between links, this locks against the wall of the cavity being cleaned. The scrape tag is for the anchoring use: hold the tip against the inside of a tube or a concave shell and the reaction force becomes a scraping load instead of a buckling load. Scale choice: 6-30 mm, the smallest printed tip whose tooth can still be a real tooth, and it must mate to a probe of the same section. Doubt: growing a 0.9 mm apex to 15 mm changes the puncture mechanics completely, fine in a soft phantom or a fouled surface, useless against anything wood-hard unless the teeth are a harder material than the body.
