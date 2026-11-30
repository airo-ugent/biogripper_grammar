---
id: blk_prehensile_tail_coil_engagement_ladder
name: Prehensile tail coil engagement ladder
organism: Chamaeleo calyptratus (veiled chameleon); prehensile, non-autotomizing tail
  used as an extra limb
structure: A tapering muscular tail whose ventral skin carries the same setal carpet
  as the sole of the foot, and which can be laid against, looped part way round, or
  fully coiled around a perch.
function: 'It is an anchor that extends the animal''s reach across gaps: as the gap
  grows the chameleon steps up how much tail it commits, from no contact, to contact
  without coiling, to a full coil, and finally to moving the hind feet up to the end
  of the perch. On rougher perches veiled chameleons crossed up to 1.75 times their
  shoulder-hip length.'
mechanism: 'Coiling turns a push into a capstan hold: the bending force of the tail
  and the weight of the body set the normal force, and the wrap angle multiplies the
  holding friction exponentially, so more turns carry more load with no extra actuation.
  Substrate roughness raises the base friction the coil starts from, which is why
  one loose loop on bark replaces several tight turns on a smooth dowel. The taper
  makes the distal loops compliant and easy to lay on while the proximal segments,
  with more muscle and bone, carry the load.'
bio_scale_mm:
- 10.0
- 90.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: wrap angle committed
  min: 0.25
  max: 2
  unit: turns
  note: the three observed tail states (touch, partial loop, full coil) map roughly
    to quarter, half and full turns; Luger et al. 2021
- name: gap crossed without an anchor
  min: 0.5
  max: 1.75
  unit: shoulder-hip lengths
  note: up to 1.75 on the rougher substrate (Luger et al. 2021); printed as the reach
    this element must buy
- name: coil former diameter
  min: 8
  max: 50
  unit: mm
  note: proposed; the pipe, rail or branch the anchor wraps
- name: distal taper rate
  min: 0.5
  max: 0.95
  unit: ratio per segment
  note: proposed, mimicking a tail that narrows toward the tip
- name: segment length
  min: 8
  max: 30
  unit: mm
  note: proposed
- name: ventral friction field
  min: null
  max: null
  unit: texture
  note: setae cover the ventral tail as well as the foot (Spinner et al. 2014); reuse
    the bristle carpet here rather than designing a second face
references:
- doi: 10.26496/bjz.2021.83
  arxiv: null
  title: Do substrate roughness and gap distance impact gap-bridging strategies in
    arboreal chameleons?
  year: 2021
  resolved: true
- doi: 10.1038/srep05481
  arxiv: null
  title: 'Subdigital setae of chameleon feet: Friction-enhancing microstructures for
    a wide range of substrate roughness'
  year: 2014
  resolved: true
- doi: 10.1038/s41598-025-20357-3
  arxiv: null
  title: A new twist in the evolution of chameleons uncovers an extremely specialized
    optic nerve morphology
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- lock
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: heaviest of the five. blk_spider_monkey_prehensile_tail_chain (merged),
  blk_prehensile_tail_ventral_friction_pad and blk_padless_furred_tail_wrap already
  hold the wrapping-tail idea, and blk_caudal_transverse_process_lever_tuning is already
  Chamaeleo calyptratus, so the only reason to card this is the two genuinely new
  items: a discrete engagement ladder (touch, partial loop, full coil, plus hind-foot
  repositioning) that switches on gap distance, and the measured coupling between
  substrate roughness and reachable span. The capstan brick in the library names no
  organism, and this card supplies one. Useful as a self-anchoring element for a wiping
  gripper working inside a tube rather than as a fingertip. CAUTION: the abstract
  prints the crossing distance as ''1 75 times the shoulder-hip length'' and I read
  that as 1.75; males crossed relatively further than females, probably through size
  and strength, which is a sex confound if anyone benchmarks against it. Collins et
  al. 2025 is cited only for the tail being prehensile and non-autotomizing. All sizes
  estimated; no print evidence of any process in the seed.'
provenance:
  query: chameleon foot grasping
  seed: b027
  source: openalex
  worker: b027
  batch: 3
---

# Prehensile tail coil engagement ladder

Organism: Chamaeleo calyptratus (veiled chameleon); prehensile, non-autotomizing tail used as an extra limb.

Structure. A tapering muscular tail whose ventral skin carries the same setal carpet as the sole of the foot, and which can be laid against, looped part way round, or fully coiled around a perch.

Function. It is an anchor that extends the animal's reach across gaps: as the gap grows the chameleon steps up how much tail it commits, from no contact, to contact without coiling, to a full coil, and finally to moving the hind feet up to the end of the perch. On rougher perches veiled chameleons crossed up to 1.75 times their shoulder-hip length.

Mechanism. Coiling turns a push into a capstan hold: the bending force of the tail and the weight of the body set the normal force, and the wrap angle multiplies the holding friction exponentially, so more turns carry more load with no extra actuation. Substrate roughness raises the base friction the coil starts from, which is why one loose loop on bark replaces several tight turns on a smooth dowel. The taper makes the distal loops compliant and easy to lay on while the proximal segments, with more muscle and bone, carry the load.

Scale: organism 10 to 90 mm; proposed brick 60 to 150 mm.

References:
- Do substrate roughness and gap distance impact gap-bridging strategies in arboreal chameleons? (2021), doi:10.26496/bjz.2021.83
- Subdigital setae of chameleon feet: Friction-enhancing microstructures for a wide range of substrate roughness (2014), doi:10.1038/srep05481
- A new twist in the evolution of chameleons uncovers an extremely specialized optic nerve morphology (2025), doi:10.1038/s41598-025-20357-3

Notes. OVERLAP: heaviest of the five. blk_spider_monkey_prehensile_tail_chain (merged), blk_prehensile_tail_ventral_friction_pad and blk_padless_furred_tail_wrap already hold the wrapping-tail idea, and blk_caudal_transverse_process_lever_tuning is already Chamaeleo calyptratus, so the only reason to card this is the two genuinely new items: a discrete engagement ladder (touch, partial loop, full coil, plus hind-foot repositioning) that switches on gap distance, and the measured coupling between substrate roughness and reachable span. The capstan brick in the library names no organism, and this card supplies one. Useful as a self-anchoring element for a wiping gripper working inside a tube rather than as a fingertip. CAUTION: the abstract prints the crossing distance as '1 75 times the shoulder-hip length' and I read that as 1.75; males crossed relatively further than females, probably through size and strength, which is a sex confound if anyone benchmarks against it. Collins et al. 2025 is cited only for the tail being prehensile and non-autotomizing. All sizes estimated; no print evidence of any process in the seed.
