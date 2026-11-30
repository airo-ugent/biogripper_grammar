---
id: blk_larval_siphon_pecten_spine_comb
name: Larval siphon pecten spine comb
organism: Culicidae (mosquito) 4th-instar larva, respiratory siphon
structure: A slender tube, 0.92 mm long and 0.26 mm wide (index 3.48), widest at the
  base and narrowing to the apex, with numerous small pecten toothlets scattered from
  base to apex. Six unpaired subventral tufts sit basally - four strong, simple and
  finely aciculate, two very small and doubled - and there are usually two pairs of
  subdorsal tufts, each single.
function: Sheds water, film and adhering debris as the tube is dragged through the
  surface film, and helps hold the tip at the interface. The source gives arrangement
  and counts only; this cleaning/stabilising reading is interpretation and should
  be checked against a functional study.
mechanism: 'A high-aspect-ratio flexible shaft carrying a distributed bed of short,
  stiff, backward-pointing teeth: the teeth are shorter and stiffer than the shaft,
  so a stroke along the shaft wipes material off while the tube bends instead of breaking.
  The basal setal tufts add a coarser brush where relative flow is highest.'
bio_scale_mm:
- 0.26
- 0.92
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: siphon length
  min: 0.92
  max: 0.92
  unit: mm
  note: Miyagi 2022, 4th instar
- name: siphon width
  min: 0.26
  max: 0.26
  unit: mm
  note: measured at base; tube narrows to apex
- name: slenderness index
  min: 3.48
  max: 3.48
  unit: length/width
  note: reported directly; governs how thin a printed reaching wand can get before
    it just bends
- name: pecten tooth distribution
  min: null
  max: null
  unit: null
  note: '''small, numerously scattered from base to apex''; source gives no tooth
    count or spacing'
- name: subventral tufts
  min: 6
  max: 6
  unit: tufts
  note: unpaired; 4 strong basal + 2 very small doubled apical
- name: subdorsal tuft pairs
  min: 2
  max: 2
  unit: pairs
  note: each tuft single
- name: printed wand diameter
  min: 3.0
  max: 8.0
  unit: mm
  note: proposed; keeps a 0.26 mm biological tube printable and matchable to a gap
    width
- name: printed tooth height
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed; must stay short relative to shaft so the shaft flexes first
references:
- doi: 10.7601/mez.73.7
  arxiv: null
  title: 'Description of a new mosquito species, Topomyia (Suaymyia) puehensis, (Diptera:
    Culicidae) from Sarawak, Malaysia'
  year: 2022
  resolved: true
tags:
- reach
- brush
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: bristle bed shares family tip territory with pad_bristle, but the
  carrier is a slender wand rather than a pad, so this is the bristle/comb instance
  that also serves the reach-into-narrow-gaps class; no existing brick covers a comb
  on a reaching probe. Doubts: pecten teeth are counted and spaced nowhere in the
  text, so the two numeric parameters marked null are genuinely unreported and the
  template must span them by trial. Reported index 3.48 is the one hard number worth
  keeping - it caps the aspect ratio a TPU wand can hold under a wiping load. print_scale_mm
  chosen as an 8 mm root tapering to about 2.3 mm at 30 mm long, i.e. preserving the
  measured length/width index at a printable scale.'
provenance:
  query: mosquito antenna cleaning comb
  seed: s092
  source: openalex
  worker: s092
  batch: 1
---

# Larval siphon pecten spine comb

Organism: Culicidae (mosquito) 4th-instar larva, respiratory siphon.

Structure. A slender tube, 0.92 mm long and 0.26 mm wide (index 3.48), widest at the base and narrowing to the apex, with numerous small pecten toothlets scattered from base to apex. Six unpaired subventral tufts sit basally - four strong, simple and finely aciculate, two very small and doubled - and there are usually two pairs of subdorsal tufts, each single.

Function. Sheds water, film and adhering debris as the tube is dragged through the surface film, and helps hold the tip at the interface. The source gives arrangement and counts only; this cleaning/stabilising reading is interpretation and should be checked against a functional study.

Mechanism. A high-aspect-ratio flexible shaft carrying a distributed bed of short, stiff, backward-pointing teeth: the teeth are shorter and stiffer than the shaft, so a stroke along the shaft wipes material off while the tube bends instead of breaking. The basal setal tufts add a coarser brush where relative flow is highest.

Scale: organism 0.26 to 0.92 mm; proposed brick 8 to 30 mm.

References:
- Description of a new mosquito species, Topomyia (Suaymyia) puehensis, (Diptera: Culicidae) from Sarawak, Malaysia (2022), doi:10.7601/mez.73.7

Notes. Overlap: bristle bed shares family tip territory with pad_bristle, but the carrier is a slender wand rather than a pad, so this is the bristle/comb instance that also serves the reach-into-narrow-gaps class; no existing brick covers a comb on a reaching probe. Doubts: pecten teeth are counted and spaced nowhere in the text, so the two numeric parameters marked null are genuinely unreported and the template must span them by trial. Reported index 3.48 is the one hard number worth keeping - it caps the aspect ratio a TPU wand can hold under a wiping load. print_scale_mm chosen as an 8 mm root tapering to about 2.3 mm at 30 mm long, i.e. preserving the measured length/width index at a printable scale.
