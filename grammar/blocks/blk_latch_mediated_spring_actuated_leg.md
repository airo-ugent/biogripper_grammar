---
id: blk_latch_mediated_spring_actuated_leg
name: Latch-mediated spring-actuated leg strike
organism: 'Mantispa styriaca (Mantispidae, Neuroptera) and Mantodea (praying mantises,
  incl. Sphodromantis lineola) raptorial foreleg. Body part: femur-tibia joint with
  its elastic cuticle and latch.'
structure: The strike spans two articles - a thick femur that houses the tibial flexor
  muscles and a blade-like tibia that folds against it - joined through soft membranous
  cuticle and padded with resilin-dominated zones at the joint and spine bases. A
  set of coxal and femoral muscles holds the leg cocked, and the tibia can be caught
  against the femoral ridge and spine row before release.
function: It delivers a strike far faster and more powerful than the femur muscles
  could produce on their own, which is what lets a sit-and-wait predator take prey
  as large and as defended as a cockroach. The same apparatus then holds the catch,
  so the elastic element must work on both sides of the strike.
mechanism: Muscles load a flexible element quasi-statically, a latch holds it, and
  releasing the latch dumps the stored elastic energy into the femur-tibia joint in
  one snap - a latch-mediated spring actuation system, which is the mechanism proposed
  for the lacewing strike from its anatomy. The soft cuticle zones along the joint
  and at the spine bases are the plausible springs and the ridge-and-spine catch the
  plausible latch, with the coxo-thoracic joint providing aim before release. Across
  ten mantis species the strike outcome is repeatable even where the segment morphology
  differs a lot, so the release behaviour is not finely tuned to leg geometry.
bio_scale_mm:
- 6.0
- 40.0
print_scale_mm:
- 70.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: cock angle before release
  min: 20
  max: 60
  unit: deg
  note: print choice; the biological cocked posture is described behaviourally, no
    angle in the fetched texts
- name: elastic pad extent along the member
  min: 0.33
  max: 0.5
  unit: fraction of segment length
  note: size of the resilin-dominated zones that Busse 2021 quantifies as fractions
    of femur length, used here as the spring volume
- name: latch engagement depth
  min: 0.5
  max: 2.5
  unit: mm
  note: print choice for the ridge-and-spine or hook-and-notch catch; not measured
    in any source
- name: release trigger force to strike force ratio
  min: null
  max: null
  unit: ratio
  note: the quantity that decides whether the latch is printable at all; no source
    measures it for these legs
- name: stored-energy member count
  min: 1
  max: 4
  unit: count
  note: how many parallel TPU spring leaves across the joint, my design knob
- name: morphology sensitivity of strike
  min: null
  max: null
  unit: index
  note: Garikipati 2025 finds minimal effect of linear morphology on strike kinematics
    across ten species, i.e. a low sensitivity - a licence to print one latch design
    at many scales rather than retune it
references:
- doi: 10.1007/s00435-021-00524-6
  arxiv: null
  title: 'Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta:
    Neuroptera)'
  year: 2021
  resolved: true
- doi: 10.1242/jeb.250626
  arxiv: null
  title: 'Many-to-one mapping in Mantodea: camouflage strategy and phylogeny drive
    strike variation in prey capture with raptorial forelegs'
  year: 2025
  resolved: true
- doi: 10.1002/jmor.21590
  arxiv: null
  title: Extrinsic and intrinsic musculature of the raptorial forelegs in Mantodea
    (Insecta) in the light of functionality and sexual dimorphism
  year: 2023
  resolved: true
tags:
- capture
- grasp
- lock
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: overlaps blk_tuned_series_elastic_leg_compliance (Phyllium jumping
  legs and flea catapult), blk_click_beetle_latched_resilin_thoracic_spring and blk_click_beetle_prosternal_spine_and_socket_latch
  (the latch geometry) and the tip_bistable / blk_venus_flytrap snap-through. The
  distinct offering is a latched TWO-ARTICLE limb strike on a gripper finger - snap
  the tibia shut inside the finger envelope - rather than a whole-body jump or a monolithic
  shell snap, and the latch here is the femoral spine ridge itself. DOUBTS: lowest
  confidence of the set. Busse 2021 proposes the catapult from morphology and words
  it as a possible mechanism; it was never measured, and neither the spring element
  nor the latch is identified with certainty, so a print would be testing a hypothesis,
  not copying a mechanism. No timing, force or energy figure appears in the fetched
  excerpt, so no energy claim is made here. No printing evidence, so both evidence
  lists empty. INSTRUCTIONS IN FETCHED TEXT: none.'
provenance:
  query: praying mantis raptorial foreleg
  seed: b003
  source: openalex
  worker: b003
  batch: 3
---

# Latch-mediated spring-actuated leg strike

Organism: Mantispa styriaca (Mantispidae, Neuroptera) and Mantodea (praying mantises, incl. Sphodromantis lineola) raptorial foreleg. Body part: femur-tibia joint with its elastic cuticle and latch..

Structure. The strike spans two articles - a thick femur that houses the tibial flexor muscles and a blade-like tibia that folds against it - joined through soft membranous cuticle and padded with resilin-dominated zones at the joint and spine bases. A set of coxal and femoral muscles holds the leg cocked, and the tibia can be caught against the femoral ridge and spine row before release.

Function. It delivers a strike far faster and more powerful than the femur muscles could produce on their own, which is what lets a sit-and-wait predator take prey as large and as defended as a cockroach. The same apparatus then holds the catch, so the elastic element must work on both sides of the strike.

Mechanism. Muscles load a flexible element quasi-statically, a latch holds it, and releasing the latch dumps the stored elastic energy into the femur-tibia joint in one snap - a latch-mediated spring actuation system, which is the mechanism proposed for the lacewing strike from its anatomy. The soft cuticle zones along the joint and at the spine bases are the plausible springs and the ridge-and-spine catch the plausible latch, with the coxo-thoracic joint providing aim before release. Across ten mantis species the strike outcome is repeatable even where the segment morphology differs a lot, so the release behaviour is not finely tuned to leg geometry.

Scale: organism 6 to 40 mm; proposed brick 70 to 150 mm.

References:
- Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta: Neuroptera) (2021), doi:10.1007/s00435-021-00524-6
- Many-to-one mapping in Mantodea: camouflage strategy and phylogeny drive strike variation in prey capture with raptorial forelegs (2025), doi:10.1242/jeb.250626
- Extrinsic and intrinsic musculature of the raptorial forelegs in Mantodea (Insecta) in the light of functionality and sexual dimorphism (2023), doi:10.1002/jmor.21590

Notes. OVERLAP: overlaps blk_tuned_series_elastic_leg_compliance (Phyllium jumping legs and flea catapult), blk_click_beetle_latched_resilin_thoracic_spring and blk_click_beetle_prosternal_spine_and_socket_latch (the latch geometry) and the tip_bistable / blk_venus_flytrap snap-through. The distinct offering is a latched TWO-ARTICLE limb strike on a gripper finger - snap the tibia shut inside the finger envelope - rather than a whole-body jump or a monolithic shell snap, and the latch here is the femoral spine ridge itself. DOUBTS: lowest confidence of the set. Busse 2021 proposes the catapult from morphology and words it as a possible mechanism; it was never measured, and neither the spring element nor the latch is identified with certainty, so a print would be testing a hypothesis, not copying a mechanism. No timing, force or energy figure appears in the fetched excerpt, so no energy claim is made here. No printing evidence, so both evidence lists empty. INSTRUCTIONS IN FETCHED TEXT: none.
