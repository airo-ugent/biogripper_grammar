---
id: blk_predaceous_larval_grasping_maxilla_comb
name: Predaceous larval grasping maxilla comb
organism: Topomyia (Suaymyia) puehensis, 4th-instar larva (predaceous culicid)
structure: 'An enlarged maxilla: the maxillary bundle is well developed but shorter
  than the maxillary body, the front edge carries several short lanceolate setae (laciniarastrum)
  and a row of spicules, the maxillary horn is absent and the apical teeth are obsolete.
  The mandible is a dark hook with one large apical tooth and three ventral teeth.'
function: Grasps and swallows prey. Larvae were collected individually from the leaf
  axils of taro aroid plants and are predaceous, with maxillae the authors describe
  as apparently adapted for grasping prey (source abstract).
mechanism: 'A slender toothed bundle works as a tongue-like grapple: the spicule row
  and lanceolate setae hold a slippery prey item against the maxillary body while
  the single hooked mandible tooth drags it inward, the three ventral teeth backing
  it out. In non-predaceous larvae the same head carries filter rakes instead, so
  the array is a swap between sieve and grapple on one mounting (Ross 1947).'
bio_scale_mm:
- 0.5
- 1.25
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: head capsule width
  min: 1.25
  max: 1.25
  unit: mm
  note: Miyagi 2022; the maxilla is called large but not measured, hence bio_scale_mm
    is bounded by the head
- name: maxillary bundle to body ratio
  min: null
  max: 1.0
  unit: ratio
  note: source states only 'shorter than length of maxillary body'
- name: laciniarastrum setae
  min: 4
  max: 12
  unit: setae
  note: source says 'several short lanceolate setae'; range is my reading of 'several',
    flagged
- name: spicule row
  min: 3
  max: 10
  unit: spicules
  note: '''a row of several spicules''; count not given'
- name: mandibular teeth
  min: 4
  max: 4
  unit: teeth
  note: 1 large apical + 3 ventral, reported
- name: printed grapple length
  min: 15
  max: 35
  unit: mm
  note: proposed fingertip segment length
- name: printed hook tip radius
  min: 0.4
  max: 1.5
  unit: mm
  note: proposed; 0.4 mm is about the finest reliable TPU tip
references:
- doi: 10.7601/mez.73.7
  arxiv: null
  title: 'Description of a new mosquito species, Topomyia (Suaymyia) puehensis, (Diptera:
    Culicidae) from Sarawak, Malaysia'
  year: 2022
  resolved: true
- doi: 10.21900/j.inhs.v24.195
  arxiv: null
  title: The Mosquitoes of Illinois (Diptera, Culicidae)
  year: 1947
  resolved: true
tags:
- grasp
- capture
- brush
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: the grasping role lands on the grasp-and-wrap class rather than bristle
  and comb; it is kept because the grasping organ here IS a setal/spicule comb, and
  because the same head carries either the sieve of card 1 or this grapple, which
  is a useful argument for interchangeable comb tips. Only mandible tooth counts are
  hard numbers; the setae and spicule ranges are my reading of ''several'' and should
  not be treated as source data. No printed FDM version of any of these structures
  exists in the s092 corpus, so fdm_evidence is empty on all four cards. Doubt: ''apparently
  adapted for grasping prey'' is the authors'' own hedge, carried through here.'
provenance:
  query: mosquito antenna cleaning comb
  seed: s092
  source: openalex
  worker: s092
  batch: 1
---

# Predaceous larval grasping maxilla comb

Organism: Topomyia (Suaymyia) puehensis, 4th-instar larva (predaceous culicid).

Structure. An enlarged maxilla: the maxillary bundle is well developed but shorter than the maxillary body, the front edge carries several short lanceolate setae (laciniarastrum) and a row of spicules, the maxillary horn is absent and the apical teeth are obsolete. The mandible is a dark hook with one large apical tooth and three ventral teeth.

Function. Grasps and swallows prey. Larvae were collected individually from the leaf axils of taro aroid plants and are predaceous, with maxillae the authors describe as apparently adapted for grasping prey (source abstract).

Mechanism. A slender toothed bundle works as a tongue-like grapple: the spicule row and lanceolate setae hold a slippery prey item against the maxillary body while the single hooked mandible tooth drags it inward, the three ventral teeth backing it out. In non-predaceous larvae the same head carries filter rakes instead, so the array is a swap between sieve and grapple on one mounting (Ross 1947).

Scale: organism 0.5 to 1.25 mm; proposed brick 15 to 35 mm.

References:
- Description of a new mosquito species, Topomyia (Suaymyia) puehensis, (Diptera: Culicidae) from Sarawak, Malaysia (2022), doi:10.7601/mez.73.7
- The Mosquitoes of Illinois (Diptera, Culicidae) (1947), doi:10.21900/j.inhs.v24.195

Notes. Overlap: the grasping role lands on the grasp-and-wrap class rather than bristle and comb; it is kept because the grasping organ here IS a setal/spicule comb, and because the same head carries either the sieve of card 1 or this grapple, which is a useful argument for interchangeable comb tips. Only mandible tooth counts are hard numbers; the setae and spicule ranges are my reading of 'several' and should not be treated as source data. No printed FDM version of any of these structures exists in the s092 corpus, so fdm_evidence is empty on all four cards. Doubt: 'apparently adapted for grasping prey' is the authors' own hedge, carried through here.
