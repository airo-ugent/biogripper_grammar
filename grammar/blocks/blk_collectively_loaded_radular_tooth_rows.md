---
id: blk_collectively_loaded_radular_tooth_rows
name: Collectively loaded radular tooth rows
organism: Gastropoda (snails), radula-bearing Mollusca
structure: Teeth, the membrane that holds them and the support behind them form one
  shared load path instead of a row of independent cantilevers. The pattern repeats
  along the ribbon, so several rows are engaged at any moment and the array carries
  wear margin in reserve.
function: Spreading the feeding force over many teeth and rows keeps the stress on
  any one of them below what would fracture it, and the band keeps working after individual
  teeth chip or blunt. That redundancy is what lets a soft feeding organ survive on
  abrasive substrate.
mechanism: A compliant path between stiff elements lets an overloaded tooth shed force
  into its neighbours as the surrounding material deflects, so peak stress does not
  sit on one root. Cracks stop at the soft boundary rather than running through the
  array, so damage stays local and the next rows continue to cut. A brick version
  is a band of small teeth with a wear margin, or several interchangeable tooth tiles
  snapped into one pad, so a chipped tile is swapped and the fingertip body is kept.
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: teeth_per_band
  min: 4.0
  max: 16.0
  unit: count
  note: proposed; elements in one transverse row
- name: bands_in_contact
  min: 2.0
  max: 8.0
  unit: count
  note: proposed; rows engaged at once, the load-sharing knob
- name: tooth_pitch_mm
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed; pitch between neighbours
- name: tile_side_mm
  min: 8.0
  max: 25.0
  unit: mm
  note: proposed; side of one replaceable tooth tile
- name: tile_gap_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; clearance between tiles, also the crack-arrest layer thickness
- name: retention_depth_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; depth of a snap or dovetail that holds a tile
- name: tile_count_per_pad
  min: 1.0
  max: 4.0
  unit: count
  note: proposed; spare wear margin carried on the brick
- name: array_conform_radius_mm
  min: 30.0
  max: 200.0
  unit: mm
  note: proposed; substrate curvature the tiled array must follow
references:
- doi: 10.1116/6.0003672
  arxiv: null
  title: 'Performance of biological food processing interfaces: Perspectives on the
    science of mollusc radula'
  year: 2024
  resolved: true
tags:
- scrape
- brush
- capture
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Anchored on the abstract''s statement that the interplay between radular components
  gives collective effects that withstand feeding forces and reduce structural failure;
  the source gives no counts, pitches or dimensions, so all eight parameters are proposed
  design spans and bio_scale_mm is an estimate. Mechanically this card is about the
  load path and the replaceable array, not about tooth shape, so it is kept separate
  from the ribbon and mineral-tip cards; verify dedupes on name and mechanism similarity,
  and both texts are deliberately distinct. Overlaps pad_bristle (insect grooming
  combs, still without a source card) on the idea of a serviceable bristle or tooth
  tile, and blk_beaded_string / blk_snake_scale only loosely on distributed elements;
  the crack-arrest argument is untested here and needs a coupon. Loose debris between
  the tiles is a real risk when the array is used for wiping: tagged capture for that
  reason, and a drain or clearance parameter should be checked at template design.'
provenance:
  query: mollusc radula scraping mechanics
  seed: s067
  source: crossref
  worker: s067
  batch: 1
---

# Collectively loaded radular tooth rows

Organism: Gastropoda (snails), radula-bearing Mollusca.

Structure. Teeth, the membrane that holds them and the support behind them form one shared load path instead of a row of independent cantilevers. The pattern repeats along the ribbon, so several rows are engaged at any moment and the array carries wear margin in reserve.

Function. Spreading the feeding force over many teeth and rows keeps the stress on any one of them below what would fracture it, and the band keeps working after individual teeth chip or blunt. That redundancy is what lets a soft feeding organ survive on abrasive substrate.

Mechanism. A compliant path between stiff elements lets an overloaded tooth shed force into its neighbours as the surrounding material deflects, so peak stress does not sit on one root. Cracks stop at the soft boundary rather than running through the array, so damage stays local and the next rows continue to cut. A brick version is a band of small teeth with a wear margin, or several interchangeable tooth tiles snapped into one pad, so a chipped tile is swapped and the fingertip body is kept.

Scale: organism 1 to 20 mm; proposed brick 20 to 60 mm.

References:
- Performance of biological food processing interfaces: Perspectives on the science of mollusc radula (2024), doi:10.1116/6.0003672

Notes. Anchored on the abstract's statement that the interplay between radular components gives collective effects that withstand feeding forces and reduce structural failure; the source gives no counts, pitches or dimensions, so all eight parameters are proposed design spans and bio_scale_mm is an estimate. Mechanically this card is about the load path and the replaceable array, not about tooth shape, so it is kept separate from the ribbon and mineral-tip cards; verify dedupes on name and mechanism similarity, and both texts are deliberately distinct. Overlaps pad_bristle (insect grooming combs, still without a source card) on the idea of a serviceable bristle or tooth tile, and blk_beaded_string / blk_snake_scale only loosely on distributed elements; the crack-arrest argument is untested here and needs a coupon. Loose debris between the tiles is a real risk when the array is used for wiping: tagged capture for that reason, and a drain or clearance parameter should be checked at template design.
