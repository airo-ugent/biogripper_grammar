---
id: blk_bee_galeal_capillary_channel
name: Bee galeal capillary channel
organism: Apis mellifera (western honey bee)
structure: 'The proboscis as a whole: a pair of galeae together with the setose glossa
  and labial palpi form an elongate mouthpart in which a lined channel runs to the
  fluid, rather than a bare tube.'
function: It delivers fluid to the mouth in a sucking mode as well as letting the
  hairy glossa lap, so the bee can take nectar both from open pools and from where
  only the channel reaches. The source frames the same structure as a model for engineered
  microfluidic transport.
mechanism: A bristle-lined groove keeps a liquid film attached to its walls by capillarity,
  so transport along the channel is driven by wetting and by the stroke rather than
  by a pump. Lining a channel with a setal field increases the wetted area it can
  hold and gives a path that resists dewetting, which is what a printed wick or fluid-charged
  brush groove has to do.
bio_scale_mm:
- 1.0
- 4.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: channel length
  min: 20.0
  max: 60.0
  unit: mm
  note: proposed print length of a bristle-lined wick segment on a finger
- name: channel inner width
  min: 2.0
  max: 6.0
  unit: mm
  note: proposed; wide enough to print as a groove, narrow enough to hold a film
- name: internal bristle length
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; bristles standing into the groove
- name: internal bristle pitch
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed
- name: working fluid concentration band
  min: 35.0
  max: 45.0
  unit: '% w/w sucrose'
  note: from the bee wear study; the viscosity range the natural system actually serves
- name: feeding mode
  min: null
  max: null
  unit: 'null'
  note: lapping or sucking, both named in the review abstract; no transition criterion
    reported
references:
- doi: 10.3390/insects12090762
  arxiv: null
  title: 'Nectar Feeding by a Honey Bee''s Hairy Tongue: Morphology, Dynamics, and
    Energy-Saving Strategies'
  year: 2021
  resolved: true
tags:
- brush
- wipe
- reach
- capture
confidence: 0.45
status: verified
restricted: false
notes: Split out from the glossa brush because the structure is the whole proboscis
  and the function is transport along a lined channel, which is the brick a cleaning
  gripper needs to keep a brush pad charged with fluid or cleaning medium. The review
  abstract supports only that the mouthparts are galeae plus palpi plus glossa and
  that lapping and sucking are the two modes, plus an explicit aspiration toward microfluidic
  transport; the capillary-lined-groove mechanism is my reading of that, not a quoted
  finding, so the card is a lead rather than a settled mechanism and needs the full
  text. bio_scale_mm 1-4 mm is my estimate for the bee proboscis, not a reported figure.
  print_scale_mm chosen as a finger-length segment that a pad tile could sit on. Would
  be a merge candidate with the first card if the curator wants one bee-brush brick;
  actuation list is the design default because no source builds a robot.
provenance:
  query: honey possum tongue brush nectar
  seed: s087
  source: crossref
  worker: s087
  batch: 1
---

# Bee galeal capillary channel

Organism: Apis mellifera (western honey bee).

Structure. The proboscis as a whole: a pair of galeae together with the setose glossa and labial palpi form an elongate mouthpart in which a lined channel runs to the fluid, rather than a bare tube.

Function. It delivers fluid to the mouth in a sucking mode as well as letting the hairy glossa lap, so the bee can take nectar both from open pools and from where only the channel reaches. The source frames the same structure as a model for engineered microfluidic transport.

Mechanism. A bristle-lined groove keeps a liquid film attached to its walls by capillarity, so transport along the channel is driven by wetting and by the stroke rather than by a pump. Lining a channel with a setal field increases the wetted area it can hold and gives a path that resists dewetting, which is what a printed wick or fluid-charged brush groove has to do.

Scale: organism 1 to 4 mm; proposed brick 20 to 60 mm.

References:
- Nectar Feeding by a Honey Bee's Hairy Tongue: Morphology, Dynamics, and Energy-Saving Strategies (2021), doi:10.3390/insects12090762

Notes. Split out from the glossa brush because the structure is the whole proboscis and the function is transport along a lined channel, which is the brick a cleaning gripper needs to keep a brush pad charged with fluid or cleaning medium. The review abstract supports only that the mouthparts are galeae plus palpi plus glossa and that lapping and sucking are the two modes, plus an explicit aspiration toward microfluidic transport; the capillary-lined-groove mechanism is my reading of that, not a quoted finding, so the card is a lead rather than a settled mechanism and needs the full text. bio_scale_mm 1-4 mm is my estimate for the bee proboscis, not a reported figure. print_scale_mm chosen as a finger-length segment that a pad tile could sit on. Would be a merge candidate with the first card if the curator wants one bee-brush brick; actuation list is the design default because no source builds a robot.
