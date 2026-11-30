---
id: blk_allometric_caudal_bending_strength
name: Allometric caudal bending-strength gradient
organism: Cebus albifrons and Cebus apella (white-fronted and brown capuchins), infant
  to adult series
structure: 'Caudal centra whose midshaft cross-section is stouter relative to body
  size in infants and juveniles than in adults: bending strength measured as polar
  section modulus at midshaft scales to body mass with negative allometry, while craniocaudal
  length scales with positive allometry.'
function: Young capuchins use the prehensile tail in a greater number and greater
  variety of positional behaviours than adults, so the tail has to carry suspension
  loads while the animal is still small and growing. The skeleton gives them a large
  bending-strength reserve exactly through the ages when tail use peaks.
mechanism: 'Bending strength of a tube-like link is set by its polar section modulus,
  that is by how much material sits far from the neutral axis, while link length only
  buys reach and joint count. Because strength grows more slowly than mass and length
  grows faster, a chain loses reserve first at its most-loaded proximal link, so grading
  belongs in the midshaft section - outer diameter and wall - and not in the joint.
  For a printed link the same lever is wall placement: thicken the wall and widen
  the midshaft at the base of the wrap, thin the wall before shortening the link,
  and a slender distal tip still carries its pull-out load.'
bio_scale_mm:
- 6.0
- 25.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: midshaft_outer_diameter_mm
  min: 8.0
  max: 26.0
  unit: mm
  note: the section-modulus lever, proximal to distal; my proposal, the source reports
    the scaling law and not the diameters
- name: wall_thickness_mm
  min: 1.2
  max: 4.0
  unit: mm
  note: printed analogue of a stouter centrum; grade up toward the loaded base
- name: segment_length_mm
  min: 10.0
  max: 45.0
  unit: mm
  note: craniocaudal length of one link; grows with size in the source's positive
    allometry
- name: slenderness_length_to_diameter
  min: 1.2
  max: 3.5
  unit: null
  note: 'the trade-off the allometry exposes: reach against bending reserve'
- name: proximal_to_distal_section_modulus_ratio
  min: 1.5
  max: 4.0
  unit: null
  note: proposed grading for a 3-6 link wrap finger; not reported by the source
- name: core_infill_percent
  min: 20.0
  max: 90.0
  unit: '%'
  note: cheap FDM way to move material outward to the wall; a per-segment setting
- name: strength_allometry_exponent
  min: null
  max: null
  unit: null
  note: polar section modulus vs body mass scales with negative allometry, length
    with positive allometry; the exponent values are in the paper's tables, not the
    abstract, and the full text was not available to this seed
- name: load_fraction_carried
  min: 0.3
  max: 1.0
  unit: null
  note: share of the effector and tool load one link must rate for; 1.0 matches a
    tail that sustains the animal's entire mass
references:
- doi: 10.1002/ajpa.21617
  arxiv: null
  title: Tail growth tracks the ontogeny of prehensile tail use in capuchin monkeys
    (Cebus albifrons and C. apella)
  year: 2011
  resolved: true
- doi: 10.1002/9781119179313.wbprim0456
  arxiv: null
  title: Prehensile Tail
  year: 2017
  resolved: true
- doi: 10.1002/jmor.1052240308
  arxiv: null
  title: Comparative and functional myology of the prehensile tail in new world monkeys
  year: 1995
  resolved: true
tags:
- grasp
- wrap
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: a sizing rule rather than a new joint, so it supports existing bricks
  taper and vertebra, and it overlaps blk_caudal_transverse_process_lever_tuning (s001,
  which already proposes grading wall_thickness 1.2-3.2 mm) and blk_graded_prehensile_tail_vertebral_chain
  (s005, taper by link length and joint size). The new content over those is a measured
  scaling law: strength as polar section modulus at midshaft scales with negative
  allometry to body mass while length scales with positive allometry, which says the
  reserve should be bought with midshaft material graded by load path, not by joint
  geometry. Lemelin''s more uniform muscle mass along the tail is cited here only
  for the matching rule that actuator mass should not all stack at the base; its tendon-routing
  mechanism is already carded by s005 and I did not repeat it. bio_scale_mm [6, 25]
  is MY estimate for one capuchin caudal vertebra and its midshaft; no millimetre
  value or exponent appears in the abstract and no text_file was provided for this
  seed, so the curator must pull the numbers from the paper before promotion. print_scale_mm
  [60, 150] is a 3-6 link graded finger at the brick cap, 10-45 mm per link. No print
  evidence: nothing in this seed was printed by anyone.'
provenance:
  query: Comparative and functional myology of the prehensile tail in New World monkeys
  seed: h02
  source: crossref
  worker: h02
  batch: 1
---

# Allometric caudal bending-strength gradient

Organism: Cebus albifrons and Cebus apella (white-fronted and brown capuchins), infant to adult series.

Structure. Caudal centra whose midshaft cross-section is stouter relative to body size in infants and juveniles than in adults: bending strength measured as polar section modulus at midshaft scales to body mass with negative allometry, while craniocaudal length scales with positive allometry.

Function. Young capuchins use the prehensile tail in a greater number and greater variety of positional behaviours than adults, so the tail has to carry suspension loads while the animal is still small and growing. The skeleton gives them a large bending-strength reserve exactly through the ages when tail use peaks.

Mechanism. Bending strength of a tube-like link is set by its polar section modulus, that is by how much material sits far from the neutral axis, while link length only buys reach and joint count. Because strength grows more slowly than mass and length grows faster, a chain loses reserve first at its most-loaded proximal link, so grading belongs in the midshaft section - outer diameter and wall - and not in the joint. For a printed link the same lever is wall placement: thicken the wall and widen the midshaft at the base of the wrap, thin the wall before shortening the link, and a slender distal tip still carries its pull-out load.

Scale: organism 6 to 25 mm; proposed brick 60 to 150 mm.

References:
- Tail growth tracks the ontogeny of prehensile tail use in capuchin monkeys (Cebus albifrons and C. apella) (2011), doi:10.1002/ajpa.21617
- Prehensile Tail (2017), doi:10.1002/9781119179313.wbprim0456
- Comparative and functional myology of the prehensile tail in new world monkeys (1995), doi:10.1002/jmor.1052240308

Notes. OVERLAP: a sizing rule rather than a new joint, so it supports existing bricks taper and vertebra, and it overlaps blk_caudal_transverse_process_lever_tuning (s001, which already proposes grading wall_thickness 1.2-3.2 mm) and blk_graded_prehensile_tail_vertebral_chain (s005, taper by link length and joint size). The new content over those is a measured scaling law: strength as polar section modulus at midshaft scales with negative allometry to body mass while length scales with positive allometry, which says the reserve should be bought with midshaft material graded by load path, not by joint geometry. Lemelin's more uniform muscle mass along the tail is cited here only for the matching rule that actuator mass should not all stack at the base; its tendon-routing mechanism is already carded by s005 and I did not repeat it. bio_scale_mm [6, 25] is MY estimate for one capuchin caudal vertebra and its midshaft; no millimetre value or exponent appears in the abstract and no text_file was provided for this seed, so the curator must pull the numbers from the paper before promotion. print_scale_mm [60, 150] is a 3-6 link graded finger at the brick cap, 10-45 mm per link. No print evidence: nothing in this seed was printed by anyone.
