---
id: blk_two_sarcomere_length_grades_in_the_claw
name: Two sarcomere-length grades in the claw closer
organism: Homarus americanus (American lobster), closer muscle of the cheliped, short-
  and long-sarcomere fibre classes
structure: Each claw closer holds two fibre classes told apart by sarcomere length,
  and the mix and the regional layout of the two differ between claw types. In the
  cutter over 60% of the closer fibres are the short-sarcomere class in a distinct
  regional distribution, while the crusher progressively loses that class and keeps
  mostly long-sarcomere fibres.
function: One muscle then delivers both a fast close over a short travel and a slow
  strong maintained close, placed where the joint needs each, which is what lets a
  crusher hold a hard object under a large sustained load while the cutter snaps.
  The two claws start nearly identical at stage 4 and only take up these different
  fibre mixes as they differentiate.
mechanism: 'The closer is a graded actuator rather than a uniform one: the short-sarcomere
  class shortens quickly over a small excursion and the long-sarcomere class works
  over a longer range, and their regional separation puts the two grades in different
  parts of the same muscle. So a single neural command gives an early fast component
  and a late force-holding component from the same anatomical pull. A printed analogue
  is a tendon-drawn closer built as parallel pleated TPU columns with two pleat pitches,
  coarse pitch for a long fast approach stroke and fine pitch on the crushing side
  so the last millimetres of travel stall into a high clamp force that holds the folded
  cloth under shear with the tendon parked.'
bio_scale_mm:
- 11.0
- 92.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: short-sarcomere fibre fraction of the closer
  min: 0.0
  max: 0.65
  unit: fraction
  note: 'source value: cutter exceeds 0.6 by stage 6, crusher loses this class by
    about stage 13-15 (Govind and Lang 1978)'
- name: fast-grade column fraction
  min: 0.0
  max: 0.7
  unit: fraction
  note: print translation of the fibre fraction; sweep both claw types
- name: pleat pitch
  min: 1.5
  max: 6
  unit: mm
  note: proposal; two discrete pitches in one part, not a continuum
- name: pleats per column
  min: 4
  max: 24
  unit: count
  note: proposal; sets stroke of each grade
- name: column wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: proposal for TPU 95A
- name: columns per closer
  min: 4
  max: 16
  unit: count
  note: proposal
- name: column length
  min: 20
  max: 60
  unit: mm
  note: proposal; sets the regional split along the finger
references:
- doi: 10.2307/1540774
  arxiv: null
  title: DEVELOPMENT OF THE DIMORPHIC CLAW CLOSER MUSCLES OF THE LOBSTER HOMARUS AMERICANUS.
    III. TRANSFORMATION TO DIMORPHIC MUSCLES IN JUVENILES.
  year: 1978
  resolved: true
- doi: 10.2307/1541042
  arxiv: null
  title: DEVELOPMENT OF THE DIMORPHIC CLAW CLOSER MUSCLES OF THE LOBSTER HOMARUS AMERICANUS.
    IV. CHANGES IN FUNCTIONAL MORPHOLOGY DURING GROWTH
  year: 1979
  resolved: true
tags:
- stiffen
- grasp
- wrap
- wipe
confidence: 0.4
status: verified
restricted: false
notes: 'Also belongs to class (a) stiffness switching: the two-pitch pleated closer
  is a passive force/stiffness split under one tendon pull, which is why it is tagged
  stiffen. Overlap: blk_muscle_tendon_series_elastic_joint and blk_spring_lamella_tpu_fingertip_pad
  in the flexure and pad_plain families already cover series elasticity and printed
  spring lamellae; the new content is a regional two-grade split sized by a real biological
  proportion (the over-60% figure), which no existing brick quotes, so it may survive
  as a variant rather than a merge. The Costello and Lang 1979 hit is cited from its
  title only (empty abstract: functional morphology of the closer muscles changes
  during growth); no claim in this card rests on it beyond the growth-change framing.
  Sarcomere-length mechanics do not transfer literally to pleat pitch, so confidence
  is modest. bio_scale_mm again carapace length as reported; the muscle itself is
  not dimensioned in the retrieved text.'
provenance:
  query: lobster crusher pincer claw morphology
  seed: m024
  source: s2
  worker: m024
  batch: 3
---

# Two sarcomere-length grades in the claw closer

Organism: Homarus americanus (American lobster), closer muscle of the cheliped, short- and long-sarcomere fibre classes.

Structure. Each claw closer holds two fibre classes told apart by sarcomere length, and the mix and the regional layout of the two differ between claw types. In the cutter over 60% of the closer fibres are the short-sarcomere class in a distinct regional distribution, while the crusher progressively loses that class and keeps mostly long-sarcomere fibres.

Function. One muscle then delivers both a fast close over a short travel and a slow strong maintained close, placed where the joint needs each, which is what lets a crusher hold a hard object under a large sustained load while the cutter snaps. The two claws start nearly identical at stage 4 and only take up these different fibre mixes as they differentiate.

Mechanism. The closer is a graded actuator rather than a uniform one: the short-sarcomere class shortens quickly over a small excursion and the long-sarcomere class works over a longer range, and their regional separation puts the two grades in different parts of the same muscle. So a single neural command gives an early fast component and a late force-holding component from the same anatomical pull. A printed analogue is a tendon-drawn closer built as parallel pleated TPU columns with two pleat pitches, coarse pitch for a long fast approach stroke and fine pitch on the crushing side so the last millimetres of travel stall into a high clamp force that holds the folded cloth under shear with the tendon parked.

Scale: organism 11 to 92 mm; proposed brick 60 to 110 mm.

References:
- DEVELOPMENT OF THE DIMORPHIC CLAW CLOSER MUSCLES OF THE LOBSTER HOMARUS AMERICANUS. III. TRANSFORMATION TO DIMORPHIC MUSCLES IN JUVENILES. (1978), doi:10.2307/1540774
- DEVELOPMENT OF THE DIMORPHIC CLAW CLOSER MUSCLES OF THE LOBSTER HOMARUS AMERICANUS. IV. CHANGES IN FUNCTIONAL MORPHOLOGY DURING GROWTH (1979), doi:10.2307/1541042

Notes. Also belongs to class (a) stiffness switching: the two-pitch pleated closer is a passive force/stiffness split under one tendon pull, which is why it is tagged stiffen. Overlap: blk_muscle_tendon_series_elastic_joint and blk_spring_lamella_tpu_fingertip_pad in the flexure and pad_plain families already cover series elasticity and printed spring lamellae; the new content is a regional two-grade split sized by a real biological proportion (the over-60% figure), which no existing brick quotes, so it may survive as a variant rather than a merge. The Costello and Lang 1979 hit is cited from its title only (empty abstract: functional morphology of the closer muscles changes during growth); no claim in this card rests on it beyond the growth-change framing. Sarcomere-length mechanics do not transfer literally to pleat pitch, so confidence is modest. bio_scale_mm again carapace length as reported; the muscle itself is not dimensioned in the retrieved text.
