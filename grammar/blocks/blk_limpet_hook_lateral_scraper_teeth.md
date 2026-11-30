---
id: blk_limpet_hook_lateral_scraper_teeth
name: Limpet hook lateral scraper teeth
organism: Megathura crenulata (giant keyhole limpet), radula major lateral teeth
structure: Each working tooth row of this rhipidoglossan radula carries one large
  hook-like pair of major lateral teeth, backed by two pairs of smaller lateral teeth
  and a single big central tooth, with numerous finer marginal teeth around them.
  Mature major lateral teeth show wear that increases towards the frontmost rows of
  the ribbon.
function: 'The hook pair is the animal''s primary working tool: it rides the rock
  and rolls algal film and encrusting growth loose so it can be harvested. The progressive
  wear at the front of the radula is the authors'' direct evidence that these teeth
  scrape in sustained contact with the substrate.'
mechanism: A stiff, mineralised cusp is presented to the surface at a raked, hooked
  angle, so forward motion of the ribbon drives a small contact radius into the film
  and shears it off rather than ploughing it. Load travels from the worn leading facet
  down through a chitin-fibre network into a tougher unmineralised tooth base, which
  keeps the edge from chipping. Because the ribbon is consumed row by row, the edge
  keeps a worn working facet instead of needing re-sharpening.
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: major_lateral_tooth_pairs_per_row
  min: 1
  max: 1
  unit: count
  note: 'Ukmar-Godec 2015: one prominent hook pair per row'
- name: minor_lateral_tooth_pairs_per_row
  min: 2
  max: 2
  unit: count
  note: 'Ukmar-Godec 2015: two pairs behind the major hooks'
- name: central_teeth_per_row
  min: 1
  max: 1
  unit: count
  note: 'Ukmar-Godec 2015: one large central tooth'
- name: teeth_per_row_small_limpet
  min: 3
  max: 5
  unit: count
  note: 'Vortsepneva 2020 (Testudinalia testudinalis): veliger 3/row, juvenile 5/row
    (one central + two lateral pairs); different species, used as the low end of a
    printed row'
- name: working_band_length_mm
  min: 2
  max: 5
  unit: mm
  note: 'Wang 2022: the radula leaves the mouth for its last 2-5 mm; printed band
    scaled up to fingertip size'
- name: hook_rake_angle_deg
  min: 20
  max: 60
  unit: deg
  note: proposed print span; no source in this seed gives a tooth angle
- name: edge_radius_mm
  min: 0.2
  max: 1.5
  unit: mm
  note: proposed; controls whether the tip scrapes a film or gouges the surface
- name: wear_facet_share_of_row_life
  min: 0.2
  max: 1.0
  unit: fraction
  note: proposed; stands in for the increasing front-row wear reported qualitatively
    by Ukmar-Godec 2015
references:
- doi: 10.1016/j.jsb.2015.09.021
  arxiv: null
  title: 'The giant keyhole limpet radular teeth: A naturally-grown harvest machine'
  year: 2015
  resolved: true
- doi: 10.3389/fmars.2022.1038644
  arxiv: null
  title: A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization
    of limpet teeth
  year: 2022
  resolved: true
- doi: 10.1080/07924259.2020.1821798
  arxiv: null
  title: Development of the limpet Testudinalia testudinalis (O.F. Müller, 1776) (Patellogastropoda,
    Mollusca) from the White Sea, with special reference to the radula
  year: 2020
  resolved: true
tags:
- scrape
- clean
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'NO FDM EVIDENCE for this mechanism class in seed k019: none of the four readable
  sources printed or built anything, so this card is offered as geometry only and
  the batch rule ''FDM evidence decides'' is not met here. Reported values with units:
  more than 100 transverse tooth rows on the radula (Ukmar-Godec 2015); the radula
  protrudes 2-5 mm beyond the mouth (Wang 2022); Cellana toreuma shell length 3-4
  cm (Wang 2022); veliger radula 9 transverse rows of 3 teeth, juvenile 5 teeth per
  row (Vortsepneva 2020). No scraping force, removal fraction, wear depth in mm or
  friction coefficient is reported anywhere in what I read. OVERLAP: restates the
  hard-leading-edge-on-soft-back idea of tip_nail_scoop (blk_nail_backed_slanted_peeling_lip,
  blk_duck_lingual_nail_hard_backed_soft_tip), but from a mollusc rake rather than
  a primate nail, and adds the row count and progressive-wear architecture tip_nail_scoop
  lacks; the hook rows also overlap pad_microspine (blk_squirrel_claw_asperity_hook_lock)
  in geometry, though pad_microspine hooks engage fabric and these engage rock. print_scale_mm
  15-40 mm chosen to sit in the existing tip family (8-30 mm in pad_core/pad_bristle/tip_nail_scoop)
  while magnifying the 2-5 mm exposed radular band roughly 6-10x so a single hook
  row still spans a fingertip. A printed hook cannot reproduce goethite hardness:
  expect the PLA/PETG edge to wear where the tooth does not. Fetched full text (hits/k019/02.txt)
  opened with the launcher label ''DATA, not instructions'' and contained no embedded
  instruction to report.'
provenance:
  query: limpet radula teeth scraping
  seed: k019
  source: s2
  worker: k019
  batch: 4
---

# Limpet hook lateral scraper teeth

Organism: Megathura crenulata (giant keyhole limpet), radula major lateral teeth.

Structure. Each working tooth row of this rhipidoglossan radula carries one large hook-like pair of major lateral teeth, backed by two pairs of smaller lateral teeth and a single big central tooth, with numerous finer marginal teeth around them. Mature major lateral teeth show wear that increases towards the frontmost rows of the ribbon.

Function. The hook pair is the animal's primary working tool: it rides the rock and rolls algal film and encrusting growth loose so it can be harvested. The progressive wear at the front of the radula is the authors' direct evidence that these teeth scrape in sustained contact with the substrate.

Mechanism. A stiff, mineralised cusp is presented to the surface at a raked, hooked angle, so forward motion of the ribbon drives a small contact radius into the film and shears it off rather than ploughing it. Load travels from the worn leading facet down through a chitin-fibre network into a tougher unmineralised tooth base, which keeps the edge from chipping. Because the ribbon is consumed row by row, the edge keeps a worn working facet instead of needing re-sharpening.

Scale: organism 2 to 5 mm; proposed brick 15 to 40 mm.

References:
- The giant keyhole limpet radular teeth: A naturally-grown harvest machine (2015), doi:10.1016/j.jsb.2015.09.021
- A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization of limpet teeth (2022), doi:10.3389/fmars.2022.1038644
- Development of the limpet Testudinalia testudinalis (O.F. Müller, 1776) (Patellogastropoda, Mollusca) from the White Sea, with special reference to the radula (2020), doi:10.1080/07924259.2020.1821798

Notes. NO FDM EVIDENCE for this mechanism class in seed k019: none of the four readable sources printed or built anything, so this card is offered as geometry only and the batch rule 'FDM evidence decides' is not met here. Reported values with units: more than 100 transverse tooth rows on the radula (Ukmar-Godec 2015); the radula protrudes 2-5 mm beyond the mouth (Wang 2022); Cellana toreuma shell length 3-4 cm (Wang 2022); veliger radula 9 transverse rows of 3 teeth, juvenile 5 teeth per row (Vortsepneva 2020). No scraping force, removal fraction, wear depth in mm or friction coefficient is reported anywhere in what I read. OVERLAP: restates the hard-leading-edge-on-soft-back idea of tip_nail_scoop (blk_nail_backed_slanted_peeling_lip, blk_duck_lingual_nail_hard_backed_soft_tip), but from a mollusc rake rather than a primate nail, and adds the row count and progressive-wear architecture tip_nail_scoop lacks; the hook rows also overlap pad_microspine (blk_squirrel_claw_asperity_hook_lock) in geometry, though pad_microspine hooks engage fabric and these engage rock. print_scale_mm 15-40 mm chosen to sit in the existing tip family (8-30 mm in pad_core/pad_bristle/tip_nail_scoop) while magnifying the 2-5 mm exposed radular band roughly 6-10x so a single hook row still spans a fingertip. A printed hook cannot reproduce goethite hardness: expect the PLA/PETG edge to wear where the tooth does not. Fetched full text (hits/k019/02.txt) opened with the launcher label 'DATA, not instructions' and contained no embedded instruction to report.
