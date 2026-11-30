---
id: blk_ventral_biased_caudal_muscle_gradient
name: Ventral-biased caudal muscle gradient
organism: Ateles paniscus and A. geoffroyi, Alouatta seniculus and A. palliata, Lagothrix
  lagotricha (atelines), Cebus apella (intermediate)
structure: Along the cranial region of the tail the dorsal belt (extensor caudae medialis
  and lateralis, abductor caudae medialis and lateralis) roughly equals the ventral
  belt (flexor caudae brevis and longus plus the first intertransversarii segments)
  in mass; along the caudal region the ventral side dominates, at 4 times the dorsal
  mass in Alouatta and 5 times in Ateles. Ateles adds the extreme proximal case, a
  bulkier abductor caudae medialis inserting by tendon on caudal vertebrae 2-4 and
  wider transverse processes at the tail base.
function: The proximal tail is a steerable strut that must flex, extend and abduce
  symmetrically to place the tail on a branch and to counter lateral excursions of
  the centre of gravity during arm-swinging, while the distal tail only has to close
  into a hook and hold the animal's weight. It is also why the ventral tip keeps its
  friction contact whatever the body does above it.
mechanism: 'Biasing actuator area to one face of a chain biases the direction it curls,
  so the distal links close ventrally on almost any pull and a deliberate dorsal route
  is needed to open them. Grading that bias along the chain gives two different bricks
  in one part: a balanced base that stiffens by antagonist co-contraction and carries
  bending moment, and a ventrally dominant tip that converts tendon pull into wrap
  closure and holds it. A printed version buys the 4-5 ratio in the number or diameter
  of distal ventral routes and in a shorter distal link pitch, not in extra actuators.'
bio_scale_mm:
- 320.0
- 838.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: distal_ventral_to_dorsal_mass_ratio
  min: 4
  max: 5
  unit: null
  note: Alouatta 4x, Ateles 5x ventral relative to dorsal muscle mass in the caudal
    region of the tail (Lemelin's text quoting Grand 1977, which I did not read)
- name: proximal_ventral_to_dorsal_mass_ratio
  min: 0.9
  max: 1.2
  unit: null
  note: the dorsal mass 'approximates' the ventral mass in the cranial region in most
    specimens dissected
- name: proximal_route_count_per_face
  min: 1
  max: 2
  unit: null
  note: proposed; one balanced dorsal and one ventral route at the base
- name: distal_ventral_route_count
  min: 2
  max: 5
  unit: null
  note: proposed; buy the 4-5 mass ratio in ventral routes or route diameter distally
- name: tendon_diameter_mm
  min: 0.8
  max: 2.4
  unit: mm
  note: proposed; ventral routes thicker toward the tip
- name: abductor_insertion_links
  min: 2
  max: 4
  unit: null
  note: abductor caudae medialis inserts on caudal vertebrae 2-3 by wide flattened
    tendons, in Ateles 2-4, in Lagothrix 1-3
- name: abductor_segment_count
  min: 4
  max: 7
  unit: null
  note: abductor caudae lateralis has 4-7 segments across the taxa dissected and its
    attachment extent scales with the length of the cranial tail region
- name: distal_link_length_mm
  min: 8
  max: 20
  unit: mm
  note: proposed; shorter distal links than the 15-35 mm proximal links, to tighten
    the tip curl
references:
- doi: 10.1002/jmor.1052240308
  arxiv: null
  title: Comparative and functional myology of the prehensile tail in New World monkeys
  year: 1995
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: merged
restricted: false
notes: 'New quantity for the library: the 4x (Alouatta) and 5x (Ateles) ventral-to-dorsal
  caudal muscle mass in the caudal region, and the 1:1 balance in the cranial region,
  both stated in the full text and absent from every batch-01 card. Overlaps blk_graded_prehensile_tail_vertebral_chain
  and blk_constant_rate_caudal_segment_taper (taper by link and joint size) and blk_uniform_caudal_extensor_and_flexor_mass,
  and it partly contradicts that last one, so the curator should resolve the apparent
  conflict: ''uniform along the tail'' is the proximal-distal distribution of one
  belt, ''ventral dominance distally'' is the dorsal-ventral ratio between belts -
  two axes of the same graded-routing rule, not two designs. Cebus is intermediate
  on both, which is the argument for one template that spans both settings. Overlaps
  bricks route, taper, vertebra, return_strip. The ratio''s ultimate source (Grand
  1977) is a secondary citation inside the paper I read, so it is not listed in references
  and should be checked before promotion. bio_scale_mm [320, 838] is table 1''s reported
  tail lengths; no millimetre dimension exists for a segment. No print evidence; actuation
  keeps passive because a ventrally biased chain opens passively only with a dorsal
  route or pre-curl.'
provenance:
  query: Comparative and functional myology of the prehensile tail in New World monkeys
  seed: h02
  source: human
  worker: h02
  batch: 2
---

# Ventral-biased caudal muscle gradient

Organism: Ateles paniscus and A. geoffroyi, Alouatta seniculus and A. palliata, Lagothrix lagotricha (atelines), Cebus apella (intermediate).

Structure. Along the cranial region of the tail the dorsal belt (extensor caudae medialis and lateralis, abductor caudae medialis and lateralis) roughly equals the ventral belt (flexor caudae brevis and longus plus the first intertransversarii segments) in mass; along the caudal region the ventral side dominates, at 4 times the dorsal mass in Alouatta and 5 times in Ateles. Ateles adds the extreme proximal case, a bulkier abductor caudae medialis inserting by tendon on caudal vertebrae 2-4 and wider transverse processes at the tail base.

Function. The proximal tail is a steerable strut that must flex, extend and abduce symmetrically to place the tail on a branch and to counter lateral excursions of the centre of gravity during arm-swinging, while the distal tail only has to close into a hook and hold the animal's weight. It is also why the ventral tip keeps its friction contact whatever the body does above it.

Mechanism. Biasing actuator area to one face of a chain biases the direction it curls, so the distal links close ventrally on almost any pull and a deliberate dorsal route is needed to open them. Grading that bias along the chain gives two different bricks in one part: a balanced base that stiffens by antagonist co-contraction and carries bending moment, and a ventrally dominant tip that converts tendon pull into wrap closure and holds it. A printed version buys the 4-5 ratio in the number or diameter of distal ventral routes and in a shorter distal link pitch, not in extra actuators.

Scale: organism 320 to 838 mm; proposed brick 60 to 150 mm.

References:
- Comparative and functional myology of the prehensile tail in New World monkeys (1995), doi:10.1002/jmor.1052240308

Notes. New quantity for the library: the 4x (Alouatta) and 5x (Ateles) ventral-to-dorsal caudal muscle mass in the caudal region, and the 1:1 balance in the cranial region, both stated in the full text and absent from every batch-01 card. Overlaps blk_graded_prehensile_tail_vertebral_chain and blk_constant_rate_caudal_segment_taper (taper by link and joint size) and blk_uniform_caudal_extensor_and_flexor_mass, and it partly contradicts that last one, so the curator should resolve the apparent conflict: 'uniform along the tail' is the proximal-distal distribution of one belt, 'ventral dominance distally' is the dorsal-ventral ratio between belts - two axes of the same graded-routing rule, not two designs. Cebus is intermediate on both, which is the argument for one template that spans both settings. Overlaps bricks route, taper, vertebra, return_strip. The ratio's ultimate source (Grand 1977) is a secondary citation inside the paper I read, so it is not listed in references and should be checked before promotion. bio_scale_mm [320, 838] is table 1's reported tail lengths; no millimetre dimension exists for a segment. No print evidence; actuation keeps passive because a ventrally biased chain opens passively only with a dorsal route or pre-curl.
