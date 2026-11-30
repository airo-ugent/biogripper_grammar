---
id: blk_shear_switched_dry_adhesive_transfer
name: Shear-switched dry-adhesive transfer stamp pad
organism: 'none (engineered device part: the elastomeric stamp face of a transfer-printing
  head)'
structure: A thin, soft, microstructured stamp face that is pressed onto a patterned
  layer or device and lifted away again. The abstracts describe stamps that also work
  on flexible substrates and non-planar, 0-3D surface morphologies, i.e. the face
  has to conform rather than sit flat.
function: Holds a part firmly enough to pick it up and let it go cleanly at the next
  place, with no adhesive, vacuum or residue, over and over. For this gripper the
  same behaviour is what a reusable tip needs when it grabs a limp wipe or cloth and
  drops it.
mechanism: 'Adhesion is switched by competing fracture: pick-up succeeds when the
  stamp-part bond is tougher than the part-substrate bond, and printing is the same
  inequality reversed. The lever is geometry plus load path - preload and shear raise
  the stamp-side bond, a peel at a rising angle lowers it - so a passive tip can be
  made to stick and release by how the jaw moves, not by a glue or a pump. Contact
  area, not suction, is what carries the load, so it works on curved and concave surfaces.'
bio_scale_mm:
- 0.001
- 0.1
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: stamp_feature_size
  min: 0.001
  max: 0.1
  unit: mm
  note: the review speaks of 0-3D micro- and nano-structured stamps; its abstract
    gives no numbers, so this range is a reading of 'micro/nano', not a measured value
- name: peel_angle
  min: 0
  max: 90
  unit: deg
  note: release route; only quantified in the sibling gecko-tape study (Ko 2024),
    which measured peel force falling exponentially across this range
- name: skin_thickness
  min: null
  max: null
  unit: mm
  note: not reported; thinner conformable skins should be tried first because the
    review's whole argument is that adhesion is governed by real contact on rough
    and curved topographies
- name: cycle_count
  min: null
  max: null
  unit: pick-up and print cycles
  note: not reported in the abstract, but it is the number that decides whether a
    sticky wiping brick is usable; the UPC 2018 test assembly is the one source here
    that measures pad performance after different cleaning methods
references:
- doi: 10.1088/2631-7990/ad5391
  arxiv: null
  title: 'Advancements in transfer printing techniques for flexible electronics: adjusting
    interfaces and promoting versatility'
  year: 2024
  resolved: true
tags:
- adhere
- capture
- conform
- lock
confidence: 0.35
status: verified
restricted: false
notes: 'ABSTRACT-ONLY CARD: I read only the abstract of the transfer-printing review
  (cited-by 46), so the mechanism sentence is a paraphrase of its stated theme (controlling
  adhesion at substrate/device/stamp interfaces, competing fracture for pick-up and
  print) and no fabrication, material or force data is claimed from it; the four parameter
  slots with nulls are where the source is silent. VALUE: this is the switchable on/off
  half of the adhesion class - what a gecko-style pad must do to be a usable brick,
  since a permanently sticky fingertip would defeat a cleaning gripper. OVERLAP: behaves
  like an inverse of tip_nail_scoop (peel-release edge geometry, wedge_deg 10..45)
  and shares the on/off framing with pad_microspine''s hook lock; no existing brick
  switches adhesion, so keep this separate from the previous card. ACTUATION: ''other''
  is for the stimulus-switched stamps the review classifies (shape-memory, thermally
  or magnetically switched adhesion) - the only such source I found, Son 2023 on shape-memory-polymer
  dry adhesives, has no DOI or arXiv id in the hit and so cannot be referenced; ''host_jaw''
  because reversing the load path is what a gripper already does. No source in this
  hit set printed this stamp by FDM or by any stated process, so both evidence lists
  are empty and confidence is limited to reproducing the shear-stick/peel-release
  behaviour with a mm-scale printed pad in TPU, not the pick-up of micro-devices.
  print_scale_mm is proposed for a fingertip stamp pad (no printed or robotic size
  is given in the sources).'
provenance:
  query: gecko wedge adhesive 3D printed mould
  seed: g008
  source: openalex
  worker: g008
  batch: 4
---

# Shear-switched dry-adhesive transfer stamp pad

Organism: none (engineered device part: the elastomeric stamp face of a transfer-printing head).

Structure. A thin, soft, microstructured stamp face that is pressed onto a patterned layer or device and lifted away again. The abstracts describe stamps that also work on flexible substrates and non-planar, 0-3D surface morphologies, i.e. the face has to conform rather than sit flat.

Function. Holds a part firmly enough to pick it up and let it go cleanly at the next place, with no adhesive, vacuum or residue, over and over. For this gripper the same behaviour is what a reusable tip needs when it grabs a limp wipe or cloth and drops it.

Mechanism. Adhesion is switched by competing fracture: pick-up succeeds when the stamp-part bond is tougher than the part-substrate bond, and printing is the same inequality reversed. The lever is geometry plus load path - preload and shear raise the stamp-side bond, a peel at a rising angle lowers it - so a passive tip can be made to stick and release by how the jaw moves, not by a glue or a pump. Contact area, not suction, is what carries the load, so it works on curved and concave surfaces.

Scale: organism 0.001 to 0.1 mm; proposed brick 20 to 50 mm.

References:
- Advancements in transfer printing techniques for flexible electronics: adjusting interfaces and promoting versatility (2024), doi:10.1088/2631-7990/ad5391

Notes. ABSTRACT-ONLY CARD: I read only the abstract of the transfer-printing review (cited-by 46), so the mechanism sentence is a paraphrase of its stated theme (controlling adhesion at substrate/device/stamp interfaces, competing fracture for pick-up and print) and no fabrication, material or force data is claimed from it; the four parameter slots with nulls are where the source is silent. VALUE: this is the switchable on/off half of the adhesion class - what a gecko-style pad must do to be a usable brick, since a permanently sticky fingertip would defeat a cleaning gripper. OVERLAP: behaves like an inverse of tip_nail_scoop (peel-release edge geometry, wedge_deg 10..45) and shares the on/off framing with pad_microspine's hook lock; no existing brick switches adhesion, so keep this separate from the previous card. ACTUATION: 'other' is for the stimulus-switched stamps the review classifies (shape-memory, thermally or magnetically switched adhesion) - the only such source I found, Son 2023 on shape-memory-polymer dry adhesives, has no DOI or arXiv id in the hit and so cannot be referenced; 'host_jaw' because reversing the load path is what a gripper already does. No source in this hit set printed this stamp by FDM or by any stated process, so both evidence lists are empty and confidence is limited to reproducing the shear-stick/peel-release behaviour with a mm-scale printed pad in TPU, not the pick-up of micro-devices. print_scale_mm is proposed for a fingertip stamp pad (no printed or robotic size is given in the sources).
