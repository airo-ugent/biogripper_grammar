---
id: blk_graded_prehensile_tail_vertebral_chain
name: Graded prehensile-tail vertebral chain
organism: Prehensile-tailed New World monkeys (Atelidae and Cebus/Sapajus)
structure: A long chain of vertebral segments that become shorter toward the tip while
  their joints become relatively larger and more convex, with expanded bony attachment
  flanges. The result is a tapering, finely jointed distal tip on a stouter proximal
  chain.
function: It is the skeletal core of a tail that can support body weight from one
  coil and still place the grip pad precisely on a branch. Bending is concentrated
  near the tip, so the proximal chain stays stiff and load-bearing.
mechanism: Each joint is a pair of overlapping convex articular surfaces that guide
  one another and resist being pulled apart, so conformity and load path are preserved
  as the joint rotates under tension. Because distal segments are shorter, the same
  tendon excursion closes a larger angle per unit length near the tip, so a small
  pull tightens the coil around a thin substrate. Large muscle flanges let each individual
  joint be bent hard without a weak point along the chain.
bio_scale_mm:
- 3.0
- 40.0
print_scale_mm:
- 10.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: segment_length_mm
  min: 10
  max: 45
  unit: mm
  note: length of one printed link
- name: taper_ratio
  min: 0.35
  max: 1.0
  unit: null
  note: distal:proximal segment length; the source states distal vertebrae are shorter
    but gives no ratio
- name: segments_per_brick
  min: 2
  max: 6
  unit: null
  note: proposed; chain pitch for a 5-150 mm print
- name: joint_face_radius_mm
  min: 2
  max: 12
  unit: mm
  note: stand-in for the 'larger and more convex articular surfaces' of the source;
    unquantified
- name: joint_overlap_mm
  min: 1
  max: 5
  unit: mm
  note: how far the convex faces ride over each other to resist distraction; proposed
- name: max_joint_rotation_deg
  min: 10
  max: 50
  unit: deg
  note: proposed; set by overlap depth and stop geometry
- name: chain_outer_diameter_mm
  min: 6
  max: 26
  unit: mm
  note: proximal to distal; keeps the brick inside a fingertip envelope
- name: wall_mm
  min: 1.2
  max: 3.0
  unit: mm
  note: proposed; PETG link with TPU hinge, or all-TPU printed in place
references:
- doi: 10.5206/wurjhns.2017-18.4
  arxiv: null
  title: 'Evolutionary GEM: The Evolution of the Primate Prehensile Tail'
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
- lock
confidence: 0.65
status: verified
restricted: false
notes: 'Overlaps vertebra (brittle-star ossicle) and taper (seahorse/brittle-star/SpiRobs
  taper); the new content is the joint style, a pair of overlapping convex articulating
  faces that carry tension without a boss-and-recess (that is intervertebral / brittle-star
  lock) or a plate ring. Also a candidate variant for jamming_string, since the same
  taper can be jammed by a central tendon. Adds a graded-taper rule (shorter distal
  links, more joints, bigger stops) that our existing tapers state only as a diameter
  taper. Everything here comes from abstract-level prose: ''shorter distal vertebrae'',
  ''greater number of zygapophyseal joints'', ''larger and more convex articular surfaces''.
  No counts, angles or dimensions, so all parameter values are proposals and the curator
  should pull numbers from the full text before promotion. No printing evidence for
  a vertebrate-vertebra chain brick.'
provenance:
  query: chameleon tail prehensile coiling
  seed: s005
  source: crossref
  worker: s005
  batch: 1
---

# Graded prehensile-tail vertebral chain

Organism: Prehensile-tailed New World monkeys (Atelidae and Cebus/Sapajus).

Structure. A long chain of vertebral segments that become shorter toward the tip while their joints become relatively larger and more convex, with expanded bony attachment flanges. The result is a tapering, finely jointed distal tip on a stouter proximal chain.

Function. It is the skeletal core of a tail that can support body weight from one coil and still place the grip pad precisely on a branch. Bending is concentrated near the tip, so the proximal chain stays stiff and load-bearing.

Mechanism. Each joint is a pair of overlapping convex articular surfaces that guide one another and resist being pulled apart, so conformity and load path are preserved as the joint rotates under tension. Because distal segments are shorter, the same tendon excursion closes a larger angle per unit length near the tip, so a small pull tightens the coil around a thin substrate. Large muscle flanges let each individual joint be bent hard without a weak point along the chain.

Scale: organism 3 to 40 mm; proposed brick 10 to 45 mm.

References:
- Evolutionary GEM: The Evolution of the Primate Prehensile Tail (2017), doi:10.5206/wurjhns.2017-18.4
- Comparative and functional myology of the prehensile tail in new world monkeys (1995), doi:10.1002/jmor.1052240308

Notes. Overlaps vertebra (brittle-star ossicle) and taper (seahorse/brittle-star/SpiRobs taper); the new content is the joint style, a pair of overlapping convex articulating faces that carry tension without a boss-and-recess (that is intervertebral / brittle-star lock) or a plate ring. Also a candidate variant for jamming_string, since the same taper can be jammed by a central tendon. Adds a graded-taper rule (shorter distal links, more joints, bigger stops) that our existing tapers state only as a diameter taper. Everything here comes from abstract-level prose: 'shorter distal vertebrae', 'greater number of zygapophyseal joints', 'larger and more convex articular surfaces'. No counts, angles or dimensions, so all parameter values are proposals and the curator should pull numbers from the full text before promotion. No printing evidence for a vertebrate-vertebra chain brick.
