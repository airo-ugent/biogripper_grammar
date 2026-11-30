---
id: blk_hawkmoth_epiphysis_antenna_pincer
name: Hawkmoth epiphysis antenna pincer
organism: Sphingidae (hawkmoths), tribes Dilophonotini and Philampelini
structure: Hawkmoths clean their antennae with the epiphysis, a spiniform outgrowth
  of the foretibia that works against the basal tarsomeral side of the joint as a
  forcep-like slit; the equivalent tibia-tarsal complex in Hymenoptera is called the
  strigilis. True bugs (Heteroptera) reach the same result with a comb at the apex
  of the foretibia instead, so the aperture can be built from a spur pair or from
  bristles.
function: Foraging hawkmoths contact pollen on much of the body, particularly the
  antennae, and draw the flagellum through the epiphysis slit to strip it off, keeping
  the antenna's sensory surface clear. The structure is a sphingid synapomorphy, so
  it is a stable, repeatedly used device rather than an incidental fold.
mechanism: 'Two stiff arms define a fixed gauged aperture and the member is bent into
  it, so the wiping force comes from the leg''s own push against the closing joint
  rather than from a spring. Epiphysis length and width scale with positive allometry
  against antennal length, and the epiphysis position along the tibia scales with
  tibial length: the gauge is tuned to the diameter of the thing cleaned, which is
  the transferable design rule. The slit is a wiper ring that seals around a tapering
  member along most of its stroke.'
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pincer aperture
  min: 1.5
  max: 10.0
  unit: mm
  note: size from the member being stripped or wiped, following the observed allometry
- name: spur (epiphysis) length
  min: 4.0
  max: 20.0
  unit: mm
  note: bio length scales positively with antennal length; print the ratio, not the
    absolute
- name: spur width at base
  min: 1.5
  max: 6.0
  unit: mm
  note: stiffness of the moving arm
- name: spur position along tibia
  min: 0.4
  max: 0.9
  unit: fraction of member length
  note: bio position scales with tibial length; sets the lever arm and the bend angle
    needed to enter
- name: included angle between arms
  min: 15
  max: 70
  unit: deg
  note: narrow angle grips and seals, wide angle accepts a bigger member
- name: tip taper radius
  min: 0.3
  max: 1.5
  unit: mm
  note: rounded lip so the member enters without being cut
- name: opposing pad thickness
  min: 1.0
  max: 4.0
  unit: mm
  note: soft insert on the tarsal side, the compliant half of the forcep
references:
- doi: 10.11606/d.38.2021.tde-19052021-143817
  arxiv: null
  title: 'Comparative morphology of the epiphyses of Dilophonotini Burmeister, 1878
    and Philampelini Burmeister, 1878 (Lepidoptera: Sphingidae)'
  year: 2021
  resolved: true
tags:
- clean
- wipe
- lock
- capture
- reach
confidence: 0.55
status: verified
restricted: false
notes: Only the front matter and the grooming literature review were in the fetched
  text (truncated at 20k characters, cut off as the strigilis discussion starts),
  so no absolute epiphysis measurements are available; bio_scale_mm and every parameter
  are estimates, and the only quantitative content is the two positive allometries
  (epiphysis size vs antennal length; epiphysis position vs tibial length). Overlaps
  card 1 as the same tibia-tarsal cleaning complex, but adds the rigid-forcep variant
  and the aperture-sizing rule, which card 1 does not state. Value for the gripper
  is a compliant slot that both captures and wipes a slender tool on insertion and
  withdrawal; no print evidence in the source.
provenance:
  query: ant antenna cleaner strigil
  seed: s082
  source: openalex
  worker: s082
  batch: 1
---

# Hawkmoth epiphysis antenna pincer

Organism: Sphingidae (hawkmoths), tribes Dilophonotini and Philampelini.

Structure. Hawkmoths clean their antennae with the epiphysis, a spiniform outgrowth of the foretibia that works against the basal tarsomeral side of the joint as a forcep-like slit; the equivalent tibia-tarsal complex in Hymenoptera is called the strigilis. True bugs (Heteroptera) reach the same result with a comb at the apex of the foretibia instead, so the aperture can be built from a spur pair or from bristles.

Function. Foraging hawkmoths contact pollen on much of the body, particularly the antennae, and draw the flagellum through the epiphysis slit to strip it off, keeping the antenna's sensory surface clear. The structure is a sphingid synapomorphy, so it is a stable, repeatedly used device rather than an incidental fold.

Mechanism. Two stiff arms define a fixed gauged aperture and the member is bent into it, so the wiping force comes from the leg's own push against the closing joint rather than from a spring. Epiphysis length and width scale with positive allometry against antennal length, and the epiphysis position along the tibia scales with tibial length: the gauge is tuned to the diameter of the thing cleaned, which is the transferable design rule. The slit is a wiper ring that seals around a tapering member along most of its stroke.

Scale: organism 0.5 to 3 mm; proposed brick 12 to 40 mm.

References:
- Comparative morphology of the epiphyses of Dilophonotini Burmeister, 1878 and Philampelini Burmeister, 1878 (Lepidoptera: Sphingidae) (2021), doi:10.11606/d.38.2021.tde-19052021-143817

Notes. Only the front matter and the grooming literature review were in the fetched text (truncated at 20k characters, cut off as the strigilis discussion starts), so no absolute epiphysis measurements are available; bio_scale_mm and every parameter are estimates, and the only quantitative content is the two positive allometries (epiphysis size vs antennal length; epiphysis position vs tibial length). Overlaps card 1 as the same tibia-tarsal cleaning complex, but adds the rigid-forcep variant and the aperture-sizing rule, which card 1 does not state. Value for the gripper is a compliant slot that both captures and wipes a slender tool on insertion and withdrawal; no print evidence in the source.
