---
id: blk_sundew_snap_tentacle_catapult_array
name: Sundew snap-tentacle catapult array
organism: 'Drosera section Bryastrum (pygmy sundews: D. pygmaea, D. occidentalis,
  D. microscapa); D. glanduligera (section Coelophylla) as the one-shot case'
structure: A stemless rosette with trapping leaves 0.8-2 mm across whose margin carries
  12-18 protruding, mucus-free snap-tentacles; each is a slender stalk with a sensitive
  head under 0.1 mm sitting on a hinge zone of motor tissue, and the leaf centre carries
  separate glue tentacles that do not move.
function: 'Catches crawling micro-arthropods such as springtails and mites: a touched
  tentacle bends through 180 degrees in a fraction of a second, lifting prey off the
  ground like a trip line and carrying it from the periphery onto the sticky leaf
  centre. Several tentacles fire at once when the leaf is touched all over, and the
  authors note that submerged, simultaneously triggered tentacles would form a grid-cage
  able to take prey underwater without mucilage - the proposed evolutionary step toward
  an aquatic snap trap.'
mechanism: A receptor potential in the head triggers a cascade of action potentials
  that hydraulically bends the hinge zone below it; the fastest travel is the first
  45 degrees, and a single mechanical touch usually stops the bend at 45-70 degrees,
  so repeated stimulation, or salty and amine chemical stimulation, is needed to complete
  180 degrees. In D. glanduligera the hinge cells burst under compression during the
  movement, giving a one-shot catapult with 400 ms response and a 75 ms fling; the
  pygmy tentacles re-extend within about a day and fire repeatedly, i.e. reusable
  hydraulic flippers rather than breakable springs, and the lamina stays immobile
  throughout.
bio_scale_mm:
- 0.8
- 2.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- tendon
- passive
parameters:
- name: rosette pad diameter
  min: 30
  max: 70
  unit: mm
  note: printed fingertip disc carrying the array; biological trapping leaf is 0.8-2
    mm
- name: tentacles (bristles) per leaf
  min: 12
  max: 18
  unit: count
  note: biological count per D. glanduligera leaf; all pygmy species in the study
    carry a marginal ring of them
- name: bristle stem length
  min: 5
  max: 15
  unit: mm
  note: printed; the tentacles protrude visibly from a 1 mm leaf but no length is
    given in the text
- name: bristle head diameter
  min: 1
  max: 3
  unit: mm
  note: printed; biological head is under 0.1 mm, so it cannot be scaled one-to-one
    on an FDM printer
- name: flip angle per bristle
  min: 45
  max: 180
  unit: deg
  note: 'biological stages: 45-70 deg for a single touch, 120-140 deg for the fast
    species, 180 deg when stimulation continues'
- name: flip time
  min: 75
  max: 3000
  unit: ms
  note: 'biological: 75 ms measured for D. glanduligera by high-speed camera, 3 s
    to over 30 s for the larger pygmies'
- name: latency to first motion
  min: 400
  max: 12000
  unit: ms
  note: 'biological: 400 ms after one touch in D. glanduligera, 1-2 s for the three
    smallest pygmies fed fish food, 3-12 s for larger species'
- name: hinge-zone wall thickness
  min: 0.8
  max: 2
  unit: mm
  note: printed; the plant concentrates the bending in a small hinge band under the
    head - make it the only thin section of the bristle root
references:
- doi: 10.55360/cpn444.sh284
  arxiv: null
  title: Several pygmy Sundew species possess catapult-flypaper traps with repetitive
    function, indicating a possible evolutionary change into aquatic snap traps similar
    to Aldrovanda
  year: 2015
  resolved: true
- doi: 10.3732/ajb.89.9.1503
  arxiv: null
  title: Molecular evidence for the common origin of snap-traps among carnivorous
    plants
  year: 2002
  resolved: true
- doi: 10.1111/j.1469-8137.2009.02935.x
  arxiv: null
  title: 'Evolving Darwin''s ''most wonderful'' plant: ecological steps to a snap-trap'
  year: 2009
  resolved: true
tags:
- brush
- capture
- clean
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: sits in the pad_bristle family (blk_tapered_rooted_hair_bristle_array,
  blk_angled_bristle_array_anisotropic, blk_follicle_potted_sensing_bristle, blk_bristle_layout_switches_translation_to,
  blk_dense_bristle_field_transmitting_sustained_shear) but those are passive combs
  relying on inclination and friction anisotropy; here each bristle flips under its
  own actuation, so the array moves captured material inward across the surface instead
  of just resisting one direction of sliding - the sweep-a-corner / gather-swarf behaviour
  the gripper brief asks for. Flagging explicitly: this is a bristle mechanism with
  NO FDM evidence in this seed, so it cannot on its own satisfy the batch requirement
  that the printed-bristle class carry FDM proof; it should merge with an evidenced
  bristle brick before promotion. Speed does not scale: 75 ms came from millimetre
  hydraulics, so expect 0.2-1 s per bristle at 10 mm and treat the brick as a directional
  sweep and anti-escape comb, not a catapult. The paper''s own two speculative points
  are kept as doubts, not design drivers: electrostatic attraction is invoked to explain
  prey sticking to mucus-free heads and to explain fish food leaping onto them, with
  the authors themselves noting no publication supports it for pygmy Drosera; and
  the underwater grid-cage is a hypothesis, not an observation. Full text of the CPN
  article read; the D. glanduligera 75 ms figure is reported there from the authors''
  2012 high-speed work with Freiburg''s Plant Biomechanics Group, which is not itself
  one of this seed''s hits, so only Hartmeyer is cited as its source here. The two
  2002/2009 references are carried because their abstracts place the snap-tentacle
  as the evolutionary intermediate between a flypaper tentacle and a snap-trap lobe,
  which is the justification for putting bristles and lobes in the same family of
  bricks.'
provenance:
  query: Aldrovanda snap trap
  seed: b016
  source: openalex
  worker: b016
  batch: 3
---

# Sundew snap-tentacle catapult array

Organism: Drosera section Bryastrum (pygmy sundews: D. pygmaea, D. occidentalis, D. microscapa); D. glanduligera (section Coelophylla) as the one-shot case.

Structure. A stemless rosette with trapping leaves 0.8-2 mm across whose margin carries 12-18 protruding, mucus-free snap-tentacles; each is a slender stalk with a sensitive head under 0.1 mm sitting on a hinge zone of motor tissue, and the leaf centre carries separate glue tentacles that do not move.

Function. Catches crawling micro-arthropods such as springtails and mites: a touched tentacle bends through 180 degrees in a fraction of a second, lifting prey off the ground like a trip line and carrying it from the periphery onto the sticky leaf centre. Several tentacles fire at once when the leaf is touched all over, and the authors note that submerged, simultaneously triggered tentacles would form a grid-cage able to take prey underwater without mucilage - the proposed evolutionary step toward an aquatic snap trap.

Mechanism. A receptor potential in the head triggers a cascade of action potentials that hydraulically bends the hinge zone below it; the fastest travel is the first 45 degrees, and a single mechanical touch usually stops the bend at 45-70 degrees, so repeated stimulation, or salty and amine chemical stimulation, is needed to complete 180 degrees. In D. glanduligera the hinge cells burst under compression during the movement, giving a one-shot catapult with 400 ms response and a 75 ms fling; the pygmy tentacles re-extend within about a day and fire repeatedly, i.e. reusable hydraulic flippers rather than breakable springs, and the lamina stays immobile throughout.

Scale: organism 0.8 to 2 mm; proposed brick 30 to 70 mm.

References:
- Several pygmy Sundew species possess catapult-flypaper traps with repetitive function, indicating a possible evolutionary change into aquatic snap traps similar to Aldrovanda (2015), doi:10.55360/cpn444.sh284
- Molecular evidence for the common origin of snap-traps among carnivorous plants (2002), doi:10.3732/ajb.89.9.1503
- Evolving Darwin's 'most wonderful' plant: ecological steps to a snap-trap (2009), doi:10.1111/j.1469-8137.2009.02935.x

Notes. Overlap: sits in the pad_bristle family (blk_tapered_rooted_hair_bristle_array, blk_angled_bristle_array_anisotropic, blk_follicle_potted_sensing_bristle, blk_bristle_layout_switches_translation_to, blk_dense_bristle_field_transmitting_sustained_shear) but those are passive combs relying on inclination and friction anisotropy; here each bristle flips under its own actuation, so the array moves captured material inward across the surface instead of just resisting one direction of sliding - the sweep-a-corner / gather-swarf behaviour the gripper brief asks for. Flagging explicitly: this is a bristle mechanism with NO FDM evidence in this seed, so it cannot on its own satisfy the batch requirement that the printed-bristle class carry FDM proof; it should merge with an evidenced bristle brick before promotion. Speed does not scale: 75 ms came from millimetre hydraulics, so expect 0.2-1 s per bristle at 10 mm and treat the brick as a directional sweep and anti-escape comb, not a catapult. The paper's own two speculative points are kept as doubts, not design drivers: electrostatic attraction is invoked to explain prey sticking to mucus-free heads and to explain fish food leaping onto them, with the authors themselves noting no publication supports it for pygmy Drosera; and the underwater grid-cage is a hypothesis, not an observation. Full text of the CPN article read; the D. glanduligera 75 ms figure is reported there from the authors' 2012 high-speed work with Freiburg's Plant Biomechanics Group, which is not itself one of this seed's hits, so only Hartmeyer is cited as its source here. The two 2002/2009 references are carried because their abstracts place the snap-tentacle as the evolutionary intermediate between a flypaper tentacle and a snap-trap lobe, which is the justification for putting bristles and lobes in the same family of bricks.
