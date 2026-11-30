---
id: blk_advancing_radula_replacement_tooth
name: Advancing radula replacement tooth conveyor
organism: Limpets (Megathura crenulata, Cellana toreuma, Testudinalia testudinalis),
  whole radula ribbon on the odontophore
structure: The radula is a tongue-like ribbon carrying more than 100 transverse rows
  of teeth; rows are secreted at the back, mature as they advance, and take up new
  working positions along the ribbon. The last 2-5 mm of the ribbon leaves the mouth
  and does the contact work.
function: 'It gives the animal a permanently fresh scraping edge without re-sharpening:
  a tooth performs briefly at the front, wears, and is shed, with the next row already
  standing in its place. Development shows the same conveyor running from larval stages,
  when nine rows of three teeth are already laid down, through to the juvenile and
  adult tooth forms.'
mechanism: 'The odontophore pushes the ribbon so each row is presented to the substrate
  at a fixed angle, loaded in sequence rather than all at once, which spreads wear
  along the band. Maturation changes composition and stiffness along the ribbon in
  one direction, so a row hardens before it reaches the working position and is spent
  after it. The result is a consumable tool: the working edge is sacrificial and self-replacing,
  and the band keeps its geometry as it is eaten away.'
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
- servo
parameters:
- name: transverse_tooth_rows
  min: 100
  max: 400
  unit: count
  note: 'Ukmar-Godec 2015: more than 100 rows on the M. crenulata radula'
- name: rows_on_larval_ribbon
  min: 9
  max: 9
  unit: count
  note: 'Vortsepneva 2020: veliger radula of Testudinalia testudinalis has nine transverse
    rows'
- name: teeth_per_row
  min: 3
  max: 5
  unit: count
  note: 'Vortsepneva 2020: 3 per row in the veliger, 5 (one central plus two lateral
    pairs) in the juvenile; adults add hook-like marginal teeth'
- name: engaged_band_length_mm
  min: 2
  max: 5
  unit: mm
  note: 'Wang 2022: the last 2-5 mm of the radula is outside the mouth; printed analogue
    is the contact band at the tip'
- name: replacement_rows_per_printed_band
  min: 3
  max: 12
  unit: count
  note: proposed; how many spare tooth rows to print into one consumable strip
- name: row_pitch_mm
  min: 2
  max: 8
  unit: mm
  note: proposed; set by a printed tooth row that still reaches an inside corner
- name: index_travel_per_stroke_mm
  min: 1
  max: 8
  unit: mm
  note: proposed; advance one spent row per jaw stroke or per swap
references:
- doi: 10.1016/j.jsb.2015.09.021
  arxiv: null
  title: 'The giant keyhole limpet radular teeth: A naturally-grown harvest machine'
  year: 2015
  resolved: true
- doi: 10.1080/07924259.2020.1821798
  arxiv: null
  title: Development of the limpet Testudinalia testudinalis (O.F. Müller, 1776) (Patellogastropoda,
    Mollusca) from the White Sea, with special reference to the radula
  year: 2020
  resolved: true
- doi: 10.3389/fmars.2022.1038644
  arxiv: null
  title: A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization
    of limpet teeth
  year: 2022
  resolved: true
tags:
- scrape
- clean
- reach
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'The transferable idea is consumability, not the mineral: print a strip of
  several tooth rows, index or slide it forward as the front row wears, and the scraper
  edge never needs grinding. Reported values with units: >100 rows, teeth maturing
  and advancing in position along the radula, frontmost rows most worn (Ukmar-Godec
  2015); veliger 9 transverse rows of 3 teeth, juvenile 5 teeth per row with two lateral
  pairs and one hook-like marginal pair (Vortsepneva 2020); 2-5 mm exposed ribbon,
  3-4 cm shell length (Wang 2022). No wear rate, force or lifetime number is given
  by any of these. NO FDM EVIDENCE in this seed: the architecture is from microscopy
  and development studies, nothing printed. OVERLAP: closest to tip_nail_scoop''s
  blk_replaceable_nail_lip_for_thin_card_scoop (replaceable edge) and to pad_tread
  as a face that can be swapped, and it can be built on the host_jaw brick; no existing
  brick carries the advancing-multi-row idea, so this is the one genuinely new tip
  mechanism the seed produced. ''servo'' in actuation is my proposal for row indexing,
  not a source claim - the biology is muscular/odontophore-driven, which the passive
  and host_jaw entries cover. Risk: printed TPU or PETG rows will dull rather than
  shed cleanly, so the conveyor may be worth printing as a cheap consumable cassette
  swapped by hand.'
provenance:
  query: limpet radula teeth scraping
  seed: k019
  source: s2
  worker: k019
  batch: 4
---

# Advancing radula replacement tooth conveyor

Organism: Limpets (Megathura crenulata, Cellana toreuma, Testudinalia testudinalis), whole radula ribbon on the odontophore.

Structure. The radula is a tongue-like ribbon carrying more than 100 transverse rows of teeth; rows are secreted at the back, mature as they advance, and take up new working positions along the ribbon. The last 2-5 mm of the ribbon leaves the mouth and does the contact work.

Function. It gives the animal a permanently fresh scraping edge without re-sharpening: a tooth performs briefly at the front, wears, and is shed, with the next row already standing in its place. Development shows the same conveyor running from larval stages, when nine rows of three teeth are already laid down, through to the juvenile and adult tooth forms.

Mechanism. The odontophore pushes the ribbon so each row is presented to the substrate at a fixed angle, loaded in sequence rather than all at once, which spreads wear along the band. Maturation changes composition and stiffness along the ribbon in one direction, so a row hardens before it reaches the working position and is spent after it. The result is a consumable tool: the working edge is sacrificial and self-replacing, and the band keeps its geometry as it is eaten away.

Scale: organism 2 to 5 mm; proposed brick 25 to 60 mm.

References:
- The giant keyhole limpet radular teeth: A naturally-grown harvest machine (2015), doi:10.1016/j.jsb.2015.09.021
- Development of the limpet Testudinalia testudinalis (O.F. Müller, 1776) (Patellogastropoda, Mollusca) from the White Sea, with special reference to the radula (2020), doi:10.1080/07924259.2020.1821798
- A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization of limpet teeth (2022), doi:10.3389/fmars.2022.1038644

Notes. The transferable idea is consumability, not the mineral: print a strip of several tooth rows, index or slide it forward as the front row wears, and the scraper edge never needs grinding. Reported values with units: >100 rows, teeth maturing and advancing in position along the radula, frontmost rows most worn (Ukmar-Godec 2015); veliger 9 transverse rows of 3 teeth, juvenile 5 teeth per row with two lateral pairs and one hook-like marginal pair (Vortsepneva 2020); 2-5 mm exposed ribbon, 3-4 cm shell length (Wang 2022). No wear rate, force or lifetime number is given by any of these. NO FDM EVIDENCE in this seed: the architecture is from microscopy and development studies, nothing printed. OVERLAP: closest to tip_nail_scoop's blk_replaceable_nail_lip_for_thin_card_scoop (replaceable edge) and to pad_tread as a face that can be swapped, and it can be built on the host_jaw brick; no existing brick carries the advancing-multi-row idea, so this is the one genuinely new tip mechanism the seed produced. 'servo' in actuation is my proposal for row indexing, not a source claim - the biology is muscular/odontophore-driven, which the passive and host_jaw entries cover. Risk: printed TPU or PETG rows will dull rather than shed cleanly, so the conveyor may be worth printing as a cheap consumable cassette swapped by hand.
