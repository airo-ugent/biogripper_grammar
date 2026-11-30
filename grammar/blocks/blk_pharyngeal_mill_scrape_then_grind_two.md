---
id: blk_pharyngeal_mill_scrape_then_grind_two
name: Pharyngeal mill scrape-then-grind two stages
organism: Parrotfishes (Labridae, Scarinae), pharyngeal jaws in the throat, decoupled
  from the oral beak
structure: A second set of toothed jaws far back in the throat, with its own drive
  and its own opposing plates, mechanically separate from the oral jaws at the front
  of the mouth.
function: The oral beak frees algae together with large quantities of limestone, then
  the pharyngeal mill pulverizes that carbonate into sand while the algae is reduced
  to digestible fragments; inorganic residue can make up over 70% of gut volume.
mechanism: Because the two stages are decoupled, the crushing load never returns to
  the scraping edge, and each stage can be built for its own duty - a hard thin collector
  in front, a heavy grinding pair behind. Randall's foreword image is a cement mixer
  running in reverse. Phylogenetic work on the group ties parrotfish success as reef
  herbivores to modifications of the pharyngeal and oral jaws, that is, to this split
  of collecting from processing.
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
- servo
parameters:
- name: stage_separation_mm
  min: 6
  max: 30
  unit: mm
  note: distance from scrape edge to the processing zone along the tip
- name: crushing_gap_mm
  min: 0.3
  max: 3
  unit: mm
  note: clearance between the two downstream faces; proposed, source gives no gap
- name: mill_plate_diameter_mm
  min: 8
  max: 30
  unit: mm
  note: size of the opposed processing faces
- name: mill_tooth_pitch_mm
  min: 1
  max: 6
  unit: mm
  note: coarseness of the grinding relief, set by the debris size to be captured
- name: mill_depth_mm
  min: 4
  max: 15
  unit: mm
  note: how much of the tip length the second stage occupies
- name: throughput_channel_mm
  min: 3
  max: 12
  unit: mm
  note: exit path for processed debris so the second stage does not choke
references:
- doi: 10.1201/9781315118079
  arxiv: null
  title: Biology of Parrotfishes
  year: 2018
  resolved: true
- doi: 10.1098/rspb.2009.0876
  arxiv: null
  title: Influence of sexual selection and feeding functional morphology on diversification
    rate of parrotfishes (Scaridae)
  year: 2009
  resolved: true
tags:
- scrape
- clean
- capture
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'OVERLAP: no existing brick does two-stage collection-then-processing; the
  closest is pad_bristle, which is single-stage, and tip_nail_scoop, which is single-stage
  collection only. This card''s contribution is architectural (decouple the freeing
  of bonded deposit from its comminution so neither stage loads the other), which
  for the cleaning gripper means a scrape lip upstream and a pinching/crushing or
  compacting zone downstream on a separate drive. Lowest confidence of the set: the
  second stage is the least geometrically specified by the sources (no plate dimension,
  no gap, no throughput rate is reported anywhere) and a mill that grinds sand out
  of a printed tip is a severe abrasion problem for TPU/PETG/PLA; a scaled-down version
  for soft debris only is more realistic than a limestone grinder. bio_scale_mm [10,
  50] is again my proportional estimate of the pharyngeal-mill unit for the 206-559
  mm standard lengths reported in Gobalet 2018 - no source in this seed gives pharyngeal
  jaw dimensions; print_scale_mm [25, 70] assumes a two-stage tip that must hold both
  zones in one finger segment, larger than any current tip brick. Values reported
  by the sources that this card rests on: inorganic residue over 70% of gut volume
  in some cases (Gobalet 1980 as cited), gut contents dominated by carbonate rubble,
  no stomach and a very long intestine, and pharyngeal grinding described qualitatively
  only. No FDM or other print evidence; no embedded instructions in the fetched text.'
provenance:
  query: parrotfish beak biomechanics
  seed: k021
  source: openalex
  worker: k021
  batch: 4
---

# Pharyngeal mill scrape-then-grind two stages

Organism: Parrotfishes (Labridae, Scarinae), pharyngeal jaws in the throat, decoupled from the oral beak.

Structure. A second set of toothed jaws far back in the throat, with its own drive and its own opposing plates, mechanically separate from the oral jaws at the front of the mouth.

Function. The oral beak frees algae together with large quantities of limestone, then the pharyngeal mill pulverizes that carbonate into sand while the algae is reduced to digestible fragments; inorganic residue can make up over 70% of gut volume.

Mechanism. Because the two stages are decoupled, the crushing load never returns to the scraping edge, and each stage can be built for its own duty - a hard thin collector in front, a heavy grinding pair behind. Randall's foreword image is a cement mixer running in reverse. Phylogenetic work on the group ties parrotfish success as reef herbivores to modifications of the pharyngeal and oral jaws, that is, to this split of collecting from processing.

Scale: organism 10 to 50 mm; proposed brick 25 to 70 mm.

References:
- Biology of Parrotfishes (2018), doi:10.1201/9781315118079
- Influence of sexual selection and feeding functional morphology on diversification rate of parrotfishes (Scaridae) (2009), doi:10.1098/rspb.2009.0876

Notes. OVERLAP: no existing brick does two-stage collection-then-processing; the closest is pad_bristle, which is single-stage, and tip_nail_scoop, which is single-stage collection only. This card's contribution is architectural (decouple the freeing of bonded deposit from its comminution so neither stage loads the other), which for the cleaning gripper means a scrape lip upstream and a pinching/crushing or compacting zone downstream on a separate drive. Lowest confidence of the set: the second stage is the least geometrically specified by the sources (no plate dimension, no gap, no throughput rate is reported anywhere) and a mill that grinds sand out of a printed tip is a severe abrasion problem for TPU/PETG/PLA; a scaled-down version for soft debris only is more realistic than a limestone grinder. bio_scale_mm [10, 50] is again my proportional estimate of the pharyngeal-mill unit for the 206-559 mm standard lengths reported in Gobalet 2018 - no source in this seed gives pharyngeal jaw dimensions; print_scale_mm [25, 70] assumes a two-stage tip that must hold both zones in one finger segment, larger than any current tip brick. Values reported by the sources that this card rests on: inorganic residue over 70% of gut volume in some cases (Gobalet 1980 as cited), gut contents dominated by carbonate rubble, no stomach and a very long intestine, and pharyngeal grinding described qualitatively only. No FDM or other print evidence; no embedded instructions in the fetched text.
