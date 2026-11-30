---
id: blk_permeability_switched_needle_or_suction
name: Permeability-switched needle or suction grip
organism: None stated (engineered soft microneedle gripper; the source names no organism)
structure: 'One soft finger carrying both grips in the same tip: a field of fine compliant
  needles for a pinch through the cloth, and a sealing land over a vacuum chamber
  for a suction grip, with an air channel to an embedded pressure reading, all in
  a body that flattens under press load instead of passing it into the cloth.'
function: It lifts a single sheet out of a stack of limp, unstructured fabric and
  then carries it, whichever fabric the station presents - the situation a wiping
  tool meets when the medium changes from a breathable cloth to a coated or film-backed
  one.
mechanism: 'The fabric decides the grip. Air-permeable cloth cannot hold a vacuum,
  so the finger pinches and its needles engage the yarn network through one ply; non-permeable
  cloth seals, so the same finger lifts it by suction, with 95% and 100% single-sheet
  separation for the two cases. The choice is not operator-set: before gripping, the
  finger presses and the integrated air-pressure sensor reads the decay through the
  fabric in the vacuum regulator, so one pressure channel serves as permeability test,
  contact detector and press-force regulator, and the mode change takes 0.65 s. The
  compliant body distributes the stress so the tip endures up to 50 N of pressing
  without damaging cloth or finger, and the structure held over 10,000 actuation cycles.'
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- vacuum
- passive
parameters:
- name: pressing force at tip
  min: 0.0
  max: 50.0
  unit: N
  note: 'source-reported: the compliant body distributes stress and endures up to
    50 N pressing without damaging fabric or gripper'
- name: mode-switch actuation time
  min: 0.65
  max: 0.65
  unit: s
  note: source-reported for the two gripping modes
- name: single-sheet separation success
  min: 95.0
  max: 100.0
  unit: '%'
  note: 'source-reported: 95% by pinch on air-permeable fabric, 100% by suction on
    non-air-permeable fabric'
- name: repeated-actuation endurance
  min: 10000.0
  max: 10000.0
  unit: cycles
  note: source-reported count over which performance and structure were maintained
- name: needle height
  min: 1.0
  max: 3.0
  unit: mm
  note: 'proposed, not in the abstract: only long enough to pass one ply and stay
    engaged while the sheet is dragged'
- name: needle pitch
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed; several needles per yarn interval so the load is shared and one
    engaged yarn does not tear
- name: suction land width
  min: 3.0
  max: 8.0
  unit: mm
  note: proposed annular sealing rim inside a 25-60 mm pad face; the source seals
    but reports no rim geometry
- name: air-permeability decision threshold
  min: null
  max: null
  unit: null
  note: the source selects the mode on a pressure reading taken in the vacuum regulator
    but publishes no threshold value; a template sweep needs the full text
references:
- doi: 10.1109/tmech.2023.3334246
  arxiv: null
  title: Multifunctional Soft Gripper With Microneedles and Integrated Sensing for
    Robotic Fabric Handling
  year: 2024
  resolved: true
- doi: 10.1109/tmech.2023.3334246/mm1
  arxiv: null
  title: Multifunctional Soft Gripper With Microneedles and Integrated Sensing for
    Robotic Fabric Handling_supp2-3334246.mp4
  year: null
  resolved: true
tags:
- grasp
- capture
- conform
- adhere
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: splits two existing bricks - blk_needle_array_carrier_for_foam_pads
  (steel needles through PU foam and elastic fabric, seed o009) and blk_needle_anchor_with_suction_sealed_backing_ring
  (Gripe-Needle: needle anchor plus suction-sealed backing rim) - and sits with the
  pad_microspine family and the sucker bricks blk_cephalopod_sucker_rim_seal and blk_octopus_sucker_passive_suction_pad.
  What is new is the SUBSTRATE-SELECTED MODE SWITCH: one finger decides pinch or suction
  by testing the cloth''s air permeability through its own pressure channel, which
  is a control rule a brick family should carry, and it supplies this seed''s only
  hard numbers (50 N, 0.65 s, 95/100%, 10,000 cycles). PROVENANCE CAUTION: seed m020
  returned only the two supplementary-video records of this paper (10.1109/tmech.2023.3334246/mm1
  and /mm2, no abstract); the abstract transcribed here is from the sibling hit file
  experiments/scout/batch-03/hits/m008.json line 118, same batch and same paper, which
  is outside my own seed''s result list and is disclosed for that reason. That record
  gives year 2024 while the DOI segment reads 2023. FABRICATION: no print process
  of any kind is stated (soft body, most likely moulded elastomer), so both evidence
  lists are empty and this card must not be read as FDM evidence - the full text is
  needed before anyone claims a printed needle field. PRINTABILITY DOUBT: a sub-mm
  TPU needle will buckle rather than pierce a tight woven, the same objection logged
  on blk_needle_array_carrier_for_foam_pads, which is why confidence is 0.45; stiff
  PETG or PLA pins in a TPU backing, or moulded barbs, are the credible routes. CLASS
  NOTE: this brick needs vacuum, so it serves cloth and sponge holding, not the ''adhesion
  and friction without vacuum'' class.'
provenance:
  query: fabric gripper industrial textile
  seed: m020
  source: crossref
  worker: m020
  batch: 3
---

# Permeability-switched needle or suction grip

Organism: None stated (engineered soft microneedle gripper; the source names no organism).

Structure. One soft finger carrying both grips in the same tip: a field of fine compliant needles for a pinch through the cloth, and a sealing land over a vacuum chamber for a suction grip, with an air channel to an embedded pressure reading, all in a body that flattens under press load instead of passing it into the cloth.

Function. It lifts a single sheet out of a stack of limp, unstructured fabric and then carries it, whichever fabric the station presents - the situation a wiping tool meets when the medium changes from a breathable cloth to a coated or film-backed one.

Mechanism. The fabric decides the grip. Air-permeable cloth cannot hold a vacuum, so the finger pinches and its needles engage the yarn network through one ply; non-permeable cloth seals, so the same finger lifts it by suction, with 95% and 100% single-sheet separation for the two cases. The choice is not operator-set: before gripping, the finger presses and the integrated air-pressure sensor reads the decay through the fabric in the vacuum regulator, so one pressure channel serves as permeability test, contact detector and press-force regulator, and the mode change takes 0.65 s. The compliant body distributes the stress so the tip endures up to 50 N of pressing without damaging cloth or finger, and the structure held over 10,000 actuation cycles.

Scale: organism 15 to 30 mm; proposed brick 25 to 60 mm.

References:
- Multifunctional Soft Gripper With Microneedles and Integrated Sensing for Robotic Fabric Handling (2024), doi:10.1109/tmech.2023.3334246
- Multifunctional Soft Gripper With Microneedles and Integrated Sensing for Robotic Fabric Handling_supp2-3334246.mp4 (None), doi:10.1109/tmech.2023.3334246/mm1

Notes. OVERLAP: splits two existing bricks - blk_needle_array_carrier_for_foam_pads (steel needles through PU foam and elastic fabric, seed o009) and blk_needle_anchor_with_suction_sealed_backing_ring (Gripe-Needle: needle anchor plus suction-sealed backing rim) - and sits with the pad_microspine family and the sucker bricks blk_cephalopod_sucker_rim_seal and blk_octopus_sucker_passive_suction_pad. What is new is the SUBSTRATE-SELECTED MODE SWITCH: one finger decides pinch or suction by testing the cloth's air permeability through its own pressure channel, which is a control rule a brick family should carry, and it supplies this seed's only hard numbers (50 N, 0.65 s, 95/100%, 10,000 cycles). PROVENANCE CAUTION: seed m020 returned only the two supplementary-video records of this paper (10.1109/tmech.2023.3334246/mm1 and /mm2, no abstract); the abstract transcribed here is from the sibling hit file experiments/scout/batch-03/hits/m008.json line 118, same batch and same paper, which is outside my own seed's result list and is disclosed for that reason. That record gives year 2024 while the DOI segment reads 2023. FABRICATION: no print process of any kind is stated (soft body, most likely moulded elastomer), so both evidence lists are empty and this card must not be read as FDM evidence - the full text is needed before anyone claims a printed needle field. PRINTABILITY DOUBT: a sub-mm TPU needle will buckle rather than pierce a tight woven, the same objection logged on blk_needle_array_carrier_for_foam_pads, which is why confidence is 0.45; stiff PETG or PLA pins in a TPU backing, or moulded barbs, are the credible routes. CLASS NOTE: this brick needs vacuum, so it serves cloth and sponge holding, not the 'adhesion and friction without vacuum' class.
