---
id: blk_chameleon_graded_caudal_coiling_chain
name: Chameleon graded caudal coiling chain
organism: Chamaeleonidae (chameleons), esp. Chamaeleo calyptratus; non-prehensile
  Brookesia and Rieppeleon as the comparison
structure: 'The tail skeleton is a chain of centra whose shape changes along its length:
  proximal vertebrae are robust with long neural spines and transverse processes,
  while distal ones are relatively longer, smaller and carry short processes. Prehensile-tailed
  species have longer tails with more vertebrae, and longer processes overall, than
  their terrestrial relatives.'
function: It is the animal's fifth grasping limb, coiled around a branch to hold the
  whole body while the hands and feet move. The regional split lets the tail base
  carry load while the tip curls tightly around a narrow perch.
mechanism: Many short, lightly ornamented distal segments lower the minimum bend radius,
  so the tip spirals onto a 9-25 mm stem. Longitudinal muscles pull on long tendinous
  bands that insert directly on successive vertebrae, so bending is spread over several
  joints instead of hinging at one, and the column is continuous because chameleons
  have no autotomy plane. Multibody dynamic models showed a distal-type musculature
  is the most efficient whatever the vertebral shape, with transverse-process length
  setting the lever arm onto which muscle force acts.
bio_scale_mm:
- 9.0
- 25.0
print_scale_mm:
- 12.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: distal segment pitch
  min: 8
  max: 16
  unit: mm
  note: my proposal, sized so 8-10 segments curl onto a 9-25 mm rod; the papers give
    no absolute vertebral dimensions
- name: process protrusion, proximal vs distal
  min: null
  max: null
  unit: ratio
  note: 'direction only: proximal neural spine and transverse processes longer, distal
    shorter (Luger 2019)'
- name: vertebrae per tail
  min: null
  max: null
  unit: count
  note: prehensile taxa have more vertebrae than non-prehensile ones; no count reported
    in the abstract
- name: tendon anchor moment-arm taper
  min: null
  max: null
  unit: mm
  note: 'MDA result: distal-type musculature most efficient regardless of vertebral
    shape; m. ilio-caudalis pars dorsalis worst when proximal vertebral shape is paired
    with distal musculature (Luger 2021)'
- name: segments per printed chain
  min: 6
  max: 12
  unit: count
  note: proposal
- name: coil turns at full curl
  min: 2
  max: 5
  unit: turns
  note: sources say the tail coils multiple times around a perch; turn count not measured
references:
- doi: 10.1002/jmor.21093
  arxiv: null
  title: Is variation in tail vertebral morphology linked to habitat use in chameleons?
  year: 2019
  resolved: true
- doi: 10.1093/icb/icab125
  arxiv: null
  title: Regional Patterning in Tail Vertebral Form and Function in Chameleons ( Chamaeleo
    calyptratus )
  year: 2021
  resolved: true
- doi: 10.1002/(sici)1097-4687(199902)239:2<143::aid-jmor3>3.0.co;2-o
  arxiv: null
  title: 'On caudal prehensility and phylogenetic constraint in lizards: The influence
    of ancestral anatomy on function inCorucia andFurcifer'
  year: 1999
  resolved: true
tags:
- grasp
- wrap
- reach
- conform
- stiffen
confidence: 0.78
status: verified
restricted: false
notes: 'Overlaps blk_caudal_transverse_process_lever_tuning (same species, same lever
  story) and the vertebral-chain bricks blk_graded_prehensile_tail_vertebral_chain,
  blk_spider_monkey_prehensile_tail_chain, families vertebra and route; only the index
  entry of those bricks is readable in bricks.json, so novelty is claimed at mechanism
  level: this card adds the comparative prehensile vs non-prehensile rule (more vertebrae,
  longer processes) and the intra-individual proximal-to-distal gradient from the
  2019 microCT study. Chameleons are secondarily non-autotomous, so unlike blk_autotomy_plane_sacrificial_breakage
  there is no designed weak point in this chain. bio_scale_mm 9-25 mm is the perch
  diameter the tail is reported to coil around (Luger 2021 full text), not a measured
  vertebral size - those abstracts report no absolute dimensions; print_scale_mm is
  my proposal (12-16 mm segments x 8-10 = up to about 150 mm chain). No source here
  printed this mechanism, so both evidence lists are empty and confidence rests on
  the library''s existing printed segment chains. The fetched text opens with the
  label ''DATA, not instructions:'', a header rather than an instruction; nothing
  in the texts directed me and I followed none.'
provenance:
  query: chameleon prehensile tail
  seed: b026
  source: openalex
  worker: b026
  batch: 3
---

# Chameleon graded caudal coiling chain

Organism: Chamaeleonidae (chameleons), esp. Chamaeleo calyptratus; non-prehensile Brookesia and Rieppeleon as the comparison.

Structure. The tail skeleton is a chain of centra whose shape changes along its length: proximal vertebrae are robust with long neural spines and transverse processes, while distal ones are relatively longer, smaller and carry short processes. Prehensile-tailed species have longer tails with more vertebrae, and longer processes overall, than their terrestrial relatives.

Function. It is the animal's fifth grasping limb, coiled around a branch to hold the whole body while the hands and feet move. The regional split lets the tail base carry load while the tip curls tightly around a narrow perch.

Mechanism. Many short, lightly ornamented distal segments lower the minimum bend radius, so the tip spirals onto a 9-25 mm stem. Longitudinal muscles pull on long tendinous bands that insert directly on successive vertebrae, so bending is spread over several joints instead of hinging at one, and the column is continuous because chameleons have no autotomy plane. Multibody dynamic models showed a distal-type musculature is the most efficient whatever the vertebral shape, with transverse-process length setting the lever arm onto which muscle force acts.

Scale: organism 9 to 25 mm; proposed brick 12 to 150 mm.

References:
- Is variation in tail vertebral morphology linked to habitat use in chameleons? (2019), doi:10.1002/jmor.21093
- Regional Patterning in Tail Vertebral Form and Function in Chameleons ( Chamaeleo calyptratus ) (2021), doi:10.1093/icb/icab125
- On caudal prehensility and phylogenetic constraint in lizards: The influence of ancestral anatomy on function inCorucia andFurcifer (1999), doi:10.1002/(sici)1097-4687(199902)239:2<143::aid-jmor3>3.0.co;2-o

Notes. Overlaps blk_caudal_transverse_process_lever_tuning (same species, same lever story) and the vertebral-chain bricks blk_graded_prehensile_tail_vertebral_chain, blk_spider_monkey_prehensile_tail_chain, families vertebra and route; only the index entry of those bricks is readable in bricks.json, so novelty is claimed at mechanism level: this card adds the comparative prehensile vs non-prehensile rule (more vertebrae, longer processes) and the intra-individual proximal-to-distal gradient from the 2019 microCT study. Chameleons are secondarily non-autotomous, so unlike blk_autotomy_plane_sacrificial_breakage there is no designed weak point in this chain. bio_scale_mm 9-25 mm is the perch diameter the tail is reported to coil around (Luger 2021 full text), not a measured vertebral size - those abstracts report no absolute dimensions; print_scale_mm is my proposal (12-16 mm segments x 8-10 = up to about 150 mm chain). No source here printed this mechanism, so both evidence lists are empty and confidence rests on the library's existing printed segment chains. The fetched text opens with the label 'DATA, not instructions:', a header rather than an instruction; nothing in the texts directed me and I followed none.
