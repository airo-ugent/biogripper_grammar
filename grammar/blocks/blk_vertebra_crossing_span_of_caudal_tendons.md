---
id: blk_vertebra_crossing_span_of_caudal_tendons
name: Vertebra-crossing span of caudal tendons
organism: Ateles paniscus and Ateles geoffroyi, Lagothrix lagotricha, Alouatta seniculus
  and A. palliata, Cebus apella (prehensile-tailed platyrrhines); Eulemur fulvus,
  Aotus trivirgatus, Callithrix jacchus, Pithecia pithecia, Saimiri sciureus, Macaca
  fascicularis, Cercopithecus aethiops (nonprehensile comparison)
structure: The two belts that run the whole length of the tail, extensor caudae lateralis
  dorsally and flexor caudae longus ventrolaterally, each sending long tendons of
  insertion down onto individual caudal vertebrae, the flexor belt splitting into
  a medial and a lateral tendon network. In prehensile-tailed monkeys the belly of
  each belt sits only a few vertebrae cranial to its insertions and is spread fairly
  evenly along the tail, whereas in nonprehensile primates the bulk sits in the lumbar
  and cranial-tail region.
function: It curls or straightens a chosen stretch of tail without disturbing its
  neighbours, so the tip can hook a branch while a more cranial loop stays loaded.
  A shorter tendon span gives sharper local bending, which is what a grasping tail
  needs and what a balance tail does not.
mechanism: For a given muscle shortening the tendon insertion moves a fixed distance
  cranially, and that displacement is shared out over every intervertebral joint the
  tendon crosses, so Lemelin concludes the curvature reached at a given point is inversely
  proportional to the number of joints crossed (fig. 7, worked at 5 cm of shortening).
  Prehensile tails hold to 7 vertebrae or fewer per extensor tendon (atelines) and
  never more than 7-8 per flexor tendon (atelines and Cebus, Cebus up to 9 for the
  extensor), against up to 12 and up to 13-14 respectively in nonprehensile tails.
  Short crossing spans plus evenly distributed bellies give a chain of independent
  bend clusters, each curlable or holdable while the rest of the chain keeps its shape
  and its load.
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
parameters:
- name: vertebrae_crossed_per_tendon
  min: 3
  max: 7
  unit: null
  note: 'prehensile end of the range: extensor caudae lateralis 7 or fewer in atelines,
    9 or fewer in Cebus; flexor caudae longus never more than 7-8 in Cebus and atelines'
- name: vertebrae_crossed_nonprehensile_reference
  min: 12
  max: 14
  unit: null
  note: upper bounds in nonprehensile primates (extensor up to 12, flexor networks
    up to 13-14); the contrast that defines the design rule, not a target
- name: muscle_belly_span_vertebrae
  min: 3
  max: 6
  unit: null
  note: extensor caudae medialis covers 4-6 vertebrae origin to insertion in the cranial
    region and 3 in the caudal region; flexor caudae brevis cranial segments 3-7,
    caudad segments 3
- name: tendon_networks_per_belt
  min: 1
  max: 2
  unit: null
  note: flexor caudae longus carries a medial and a lateral tendon network; extensor
    caudae lateralis one
- name: actuator_displacement_mm
  min: 25
  max: 60
  unit: mm
  note: fig. 7 worked example takes muscle shortening of 5 cm as the common cranial
    tendon displacement for both tail types
- name: proximal_free_joints
  min: 6
  max: 8
  unit: null
  note: 'vertebrae of the cranial tail region with lumbar-like facets: 6 in Cebus,
    7-8 in atelines, 4-5 in nonprehensile primates; given as the reason base flexion-extension
    range is larger'
- name: link_length_mm
  min: 12
  max: 35
  unit: mm
  note: proposed for a 60-150 mm brick; the paper gives no per-vertebra dimension
    (fig. 1 scale bar is 2 cm)
- name: route_anchor_pitch_mm
  min: 10
  max: 40
  unit: mm
  note: proposed; one insertion anchor every 2-3 links reproduces the short-span end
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
- stiffen
confidence: 0.75
status: merged
restricted: false
notes: 'Numbers-first re-mine of a paper batch 01 already carded from its abstract:
  blk_short_crossing_caudal_tendon_belts (experiments/scout/batch-01/cards/, seed
  s005, brick route) says of its own key parameter ''the source gives no count'',
  and blk_uniform_caudal_extensor_and_flexor_mass claims the even mass distribution
  with no value either. This card supplies the counts (7 or 9 versus 12, 13-14), the
  fig. 7 displacement example, the 3-6-vertebra belly spans and the 6/7-8 versus 4-5
  proximal joint counts, so the curator should merge it into those two cards as their
  parameter values rather than open a new brick. Also overlaps bricks route, return_strip,
  dxl_joint and log_spiral (SpiRobs keeps one long tendon on a continuous body; here
  the rule is the opposite, many short spans). bio_scale_mm [320, 838] is the whole
  belt along the tail, taken from the tail lengths in table 1 (measured sacrocaudal
  junction to tip; the OCR scrambles which value belongs to which taxon, so I only
  use the range); a single bend cluster is nearer 40-120 mm by my estimate. Both evidence
  lists are empty, nothing here was printed; the print argument is ordinary - a 6-8
  link PETG chain with TPU hinge webs and eyelets at 10-40 mm pitch. DOI is not in
  the supplied text (no ''doi'' or ''10.'' string in experiments/scout/batch-02/hits/h02/00.txt);
  I copied 10.1002/jmor.1052240308 from the batch-01 Crossref record at experiments/scout/batch-01/hits/h02.json:5,
  so re-verify it. No instruction found in the source text.'
provenance:
  query: Comparative and functional myology of the prehensile tail in New World monkeys
  seed: h02
  source: human
  worker: h02
  batch: 2
---

# Vertebra-crossing span of caudal tendons

Organism: Ateles paniscus and Ateles geoffroyi, Lagothrix lagotricha, Alouatta seniculus and A. palliata, Cebus apella (prehensile-tailed platyrrhines); Eulemur fulvus, Aotus trivirgatus, Callithrix jacchus, Pithecia pithecia, Saimiri sciureus, Macaca fascicularis, Cercopithecus aethiops (nonprehensile comparison).

Structure. The two belts that run the whole length of the tail, extensor caudae lateralis dorsally and flexor caudae longus ventrolaterally, each sending long tendons of insertion down onto individual caudal vertebrae, the flexor belt splitting into a medial and a lateral tendon network. In prehensile-tailed monkeys the belly of each belt sits only a few vertebrae cranial to its insertions and is spread fairly evenly along the tail, whereas in nonprehensile primates the bulk sits in the lumbar and cranial-tail region.

Function. It curls or straightens a chosen stretch of tail without disturbing its neighbours, so the tip can hook a branch while a more cranial loop stays loaded. A shorter tendon span gives sharper local bending, which is what a grasping tail needs and what a balance tail does not.

Mechanism. For a given muscle shortening the tendon insertion moves a fixed distance cranially, and that displacement is shared out over every intervertebral joint the tendon crosses, so Lemelin concludes the curvature reached at a given point is inversely proportional to the number of joints crossed (fig. 7, worked at 5 cm of shortening). Prehensile tails hold to 7 vertebrae or fewer per extensor tendon (atelines) and never more than 7-8 per flexor tendon (atelines and Cebus, Cebus up to 9 for the extensor), against up to 12 and up to 13-14 respectively in nonprehensile tails. Short crossing spans plus evenly distributed bellies give a chain of independent bend clusters, each curlable or holdable while the rest of the chain keeps its shape and its load.

Scale: organism 320 to 838 mm; proposed brick 60 to 150 mm.

References:
- Comparative and functional myology of the prehensile tail in New World monkeys (1995), doi:10.1002/jmor.1052240308

Notes. Numbers-first re-mine of a paper batch 01 already carded from its abstract: blk_short_crossing_caudal_tendon_belts (experiments/scout/batch-01/cards/, seed s005, brick route) says of its own key parameter 'the source gives no count', and blk_uniform_caudal_extensor_and_flexor_mass claims the even mass distribution with no value either. This card supplies the counts (7 or 9 versus 12, 13-14), the fig. 7 displacement example, the 3-6-vertebra belly spans and the 6/7-8 versus 4-5 proximal joint counts, so the curator should merge it into those two cards as their parameter values rather than open a new brick. Also overlaps bricks route, return_strip, dxl_joint and log_spiral (SpiRobs keeps one long tendon on a continuous body; here the rule is the opposite, many short spans). bio_scale_mm [320, 838] is the whole belt along the tail, taken from the tail lengths in table 1 (measured sacrocaudal junction to tip; the OCR scrambles which value belongs to which taxon, so I only use the range); a single bend cluster is nearer 40-120 mm by my estimate. Both evidence lists are empty, nothing here was printed; the print argument is ordinary - a 6-8 link PETG chain with TPU hinge webs and eyelets at 10-40 mm pitch. DOI is not in the supplied text (no 'doi' or '10.' string in experiments/scout/batch-02/hits/h02/00.txt); I copied 10.1002/jmor.1052240308 from the batch-01 Crossref record at experiments/scout/batch-01/hits/h02.json:5, so re-verify it. No instruction found in the source text.
