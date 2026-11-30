---
id: blk_elephant_predigit_cartilaginous_pad
name: Elephant predigit cartilaginous pad strut
organism: Elephantidae (Loxodonta africana, Elephas maximus)
structure: A massive cartilaginous rod, the prepollex of the forefoot and the prehallux
  of the hindfoot, lies in the footpad on the side away from the digits. It is an
  expanded sesamoid that articulates with the carpal or tarsal bones and reaches distally
  into the fat cushion, and none of these rays touches the ground directly.
function: 'It works as a false digit: it props the heel of the large cushion off the
  ground and lets the animal stand tip-toed, and Hutchinson et al. show it loads functionally
  like a real digit. It prevents the cushion from being squeezed flat under several
  tonnes.'
mechanism: The rod is a compliant beam anchored to the skeleton at one end and buried
  in the pad, so it carries cushion load in compression and bending instead of letting
  soft tissue extrude sideways. Its patchy ossification of a cartilaginous precursor
  keeps it viscoelastic, which is tougher than bone under repeated high load. The
  surrounding fibrous compartments pull on it in tension, so strut compression and
  membrane tension share one load path.
bio_scale_mm:
- 100.0
- 200.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: rod cross-sectional area scaling exponent vs body mass
  min: 0.73
  max: 0.82
  unit: exponent
  note: 'above isometry, manus and pes predigits respectively (Miller 2007): the support
    member must grow faster than the pad it props'
- name: rod length as share of pad span
  min: 0.4
  max: 0.8
  unit: fraction
  note: proposed; rod reaches distally into the cushion but not to the ground
- name: rod section width
  min: 5
  max: 16
  unit: mm
  note: proposed for a 50-110 mm brick
- name: rod height above the contact face
  min: 3
  max: 12
  unit: mm
  note: 'keep the strut buried: no ray touches the ground (Weissengruber 2006)'
- name: stiff core fraction along the rod
  min: 0
  max: 0.5
  unit: fraction
  note: 'print analogue of patchy ossification: a graded PETG core inside TPU, stiffer
    toward the anchored end'
- name: articulation angle to the mounting block
  min: 0
  max: 45
  unit: deg
  note: osteological correlates of predigit-carpal/tarsal articulation (Hutchinson
    2011); no angle reported
references:
- doi: 10.1126/science.1211437
  arxiv: null
  title: 'From Flat Foot to Fat Foot: Structure, Ontogeny, Function, and Evolution
    of Elephant “Sixth Toes”'
  year: 2011
  resolved: true
- doi: 10.1098/rsif.2007.1220
  arxiv: null
  title: Ontogenetic scaling of foot musculoskeletal anatomy in elephants
  year: 2007
  resolved: true
- doi: 10.1111/j.1469-7580.2006.00648.x
  arxiv: null
  title: The structure of the cushions in the feet of African elephants (Loxodonta
    africana)
  year: 2006
  resolved: true
- doi: 10.1371/journal.pone.0155223
  arxiv: null
  title: Housing and Demographic Risk Factors Impacting Foot and Musculoskeletal Health
    in African Elephants [Loxodonta africana] and Asian Elephants [Elephas maximus]
    in North American Zoos
  year: 2016
  resolved: true
tags:
- stiffen
- conform
- grasp
confidence: 0.72
status: parked
restricted: false
notes: 'The most directly printable idea in the seed: a stiff rib or rod overmoulded
  inside a soft pad, anchored at one end to the mounting block. Overlap: blk_hyoid_stiff_core_compliant_shell_rod
  (stiff core in a compliant shell, but a whole rod element rather than a pad-internal
  strut), blk_origami_endoskeleton_backed_conforming_pad (endoskeleton-backed pad,
  no load-anchored rod), blk_vertebrate_joint_cartilage_layering (cartilage, not a
  supporting ray), and blk_heel_pad_compartmented_lattice, which has no internal strut
  at all. Added value: the support member''s cross-sectional area grows super-linearly
  with body mass (Miller 2007), and a partly ossified (graded) member beats a fully
  rigid one for cyclic load (Hutchinson 2011). Miller 2016 states the same rod plainly:
  a cartilaginous rod extends caudally to support the large heel cushion. bio_scale_mm
  is inferred from foot size; the sources give no length or diameter. No printed version
  in any hit, so evidence lists are empty and the high confidence rests on printability
  of the geometry, not on a built precedent.'
provenance:
  query: elephant foot pad structure
  seed: z004
  source: openalex
  worker: z004
  batch: 2
---

# Elephant predigit cartilaginous pad strut

Organism: Elephantidae (Loxodonta africana, Elephas maximus).

Structure. A massive cartilaginous rod, the prepollex of the forefoot and the prehallux of the hindfoot, lies in the footpad on the side away from the digits. It is an expanded sesamoid that articulates with the carpal or tarsal bones and reaches distally into the fat cushion, and none of these rays touches the ground directly.

Function. It works as a false digit: it props the heel of the large cushion off the ground and lets the animal stand tip-toed, and Hutchinson et al. show it loads functionally like a real digit. It prevents the cushion from being squeezed flat under several tonnes.

Mechanism. The rod is a compliant beam anchored to the skeleton at one end and buried in the pad, so it carries cushion load in compression and bending instead of letting soft tissue extrude sideways. Its patchy ossification of a cartilaginous precursor keeps it viscoelastic, which is tougher than bone under repeated high load. The surrounding fibrous compartments pull on it in tension, so strut compression and membrane tension share one load path.

Scale: organism 100 to 200 mm; proposed brick 50 to 110 mm.

References:
- From Flat Foot to Fat Foot: Structure, Ontogeny, Function, and Evolution of Elephant “Sixth Toes” (2011), doi:10.1126/science.1211437
- Ontogenetic scaling of foot musculoskeletal anatomy in elephants (2007), doi:10.1098/rsif.2007.1220
- The structure of the cushions in the feet of African elephants (Loxodonta africana) (2006), doi:10.1111/j.1469-7580.2006.00648.x
- Housing and Demographic Risk Factors Impacting Foot and Musculoskeletal Health in African Elephants [Loxodonta africana] and Asian Elephants [Elephas maximus] in North American Zoos (2016), doi:10.1371/journal.pone.0155223

Notes. The most directly printable idea in the seed: a stiff rib or rod overmoulded inside a soft pad, anchored at one end to the mounting block. Overlap: blk_hyoid_stiff_core_compliant_shell_rod (stiff core in a compliant shell, but a whole rod element rather than a pad-internal strut), blk_origami_endoskeleton_backed_conforming_pad (endoskeleton-backed pad, no load-anchored rod), blk_vertebrate_joint_cartilage_layering (cartilage, not a supporting ray), and blk_heel_pad_compartmented_lattice, which has no internal strut at all. Added value: the support member's cross-sectional area grows super-linearly with body mass (Miller 2007), and a partly ossified (graded) member beats a fully rigid one for cyclic load (Hutchinson 2011). Miller 2016 states the same rod plainly: a cartilaginous rod extends caudally to support the large heel cushion. bio_scale_mm is inferred from foot size; the sources give no length or diameter. No printed version in any hit, so evidence lists are empty and the high confidence rests on printability of the geometry, not on a built precedent.
