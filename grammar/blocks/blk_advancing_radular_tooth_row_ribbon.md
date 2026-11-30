---
id: blk_advancing_radular_tooth_row_ribbon
name: Advancing radular tooth-row ribbon
organism: Limpet radulae (Patella vulgata, Cellana toreuma, Megathura crenulata)
structure: 'The radula is a conveyor of teeth rather than a fixed tool: more than
  100 rows sit on one chitinous band, maturing as they travel, with the oldest and
  most worn rows at the front end and unmineralised new rows at the back.'
function: 'Keeps a rasp that never needs sharpening - worn and broken teeth are carried
  out of the leading edge and shed while fresh hardened rows take their place. Damage
  is routine and disposable: limpets under CO2 stress show more damaged teeth without
  any change in feeding rate.'
mechanism: 'Two material states coexist in one organ - a flexible unmieralised chitin
  band behind and a stiff mineralised tooth ahead - and growth itself indexes the
  cutting edge forward, with maturation marked by an abrupt change in amino-acid composition
  and the laying down of a chitinous fibre network. The printed analogue is a chain
  of identical rasp segments riding a track on the fingertip: each segment is advanced
  one row pitch when the leading face wears, and the whole ribbon is swapped as one
  cheap part.'
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: segment_length_mm
  min: 10
  max: 20
  unit: mm
  note: proposed; one wear stage per segment
- name: segments_per_ribbon
  min: 3
  max: 8
  unit: segments
  note: proposed service life as re-indexings per ribbon
- name: index_pitch_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: one tooth-row pitch per advance, matching rasp-band row pitch
- name: ribbon_width_mm
  min: 12
  max: 30
  unit: mm
  note: proposed fingertip face width
- name: rows_per_segment
  min: 4
  max: 15
  unit: rows
  note: proposed
- name: dovetail_clearance_mm
  min: 0.15
  max: 0.4
  unit: mm
  note: proposed FDM press-fit allowance for a replaceable cartridge
- name: leading_wear_land_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: printed sacrificial land standing in for the worn front rows (Ukmar 2015)
references:
- doi: 10.1016/j.jsb.2015.09.021
  arxiv: null
  title: 'The giant keyhole limpet radular teeth: A naturally-grown harvest machine'
  year: 2015
  resolved: true
- doi: 10.1017/s0025315410000457
  arxiv: null
  title: Short-term exposure to hypercapnia does not compromise feeding, acid-base
    balance or respiration of Patella vulgata but surprisingly is accompanied by radula
    damage
  year: 2010
  resolved: true
- doi: 10.1002/pmic.201800194
  arxiv: null
  title: The Microstructure, Proteomics and Crystallization of the Limpet Teeth
  year: 2018
  resolved: true
tags:
- scrape
- clean
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Weakest source support of the five: the biology is a growth conveyor, not
  a mechanical indexer, so the track, dovetail clearance and segment counts are my
  proposal and the ''other'' actuation means manual re-indexing by a human. Overlap:
  jamming_string and taper are also chains of printed segments, but neither renews
  a wearing face; could be promoted as a consumable-cartridge convention shared by
  every scraping tip rather than as one brick. Marchant 2010 is cited only for the
  fact that damaged teeth are tolerated and replaced, not for any geometry. No printed
  evidence in any source.'
provenance:
  query: limpet radula teeth feeding
  seed: s068
  source: openalex
  worker: s068
  batch: 1
---

# Advancing radular tooth-row ribbon

Organism: Limpet radulae (Patella vulgata, Cellana toreuma, Megathura crenulata).

Structure. The radula is a conveyor of teeth rather than a fixed tool: more than 100 rows sit on one chitinous band, maturing as they travel, with the oldest and most worn rows at the front end and unmineralised new rows at the back.

Function. Keeps a rasp that never needs sharpening - worn and broken teeth are carried out of the leading edge and shed while fresh hardened rows take their place. Damage is routine and disposable: limpets under CO2 stress show more damaged teeth without any change in feeding rate.

Mechanism. Two material states coexist in one organ - a flexible unmieralised chitin band behind and a stiff mineralised tooth ahead - and growth itself indexes the cutting edge forward, with maturation marked by an abrupt change in amino-acid composition and the laying down of a chitinous fibre network. The printed analogue is a chain of identical rasp segments riding a track on the fingertip: each segment is advanced one row pitch when the leading face wears, and the whole ribbon is swapped as one cheap part.

Scale: organism 2 to 5 mm; proposed brick 50 to 110 mm.

References:
- The giant keyhole limpet radular teeth: A naturally-grown harvest machine (2015), doi:10.1016/j.jsb.2015.09.021
- Short-term exposure to hypercapnia does not compromise feeding, acid-base balance or respiration of Patella vulgata but surprisingly is accompanied by radula damage (2010), doi:10.1017/s0025315410000457
- The Microstructure, Proteomics and Crystallization of the Limpet Teeth (2018), doi:10.1002/pmic.201800194

Notes. Weakest source support of the five: the biology is a growth conveyor, not a mechanical indexer, so the track, dovetail clearance and segment counts are my proposal and the 'other' actuation means manual re-indexing by a human. Overlap: jamming_string and taper are also chains of printed segments, but neither renews a wearing face; could be promoted as a consumable-cartridge convention shared by every scraping tip rather than as one brick. Marchant 2010 is cited only for the fact that damaged teeth are tolerated and replaced, not for any geometry. No printed evidence in any source.
