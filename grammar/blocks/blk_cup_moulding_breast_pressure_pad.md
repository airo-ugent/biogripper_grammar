---
id: blk_cup_moulding_breast_pressure_pad
name: Cup-moulding breast pressure pad
organism: Passeriformes (finches, long-tailed tits, weavers)
structure: After bringing material, the bird sits in the cup and shapes it with its
  breast and feet - moulding soft material by body pressure, vibrating head movements
  and side-to-side rubbing - while the male tucks each new piece into the growing
  wall as he turns in it.
function: It turns a loose pile of fibres and feathers into an even egg-shaped bowl
  and wedges every new piece into place, so thousands of lining items (an estimated
  2600 feathers in a long-tailed tit nest) get set without the bird placing each one.
mechanism: 'Large-area normal load combined with a rotating slide: a soft body pressed
  against a flexible shell spreads the contact over whatever curvature it meets, and
  interfacial friction drags loose pieces into position and packs them against the
  wall. The resulting shape comes from the load path rather than from the shape of
  the wall, so one motion works on cups of different curvature. Read as a brick, it
  is a dome pad on a passive wrist that carries a cloth or loose media and presses
  it into a concave target, keeping a flush wipe over bowl curvature and an inside
  corner.'
bio_scale_mm:
- 25.0
- 60.0
print_scale_mm:
- 35.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: dome radius
  min: 15
  max: 50
  unit: mm
  note: estimate; sets the contact patch that forms the cup
- name: pad shell thickness
  min: 3
  max: 12
  unit: mm
  note: estimate; thicker shell spreads load and lowers peak pressure
- name: contact patch diameter at load
  min: 15
  max: 50
  unit: mm
  note: estimate, the functional unit of the moulding surface
- name: target curvature radius
  min: 20
  max: 120
  unit: mm
  note: concave bowl and cup range the pad must stay flush over, task S2
- name: orbit angle per stroke
  min: 30
  max: 360
  unit: deg
  note: the bird rotates in the cup; the printed equivalent is a wrist yaw sweep
- name: loose media item length
  min: 10
  max: 60
  unit: mm
  note: fibre and feather scale of the lining being packed; estimate
- name: nominal normal load
  min: null
  max: null
  unit: N
  note: no source reports force; must be measured on a coupon before a template range
    can be set
references:
- doi: 10.3819/ccbr.2016.110005
  arxiv: null
  title: What Can Nest-Building Birds Teach Us?
  year: 2016
  resolved: true
- doi: 10.1007/s10336-015-1214-5
  arxiv: null
  title: 'From neurons to nests: nest-building behaviour as a model in behavioural
    and comparative neuroscience'
  year: 2015
  resolved: true
tags:
- conform
- wipe
- grasp
- clean
confidence: 0.45
status: verified
restricted: false
notes: Both sources are behavioural reviews; they give the moulding action, the tucking,
  and a feather count, but no forces and no geometry, so every value is an estimate
  and one parameter is deliberately left null rather than invented. Expect this to
  compete with the conforming-pads cards from seeds s052 and s060 - it is a conforming
  pad in media-handling clothing, and the reason to keep it is the distinct job of
  pressing a separate medium into a concave target (task S2) rather than gripping
  with the pad itself. Distinct from palm and pad_plain for the same reason. No print
  evidence; kept at 0.45 pending a load measurement.
provenance:
  query: weaver bird knot nest building
  seed: s190
  source: openalex
  worker: s190
  batch: 1
---

# Cup-moulding breast pressure pad

Organism: Passeriformes (finches, long-tailed tits, weavers).

Structure. After bringing material, the bird sits in the cup and shapes it with its breast and feet - moulding soft material by body pressure, vibrating head movements and side-to-side rubbing - while the male tucks each new piece into the growing wall as he turns in it.

Function. It turns a loose pile of fibres and feathers into an even egg-shaped bowl and wedges every new piece into place, so thousands of lining items (an estimated 2600 feathers in a long-tailed tit nest) get set without the bird placing each one.

Mechanism. Large-area normal load combined with a rotating slide: a soft body pressed against a flexible shell spreads the contact over whatever curvature it meets, and interfacial friction drags loose pieces into position and packs them against the wall. The resulting shape comes from the load path rather than from the shape of the wall, so one motion works on cups of different curvature. Read as a brick, it is a dome pad on a passive wrist that carries a cloth or loose media and presses it into a concave target, keeping a flush wipe over bowl curvature and an inside corner.

Scale: organism 25 to 60 mm; proposed brick 35 to 90 mm.

References:
- What Can Nest-Building Birds Teach Us? (2016), doi:10.3819/ccbr.2016.110005
- From neurons to nests: nest-building behaviour as a model in behavioural and comparative neuroscience (2015), doi:10.1007/s10336-015-1214-5

Notes. Both sources are behavioural reviews; they give the moulding action, the tucking, and a feather count, but no forces and no geometry, so every value is an estimate and one parameter is deliberately left null rather than invented. Expect this to compete with the conforming-pads cards from seeds s052 and s060 - it is a conforming pad in media-handling clothing, and the reason to keep it is the distinct job of pressing a separate medium into a concave target (task S2) rather than gripping with the pad itself. Distinct from palm and pad_plain for the same reason. No print evidence; kept at 0.45 pending a load measurement.
