---
id: blk_limpet_radular_rasp_band
name: Limpet radular rasp band
organism: Patella vulgata and other docoglossan limpets (Patellogastropoda)
structure: A ribbon-like feeding organ carrying more than 100 transverse rows of mineralised
  teeth, of which only the last 2-5 mm is protruded from the mouth and laid onto the
  rock. Successive rows alternate between tricuspid and unicuspid tooth forms across
  the width of the band.
function: Rasps algal films and endolithic material off rock, the rows acting like
  shovels that lift scraped material as the band is dragged longitudinally across
  the substrate.
mechanism: The band is set down on the surface and pulled toward the animal, so every
  denticle engages at a fixed rake angle and shears material in the drag direction
  only; lifting or reversing loses contact. Fresh rows arrive from behind as worn
  rows reach the leading edge, so the cutting geometry is renewed rather than sharpened.
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: band_length_mm
  min: 25
  max: 60
  unit: mm
  note: printed band; the animal's protruded rasping length is 2-5 mm (Wang 2022)
- name: band_width_mm
  min: 10
  max: 25
  unit: mm
  note: proposed fingertip-pad width
- name: tooth_row_count
  min: 8
  max: 40
  unit: rows
  note: bio band has >100 rows (Ukmar 2015); printed count kept low so teeth stay
    above one extrusion width
- name: row_pitch_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed; must exceed a 0.4 mm nozzle to print
- name: denticle_height_mm
  min: 0.5
  max: 2.5
  unit: mm
  note: proposed sacrificial tooth stand-off
- name: rake_angle_deg
  min: 25
  max: 70
  unit: deg
  note: proposed; teeth are pulled over the substrate lengthwise (Graham 1964)
- name: backing_thickness_mm
  min: 1.5
  max: 6
  unit: mm
  note: compliant subradular analogue
- name: tooth_forms_per_row_pair
  min: 2
  max: 2
  unit: forms
  note: rows alternate tricuspid and unicuspid (Wang 2018)
references:
- doi: 10.1016/j.jsb.2015.09.021
  arxiv: null
  title: 'The giant keyhole limpet radular teeth: A naturally-grown harvest machine'
  year: 2015
  resolved: true
- doi: 10.1111/j.1469-7998.1964.tb03862.x
  arxiv: null
  title: THE FUNCTIONAL ANATOMY OF THE BUCCAL MASS OF THE LIMPET (PATELLA VULGATA)
  year: 1964
  resolved: true
- doi: 10.1002/pmic.201800194
  arxiv: null
  title: The Microstructure, Proteomics and Crystallization of the Limpet Teeth
  year: 2018
  resolved: true
- doi: 10.3389/fmars.2022.1038644
  arxiv: null
  title: A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization
    of limpet teeth
  year: 2022
  resolved: true
tags:
- scrape
- wipe
- clean
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: pad_scales (snake ventral scales) also gives direction-dependent
  friction, but that is a scaled skin sliding on a surface while this is an array
  of hard denticles that positively engage and shear material; pad_bristle is a brush,
  not a rasp. Bio scale 2-5 mm is the protruded ribbon length stated in the CtCBP-1
  full text, the only size the sources give for the working unit. Print scale 25-60
  mm chosen so the band covers a pad_plain-class fingertip face on a 5-150 mm brick,
  about 10x the biological band, because one denticle has to be at least one extrusion
  wide. No source in this seed printed any limpet radula, hence empty evidence lists;
  all tooth geometry other than band length is proposed, not measured.'
provenance:
  query: limpet radula teeth feeding
  seed: s068
  source: openalex
  worker: s068
  batch: 1
---

# Limpet radular rasp band

Organism: Patella vulgata and other docoglossan limpets (Patellogastropoda).

Structure. A ribbon-like feeding organ carrying more than 100 transverse rows of mineralised teeth, of which only the last 2-5 mm is protruded from the mouth and laid onto the rock. Successive rows alternate between tricuspid and unicuspid tooth forms across the width of the band.

Function. Rasps algal films and endolithic material off rock, the rows acting like shovels that lift scraped material as the band is dragged longitudinally across the substrate.

Mechanism. The band is set down on the surface and pulled toward the animal, so every denticle engages at a fixed rake angle and shears material in the drag direction only; lifting or reversing loses contact. Fresh rows arrive from behind as worn rows reach the leading edge, so the cutting geometry is renewed rather than sharpened.

Scale: organism 2 to 5 mm; proposed brick 25 to 60 mm.

References:
- The giant keyhole limpet radular teeth: A naturally-grown harvest machine (2015), doi:10.1016/j.jsb.2015.09.021
- THE FUNCTIONAL ANATOMY OF THE BUCCAL MASS OF THE LIMPET (PATELLA VULGATA) (1964), doi:10.1111/j.1469-7998.1964.tb03862.x
- The Microstructure, Proteomics and Crystallization of the Limpet Teeth (2018), doi:10.1002/pmic.201800194
- A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization of limpet teeth (2022), doi:10.3389/fmars.2022.1038644

Notes. Overlap: pad_scales (snake ventral scales) also gives direction-dependent friction, but that is a scaled skin sliding on a surface while this is an array of hard denticles that positively engage and shear material; pad_bristle is a brush, not a rasp. Bio scale 2-5 mm is the protruded ribbon length stated in the CtCBP-1 full text, the only size the sources give for the working unit. Print scale 25-60 mm chosen so the band covers a pad_plain-class fingertip face on a 5-150 mm brick, about 10x the biological band, because one denticle has to be at least one extrusion wide. No source in this seed printed any limpet radula, hence empty evidence lists; all tooth geometry other than band length is proposed, not measured.
