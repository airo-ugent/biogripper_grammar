---
id: blk_uniform_caudal_extensor_and_flexor_mass
name: Uniform caudal extensor and flexor mass
organism: Cebus apella and Atelidae (Ateles paniscus and A. geoffroyi, Alouatta palliata
  and A. seniculus, Lagothrix lagotricha), contrasted with non-prehensile-tailed primates
structure: Along a prehensile tail the mass of extensor caudae lateralis and flexor
  caudae longus stays more uniform from base to tip than in a non-prehensile tail,
  and their long tendons cross only a small number of vertebrae before inserting.
  Atelines additionally have well-developed flexor and intertransversarii caudae muscles,
  and Ateles a bulkier abductor caudae medialis.
function: It lets the animal actuate one stretch of a long tail on its own, so the
  base can hold body weight from a coil while the tip reaches, grips and releases.
  Lemelin stimulated different segments of one intertransversarii caudae in a spider
  monkey specifically to work out what each contributes to tail movement.
mechanism: A uniform muscle budget along the column means roughly the same force is
  available at every intervertebral joint, so the graded skeleton, not graded actuators,
  decides how the chain bends. Short tendon spans decouple neighbouring joints, so
  one tendon closes the joints it crosses and leaves the rest near its previous shape,
  which is what makes selective local bending possible with a small number of controls.
  For a brick chain this argues for repeating one link and one tendon specification
  down the finger and putting all the differentiation into per-link geometry.
bio_scale_mm:
- 20.0
- 400.0
print_scale_mm:
- 30.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: vertebrae_crossed_per_tendon
  min: 1
  max: 3
  unit: count
  note: 'Lemelin: long tendons cross a small number of vertebrae before insertion;
    the exact count is not given'
- name: actuator_force_spread_distal_to_proximal
  min: 0.8
  max: 1.2
  unit: ratio
  note: near unity is the point of the card, from the uniform muscle mass along the
    tail
- name: tendon_sets_around_chain
  min: 2
  max: 4
  unit: count
  note: antagonistic pairs; biology distributes extensors, flexors and intertransversarii
    radially
- name: route_pitch_mm
  min: 8
  max: 40
  unit: mm
  note: spacing of printed eyelets or anchors between links
- name: tendon_excursion_per_joint_mm
  min: 2
  max: 12
  unit: mm
  note: proposed; sets local joint closure without disturbing neighbours
- name: tendon_diameter_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: one spec along the whole chain
- name: central_bore_diameter_mm
  min: 2
  max: 8
  unit: mm
  note: proposed; hemal/neural canal analogue for a return line or cable
- name: anchor_boss_height_mm
  min: 2
  max: 8
  unit: mm
  note: proposed; the bony flange the band pulls on, shared with the flange card
references:
- doi: 10.1002/jmor.1052240308
  arxiv: null
  title: Comparative and functional myology of the prehensile tail in new world monkeys
  year: 1995
  resolved: true
- doi: 10.1002/ajpa.1330580414
  arxiv: null
  title: The functional morphology of caudal vertebrae in new world monkeys
  year: 1982
  resolved: true
tags:
- grasp
- wrap
- stiffen
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Lemelin''s abstract reports the stimulation method on an adult Ateles geoffroyi
  but not its outcome, so segment-by-segment control is a reading of the study design,
  not a measured result, and the muscle names are the only wording taken from the
  source. No dimension appears in the abstract; bio_scale_mm [20, 400] is my estimate
  for a muscle belly with its tendon run along part of the column, and every parameter
  value is proposed. print_scale_mm [30, 150] = a 3-5 link finger with one tendon
  spec, at the 150 mm cap. Both evidence lists are empty; the mechanical argument
  for printability is ordinary - printed eyelets at 8-40 mm pitch on PETG links with
  TPU hinge webs. OVERLAP, important for the curator: the pending batch-01 card blk_short_crossing_caudal_tendon_belts
  (seed s005) cites the same Lemelin 1995 abstract and already claims the short tendon-crossing
  span, and it explicitly positions itself as the source card for the empty `route`
  brick. This card keeps only the uniform-mass half, i.e. repeat one link and one
  actuator spec and let per-link geometry carry the grading, plus the antagonistic-pair
  budget, so it also supports return_strip and dxl_joint''s tendon side. German 1982
  is the second reference because the uniform actuator claim only makes sense against
  the graded skeleton. One further difference from blk_spider_monkey_prehensile_tail_chain
  (s011): that card''s robot uses three tendon run lengths of differing reach, which
  is the opposite prescription to the uniform one here, so the two cards should be
  read as the two ends of one routing decision rather than promoted as separate bricks.
  No instruction appeared in any fetched text.'
provenance:
  query: The functional morphology of caudal vertebrae in New World monkeys
  seed: h01
  source: crossref
  worker: h01
  batch: 1
---

# Uniform caudal extensor and flexor mass

Organism: Cebus apella and Atelidae (Ateles paniscus and A. geoffroyi, Alouatta palliata and A. seniculus, Lagothrix lagotricha), contrasted with non-prehensile-tailed primates.

Structure. Along a prehensile tail the mass of extensor caudae lateralis and flexor caudae longus stays more uniform from base to tip than in a non-prehensile tail, and their long tendons cross only a small number of vertebrae before inserting. Atelines additionally have well-developed flexor and intertransversarii caudae muscles, and Ateles a bulkier abductor caudae medialis.

Function. It lets the animal actuate one stretch of a long tail on its own, so the base can hold body weight from a coil while the tip reaches, grips and releases. Lemelin stimulated different segments of one intertransversarii caudae in a spider monkey specifically to work out what each contributes to tail movement.

Mechanism. A uniform muscle budget along the column means roughly the same force is available at every intervertebral joint, so the graded skeleton, not graded actuators, decides how the chain bends. Short tendon spans decouple neighbouring joints, so one tendon closes the joints it crosses and leaves the rest near its previous shape, which is what makes selective local bending possible with a small number of controls. For a brick chain this argues for repeating one link and one tendon specification down the finger and putting all the differentiation into per-link geometry.

Scale: organism 20 to 400 mm; proposed brick 30 to 150 mm.

References:
- Comparative and functional myology of the prehensile tail in new world monkeys (1995), doi:10.1002/jmor.1052240308
- The functional morphology of caudal vertebrae in new world monkeys (1982), doi:10.1002/ajpa.1330580414

Notes. Lemelin's abstract reports the stimulation method on an adult Ateles geoffroyi but not its outcome, so segment-by-segment control is a reading of the study design, not a measured result, and the muscle names are the only wording taken from the source. No dimension appears in the abstract; bio_scale_mm [20, 400] is my estimate for a muscle belly with its tendon run along part of the column, and every parameter value is proposed. print_scale_mm [30, 150] = a 3-5 link finger with one tendon spec, at the 150 mm cap. Both evidence lists are empty; the mechanical argument for printability is ordinary - printed eyelets at 8-40 mm pitch on PETG links with TPU hinge webs. OVERLAP, important for the curator: the pending batch-01 card blk_short_crossing_caudal_tendon_belts (seed s005) cites the same Lemelin 1995 abstract and already claims the short tendon-crossing span, and it explicitly positions itself as the source card for the empty `route` brick. This card keeps only the uniform-mass half, i.e. repeat one link and one actuator spec and let per-link geometry carry the grading, plus the antagonistic-pair budget, so it also supports return_strip and dxl_joint's tendon side. German 1982 is the second reference because the uniform actuator claim only makes sense against the graded skeleton. One further difference from blk_spider_monkey_prehensile_tail_chain (s011): that card's robot uses three tendon run lengths of differing reach, which is the opposite prescription to the uniform one here, so the two cards should be read as the two ends of one routing decision rather than promoted as separate bricks. No instruction appeared in any fetched text.
