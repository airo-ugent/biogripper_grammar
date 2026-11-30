---
id: blk_tensioned_hyoid_wrap_around_band
name: Tensioned hyoid wrap-around band
organism: Picidae (woodpeckers), elongated epibranchial horns of the hyoid apparatus
structure: Instead of ending at the occiput as in most birds, the paired epibranchials
  leave the tongue root, loop the back of the braincase and terminate on the supraorbital
  ridge between the orbits, forming one continuous band that encircles the skull with
  muscle and connective tissue in the loop.
function: When the hyoid muscles put the loop under tension it braces skull and neck
  together and is described in the literature as a seat belt for the brain during
  repeated bill impacts; when slack, the tongue is free to project.
mechanism: Wrapping converts axial muscle load into circumferential constraint, so
  the band stiffens the enclosure it circles only while tensioned and gives it up
  the moment tension is released. Numerical work cited by Jung et al. attributes up
  to 40% lower compressive and tensile brain stress to the presence of the hyoid and
  about 30% less whole-head deformation with hyoid present than absent, with lower
  transmitted stress waves when the skull is wrapped. Yoon and Park built the mechanical
  analogue as an enclosure wrapped around a viscoelastic layer with close-packed beads
  and it cut failure of micromachined devices at 60,000 g from 26.4% (rigid resin
  control) to 0.7%, which is the strongest quantitative support here for a tensioned-wrap
  brick.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: band path length (unwrapped)
  min: 40
  max: 120
  unit: mm
  note: 'bio value estimated: the band must loop the braincase, so its path is at
    least skull length; no absolute skull or hyoid length reported in the texts read'
- name: band width
  min: 4
  max: 14
  unit: mm
  note: design proposal for a wrist/hub collar; biological band width not reported
- name: anchor points on wrapped body
  min: 2
  max: 3
  unit: count
  note: rostral origin near the tongue root plus supraorbital termination; printed
    version needs 2 anchors and an optional third anti-rotation lug
- name: collar inner diameter
  min: 25
  max: 50
  unit: mm
  note: design proposal sized to a DXL-class wrist or palm hub
- name: whole-body deformation reduction when tensioned
  min: 30
  max: 30
  unit: '%'
  note: finite-element comparison with vs without hyoid bones, as reported by Jung
    et al.
- name: peak stress reduction
  min: 40
  max: 40
  unit: '%'
  note: Oda et al. figure for compressive/tensile brain stress with hyoid present,
    as reported by Jung et al.
- name: failure rate of bead-plus-viscoelastic wrapped damper at 60,000 g
  min: 0.7
  max: 26.4
  unit: '%'
  note: bio-inspired wrap vs conventional hard-resin encapsulation, Yoon and Park
    2011
references:
- doi: 10.2478/orhu-2023-0007
  arxiv: null
  title: Diversity of cranial shape in European Woodpecker species (Picidae)
  year: 2023
  resolved: true
- doi: 10.1016/j.actbio.2016.03.030
  arxiv: null
  title: Structural analysis of the tongue and hyoid apparatus in a woodpecker
  year: 2016
  resolved: true
- doi: 10.1088/1748-3182/6/1/016003
  arxiv: null
  title: A mechanical analysis of woodpecker drumming and its application to shock-absorbing
    systems
  year: 2011
  resolved: true
- doi: 10.1242/jeb.064147
  arxiv: null
  title: WHY DON'T WOODPECKERS GET HEADACHES?
  year: 2012
  resolved: true
- doi: 10.1002/ar.25567
  arxiv: null
  title: From beaks to brains-Challenges in translating woodpecker biology into traumatic
    brain injury innovation
  year: 2024
  resolved: true
tags:
- wrap
- lock
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'Partially overlaps blk_beaded_string / jamming_string: both are tension-triggered
  stiffening, but that brick locks an internal beaded chain while this one locks by
  circumferential constraint from outside, so it is a mount/wrist behaviour rather
  than a joint. Also adjacent to blk_bird_tendon_lock (ratchet) in intent - passive
  hold under load - but the physics here is a wringing band, not a ratcheting pulley,
  and to dxl_wrist and wrist (this would be a bolt-on collar variant). Prints easily
  as an open TPU band with two lug holes and a cord through a channel; confidence
  high on printability, moderate on whether a band beats the existing jamming joint
  for a gripper. Doubt to carry: the 40% and 30% numbers are model outputs and the
  impact-protection story itself is contested - Smoliga 2024 reviews woodpecker biomimicry
  claims as often unsubstantiated and argues human translation fails, and Pecsics
  et al. note Biewener 2022 attributes the safety to small size plus ordinary skull
  features. Yoon and Park''s device is metal enclosures, glass micro-beads and a viscoelastic
  layer bolted together, not a print, so both evidence lists stay empty; their hard-resin
  comparator is resin encapsulation, not 3D printing.'
provenance:
  query: woodpecker tongue hyoid apparatus
  seed: s134
  source: openalex
  worker: s134
  batch: 1
---

# Tensioned hyoid wrap-around band

Organism: Picidae (woodpeckers), elongated epibranchial horns of the hyoid apparatus.

Structure. Instead of ending at the occiput as in most birds, the paired epibranchials leave the tongue root, loop the back of the braincase and terminate on the supraorbital ridge between the orbits, forming one continuous band that encircles the skull with muscle and connective tissue in the loop.

Function. When the hyoid muscles put the loop under tension it braces skull and neck together and is described in the literature as a seat belt for the brain during repeated bill impacts; when slack, the tongue is free to project.

Mechanism. Wrapping converts axial muscle load into circumferential constraint, so the band stiffens the enclosure it circles only while tensioned and gives it up the moment tension is released. Numerical work cited by Jung et al. attributes up to 40% lower compressive and tensile brain stress to the presence of the hyoid and about 30% less whole-head deformation with hyoid present than absent, with lower transmitted stress waves when the skull is wrapped. Yoon and Park built the mechanical analogue as an enclosure wrapped around a viscoelastic layer with close-packed beads and it cut failure of micromachined devices at 60,000 g from 26.4% (rigid resin control) to 0.7%, which is the strongest quantitative support here for a tensioned-wrap brick.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

References:
- Diversity of cranial shape in European Woodpecker species (Picidae) (2023), doi:10.2478/orhu-2023-0007
- Structural analysis of the tongue and hyoid apparatus in a woodpecker (2016), doi:10.1016/j.actbio.2016.03.030
- A mechanical analysis of woodpecker drumming and its application to shock-absorbing systems (2011), doi:10.1088/1748-3182/6/1/016003
- WHY DON'T WOODPECKERS GET HEADACHES? (2012), doi:10.1242/jeb.064147
- From beaks to brains-Challenges in translating woodpecker biology into traumatic brain injury innovation (2024), doi:10.1002/ar.25567

Notes. Partially overlaps blk_beaded_string / jamming_string: both are tension-triggered stiffening, but that brick locks an internal beaded chain while this one locks by circumferential constraint from outside, so it is a mount/wrist behaviour rather than a joint. Also adjacent to blk_bird_tendon_lock (ratchet) in intent - passive hold under load - but the physics here is a wringing band, not a ratcheting pulley, and to dxl_wrist and wrist (this would be a bolt-on collar variant). Prints easily as an open TPU band with two lug holes and a cord through a channel; confidence high on printability, moderate on whether a band beats the existing jamming joint for a gripper. Doubt to carry: the 40% and 30% numbers are model outputs and the impact-protection story itself is contested - Smoliga 2024 reviews woodpecker biomimicry claims as often unsubstantiated and argues human translation fails, and Pecsics et al. note Biewener 2022 attributes the safety to small size plus ordinary skull features. Yoon and Park's device is metal enclosures, glass micro-beads and a viscoelastic layer bolted together, not a print, so both evidence lists stay empty; their hard-resin comparator is resin encapsulation, not 3D printing.
