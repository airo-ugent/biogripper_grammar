---
id: blk_snake_bite_and_hold_dual_grip
name: Snake bite-and-hold dual grip
organism: Lampropeltis getula (eastern kingsnake)
structure: A short, deep head whose jaw adductors grip the prey, working at the same
  time as a separate trunk coil further down the body.
function: Bites and holds prey while the constriction coil is being formed, and bites
  alone in snakes that do not constrict; kingsnakes use it on snake prey that outsize
  them.
mechanism: Bite force scales linearly with head and body measures and head height
  is the single best predictor, so grip comes from a deeper head rather than a longer
  one; absolute bite force reaches lizard values but is low for the head size. Biting
  and constricting are powered by two different parts of the musculoskeletal system
  yet are positively and significantly correlated, so the animal can apply a small-radius
  pinch and a large-radius wrap at the same time without either stealing force from
  the other.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- tendon
parameters:
- name: jaw_depth_mm
  min: null
  max: null
  unit: mm
  note: head height is the best predictor of bite force (Penning 2016) but the abstract
    gives no absolute dimensions; measure on the printed fingertip block
- name: pinch_pad_length_mm
  min: 15
  max: 40
  unit: mm
  note: proposed span for a printed fingertip block on a cobot gripper
- name: pad_roughness_pitch_mm
  min: 0.5
  max: 3
  unit: mm
  note: proposed; the hold has to resist pull-out while the wrap tightens, and paired
    here with pad_scales if directional grip is wanted
- name: independent_force_paths
  min: 2
  max: 2
  unit: count
  note: 'the design rule taken from the paper: jaw pinch and wrap coil driven by separate
    lines, as in the animal'
references:
- doi: 10.1111/1749-4877.12216
  arxiv: null
  title: 'The scaling of bite force and constriction pressure in kingsnakes (Lampropeltis
    getula): Proximate determinants and correlated performance'
  year: 2016
  resolved: true
- doi: 10.1017/s0952836900009109
  arxiv: null
  title: The mechanics and muscular control of constriction in gopher snakes (Pituophis
    melanoleucus) and a king snake (Lampropeltis getula)
  year: 2000
  resolved: true
tags:
- grasp
- lock
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'Weaker as a geometry brick and stronger as an architecture rule, stated honestly:
  two independent force paths in one finger - a rigid deep pinch at the tip driven
  by the host jaw and a compliant wrap driven by its own tendon - because the biology
  shows they use different musculoskeletal hardware and do not trade force. Relevance
  to the target set: holding cloth, sponge or a brush handle under contact disturbance
  (I1 to I4, M1 to M4) needs a pinch that survives while a wrap takes up slack. Overlaps
  the existing non-biological host_jaw brick and would most likely be a merge into
  it, or into the card-1 coil as its proximal end; it also depends on card 1 for the
  wrap half. No print evidence: the paper is comparative physiology, nothing was built.
  bio_scale_mm is inferred from kingsnake head size and is not reported in the abstract;
  the abstract reports scaling and correlation, no absolute newton values.'
provenance:
  query: snake constriction coiling force
  seed: s014
  source: openalex
  worker: s014
  batch: 1
---

# Snake bite-and-hold dual grip

Organism: Lampropeltis getula (eastern kingsnake).

Structure. A short, deep head whose jaw adductors grip the prey, working at the same time as a separate trunk coil further down the body.

Function. Bites and holds prey while the constriction coil is being formed, and bites alone in snakes that do not constrict; kingsnakes use it on snake prey that outsize them.

Mechanism. Bite force scales linearly with head and body measures and head height is the single best predictor, so grip comes from a deeper head rather than a longer one; absolute bite force reaches lizard values but is low for the head size. Biting and constricting are powered by two different parts of the musculoskeletal system yet are positively and significantly correlated, so the animal can apply a small-radius pinch and a large-radius wrap at the same time without either stealing force from the other.

Scale: organism 10 to 30 mm; proposed brick 15 to 40 mm.

References:
- The scaling of bite force and constriction pressure in kingsnakes (Lampropeltis getula): Proximate determinants and correlated performance (2016), doi:10.1111/1749-4877.12216
- The mechanics and muscular control of constriction in gopher snakes (Pituophis melanoleucus) and a king snake (Lampropeltis getula) (2000), doi:10.1017/s0952836900009109

Notes. Weaker as a geometry brick and stronger as an architecture rule, stated honestly: two independent force paths in one finger - a rigid deep pinch at the tip driven by the host jaw and a compliant wrap driven by its own tendon - because the biology shows they use different musculoskeletal hardware and do not trade force. Relevance to the target set: holding cloth, sponge or a brush handle under contact disturbance (I1 to I4, M1 to M4) needs a pinch that survives while a wrap takes up slack. Overlaps the existing non-biological host_jaw brick and would most likely be a merge into it, or into the card-1 coil as its proximal end; it also depends on card 1 for the wrap half. No print evidence: the paper is comparative physiology, nothing was built. bio_scale_mm is inferred from kingsnake head size and is not reported in the abstract; the abstract reports scaling and correlation, no absolute newton values.
